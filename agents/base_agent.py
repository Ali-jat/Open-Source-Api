"""
BaseAgent — A user-facing agent that auto-decomposes into 20 sub-agents.

Each BaseAgent:
1. Receives a task from the user/orchestrator
2. Uses TaskDecomposer to break it into up to 20 sub-tasks
3. Spawns a SubAgent for each sub-task
4. Executes sub-agents in phases (parallel within phase, sequential across)
5. Aggregates results back into a single coherent output

All of this happens INTERNALLY — the sub-agents are the agent's own
internal processing units. No additional GPU, no extra processes.
"""

from __future__ import annotations

import asyncio
import time
import uuid
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any, Callable, Optional

from agents.sub_agent import SubAgent, SubAgentResult, SubAgentStatus
from agents.task_decomposer import (
    TaskDecomposer,
    DecompositionPlan,
    TaskComplexity,
    SubTaskDefinition,
)
from agents.guardrails import GuardrailEngine, RolePermissions, ROLE_TEMPLATES


class AgentStatus(Enum):
    """Lifecycle status of a parent agent."""
    IDLE = auto()
    DECOMPOSING = auto()
    EXECUTING = auto()
    AGGREGATING = auto()
    COMPLETED = auto()
    FAILED = auto()


@dataclass
class AgentResult:
    """Aggregated result from all sub-agents."""
    agent_id: str
    agent_name: str
    status: AgentStatus = AgentStatus.COMPLETED
    output: Any = None
    sub_results: list[SubAgentResult] = field(default_factory=list)
    decomposition_plan: Optional[DecompositionPlan] = None
    started_at: float = 0.0
    completed_at: float = 0.0
    error: Optional[str] = None
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def duration_seconds(self) -> float:
        if self.started_at and self.completed_at:
            return self.completed_at - self.started_at
        return 0.0

    @property
    def success_rate(self) -> float:
        if not self.sub_results:
            return 0.0
        successes = sum(
            1 for r in self.sub_results if r.status == SubAgentStatus.COMPLETED
        )
        return successes / len(self.sub_results)


class BaseAgent:
    """
    User-facing agent with automatic sub-agent decomposition.

    Usage:
        agent = BaseAgent(name="researcher", domain="research")
        result = await agent.execute("Find top 10 ML frameworks")
        print(result.output)

    Internally, this will:
    1. Decompose the task into up to 20 sub-tasks
    2. Create 20 SubAgent instances
    3. Execute them in phased parallel batches
    4. Aggregate all results into a single output
    """

    def __init__(
        self,
        name: str,
        domain: str = "general",
        guardrails: Optional[GuardrailEngine] = None,
        role: Optional[str] = None,
        max_sub_agents: int = 20,
        custom_processor: Optional[Callable] = None,
        custom_aggregator: Optional[Callable] = None,
    ):
        self.id = f"agent-{name}-{uuid.uuid4().hex[:8]}"
        self.name = name
        self.domain = domain
        self.guardrails = guardrails or GuardrailEngine()
        self.role = role or self._infer_role(domain)
        self.max_sub_agents = min(max_sub_agents, 20)
        self.status = AgentStatus.IDLE
        self._decomposer = TaskDecomposer(max_sub_tasks=self.max_sub_agents)
        self._sub_agents: list[SubAgent] = []
        self._custom_processor = custom_processor
        self._custom_aggregator = custom_aggregator or self._default_aggregator
        self._history: list[AgentResult] = []

    @staticmethod
    def _infer_role(domain: str) -> str:
        """Infer the best role for a given domain."""
        domain_to_role = {
            "research": "researcher",
            "software_engineering": "coder",
            "programming": "coder",
            "data_analysis": "analyst",
            "content_creation": "writer",
            "general": "assistant",
            "project_management": "planner",
        }
        return domain_to_role.get(domain, "assistant")

    @property
    def sub_agent_count(self) -> int:
        return len(self._sub_agents)

    @property
    def active_sub_agents(self) -> list[SubAgent]:
        return [sa for sa in self._sub_agents if sa.status == SubAgentStatus.RUNNING]

    async def execute(
        self,
        task: str,
        context: Optional[dict[str, Any]] = None,
        complexity_override: Optional[TaskComplexity] = None,
    ) -> AgentResult:
        """
        Execute a task by decomposing it into sub-agent work units.

        This is the main entry point. Internally:
        1. Decomposes task → sub-tasks (no GPU cost)
        2. Creates sub-agents (lightweight objects, no GPU cost)
        3. Runs sub-agents in phases (parallel within phase)
        4. Aggregates results

        Args:
            task: The task description.
            context: Optional context/data for the task.
            complexity_override: Force a specific complexity level.

        Returns:
            AgentResult with aggregated output from all sub-agents.
        """
        start_time = time.time()

        # ── Phase 1: Decompose ─────────────────────────────────────────
        self.status = AgentStatus.DECOMPOSING
        plan = self._decomposer.decompose(
            task=task,
            domain=self.domain,
            complexity_override=complexity_override,
            context=context,
        )

        # ── Phase 2: Create Sub-Agents ─────────────────────────────────
        self._sub_agents = []
        for task_def in plan.sub_tasks:
            sub_agent = SubAgent(
                task_def=task_def,
                parent_agent_id=self.id,
                guardrails=self.guardrails,
                processor=self._custom_processor,
            )
            # Inject context if provided
            if context:
                for key in task_def.context_keys:
                    if key in context:
                        sub_agent.set_context(key, context[key])
            self._sub_agents.append(sub_agent)

        # ── Phase 3: Execute in Phases ─────────────────────────────────
        self.status = AgentStatus.EXECUTING
        all_results: list[SubAgentResult] = []
        phase_outputs: dict[str, Any] = {}

        for phase_idx, phase_task_ids in enumerate(plan.execution_order):
            # Find sub-agents in this phase
            phase_agents = [
                sa for sa in self._sub_agents if sa.task_def.id in phase_task_ids
            ]

            # Build input for this phase from previous phase outputs
            phase_input = {
                "phase": phase_idx,
                "previous_outputs": phase_outputs,
                "original_task": task,
                "context": context,
            }

            # Execute all sub-agents in this phase concurrently
            phase_tasks = [sa.execute(phase_input) for sa in phase_agents]
            phase_results = await asyncio.gather(*phase_tasks, return_exceptions=True)

            for sa, result in zip(phase_agents, phase_results):
                if isinstance(result, Exception):
                    result = SubAgentResult(
                        sub_agent_id=sa.id,
                        task_id=sa.task_def.id,
                        status=SubAgentStatus.FAILED,
                        error=str(result),
                        started_at=start_time,
                        completed_at=time.time(),
                    )
                all_results.append(result)
                if result.status == SubAgentStatus.COMPLETED:
                    phase_outputs[sa.task_def.id] = result.output

        # ── Phase 4: Aggregate ─────────────────────────────────────────
        self.status = AgentStatus.AGGREGATING
        aggregated_output = await self._custom_aggregator(all_results, plan, task)

        # ── Build final result ─────────────────────────────────────────
        self.status = AgentStatus.COMPLETED
        result = AgentResult(
            agent_id=self.id,
            agent_name=self.name,
            status=AgentStatus.COMPLETED,
            output=aggregated_output,
            sub_results=all_results,
            decomposition_plan=plan,
            started_at=start_time,
            completed_at=time.time(),
            metadata={
                "domain": self.domain,
                "role": self.role,
                "sub_agent_count": len(self._sub_agents),
                "success_rate": sum(
                    1 for r in all_results if r.status == SubAgentStatus.COMPLETED
                ) / max(len(all_results), 1),
                "phases_executed": len(plan.execution_order),
            },
        )

        self._history.append(result)
        return result

    @staticmethod
    async def _default_aggregator(
        results: list[SubAgentResult],
        plan: DecompositionPlan,
        original_task: str,
    ) -> dict[str, Any]:
        """
        Default aggregator — combines sub-agent results into a structured output.

        Override this with a custom aggregator for domain-specific merging.
        """
        successful = [r for r in results if r.status == SubAgentStatus.COMPLETED]
        failed = [r for r in results if r.status == SubAgentStatus.FAILED]

        outputs_by_phase: dict[int, list[Any]] = {}
        for phase_idx, phase_ids in enumerate(plan.execution_order):
            phase_outputs = []
            for r in successful:
                if r.task_id in phase_ids:
                    phase_outputs.append(r.output)
            outputs_by_phase[phase_idx] = phase_outputs

        return {
            "task": original_task,
            "total_sub_agents": len(results),
            "successful": len(successful),
            "failed": len(failed),
            "outputs_by_phase": outputs_by_phase,
            "all_outputs": [r.output for r in successful],
            "errors": [{"task_id": r.task_id, "error": r.error} for r in failed],
            "complexity": plan.complexity.name,
        }

    async def cancel_all(self) -> None:
        """Cancel all running sub-agents."""
        for sa in self._sub_agents:
            if sa.status == SubAgentStatus.RUNNING:
                await sa.cancel()
        self.status = AgentStatus.IDLE

    def get_stats(self) -> dict[str, Any]:
        """Get agent statistics including sub-agent breakdown."""
        return {
            "agent_id": self.id,
            "agent_name": self.name,
            "domain": self.domain,
            "role": self.role,
            "status": self.status.name,
            "sub_agents": [sa.get_stats() for sa in self._sub_agents],
            "sub_agent_count": len(self._sub_agents),
            "active_sub_agents": len(self.active_sub_agents),
            "tasks_completed": len(self._history),
            "avg_success_rate": (
                sum(r.success_rate for r in self._history) / len(self._history)
                if self._history
                else 0.0
            ),
        }

    def get_history(self) -> list[AgentResult]:
        """Get task execution history."""
        return list(self._history)
