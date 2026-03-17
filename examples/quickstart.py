"""
Quick Start Example — Demonstrates all three major components.

1. Job Database search
2. API Catalog browsing
3. Agentic AI with sub-agent decomposition
"""

import asyncio
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from data.jobs_database import JobsDatabase
from api_directory.api_catalog import APICatalog
from agents.orchestrator import AgentOrchestrator
from agents.task_decomposer import TaskComplexity


def demo_jobs_database():
    """Demonstrate the Jobs Database."""
    print("=" * 60)
    print("  JOB DATABASE DEMO")
    print("=" * 60)

    db = JobsDatabase()
    stats = db.get_stats()
    print(f"\nTotal categories: {stats['total_categories']}")
    print(f"Total job roles: {stats['total_roles']}")
    print(f"Letters covered: {', '.join(stats['letters_covered'])}")

    # Search for ML roles
    print("\n--- Searching for 'machine learning' ---")
    results = db.search("machine learning")
    for r in results[:5]:
        print(f"  [{r['category']}] {r['role']}")

    # List categories starting with 'C'
    print("\n--- Categories starting with 'C' ---")
    for cat in db.get_categories_by_letter("C"):
        roles = db.get_roles(cat)
        print(f"  {cat} ({len(roles)} roles)")

    print()


def demo_api_catalog():
    """Demonstrate the API Catalog."""
    print("=" * 60)
    print("  API CATALOG DEMO")
    print("=" * 60)

    catalog = APICatalog()
    stats = catalog.get_stats()
    print(f"\nTotal categories: {stats['total_categories']}")
    print(f"Total APIs: {stats['total_apis']}")
    print(f"By auth type: {stats['by_auth_type']}")
    print(f"HTTPS enabled: {stats['https_enabled']}")

    # Browse a category
    print("\n--- Machine Learning & AI APIs ---")
    ml_apis = catalog.get_by_category("Machine Learning & AI")
    for api in ml_apis[:5]:
        print(f"  {api['name']}: {api['desc']} (Auth: {api['auth']})")
        print(f"    URL: {api['url']}")

    # Search
    print("\n--- Searching for 'weather' ---")
    results = catalog.search("weather")
    for r in results[:5]:
        print(f"  [{r['category']}] {r['name']}: {r['desc']}")

    # Free APIs (no auth required)
    free = catalog.get_free_apis()
    print(f"\n--- Free APIs (no auth): {len(free)} total ---")
    for api in free[:5]:
        print(f"  {api['name']}: {api['desc']}")

    print()


async def demo_agentic_ai():
    """Demonstrate the Agentic AI system."""
    print("=" * 60)
    print("  AGENTIC AI DEMO")
    print("=" * 60)

    # Create orchestrator
    orch = AgentOrchestrator()

    # Add 5 agents — each will internally decompose into 20 sub-agents
    orch.add_agent("researcher", domain="research")
    orch.add_agent("coder", domain="software_engineering")
    orch.add_agent("analyst", domain="data_analysis")
    orch.add_agent("writer", domain="content_creation")
    orch.add_agent("planner", domain="project_management")

    print(f"\nAgents registered: {orch.agent_count}")
    print(f"Potential sub-agents: {orch.agent_count * 20}")

    # List agents
    print("\n--- Registered Agents ---")
    for agent_info in orch.list_agents():
        print(f"  {agent_info['name']} (domain: {agent_info['domain']}, role: {agent_info['role']})")

    # Execute a task on the researcher agent
    print("\n--- Executing task on 'researcher' agent ---")
    result = await orch.execute(
        "researcher",
        "Compare the top 5 machine learning frameworks and summarize their strengths",
        complexity_override=TaskComplexity.HIGHLY_COMPLEX,
    )

    print(f"  Status: {result.status.name}")
    print(f"  Sub-agents used: {len(result.sub_results)}")
    print(f"  Success rate: {result.success_rate:.0%}")
    print(f"  Duration: {result.duration_seconds:.3f}s")
    print(f"  Phases executed: {result.metadata.get('phases_executed', 0)}")

    # Show sub-agent breakdown
    print("\n--- Sub-Agent Breakdown ---")
    agent = orch.get_agent("researcher")
    if agent:
        for sa in agent._sub_agents[:5]:
            stats = sa.get_stats()
            print(f"  {stats['name']} ({stats['task_type']}) - {stats['status']}")
        if len(agent._sub_agents) > 5:
            print(f"  ... and {len(agent._sub_agents) - 5} more sub-agents")

    # Execute multiple agents in parallel
    print("\n--- Parallel execution across 3 agents ---")
    results = await orch.execute_parallel([
        ("researcher", "Find top Python web frameworks", None),
        ("coder", "Design a REST API architecture", None),
        ("analyst", "Analyze performance benchmarks", None),
    ])
    for r in results:
        print(f"  {r.agent_name}: {r.status.name} ({len(r.sub_results)} sub-agents, {r.duration_seconds:.3f}s)")

    # Auto-route a task
    print("\n--- Auto-routing a task ---")
    result = await orch.auto_route("Write a blog post about AI trends")
    print(f"  Routed to: {result.agent_name}")
    print(f"  Sub-agents used: {len(result.sub_results)}")

    # Overall stats
    print("\n--- Orchestrator Stats ---")
    stats = orch.get_stats()
    print(f"  Total agents: {stats.total_agents}")
    print(f"  Total sub-agents active: {stats.total_sub_agents}")
    print(f"  Tasks completed: {stats.total_tasks_completed}")
    print(f"  Avg success rate: {stats.avg_success_rate:.0%}")

    print()


def main():
    print("\n" + "=" * 60)
    print("  OPEN SOURCE API DIRECTORY & AGENTIC AI FRAMEWORK")
    print("=" * 60 + "\n")

    demo_jobs_database()
    demo_api_catalog()
    asyncio.run(demo_agentic_ai())

    print("Done! All components working correctly.\n")


if __name__ == "__main__":
    main()
