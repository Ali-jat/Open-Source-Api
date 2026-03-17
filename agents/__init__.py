"""
Agentic AI Framework with Auto Sub-Agent Decomposition.

Each user-facing agent automatically decomposes into up to 20 internal
sub-agents. Sub-agents are lightweight task processors that:
- Run within the agent's own process (zero additional GPU overhead)
- Handle isolated task slices with no cross-correlation
- Are managed entirely internally by the parent agent
"""

from agents.base_agent import BaseAgent
from agents.sub_agent import SubAgent
from agents.orchestrator import AgentOrchestrator
from agents.guardrails import GuardrailEngine
from agents.task_decomposer import TaskDecomposer

__all__ = [
    "BaseAgent",
    "SubAgent",
    "AgentOrchestrator",
    "GuardrailEngine",
    "TaskDecomposer",
]
