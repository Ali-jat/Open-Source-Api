"""Tests for all major components."""

import asyncio
import sys
import os
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.jobs_database import JobsDatabase
from api_directory.api_catalog import APICatalog
from agents.orchestrator import AgentOrchestrator
from agents.base_agent import BaseAgent
from agents.sub_agent import SubAgent, SubAgentStatus
from agents.task_decomposer import TaskDecomposer, TaskComplexity
from agents.guardrails import GuardrailEngine, ViolationType, ROLE_TEMPLATES


class TestJobsDatabase(unittest.TestCase):
    def setUp(self):
        self.db = JobsDatabase()

    def test_list_categories(self):
        cats = self.db.list_categories()
        self.assertGreater(len(cats), 80)
        # Check alphabetical order
        self.assertEqual(cats, sorted(cats))

    def test_search(self):
        results = self.db.search("engineer")
        self.assertGreater(len(results), 10)

    def test_get_roles(self):
        roles = self.db.get_roles("Cybersecurity & Information Security")
        self.assertIn("Penetration Tester", roles)

    def test_categories_cover_a_to_z(self):
        stats = self.db.get_stats()
        letters = stats["letters_covered"]
        for letter in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            self.assertIn(letter, letters, f"Missing letter: {letter}")

    def test_stats(self):
        stats = self.db.get_stats()
        self.assertGreater(stats["total_categories"], 80)
        self.assertGreater(stats["total_roles"], 1500)


class TestAPICatalog(unittest.TestCase):
    def setUp(self):
        self.catalog = APICatalog()

    def test_list_categories(self):
        cats = self.catalog.list_categories()
        self.assertGreater(len(cats), 30)

    def test_search(self):
        results = self.catalog.search("weather")
        self.assertGreater(len(results), 5)

    def test_get_free_apis(self):
        free = self.catalog.get_free_apis()
        self.assertGreater(len(free), 50)

    def test_stats(self):
        stats = self.catalog.get_stats()
        self.assertGreater(stats["total_apis"], 300)

    def test_get_by_category(self):
        ml = self.catalog.get_by_category("Machine Learning & AI")
        self.assertGreater(len(ml), 10)


class TestGuardrails(unittest.TestCase):
    def setUp(self):
        self.engine = GuardrailEngine()

    def test_role_validation(self):
        allowed, _ = self.engine.validate_action("agent-1", "researcher", "search")
        self.assertTrue(allowed)

    def test_role_denial(self):
        allowed, violation = self.engine.validate_action("agent-1", "researcher", "write_file")
        self.assertFalse(allowed)
        self.assertEqual(violation.violation_type, ViolationType.UNAUTHORIZED_ACTION)

    def test_content_safety(self):
        allowed, _ = self.engine.validate_content("agent-1", "normal content here")
        self.assertTrue(allowed)

        allowed, violation = self.engine.validate_content("agent-1", "rm -rf /")
        self.assertFalse(allowed)

    def test_rate_limiting(self):
        for _ in range(10):
            self.engine.check_rate_limit("agent-test")
        # Should still be within limits
        allowed, _ = self.engine.check_rate_limit("agent-test")
        self.assertTrue(allowed)

    def test_context_isolation(self):
        self.engine.register_context("sub-1", {"ctx_a", "ctx_b"})
        allowed, _ = self.engine.validate_context_access("sub-1", "ctx_a")
        self.assertTrue(allowed)
        allowed, _ = self.engine.validate_context_access("sub-1", "ctx_secret")
        self.assertFalse(allowed)


class TestTaskDecomposer(unittest.TestCase):
    def setUp(self):
        self.decomposer = TaskDecomposer()

    def test_simple_task(self):
        complexity = self.decomposer.assess_complexity("Add a button")
        self.assertIn(complexity, [TaskComplexity.TRIVIAL, TaskComplexity.SIMPLE])

    def test_complex_task(self):
        complexity = self.decomposer.assess_complexity(
            "Analyze and compare all the machine learning frameworks, evaluate "
            "their performance, implement a comprehensive benchmark suite, and "
            "design a detailed report with visualizations and recommendations"
        )
        self.assertIn(complexity, [TaskComplexity.COMPLEX, TaskComplexity.HIGHLY_COMPLEX])

    def test_decompose_produces_sub_tasks(self):
        plan = self.decomposer.decompose(
            "Research ML frameworks",
            domain="research",
            complexity_override=TaskComplexity.HIGHLY_COMPLEX,
        )
        self.assertEqual(len(plan.sub_tasks), 20)
        self.assertGreater(len(plan.execution_order), 1)

    def test_sub_tasks_have_unique_ids(self):
        plan = self.decomposer.decompose("Test task", complexity_override=TaskComplexity.HIGHLY_COMPLEX)
        ids = [st.id for st in plan.sub_tasks]
        self.assertEqual(len(ids), len(set(ids)))


class TestBaseAgent(unittest.TestCase):
    def test_agent_creation(self):
        agent = BaseAgent(name="test", domain="research")
        self.assertEqual(agent.name, "test")
        self.assertEqual(agent.domain, "research")
        self.assertEqual(agent.role, "researcher")

    def test_agent_execution(self):
        agent = BaseAgent(name="test", domain="general")
        result = asyncio.get_event_loop().run_until_complete(
            agent.execute("Simple test task", complexity_override=TaskComplexity.SIMPLE)
        )
        self.assertGreater(len(result.sub_results), 0)
        self.assertGreater(result.success_rate, 0)


class TestOrchestrator(unittest.TestCase):
    def test_add_agents(self):
        orch = AgentOrchestrator()
        orch.add_agent("r", domain="research")
        orch.add_agent("c", domain="software_engineering")
        self.assertEqual(orch.agent_count, 2)

    def test_duplicate_agent_raises(self):
        orch = AgentOrchestrator()
        orch.add_agent("r")
        with self.assertRaises(ValueError):
            orch.add_agent("r")

    def test_execute_task(self):
        orch = AgentOrchestrator()
        orch.add_agent("test", domain="general")
        result = asyncio.get_event_loop().run_until_complete(
            orch.execute("test", "Do something simple")
        )
        self.assertIsNotNone(result.output)

    def test_five_agents_hundred_subagents(self):
        """Test that 5 agents produce up to 100 sub-agents."""
        orch = AgentOrchestrator()
        for i in range(5):
            orch.add_agent(f"agent_{i}", domain="general")

        complex_task = (
            "Analyze and compare multiple data sources, research all available "
            "options, evaluate their performance, and provide comprehensive "
            "detailed recommendations with full documentation"
        )

        async def run_all():
            results = await orch.execute_parallel([
                (f"agent_{i}", complex_task, None)
                for i in range(5)
            ])
            total_sub = sum(len(r.sub_results) for r in results)
            return total_sub, results

        total, results = asyncio.get_event_loop().run_until_complete(run_all())
        # Each agent should have produced multiple sub-agents
        self.assertGreater(total, 20)
        # All 5 agents should have results
        self.assertEqual(len(results), 5)


if __name__ == "__main__":
    unittest.main()
