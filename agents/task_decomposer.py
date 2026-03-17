"""
TaskDecomposer — Breaks a single task into up to 20 isolated sub-tasks.

This is the core intelligence that enables 1 agent → 20 sub-agents.
It analyzes a task and produces non-overlapping, non-correlated sub-task
definitions that can be processed in parallel without conflicts.

The decomposition is the agent's INTERNAL feature — it does not consume
additional GPU resources. Sub-tasks are lightweight work units processed
within the parent agent's existing resource allocation.
"""

from __future__ import annotations

import uuid
from dataclasses import dataclass, field
from enum import Enum, auto
from typing import Any, Optional


class TaskComplexity(Enum):
    """How complex a task is — determines sub-agent count."""
    TRIVIAL = auto()      # 1-2 sub-agents
    SIMPLE = auto()       # 3-5 sub-agents
    MODERATE = auto()     # 6-10 sub-agents
    COMPLEX = auto()      # 11-15 sub-agents
    HIGHLY_COMPLEX = auto()  # 16-20 sub-agents


class SubTaskType(Enum):
    """Classification of sub-task purpose."""
    PLANNING = "planning"
    RESEARCH = "research"
    DATA_GATHERING = "data_gathering"
    ANALYSIS = "analysis"
    SYNTHESIS = "synthesis"
    VALIDATION = "validation"
    TRANSFORMATION = "transformation"
    GENERATION = "generation"
    REVIEW = "review"
    OPTIMIZATION = "optimization"
    FORMATTING = "formatting"
    AGGREGATION = "aggregation"
    FILTERING = "filtering"
    CLASSIFICATION = "classification"
    EXTRACTION = "extraction"
    COMPARISON = "comparison"
    SUMMARIZATION = "summarization"
    ERROR_HANDLING = "error_handling"
    MONITORING = "monitoring"
    FINALIZATION = "finalization"


@dataclass
class SubTaskDefinition:
    """Definition of a single sub-task to be handled by a sub-agent."""
    id: str = field(default_factory=lambda: str(uuid.uuid4())[:8])
    name: str = ""
    description: str = ""
    task_type: SubTaskType = SubTaskType.GENERATION
    priority: int = 5  # 1 (highest) to 10 (lowest)
    dependencies: list[str] = field(default_factory=list)  # IDs of sub-tasks this depends on
    input_schema: dict[str, str] = field(default_factory=dict)
    output_schema: dict[str, str] = field(default_factory=dict)
    context_keys: set[str] = field(default_factory=set)  # What context this sub-task can access
    estimated_weight: float = 1.0  # Relative processing weight
    is_parallelizable: bool = True
    timeout_seconds: float = 60.0


@dataclass
class DecompositionPlan:
    """Complete plan for decomposing a task into sub-tasks."""
    task_id: str = field(default_factory=lambda: str(uuid.uuid4())[:12])
    original_task: str = ""
    complexity: TaskComplexity = TaskComplexity.MODERATE
    sub_tasks: list[SubTaskDefinition] = field(default_factory=list)
    execution_order: list[list[str]] = field(default_factory=list)  # Phases of parallel sub-task IDs
    metadata: dict[str, Any] = field(default_factory=dict)

    @property
    def sub_agent_count(self) -> int:
        return len(self.sub_tasks)

    @property
    def phase_count(self) -> int:
        return len(self.execution_order)


# ── Domain-specific decomposition templates ───────────────────────────

DECOMPOSITION_TEMPLATES: dict[str, list[dict[str, Any]]] = {
    "research": [
        {"name": "query_formulation", "type": SubTaskType.PLANNING, "priority": 1},
        {"name": "source_identification", "type": SubTaskType.RESEARCH, "priority": 1},
        {"name": "primary_search", "type": SubTaskType.DATA_GATHERING, "priority": 2},
        {"name": "secondary_search", "type": SubTaskType.DATA_GATHERING, "priority": 2},
        {"name": "tertiary_search", "type": SubTaskType.DATA_GATHERING, "priority": 2},
        {"name": "source_validation", "type": SubTaskType.VALIDATION, "priority": 3},
        {"name": "data_extraction_a", "type": SubTaskType.EXTRACTION, "priority": 3},
        {"name": "data_extraction_b", "type": SubTaskType.EXTRACTION, "priority": 3},
        {"name": "data_extraction_c", "type": SubTaskType.EXTRACTION, "priority": 3},
        {"name": "fact_checking", "type": SubTaskType.VALIDATION, "priority": 4},
        {"name": "cross_reference", "type": SubTaskType.COMPARISON, "priority": 4},
        {"name": "pattern_analysis", "type": SubTaskType.ANALYSIS, "priority": 5},
        {"name": "trend_analysis", "type": SubTaskType.ANALYSIS, "priority": 5},
        {"name": "gap_identification", "type": SubTaskType.ANALYSIS, "priority": 5},
        {"name": "insight_synthesis", "type": SubTaskType.SYNTHESIS, "priority": 6},
        {"name": "evidence_ranking", "type": SubTaskType.CLASSIFICATION, "priority": 6},
        {"name": "conclusion_drafting", "type": SubTaskType.GENERATION, "priority": 7},
        {"name": "summary_generation", "type": SubTaskType.SUMMARIZATION, "priority": 7},
        {"name": "quality_review", "type": SubTaskType.REVIEW, "priority": 8},
        {"name": "final_formatting", "type": SubTaskType.FORMATTING, "priority": 9},
    ],
    "software_engineering": [
        {"name": "requirement_analysis", "type": SubTaskType.ANALYSIS, "priority": 1},
        {"name": "architecture_planning", "type": SubTaskType.PLANNING, "priority": 1},
        {"name": "dependency_analysis", "type": SubTaskType.RESEARCH, "priority": 2},
        {"name": "interface_design", "type": SubTaskType.GENERATION, "priority": 2},
        {"name": "data_model_design", "type": SubTaskType.GENERATION, "priority": 2},
        {"name": "core_logic_impl", "type": SubTaskType.GENERATION, "priority": 3},
        {"name": "helper_functions", "type": SubTaskType.GENERATION, "priority": 3},
        {"name": "error_handling", "type": SubTaskType.ERROR_HANDLING, "priority": 3},
        {"name": "input_validation", "type": SubTaskType.VALIDATION, "priority": 4},
        {"name": "output_formatting", "type": SubTaskType.FORMATTING, "priority": 4},
        {"name": "unit_test_gen", "type": SubTaskType.GENERATION, "priority": 5},
        {"name": "integration_test_gen", "type": SubTaskType.GENERATION, "priority": 5},
        {"name": "edge_case_analysis", "type": SubTaskType.ANALYSIS, "priority": 5},
        {"name": "code_optimization", "type": SubTaskType.OPTIMIZATION, "priority": 6},
        {"name": "security_review", "type": SubTaskType.REVIEW, "priority": 6},
        {"name": "documentation_gen", "type": SubTaskType.GENERATION, "priority": 7},
        {"name": "api_doc_gen", "type": SubTaskType.GENERATION, "priority": 7},
        {"name": "performance_check", "type": SubTaskType.MONITORING, "priority": 8},
        {"name": "final_review", "type": SubTaskType.REVIEW, "priority": 9},
        {"name": "packaging", "type": SubTaskType.FINALIZATION, "priority": 10},
    ],
    "data_analysis": [
        {"name": "data_profiling", "type": SubTaskType.ANALYSIS, "priority": 1},
        {"name": "schema_analysis", "type": SubTaskType.ANALYSIS, "priority": 1},
        {"name": "data_cleaning_a", "type": SubTaskType.TRANSFORMATION, "priority": 2},
        {"name": "data_cleaning_b", "type": SubTaskType.TRANSFORMATION, "priority": 2},
        {"name": "missing_value_handling", "type": SubTaskType.TRANSFORMATION, "priority": 2},
        {"name": "outlier_detection", "type": SubTaskType.ANALYSIS, "priority": 3},
        {"name": "feature_engineering", "type": SubTaskType.TRANSFORMATION, "priority": 3},
        {"name": "statistical_summary", "type": SubTaskType.ANALYSIS, "priority": 3},
        {"name": "correlation_analysis", "type": SubTaskType.ANALYSIS, "priority": 4},
        {"name": "distribution_analysis", "type": SubTaskType.ANALYSIS, "priority": 4},
        {"name": "segmentation", "type": SubTaskType.CLASSIFICATION, "priority": 4},
        {"name": "trend_detection", "type": SubTaskType.ANALYSIS, "priority": 5},
        {"name": "anomaly_detection", "type": SubTaskType.ANALYSIS, "priority": 5},
        {"name": "hypothesis_testing", "type": SubTaskType.VALIDATION, "priority": 5},
        {"name": "visualization_prep", "type": SubTaskType.TRANSFORMATION, "priority": 6},
        {"name": "chart_generation", "type": SubTaskType.GENERATION, "priority": 6},
        {"name": "insight_extraction", "type": SubTaskType.EXTRACTION, "priority": 7},
        {"name": "report_drafting", "type": SubTaskType.GENERATION, "priority": 8},
        {"name": "quality_assurance", "type": SubTaskType.REVIEW, "priority": 9},
        {"name": "final_report", "type": SubTaskType.FINALIZATION, "priority": 10},
    ],
    "content_creation": [
        {"name": "topic_research", "type": SubTaskType.RESEARCH, "priority": 1},
        {"name": "audience_analysis", "type": SubTaskType.ANALYSIS, "priority": 1},
        {"name": "outline_creation", "type": SubTaskType.PLANNING, "priority": 2},
        {"name": "keyword_research", "type": SubTaskType.RESEARCH, "priority": 2},
        {"name": "reference_gathering", "type": SubTaskType.DATA_GATHERING, "priority": 3},
        {"name": "intro_drafting", "type": SubTaskType.GENERATION, "priority": 3},
        {"name": "body_section_a", "type": SubTaskType.GENERATION, "priority": 4},
        {"name": "body_section_b", "type": SubTaskType.GENERATION, "priority": 4},
        {"name": "body_section_c", "type": SubTaskType.GENERATION, "priority": 4},
        {"name": "body_section_d", "type": SubTaskType.GENERATION, "priority": 4},
        {"name": "examples_generation", "type": SubTaskType.GENERATION, "priority": 5},
        {"name": "data_visualization", "type": SubTaskType.GENERATION, "priority": 5},
        {"name": "conclusion_drafting", "type": SubTaskType.GENERATION, "priority": 6},
        {"name": "cta_creation", "type": SubTaskType.GENERATION, "priority": 6},
        {"name": "tone_consistency", "type": SubTaskType.REVIEW, "priority": 7},
        {"name": "grammar_check", "type": SubTaskType.VALIDATION, "priority": 7},
        {"name": "seo_optimization", "type": SubTaskType.OPTIMIZATION, "priority": 8},
        {"name": "readability_check", "type": SubTaskType.REVIEW, "priority": 8},
        {"name": "final_editing", "type": SubTaskType.REVIEW, "priority": 9},
        {"name": "publishing_prep", "type": SubTaskType.FINALIZATION, "priority": 10},
    ],
    "general": [
        {"name": "task_understanding", "type": SubTaskType.ANALYSIS, "priority": 1},
        {"name": "scope_definition", "type": SubTaskType.PLANNING, "priority": 1},
        {"name": "information_gathering_a", "type": SubTaskType.DATA_GATHERING, "priority": 2},
        {"name": "information_gathering_b", "type": SubTaskType.DATA_GATHERING, "priority": 2},
        {"name": "information_gathering_c", "type": SubTaskType.DATA_GATHERING, "priority": 2},
        {"name": "data_validation", "type": SubTaskType.VALIDATION, "priority": 3},
        {"name": "primary_analysis", "type": SubTaskType.ANALYSIS, "priority": 3},
        {"name": "secondary_analysis", "type": SubTaskType.ANALYSIS, "priority": 3},
        {"name": "pattern_recognition", "type": SubTaskType.CLASSIFICATION, "priority": 4},
        {"name": "comparison_eval", "type": SubTaskType.COMPARISON, "priority": 4},
        {"name": "filtering_ranking", "type": SubTaskType.FILTERING, "priority": 4},
        {"name": "synthesis_a", "type": SubTaskType.SYNTHESIS, "priority": 5},
        {"name": "synthesis_b", "type": SubTaskType.SYNTHESIS, "priority": 5},
        {"name": "result_generation", "type": SubTaskType.GENERATION, "priority": 6},
        {"name": "result_formatting", "type": SubTaskType.FORMATTING, "priority": 6},
        {"name": "quality_check", "type": SubTaskType.REVIEW, "priority": 7},
        {"name": "error_recovery", "type": SubTaskType.ERROR_HANDLING, "priority": 7},
        {"name": "optimization_pass", "type": SubTaskType.OPTIMIZATION, "priority": 8},
        {"name": "final_review", "type": SubTaskType.REVIEW, "priority": 9},
        {"name": "output_finalization", "type": SubTaskType.FINALIZATION, "priority": 10},
    ],
}


class TaskDecomposer:
    """
    Decomposes a single task into up to 20 non-overlapping sub-tasks.

    Key principles:
    - Each sub-task is isolated — no shared mutable state
    - Sub-tasks at the same priority level can run in parallel
    - Dependencies are explicit and acyclic
    - The decomposition itself is lightweight (no GPU usage)
    """

    def __init__(self, max_sub_tasks: int = 20):
        self.max_sub_tasks = min(max_sub_tasks, 20)

    def assess_complexity(self, task: str, context: Optional[dict] = None) -> TaskComplexity:
        """
        Assess the complexity of a task to determine how many sub-agents to use.

        Uses heuristics based on task length, keyword density, and context.
        """
        score = 0

        # Length-based scoring
        word_count = len(task.split())
        if word_count > 100:
            score += 4
        elif word_count > 50:
            score += 3
        elif word_count > 20:
            score += 2
        else:
            score += 1

        # Complexity keywords
        complex_keywords = [
            "analyze", "compare", "evaluate", "design", "implement",
            "research", "investigate", "comprehensive", "detailed",
            "multiple", "all", "every", "complete", "full",
            "optimize", "refactor", "debug", "integrate", "deploy",
        ]
        keyword_hits = sum(1 for kw in complex_keywords if kw in task.lower())
        score += min(keyword_hits, 5)

        # Multi-part detection
        conjunctions = task.lower().count(" and ") + task.lower().count(", ")
        score += min(conjunctions, 4)

        # Context-based scoring
        if context:
            if context.get("num_files", 0) > 10:
                score += 2
            if context.get("num_dependencies", 0) > 5:
                score += 1

        # Map score to complexity
        if score <= 2:
            return TaskComplexity.TRIVIAL
        elif score <= 5:
            return TaskComplexity.SIMPLE
        elif score <= 8:
            return TaskComplexity.MODERATE
        elif score <= 12:
            return TaskComplexity.COMPLEX
        else:
            return TaskComplexity.HIGHLY_COMPLEX

    def _get_sub_task_count(self, complexity: TaskComplexity) -> int:
        """Map complexity to number of sub-tasks."""
        mapping = {
            TaskComplexity.TRIVIAL: 2,
            TaskComplexity.SIMPLE: 5,
            TaskComplexity.MODERATE: 10,
            TaskComplexity.COMPLEX: 15,
            TaskComplexity.HIGHLY_COMPLEX: 20,
        }
        return min(mapping[complexity], self.max_sub_tasks)

    def decompose(
        self,
        task: str,
        domain: str = "general",
        complexity_override: Optional[TaskComplexity] = None,
        context: Optional[dict] = None,
    ) -> DecompositionPlan:
        """
        Decompose a task into a set of non-overlapping sub-tasks.

        Args:
            task: The task description.
            domain: The domain template to use.
            complexity_override: Force a specific complexity level.
            context: Additional context for decomposition.

        Returns:
            A DecompositionPlan with sub-tasks and execution ordering.
        """
        complexity = complexity_override or self.assess_complexity(task, context)
        count = self._get_sub_task_count(complexity)

        # Get template
        template_key = domain if domain in DECOMPOSITION_TEMPLATES else "general"
        template = DECOMPOSITION_TEMPLATES[template_key]

        # Select sub-tasks up to the count
        selected = template[:count]

        sub_tasks: list[SubTaskDefinition] = []
        phases: dict[int, list[str]] = {}

        for i, tmpl in enumerate(selected):
            st = SubTaskDefinition(
                id=f"st-{i:02d}",
                name=tmpl["name"],
                description=f"Sub-task: {tmpl['name'].replace('_', ' ')} for: {task[:100]}",
                task_type=tmpl["type"],
                priority=tmpl["priority"],
                context_keys={f"ctx_{tmpl['name']}"},
                estimated_weight=1.0 / count,
                is_parallelizable=True,
                timeout_seconds=60.0,
            )
            sub_tasks.append(st)

            priority = tmpl["priority"]
            if priority not in phases:
                phases[priority] = []
            phases[priority].append(st.id)

        # Build dependencies: each phase depends on the previous phase
        sorted_priorities = sorted(phases.keys())
        for idx in range(1, len(sorted_priorities)):
            prev_phase_ids = phases[sorted_priorities[idx - 1]]
            curr_phase_ids = phases[sorted_priorities[idx]]
            for st in sub_tasks:
                if st.id in curr_phase_ids:
                    st.dependencies = list(prev_phase_ids)
                    st.is_parallelizable = True  # Parallel within same phase

        execution_order = [phases[p] for p in sorted_priorities]

        return DecompositionPlan(
            original_task=task,
            complexity=complexity,
            sub_tasks=sub_tasks,
            execution_order=execution_order,
            metadata={
                "domain": template_key,
                "requested_count": count,
                "actual_count": len(sub_tasks),
                "phase_count": len(execution_order),
            },
        )

    def rebalance(self, plan: DecompositionPlan, weights: dict[str, float]) -> DecompositionPlan:
        """
        Rebalance sub-task weights based on runtime feedback.

        This allows the system to shift resources to sub-tasks that need
        more processing, without adding GPU overhead.
        """
        total_weight = sum(weights.values()) or 1.0
        for st in plan.sub_tasks:
            if st.id in weights:
                st.estimated_weight = weights[st.id] / total_weight
        return plan
