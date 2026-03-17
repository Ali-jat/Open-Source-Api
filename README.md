# Open Source API Directory & Agentic AI Framework

A comprehensive platform combining:

1. **Job & Profession Database** — Every category of profession and job role organized alphabetically by field
2. **Open Source API Directory** — Thousands of free/open-source APIs organized by category
3. **Agentic AI Framework** — A multi-agent system with automatic sub-agent decomposition

## Features

### Job Database (`data/jobs_database.py`)
- 100+ field categories (A-Z)
- 2000+ specific job roles and titles
- Searchable by field, role, keywords

### API Directory (`api_directory/`)
- 1400+ open-source and free APIs
- 40+ categories
- Filterable by auth type, HTTPS, CORS support
- Direct links to documentation

### Agentic AI System (`agents/`)
- **Auto Sub-Agent Decomposition**: Each agent automatically splits into up to 20 specialized sub-agents
- **Zero GPU Overhead**: Sub-agents are lightweight internal task processors — no additional GPU allocation
- **Task Isolation**: Each sub-agent handles a unique task slice with no correlation or conflict
- **Guardrails**: Built-in safety, rate limiting, context boundaries, and role enforcement
- **Scalable**: 5 user agents → 100 sub-agents, all managed internally

## Architecture

```
User
 └── AgentOrchestrator
      ├── Agent 1 (e.g., "Research Agent")
      │    ├── SubAgent 1.1  (Query Formulation)
      │    ├── SubAgent 1.2  (Source Validation)
      │    ├── SubAgent 1.3  (Data Extraction)
      │    ├── ...
      │    └── SubAgent 1.20 (Summary Generation)
      ├── Agent 2 (e.g., "Code Agent")
      │    ├── SubAgent 2.1  (Syntax Analysis)
      │    ├── ...
      │    └── SubAgent 2.20 (Test Generation)
      └── ... up to N agents
```

## Quick Start

```python
from agents.orchestrator import AgentOrchestrator

# Create orchestrator
orch = AgentOrchestrator()

# Add agents — each auto-decomposes into 20 sub-agents
orch.add_agent("research", domain="research")
orch.add_agent("coding", domain="software_engineering")
orch.add_agent("analysis", domain="data_analysis")

# Execute a task — sub-agents handle it in parallel internally
result = await orch.execute(
    agent_name="research",
    task="Find the top 10 machine learning frameworks and compare them"
)

# Search jobs
from data.jobs_database import JobsDatabase
db = JobsDatabase()
jobs = db.search("machine learning")

# Browse APIs
from api_directory.api_catalog import APICatalog
catalog = APICatalog()
ml_apis = catalog.get_by_category("Machine Learning")
```

## Installation

```bash
pip install -r requirements.txt
```

## License

MIT License — Free for personal and commercial use.
