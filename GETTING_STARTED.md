# Getting Started with Project Manager Agent

This guide will help you quickly get started with the Project Manager Agent system for automating your business processes.

## Quick Start (3 Minutes)

### 1. See It In Action

Run the demonstration to see what the system can do:

```bash
python3 cli_interface.py demo
```

This will show you a complete workflow: consultation → agent creation → project setup → task orchestration.

### 2. Try Interactive Mode

Start an interactive consultation session:

```bash
python3 cli_interface.py interactive
```

Then simply describe your needs:
```
> We need to automate our executive reporting and create real-time dashboards
```

The agent will:
- Analyze your requirements
- Recommend solutions
- Offer to create a project
- Set up specialized agents
- Orchestrate the workflow

### 3. Run Examples

See multiple real-world scenarios:

```bash
python3 examples.py
```

This runs four complete examples:
- C-Suite Dashboard Automation
- Marketing Campaign Automation
- Sales Pipeline Automation  
- Customer Service Automation

## Understanding the System

### What is the Project Manager Agent?

The Project Manager Agent is like having a digital business consultant and project manager who:

1. **Listens to your needs** - Understands business requirements in natural language
2. **Analyzes the situation** - Identifies complexity, priorities, and required skills
3. **Builds the team** - Creates specialized AI agents for different tasks
4. **Manages the work** - Coordinates agents and tracks progress
5. **Delivers results** - Orchestrates complete automation solutions

### Key Concepts

#### Agents
Specialized workers with specific capabilities:
- **Business Analyst** - Requirements and process analysis
- **Data Analyst** - Analytics, dashboards, insights
- **Developer** - Software development and integration
- **Marketing Specialist** - Marketing automation
- **Sales Specialist** - Sales and CRM automation
- And more...

#### Projects
Organized initiatives with:
- Requirements
- Assigned agents
- Tasks and workflows
- Progress tracking

#### Workflows
Coordinated sequences of tasks across multiple agents with priorities and dependencies.

## Common Use Cases

### For C-Suite Executives

**Problem:** Need executive dashboards and automated reporting

**Solution:**
```bash
python3 cli_interface.py interactive
```
Then describe your needs. The system will:
- Create a Business Analyst to gather requirements
- Set up a Data Analyst for dashboard creation
- Add a Developer for system integration
- Coordinate the entire project

### For Department Heads

**Problem:** Need to automate department processes

**Solution:**
```python
from project_manager_agent import ProjectManagerAgent, AgentType

pm = ProjectManagerAgent()

# Consult about your needs
response = pm.consult_with_client("dept_id", "Your automation needs here")

# System provides analysis and recommendations
print(response['recommendations'])
```

### For Business Owners

**Problem:** Need complete business automation

**Solution:** Use workflow templates for:
- Marketing automation
- Sales pipeline automation
- Customer service automation
- Operations automation

## Step-by-Step Tutorial

### Tutorial 1: Creating Your First Project

```python
from project_manager_agent import ProjectManagerAgent, AgentType

# Step 1: Initialize
pm = ProjectManagerAgent()

# Step 2: Consult
response = pm.consult_with_client(
    "my_company",
    "We need to automate our sales reporting"
)

# Step 3: Create project
project = pm.create_project(
    project_name="Sales Automation",
    client_id="my_company",
    requirements=["Automated reports", "Sales dashboard"]
)

# Step 4: Create agents
analyst = pm.create_agent(
    AgentType.DATA_ANALYST,
    "Sales Analyst",
    ["reporting", "dashboards"]
)

# Step 5: Assign and create tasks
pm.assign_agent_to_project(
    project['project_id'],
    analyst.agent_id,
    "Analytics Lead"
)

# Step 6: Check status
status = pm.get_project_status(project['project_id'])
print(f"Project: {status['project_name']}")
print(f"Status: {status['status']}")
```

### Tutorial 2: Multi-Agent Coordination

```python
pm = ProjectManagerAgent()

# Create a project
project = pm.create_project(
    "Marketing Automation",
    "client_123",
    ["Email campaigns", "Lead tracking", "Analytics"]
)

# Create specialized team
marketing = pm.create_agent(
    AgentType.MARKETING,
    "Campaign Manager",
    ["email automation", "campaigns"]
)

developer = pm.create_agent(
    AgentType.DEVELOPER,
    "Integration Developer",
    ["API integration", "automation"]
)

data = pm.create_agent(
    AgentType.DATA_ANALYST,
    "Analytics Lead",
    ["tracking", "reporting"]
)

# Assign all to project
for agent in [marketing, developer, data]:
    pm.assign_agent_to_project(
        project['project_id'],
        agent.agent_id,
        f"{agent.name} Lead"
    )

# Create coordinated workflow
workflow = [
    {
        "description": "Set up email automation",
        "agent_id": marketing.agent_id,
        "priority": "high"
    },
    {
        "description": "Integrate CRM",
        "agent_id": developer.agent_id,
        "priority": "high"
    },
    {
        "description": "Create analytics dashboard",
        "agent_id": data.agent_id,
        "priority": "medium"
    }
]

pm.orchestrate_workflow(project['project_id'], workflow)
```

## Best Practices

### 1. Start with Consultation
Always begin by describing your needs. The system's analysis helps ensure you get the right solution.

### 2. Use Appropriate Agent Types
Match agents to tasks:
- Business Analysts for requirements
- Developers for integration
- Data Analysts for dashboards
- Marketing for campaigns

### 3. Define Clear Requirements
Be specific about what you need:
- ❌ "Improve sales"
- ✅ "Automate sales reporting with weekly executive summaries"

### 4. Coordinate Multiple Agents
For complex projects:
- Use a Project Coordinator
- Define task dependencies
- Monitor progress regularly

### 5. Track Performance
Regularly check:
- Project status
- Agent performance
- Task completion rates

## Interactive Commands

When using interactive mode:

- `help` - Show available commands
- `status` - View current project status
- `agents` - List all agents
- `projects` - List all projects
- `quit` - Exit the program

Or just type your business needs in natural language!

## Workspace Structure

The system creates a `workspace/` directory with:

```
workspace/
├── agents/          # Agent configurations (JSON)
├── projects/        # Project data (JSON)
└── sessions/        # Consultation sessions (JSON)
```

All data is saved automatically and persists between sessions.

## Next Steps

1. **Run the demo** to see full capabilities
2. **Try interactive mode** with your real needs
3. **Explore examples** for inspiration
4. **Read the main README** for detailed API documentation
5. **Customize agent templates** in `agent_templates.json`

## Troubleshooting

### "No module named X"
The system uses only Python standard library. Ensure you have Python 3.7+.

### Workspace permissions
The system needs write access to create the `workspace/` directory.

### JSON errors
If you see JSON errors, the workspace files may be corrupted. Delete the `workspace/` directory and start fresh.

## Getting Help

- Check the **README.md** for comprehensive documentation
- Review **examples.py** for code samples
- Examine **agent_templates.json** for agent types and workflows
- Run **demo mode** to see the system in action

## Tips for Success

1. **Be Specific** - The more detail you provide, the better the recommendations
2. **Start Small** - Begin with one automation project before tackling everything
3. **Iterate** - Create projects, review results, and refine your approach
4. **Use Templates** - Leverage built-in workflow templates for common scenarios
5. **Monitor Progress** - Regular status checks help catch issues early

---

Ready to automate your business? Start with:

```bash
python3 cli_interface.py interactive
```

Happy automating! 🚀
