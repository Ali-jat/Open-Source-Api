"""
AgentOrchestrator — Manages multiple user agents, each with 20 sub-agents.

The orchestrator is the top-level controller that:
- Manages N user-facing agents
- Each agent auto-decomposes into up to 20 sub-agents
- Example: 5 agents → 5 × 20 = 100 sub-agents total
- Routes tasks to appropriate agents
- Ensures no cross-agent interference
- Monitors overall system health

Architecture:
    User → Orchestrator
              ├── Agent 1 (Research)    → 20 sub-agents
              ├── Agent 2 (Code)        → 20 sub-agents
              ├── Agent 3 (Analysis)    → 20 sub-agents
              ├── Agent 4 (Writing)     → 20 sub-agents
              └── Agent 5 (Planning)    → 20 sub-agents
                                          ─────────────
                                          100 sub-agents total
"""

from __future__ import annotations

import asyncio
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Optional

from agents.base_agent import BaseAgent, AgentResult, AgentStatus
from agents.guardrails import GuardrailEngine, RolePermissions
from agents.task_decomposer import TaskComplexity


@dataclass
class OrchestratorStats:
    """Overall system statistics."""
    total_agents: int = 0
    total_sub_agents: int = 0
    total_tasks_completed: int = 0
    total_tasks_failed: int = 0
    avg_success_rate: float = 0.0
    uptime_seconds: float = 0.0
    agents_by_domain: dict[str, int] = field(default_factory=dict)


class AgentOrchestrator:
    """
    Top-level orchestrator managing multiple agents.

    Each agent internally manages up to 20 sub-agents. The orchestrator:
    - Creates and registers agents
    - Routes tasks to the right agent
    - Can run multiple agents in parallel on different tasks
    - Provides unified monitoring and statistics
    - Shares a single GuardrailEngine across all agents

    Example:
        orch = AgentOrchestrator()
        orch.add_agent("researcher", domain="research")
        orch.add_agent("coder", domain="software_engineering")
        orch.add_agent("analyst", domain="data_analysis")

        # Each agent has 20 sub-agents internally
        result = await orch.execute("researcher", "Compare ML frameworks")
    """

    def __init__(
        self,
        guardrails: Optional[GuardrailEngine] = None,
        max_agents: int = 50,
    ):
        self.guardrails = guardrails or GuardrailEngine()
        self.max_agents = max_agents
        self._agents: dict[str, BaseAgent] = {}
        self._start_time = time.time()
        self._task_history: list[dict[str, Any]] = []

    @property
    def agent_count(self) -> int:
        return len(self._agents)

    @property
    def total_sub_agents(self) -> int:
        """Total sub-agents across all agents (up to N × 20)."""
        return sum(a.sub_agent_count for a in self._agents.values())

    def add_agent(
        self,
        name: str,
        domain: str = "general",
        role: Optional[str] = None,
        max_sub_agents: int = 20,
        custom_processor: Optional[Callable] = None,
        custom_aggregator: Optional[Callable] = None,
    ) -> BaseAgent:
        """
        Add a new agent to the orchestrator.

        The agent will automatically have up to 20 sub-agents when tasks
        are executed. Sub-agents are created on-demand, not at registration.

        Args:
            name: Unique name for the agent.
            domain: The agent's specialization domain.
            role: Role for guardrail enforcement. Auto-inferred if not set.
            max_sub_agents: Max sub-agents for this agent (cap: 20).
            custom_processor: Custom processing function for sub-agents.
            custom_aggregator: Custom result aggregation function.

        Returns:
            The created BaseAgent instance.
        """
        if name in self._agents:
            raise ValueError(f"Agent '{name}' already exists")
        if len(self._agents) >= self.max_agents:
            raise ValueError(f"Max agent limit ({self.max_agents}) reached")

        agent = BaseAgent(
            name=name,
            domain=domain,
            guardrails=self.guardrails,
            role=role,
            max_sub_agents=max_sub_agents,
            custom_processor=custom_processor,
            custom_aggregator=custom_aggregator,
        )
        self._agents[name] = agent
        return agent

    def remove_agent(self, name: str) -> bool:
        """Remove an agent by name."""
        if name in self._agents:
            del self._agents[name]
            return True
        return False

    def get_agent(self, name: str) -> Optional[BaseAgent]:
        """Get an agent by name."""
        return self._agents.get(name)

    def list_agents(self) -> list[dict[str, Any]]:
        """List all registered agents with their stats."""
        return [
            {
                "name": a.name,
                "domain": a.domain,
                "role": a.role,
                "status": a.status.name,
                "sub_agent_count": a.sub_agent_count,
                "tasks_completed": len(a.get_history()),
            }
            for a in self._agents.values()
        ]

    async def execute(
        self,
        agent_name: str,
        task: str,
        context: Optional[dict[str, Any]] = None,
        complexity_override: Optional[TaskComplexity] = None,
    ) -> AgentResult:
        """
        Execute a task on a specific agent.

        The agent will internally decompose the task into up to 20 sub-agents,
        execute them in phases, and return the aggregated result.

        Args:
            agent_name: Name of the agent to use.
            task: The task description.
            context: Optional context data.
            complexity_override: Force a specific complexity.

        Returns:
            AgentResult with full output and sub-agent details.
        """
        agent = self._agents.get(agent_name)
        if agent is None:
            raise ValueError(f"Agent '{agent_name}' not found. Available: {list(self._agents.keys())}")

        result = await agent.execute(
            task=task,
            context=context,
            complexity_override=complexity_override,
        )

        self._task_history.append({
            "agent_name": agent_name,
            "task": task[:200],
            "status": result.status.name,
            "duration": result.duration_seconds,
            "sub_agents_used": len(result.sub_results),
            "success_rate": result.success_rate,
            "timestamp": time.time(),
        })

        return result

    async def execute_parallel(
        self,
        tasks: list[tuple[str, str, Optional[dict]]],
    ) -> list[AgentResult]:
        """
        Execute multiple tasks on different agents in parallel.

        Args:
            tasks: List of (agent_name, task_description, optional_context) tuples.

        Returns:
            List of AgentResult, one per task.

        Example:
            results = await orch.execute_parallel([
                ("researcher", "Find ML papers", None),
                ("coder", "Write a REST API", {"language": "python"}),
                ("analyst", "Analyze sales data", {"dataset": "q4_2025"}),
            ])
        """
        coroutines = []
        for agent_name, task, context in tasks:
            coroutines.append(self.execute(agent_name, task, context))
        return await asyncio.gather(*coroutines, return_exceptions=False)

    async def auto_route(
        self,
        task: str,
        context: Optional[dict[str, Any]] = None,
    ) -> AgentResult:
        """
        Automatically route a task to the best available agent.

        Uses keyword matching to determine the most appropriate agent.
        """
        if not self._agents:
            raise ValueError("No agents registered")

        # Domain keyword mapping
        domain_keywords = {
            "research": ["research", "find", "search", "investigate", "look up", "discover"],
            "software_engineering": ["code", "program", "implement", "build", "debug", "fix", "develop", "api"],
            "data_analysis": ["analyze", "data", "statistics", "chart", "graph", "trend", "metric"],
            "content_creation": ["write", "draft", "article", "blog", "content", "copy", "email"],
            "project_management": ["plan", "schedule", "milestone", "deadline", "project", "roadmap"],
        }

        task_lower = task.lower()
        best_agent = None
        best_score = -1

        for agent in self._agents.values():
            score = 0
            keywords = domain_keywords.get(agent.domain, [])
            for kw in keywords:
                if kw in task_lower:
                    score += 1
            if score > best_score:
                best_score = score
                best_agent = agent

        if best_agent is None:
            best_agent = list(self._agents.values())[0]

        return await self.execute(best_agent.name, task, context)

    async def cancel_agent(self, agent_name: str) -> bool:
        """Cancel all running sub-agents on a specific agent."""
        agent = self._agents.get(agent_name)
        if agent:
            await agent.cancel_all()
            return True
        return False

    async def cancel_all(self) -> None:
        """Cancel all running tasks across all agents."""
        for agent in self._agents.values():
            await agent.cancel_all()

    def get_stats(self) -> OrchestratorStats:
        """Get comprehensive orchestrator statistics."""
        total_completed = sum(
            len(a.get_history()) for a in self._agents.values()
        )
        total_sub = sum(a.sub_agent_count for a in self._agents.values())
        domains: dict[str, int] = {}
        for a in self._agents.values():
            domains[a.domain] = domains.get(a.domain, 0) + 1

        avg_success = 0.0
        if self._task_history:
            avg_success = sum(
                t["success_rate"] for t in self._task_history
            ) / len(self._task_history)

        return OrchestratorStats(
            total_agents=len(self._agents),
            total_sub_agents=total_sub,
            total_tasks_completed=total_completed,
            avg_success_rate=avg_success,
            uptime_seconds=time.time() - self._start_time,
            agents_by_domain=domains,
        )

    def get_detailed_report(self) -> dict[str, Any]:
        """Get a detailed report of all agents and their sub-agents."""
        return {
            "orchestrator": {
                "uptime": time.time() - self._start_time,
                "total_agents": len(self._agents),
                "max_agents": self.max_agents,
                "total_sub_agents": self.total_sub_agents,
                "max_possible_sub_agents": len(self._agents) * 20,
            },
            "agents": {
                name: agent.get_stats()
                for name, agent in self._agents.items()
            },
            "guardrails": self.guardrails.get_stats(),
            "task_history": self._task_history[-50:],  # Last 50 tasks
        }
