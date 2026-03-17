"""
GuardrailEngine — Safety, rate limiting, context boundaries, and role enforcement.

Provides comprehensive guardrails for agents and sub-agents:
- Input/output validation
- Role-based access control
- Task boundary enforcement (sub-agents stay in their lane)
- Rate limiting per agent
- Content safety filters
- Context isolation (no data leakage between sub-agents)
- Resource usage caps (prevents GPU/memory abuse)
"""

from __future__ import annotations

import time
import re
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any, Callable, Optional


class ViolationType(Enum):
    """Types of guardrail violations."""
    ROLE_VIOLATION = auto()
    BOUNDARY_VIOLATION = auto()
    RATE_LIMIT_EXCEEDED = auto()
    CONTENT_UNSAFE = auto()
    RESOURCE_EXCEEDED = auto()
    INPUT_INVALID = auto()
    OUTPUT_INVALID = auto()
    CONTEXT_LEAK = auto()
    UNAUTHORIZED_ACTION = auto()


@dataclass
class GuardrailViolation:
    """Record of a guardrail violation."""
    violation_type: ViolationType
    agent_id: str
    description: str
    timestamp: float = field(default_factory=time.time)
    severity: str = "medium"  # low, medium, high, critical
    blocked: bool = True


@dataclass
class RateLimitConfig:
    """Rate limiting configuration."""
    max_requests_per_second: float = 50.0
    max_requests_per_minute: float = 500.0
    max_concurrent_tasks: int = 20
    burst_allowance: int = 10


@dataclass
class ResourceLimits:
    """Resource usage limits — ensures sub-agents don't hog resources."""
    max_memory_mb: float = 512.0
    max_task_duration_seconds: float = 300.0
    max_output_size_bytes: int = 10 * 1024 * 1024  # 10 MB
    max_recursion_depth: int = 5
    max_sub_agents: int = 20


@dataclass
class RolePermissions:
    """Permissions assigned to an agent role."""
    role_name: str
    allowed_actions: list[str] = field(default_factory=list)
    denied_actions: list[str] = field(default_factory=list)
    allowed_domains: list[str] = field(default_factory=list)
    can_spawn_sub_agents: bool = True
    can_access_network: bool = False
    can_modify_state: bool = False
    can_access_filesystem: bool = False
    max_sub_agents: int = 20


# ── Pre-built role templates ──────────────────────────────────────────

ROLE_TEMPLATES: dict[str, RolePermissions] = {
    "researcher": RolePermissions(
        role_name="researcher",
        allowed_actions=["search", "read", "summarize", "compare", "analyze",
                         "extract", "classify", "rank", "filter", "validate"],
        denied_actions=["write_file", "execute_code", "modify_database",
                        "send_message", "delete"],
        allowed_domains=["research", "analysis", "information_retrieval"],
        can_access_network=True,
        can_modify_state=False,
    ),
    "coder": RolePermissions(
        role_name="coder",
        allowed_actions=["read_code", "write_code", "analyze_code", "refactor",
                         "debug", "test", "lint", "format", "compile",
                         "generate_docs"],
        denied_actions=["deploy", "delete_production", "modify_infrastructure"],
        allowed_domains=["software_engineering", "programming", "devops"],
        can_access_filesystem=True,
        can_modify_state=True,
    ),
    "analyst": RolePermissions(
        role_name="analyst",
        allowed_actions=["query_data", "transform", "visualize", "compute",
                         "aggregate", "correlate", "forecast", "report"],
        denied_actions=["delete_data", "modify_schema", "export_sensitive"],
        allowed_domains=["data_analysis", "statistics", "business_intelligence"],
        can_modify_state=False,
    ),
    "writer": RolePermissions(
        role_name="writer",
        allowed_actions=["draft", "edit", "proofread", "format", "translate",
                         "summarize", "expand", "tone_adjust"],
        denied_actions=["execute_code", "modify_database", "send_email"],
        allowed_domains=["content_creation", "documentation", "communication"],
        can_modify_state=False,
    ),
    "assistant": RolePermissions(
        role_name="assistant",
        allowed_actions=["search", "read", "summarize", "schedule", "remind",
                         "organize", "prioritize", "delegate"],
        denied_actions=["execute_code", "modify_database", "deploy"],
        allowed_domains=["general", "productivity", "organization"],
        can_access_network=True,
        can_modify_state=False,
    ),
    "planner": RolePermissions(
        role_name="planner",
        allowed_actions=["decompose", "schedule", "estimate", "prioritize",
                         "allocate", "sequence", "identify_dependencies",
                         "create_milestones"],
        denied_actions=["execute", "deploy", "modify_production"],
        allowed_domains=["project_management", "planning", "strategy"],
        can_modify_state=False,
    ),
}


class GuardrailEngine:
    """
    Central guardrail engine enforcing safety across all agents and sub-agents.

    Features:
    - Role-based access control per agent/sub-agent
    - Task boundary enforcement
    - Rate limiting
    - Content safety filtering
    - Context isolation between sub-agents
    - Resource usage monitoring
    """

    def __init__(
        self,
        rate_limit_config: Optional[RateLimitConfig] = None,
        resource_limits: Optional[ResourceLimits] = None,
    ):
        self.rate_config = rate_limit_config or RateLimitConfig()
        self.resource_limits = resource_limits or ResourceLimits()
        self.violations: list[GuardrailViolation] = []
        self._role_registry: dict[str, RolePermissions] = dict(ROLE_TEMPLATES)
        self._request_timestamps: dict[str, list[float]] = {}
        self._active_tasks: dict[str, int] = {}
        self._agent_contexts: dict[str, set[str]] = {}
        self._custom_validators: list[Callable] = []
        self._blocked_patterns: list[re.Pattern] = [
            re.compile(r"(?i)(password|secret|api[_-]?key|token|credential)s?\s*[:=]"),
            re.compile(r"(?i)(drop|delete|truncate)\s+(table|database|schema)"),
            re.compile(r"(?i)rm\s+-rf\s+/"),
            re.compile(r"(?i)(sudo|chmod\s+777)"),
        ]

    # ── Role Management ───────────────────────────────────────────────

    def register_role(self, permissions: RolePermissions) -> None:
        """Register a custom role with specific permissions."""
        self._role_registry[permissions.role_name] = permissions

    def get_role(self, role_name: str) -> Optional[RolePermissions]:
        """Get permissions for a role."""
        return self._role_registry.get(role_name)

    def validate_action(
        self, agent_id: str, role_name: str, action: str, domain: str = ""
    ) -> tuple[bool, Optional[GuardrailViolation]]:
        """
        Validate whether an agent is permitted to perform an action.

        Returns (allowed: bool, violation: Optional[GuardrailViolation]).
        """
        perms = self._role_registry.get(role_name)
        if perms is None:
            v = GuardrailViolation(
                violation_type=ViolationType.ROLE_VIOLATION,
                agent_id=agent_id,
                description=f"Unknown role: {role_name}",
                severity="high",
            )
            self.violations.append(v)
            return False, v

        # Check denied actions first (deny takes precedence)
        if action in perms.denied_actions:
            v = GuardrailViolation(
                violation_type=ViolationType.UNAUTHORIZED_ACTION,
                agent_id=agent_id,
                description=f"Action '{action}' denied for role '{role_name}'",
                severity="high",
            )
            self.violations.append(v)
            return False, v

        # Check allowed actions
        if perms.allowed_actions and action not in perms.allowed_actions:
            v = GuardrailViolation(
                violation_type=ViolationType.UNAUTHORIZED_ACTION,
                agent_id=agent_id,
                description=f"Action '{action}' not in allowed list for role '{role_name}'",
                severity="medium",
            )
            self.violations.append(v)
            return False, v

        # Check domain boundaries
        if domain and perms.allowed_domains and domain not in perms.allowed_domains:
            v = GuardrailViolation(
                violation_type=ViolationType.BOUNDARY_VIOLATION,
                agent_id=agent_id,
                description=f"Domain '{domain}' outside boundary for role '{role_name}'",
                severity="medium",
            )
            self.violations.append(v)
            return False, v

        return True, None

    # ── Rate Limiting ─────────────────────────────────────────────────

    def check_rate_limit(self, agent_id: str) -> tuple[bool, Optional[GuardrailViolation]]:
        """Check if an agent has exceeded its rate limit."""
        now = time.time()

        if agent_id not in self._request_timestamps:
            self._request_timestamps[agent_id] = []

        timestamps = self._request_timestamps[agent_id]
        # Prune old timestamps (older than 60s)
        timestamps[:] = [t for t in timestamps if now - t < 60.0]

        # Check per-second limit
        recent_1s = sum(1 for t in timestamps if now - t < 1.0)
        if recent_1s >= self.rate_config.max_requests_per_second:
            v = GuardrailViolation(
                violation_type=ViolationType.RATE_LIMIT_EXCEEDED,
                agent_id=agent_id,
                description=f"Per-second rate limit exceeded: {recent_1s}/{self.rate_config.max_requests_per_second}",
                severity="medium",
            )
            self.violations.append(v)
            return False, v

        # Check per-minute limit
        if len(timestamps) >= self.rate_config.max_requests_per_minute:
            v = GuardrailViolation(
                violation_type=ViolationType.RATE_LIMIT_EXCEEDED,
                agent_id=agent_id,
                description=f"Per-minute rate limit exceeded: {len(timestamps)}/{self.rate_config.max_requests_per_minute}",
                severity="medium",
            )
            self.violations.append(v)
            return False, v

        timestamps.append(now)
        return True, None

    # ── Concurrent Task Limiting ──────────────────────────────────────

    def acquire_task_slot(self, agent_id: str) -> tuple[bool, Optional[GuardrailViolation]]:
        """Try to acquire a task slot for an agent."""
        current = self._active_tasks.get(agent_id, 0)
        if current >= self.rate_config.max_concurrent_tasks:
            v = GuardrailViolation(
                violation_type=ViolationType.RESOURCE_EXCEEDED,
                agent_id=agent_id,
                description=f"Max concurrent tasks reached: {current}/{self.rate_config.max_concurrent_tasks}",
                severity="medium",
            )
            self.violations.append(v)
            return False, v
        self._active_tasks[agent_id] = current + 1
        return True, None

    def release_task_slot(self, agent_id: str) -> None:
        """Release a task slot."""
        current = self._active_tasks.get(agent_id, 0)
        self._active_tasks[agent_id] = max(0, current - 1)

    # ── Content Safety ────────────────────────────────────────────────

    def validate_content(
        self, agent_id: str, content: str
    ) -> tuple[bool, Optional[GuardrailViolation]]:
        """Check content against safety filters."""
        for pattern in self._blocked_patterns:
            if pattern.search(content):
                v = GuardrailViolation(
                    violation_type=ViolationType.CONTENT_UNSAFE,
                    agent_id=agent_id,
                    description=f"Content matched blocked pattern: {pattern.pattern}",
                    severity="high",
                )
                self.violations.append(v)
                return False, v
        return True, None

    def add_blocked_pattern(self, pattern: str) -> None:
        """Add a custom blocked content pattern."""
        self._blocked_patterns.append(re.compile(pattern))

    # ── Context Isolation ─────────────────────────────────────────────

    def register_context(self, agent_id: str, context_keys: set[str]) -> None:
        """Register what context keys an agent/sub-agent can access."""
        self._agent_contexts[agent_id] = context_keys

    def validate_context_access(
        self, agent_id: str, requested_key: str
    ) -> tuple[bool, Optional[GuardrailViolation]]:
        """Validate that an agent is allowed to access a context key."""
        allowed = self._agent_contexts.get(agent_id)
        if allowed is not None and requested_key not in allowed:
            v = GuardrailViolation(
                violation_type=ViolationType.CONTEXT_LEAK,
                agent_id=agent_id,
                description=f"Agent '{agent_id}' attempted to access context '{requested_key}' outside its boundary",
                severity="critical",
            )
            self.violations.append(v)
            return False, v
        return True, None

    # ── Output Validation ─────────────────────────────────────────────

    def validate_output_size(
        self, agent_id: str, output: str
    ) -> tuple[bool, Optional[GuardrailViolation]]:
        """Ensure output doesn't exceed size limits."""
        size = len(output.encode("utf-8"))
        if size > self.resource_limits.max_output_size_bytes:
            v = GuardrailViolation(
                violation_type=ViolationType.RESOURCE_EXCEEDED,
                agent_id=agent_id,
                description=f"Output size {size} bytes exceeds limit {self.resource_limits.max_output_size_bytes}",
                severity="medium",
            )
            self.violations.append(v)
            return False, v
        return True, None

    # ── Custom Validators ─────────────────────────────────────────────

    def add_validator(self, validator_fn: Callable[[str, str, Any], tuple[bool, str]]) -> None:
        """
        Add a custom validator function.

        Signature: (agent_id, action, payload) -> (allowed, reason)
        """
        self._custom_validators.append(validator_fn)

    def run_custom_validators(
        self, agent_id: str, action: str, payload: Any = None
    ) -> tuple[bool, Optional[GuardrailViolation]]:
        """Run all registered custom validators."""
        for validator in self._custom_validators:
            allowed, reason = validator(agent_id, action, payload)
            if not allowed:
                v = GuardrailViolation(
                    violation_type=ViolationType.INPUT_INVALID,
                    agent_id=agent_id,
                    description=f"Custom validator failed: {reason}",
                    severity="medium",
                )
                self.violations.append(v)
                return False, v
        return True, None

    # ── Reporting ─────────────────────────────────────────────────────

    def get_violations(
        self,
        agent_id: Optional[str] = None,
        severity: Optional[str] = None,
    ) -> list[GuardrailViolation]:
        """Get violations, optionally filtered."""
        results = self.violations
        if agent_id:
            results = [v for v in results if v.agent_id == agent_id]
        if severity:
            results = [v for v in results if v.severity == severity]
        return results

    def clear_violations(self) -> None:
        """Clear violation log."""
        self.violations.clear()

    def get_stats(self) -> dict[str, Any]:
        """Get guardrail statistics."""
        return {
            "total_violations": len(self.violations),
            "violations_by_type": {
                vt.name: sum(1 for v in self.violations if v.violation_type == vt)
                for vt in ViolationType
            },
            "violations_by_severity": {
                sev: sum(1 for v in self.violations if v.severity == sev)
                for sev in ["low", "medium", "high", "critical"]
            },
            "active_tasks": dict(self._active_tasks),
            "registered_roles": list(self._role_registry.keys()),
            "blocked_patterns_count": len(self._blocked_patterns),
        }
