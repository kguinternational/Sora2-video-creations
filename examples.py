#!/usr/bin/env python3
"""
Example Usage Scripts for Project Manager Agent

This file contains various examples demonstrating how to use the
Project Manager Agent for different business automation scenarios.
"""

from project_manager_agent import ProjectManagerAgent, AgentType


def example_1_c_suite_dashboard():
    """Example 1: C-Suite Dashboard Automation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 1: C-SUITE DASHBOARD AUTOMATION")
    print("=" * 80)
    
    pm = ProjectManagerAgent(workspace_dir="./workspace/example1")
    
    # Step 1: Client consultation
    print("\n1. Consulting with C-Suite Team...")
    response = pm.consult_with_client(
        "acme_corp_exec",
        "We're a C-suite team that needs real-time dashboards showing sales, "
        "marketing ROI, and operational metrics. We need automated weekly reports."
    )
    
    print(f"Business Domain: {response['analysis']['business_domain']}")
    print(f"Complexity: {response['analysis']['complexity']}")
    print(f"Recommended Agents: {len(response['analysis']['required_agents'])}")
    
    # Step 2: Create project
    print("\n2. Creating Project...")
    project = pm.create_project(
        project_name="Executive Dashboard Suite",
        client_id="acme_corp_exec",
        requirements=[
            "Real-time sales dashboard",
            "Marketing ROI analytics",
            "Operational metrics visualization",
            "Automated weekly reports to executives"
        ]
    )
    print(f"Project Created: {project['project_name']}")
    
    # Step 3: Create and assign agents
    print("\n3. Creating Specialized Agents...")
    
    data_agent = pm.create_agent(
        AgentType.DATA_ANALYST,
        "Executive Data Analyst",
        ["dashboard creation", "data visualization", "executive reporting"]
    )
    print(f"✓ Created: {data_agent.name}")
    
    developer_agent = pm.create_agent(
        AgentType.DEVELOPER,
        "Integration Developer",
        ["API integration", "data pipeline", "automation"]
    )
    print(f"✓ Created: {developer_agent.name}")
    
    # Assign agents
    pm.assign_agent_to_project(project['project_id'], data_agent.agent_id, "Data Lead")
    pm.assign_agent_to_project(project['project_id'], developer_agent.agent_id, "Dev Lead")
    
    # Step 4: Create workflow
    print("\n4. Orchestrating Workflow...")
    workflow = [
        {
            "description": "Design executive dashboard layout",
            "agent_id": data_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Set up data pipelines from source systems",
            "agent_id": developer_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Implement real-time data visualization",
            "agent_id": data_agent.agent_id,
            "priority": "medium"
        },
        {
            "description": "Create automated weekly report generation",
            "agent_id": developer_agent.agent_id,
            "priority": "medium"
        }
    ]
    
    pm.orchestrate_workflow(project['project_id'], workflow)
    print(f"✓ Created {len(workflow)} tasks")
    
    # Step 5: Check status
    print("\n5. Project Status:")
    status = pm.get_project_status(project['project_id'])
    print(f"Status: {status['status']}")
    print(f"Progress: {status['progress']}")
    for agent in status['agents']:
        print(f"  - {agent['agent_name']}: {agent['tasks_count']} tasks")
    
    print("\n✓ Example Complete!\n")


def example_2_marketing_automation():
    """Example 2: Marketing Campaign Automation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 2: MARKETING CAMPAIGN AUTOMATION")
    print("=" * 80)
    
    pm = ProjectManagerAgent(workspace_dir="./workspace/example2")
    
    # Consultation
    print("\n1. Consulting on Marketing Needs...")
    response = pm.consult_with_client(
        "marketing_team",
        "We need to automate our email marketing campaigns, track campaign "
        "performance, and integrate with our CRM for lead nurturing."
    )
    
    # Create project
    print("\n2. Creating Marketing Automation Project...")
    project = pm.create_project(
        project_name="Marketing Campaign Automation",
        client_id="marketing_team",
        requirements=[
            "Email campaign automation",
            "Campaign performance tracking",
            "CRM integration for lead nurturing",
            "A/B testing framework"
        ]
    )
    
    # Create agents
    print("\n3. Assembling Marketing Team...")
    
    marketing_agent = pm.create_agent(
        AgentType.MARKETING,
        "Campaign Manager",
        ["email automation", "campaign management", "A/B testing"]
    )
    
    data_agent = pm.create_agent(
        AgentType.DATA_ANALYST,
        "Marketing Analytics Specialist",
        ["campaign metrics", "performance analysis", "ROI tracking"]
    )
    
    developer_agent = pm.create_agent(
        AgentType.DEVELOPER,
        "Marketing Tech Developer",
        ["CRM integration", "automation tools", "API development"]
    )
    
    print(f"✓ Created 3 specialized agents")
    
    # Assign and create workflow
    for agent in [marketing_agent, data_agent, developer_agent]:
        pm.assign_agent_to_project(project['project_id'], agent.agent_id, f"{agent.name} Lead")
    
    print("\n4. Setting Up Automation Workflow...")
    workflow = [
        {
            "description": "Configure email marketing platform",
            "agent_id": marketing_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Integrate CRM with marketing platform",
            "agent_id": developer_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Set up campaign tracking and analytics",
            "agent_id": data_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Create A/B testing framework",
            "agent_id": marketing_agent.agent_id,
            "priority": "medium"
        }
    ]
    
    pm.orchestrate_workflow(project['project_id'], workflow)
    
    status = pm.get_project_status(project['project_id'])
    print(f"✓ Project Status: {status['status']}")
    print(f"✓ {len(workflow)} tasks created and assigned")
    
    print("\n✓ Example Complete!\n")


def example_3_sales_pipeline_automation():
    """Example 3: Sales Pipeline Automation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 3: SALES PIPELINE AUTOMATION")
    print("=" * 80)
    
    pm = ProjectManagerAgent(workspace_dir="./workspace/example3")
    
    print("\n1. Consulting on Sales Automation...")
    response = pm.consult_with_client(
        "sales_dept",
        "We need to automate our sales pipeline, from lead capture to deal "
        "closure, with automated follow-ups and sales forecasting."
    )
    
    print("\n2. Creating Sales Automation Project...")
    project = pm.create_project(
        project_name="Sales Pipeline Automation",
        client_id="sales_dept",
        requirements=[
            "Automated lead capture and routing",
            "Sales pipeline visualization",
            "Automated follow-up sequences",
            "Sales forecasting and reporting"
        ]
    )
    
    print("\n3. Building Sales Automation Team...")
    
    sales_agent = pm.create_agent(
        AgentType.SALES,
        "Sales Automation Specialist",
        ["pipeline management", "lead routing", "CRM automation"]
    )
    
    analyst_agent = pm.create_agent(
        AgentType.BUSINESS_ANALYST,
        "Sales Process Analyst",
        ["process mapping", "requirements gathering", "workflow design"]
    )
    
    dev_agent = pm.create_agent(
        AgentType.DEVELOPER,
        "Sales Tech Developer",
        ["CRM development", "automation scripts", "integrations"]
    )
    
    data_agent = pm.create_agent(
        AgentType.DATA_ANALYST,
        "Sales Analytics Lead",
        ["forecasting", "pipeline analytics", "performance metrics"]
    )
    
    print(f"✓ Created 4 specialized agents")
    
    # Assign all agents
    for agent in [sales_agent, analyst_agent, dev_agent, data_agent]:
        pm.assign_agent_to_project(project['project_id'], agent.agent_id, agent.name)
    
    print("\n4. Orchestrating Sales Automation Workflow...")
    workflow = [
        {
            "description": "Map current sales process",
            "agent_id": analyst_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Configure lead routing automation",
            "agent_id": sales_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Develop automated follow-up system",
            "agent_id": dev_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Create sales forecasting model",
            "agent_id": data_agent.agent_id,
            "priority": "medium"
        },
        {
            "description": "Build pipeline visualization dashboard",
            "agent_id": data_agent.agent_id,
            "priority": "medium"
        }
    ]
    
    pm.orchestrate_workflow(project['project_id'], workflow)
    
    print(f"✓ {len(workflow)} tasks orchestrated")
    
    # Show agent performance
    print("\n5. Team Performance:")
    for agent in [sales_agent, analyst_agent, dev_agent, data_agent]:
        perf = pm.get_agent_performance(agent.agent_id)
        print(f"  {perf['agent_name']}: {perf['total_tasks']} tasks")
    
    print("\n✓ Example Complete!\n")


def example_4_customer_service_automation():
    """Example 4: Customer Service Automation"""
    print("\n" + "=" * 80)
    print("EXAMPLE 4: CUSTOMER SERVICE AUTOMATION")
    print("=" * 80)
    
    pm = ProjectManagerAgent(workspace_dir="./workspace/example4")
    
    print("\n1. Consulting on Customer Service...")
    response = pm.consult_with_client(
        "cs_team",
        "We need to automate our customer support ticketing system with "
        "intelligent routing, automated responses, and SLA monitoring."
    )
    
    print("\n2. Creating Customer Service Project...")
    project = pm.create_project(
        project_name="Customer Service Automation Platform",
        client_id="cs_team",
        requirements=[
            "Intelligent ticket routing",
            "Automated response templates",
            "SLA monitoring and alerts",
            "Customer satisfaction tracking"
        ]
    )
    
    print("\n3. Building Support Team...")
    
    cs_agent = pm.create_agent(
        AgentType.CUSTOMER_SERVICE,
        "Support Automation Specialist",
        ["ticket automation", "response templates", "escalation rules"]
    )
    
    dev_agent = pm.create_agent(
        AgentType.DEVELOPER,
        "Support Systems Developer",
        ["helpdesk integration", "automation tools", "chatbot development"]
    )
    
    print(f"✓ Created 2 specialized agents")
    
    pm.assign_agent_to_project(project['project_id'], cs_agent.agent_id, "Support Lead")
    pm.assign_agent_to_project(project['project_id'], dev_agent.agent_id, "Tech Lead")
    
    print("\n4. Setting Up Support Automation...")
    workflow = [
        {
            "description": "Configure intelligent ticket routing",
            "agent_id": cs_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Create automated response templates",
            "agent_id": cs_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Implement SLA monitoring system",
            "agent_id": dev_agent.agent_id,
            "priority": "high"
        },
        {
            "description": "Build customer satisfaction tracking",
            "agent_id": dev_agent.agent_id,
            "priority": "medium"
        }
    ]
    
    pm.orchestrate_workflow(project['project_id'], workflow)
    
    status = pm.get_project_status(project['project_id'])
    print(f"✓ Project created with {len(workflow)} tasks")
    print(f"✓ Status: {status['status']}")
    
    print("\n✓ Example Complete!\n")


def run_all_examples():
    """Run all examples"""
    print("\n" + "=" * 80)
    print("PROJECT MANAGER AGENT - USAGE EXAMPLES")
    print("=" * 80)
    print("\nRunning various automation scenarios...\n")
    
    example_1_c_suite_dashboard()
    example_2_marketing_automation()
    example_3_sales_pipeline_automation()
    example_4_customer_service_automation()
    
    print("\n" + "=" * 80)
    print("ALL EXAMPLES COMPLETED SUCCESSFULLY!")
    print("=" * 80)
    print("\nThe Project Manager Agent has demonstrated:")
    print("  ✓ C-Suite dashboard automation")
    print("  ✓ Marketing campaign automation")
    print("  ✓ Sales pipeline automation")
    print("  ✓ Customer service automation")
    print("\nEach example created specialized agents and orchestrated workflows")
    print("to deliver complete automation solutions.")
    print("\nCheck the workspace/ directory for saved configurations.")
    print("=" * 80 + "\n")


if __name__ == "__main__":
    run_all_examples()
