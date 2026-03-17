"""
SubAgent — Lightweight internal task processor.

Sub-agents are NOT independent processes or GPU consumers. They are
logical units within a parent agent that:
- Process a single isolated slice of a decomposed task
- Maintain their own context boundary (no cross-contamination)
- Report results back to the parent agent
- Have guardrails enforced by the parent's GuardrailEngine

A single parent agent spawns up to 20 sub-agents. These run within
the parent's resource allocation — zero additional GPU overhead.
"""

from __future__ import annotations

import asyncio
import time
import uuid
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any, Callable, Optional

from agents.task_decomposer import SubTaskDefinition, SubTaskType
from agents.guardrails import GuardrailEngine, GuardrailViolation


class SubAgentStatus(Enum):
    """Lifecycle status of a sub-agent."""
    IDLE = auto()
    RUNNING = auto()
    COMPLETED = auto()
    FAILED = auto()
    BLOCKED = auto()
    CANCELLED = auto()


@dataclass
class SubAgentResult:
    """Result produced by a sub-agent."""
    sub_agent_id: str
    task_id: str
    status: SubAgentStatus = SubAgentStatus.COMPLETED
    output: Any = None
    error: Optional[str] = None
    started_at: float = 0.0
    completed_at: float = 0.0
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def duration_seconds(self) -> float:
        if self.started_at and self.completed_at:
            return self.completed_at - self.started_at
        return 0.0


class SubAgent:
    """
    A lightweight, isolated task processor within a parent agent.

    Each sub-agent:
    - Has a unique ID and assigned task definition
    - Maintains its own isolated context (cannot access other sub-agents' data)
    - Processes exactly one sub-task
    - Is bound by guardrails from the parent agent
    - Runs within the parent's resource allocation (no GPU overhead)
    """

    def __init__(
        self,
        task_def: SubTaskDefinition,
        parent_agent_id: str,
        guardrails: GuardrailEngine,
        processor: Optional[Callable] = None,
    ):
        self.id = f"{parent_agent_id}::sub-{task_def.id}-{uuid.uuid4().hex[:6]}"
        self.task_def = task_def
        self.parent_agent_id = parent_agent_id
        self.guardrails = guardrails
        self.status = SubAgentStatus.IDLE
        self._processor = processor or self._default_processor
        self._context: dict[str, Any] = {}
        self._result: Optional[SubAgentResult] = None
        self._start_time: float = 0.0

        # Register context boundaries with guardrails
        self.guardrails.register_context(self.id, task_def.context_keys)

    @property
    def name(self) -> str:
        return self.task_def.name

    @property
    def result(self) -> Optional[SubAgentResult]:
        return self._result

    @property
    def is_complete(self) -> bool:
        return self.status in (SubAgentStatus.COMPLETED, SubAgentStatus.FAILED,
                               SubAgentStatus.CANCELLED)

    def set_context(self, key: str, value: Any) -> bool:
        """
        Set a context value, enforcing isolation boundaries.

        Returns False if the key is outside this sub-agent's allowed context.
        """
        allowed, violation = self.guardrails.validate_context_access(self.id, key)
        if not allowed:
            return False
        self._context[key] = value
        return True

    def get_context(self, key: str) -> Optional[Any]:
        """Get a context value if within allowed boundaries."""
        allowed, _ = self.guardrails.validate_context_access(self.id, key)
        if not allowed:
            return None
        return self._context.get(key)

    async def execute(self, input_data: Any = None) -> SubAgentResult:
        """
        Execute the sub-agent's task.

        This is a lightweight operation — no GPU allocation, no new process.
        It's simply a function call within the parent agent's existing context.
        """
        # Check rate limits
        allowed, violation = self.guardrails.check_rate_limit(self.id)
        if not allowed:
            self.status = SubAgentStatus.BLOCKED
            return SubAgentResult(
                sub_agent_id=self.id,
                task_id=self.task_def.id,
                status=SubAgentStatus.BLOCKED,
                error=f"Rate limited: {violation.description if violation else 'unknown'}",
            )

        # Acquire task slot
        allowed, violation = self.guardrails.acquire_task_slot(self.parent_agent_id)
        if not allowed:
            self.status = SubAgentStatus.BLOCKED
            return SubAgentResult(
                sub_agent_id=self.id,
                task_id=self.task_def.id,
                status=SubAgentStatus.BLOCKED,
                error=f"No task slots available: {violation.description if violation else 'unknown'}",
            )

        self.status = SubAgentStatus.RUNNING
        self._start_time = time.time()

        try:
            # Execute with timeout
            output = await asyncio.wait_for(
                self._processor(input_data, self._context, self.task_def),
                timeout=self.task_def.timeout_seconds,
            )

            # Validate output
            if isinstance(output, str):
                allowed, violation = self.guardrails.validate_output_size(self.id, output)
                if not allowed:
                    self.status = SubAgentStatus.FAILED
                    self._result = SubAgentResult(
                        sub_agent_id=self.id,
                        task_id=self.task_def.id,
                        status=SubAgentStatus.FAILED,
                        error="Output size exceeded limit",
                        started_at=self._start_time,
                        completed_at=time.time(),
                    )
                    return self._result

                allowed, violation = self.guardrails.validate_content(self.id, output)
                if not allowed:
                    self.status = SubAgentStatus.FAILED
                    self._result = SubAgentResult(
                        sub_agent_id=self.id,
                        task_id=self.task_def.id,
                        status=SubAgentStatus.FAILED,
                        error=f"Content safety violation: {violation.description if violation else 'unknown'}",
                        started_at=self._start_time,
                        completed_at=time.time(),
                    )
                    return self._result

            self.status = SubAgentStatus.COMPLETED
            self._result = SubAgentResult(
                sub_agent_id=self.id,
                task_id=self.task_def.id,
                status=SubAgentStatus.COMPLETED,
                output=output,
                started_at=self._start_time,
                completed_at=time.time(),
            )
            return self._result

        except asyncio.TimeoutError:
            self.status = SubAgentStatus.FAILED
            self._result = SubAgentResult(
                sub_agent_id=self.id,
                task_id=self.task_def.id,
                status=SubAgentStatus.FAILED,
                error=f"Timeout after {self.task_def.timeout_seconds}s",
                started_at=self._start_time,
                completed_at=time.time(),
            )
            return self._result

        except Exception as e:
            self.status = SubAgentStatus.FAILED
            self._result = SubAgentResult(
                sub_agent_id=self.id,
                task_id=self.task_def.id,
                status=SubAgentStatus.FAILED,
                error=str(e),
                started_at=self._start_time,
                completed_at=time.time(),
            )
            return self._result

        finally:
            self.guardrails.release_task_slot(self.parent_agent_id)

    async def cancel(self) -> None:
        """Cancel the sub-agent if it's running."""
        if self.status == SubAgentStatus.RUNNING:
            self.status = SubAgentStatus.CANCELLED
            self._result = SubAgentResult(
                sub_agent_id=self.id,
                task_id=self.task_def.id,
                status=SubAgentStatus.CANCELLED,
                started_at=self._start_time,
                completed_at=time.time(),
            )

    @staticmethod
    async def _default_processor(
        input_data: Any,
        context: dict[str, Any],
        task_def: SubTaskDefinition,
    ) -> dict[str, Any]:
        """
        Default processor — returns a structured placeholder result.

        In a real deployment, this would be replaced with actual processing
        logic (LLM calls, data processing, API calls, etc.).
        """
        return {
            "task_name": task_def.name,
            "task_type": task_def.task_type.value,
            "input_received": input_data is not None,
            "context_keys_available": list(context.keys()),
            "status": "processed",
            "message": f"Sub-task '{task_def.name}' processed successfully.",
        }

    def get_stats(self) -> dict[str, Any]:
        """Get sub-agent statistics."""
        return {
            "id": self.id,
            "name": self.name,
            "status": self.status.name,
            "task_type": self.task_def.task_type.value,
            "priority": self.task_def.priority,
            "duration": self._result.duration_seconds if self._result else 0.0,
            "has_result": self._result is not None,
            "context_keys": list(self.task_def.context_keys),
        }
