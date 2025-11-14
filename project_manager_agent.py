#!/usr/bin/env python3
"""
Project Manager Agent - A Meta-Agent for Managing Business Automation

This agent serves as a project manager that:
1. Consults with clients to understand their business needs
2. Creates and manages specialized agents for different tasks
3. Orchestrates business automation workflows
4. Coordinates between multiple agents to deliver solutions
"""

import json
import os
from typing import Dict, List, Optional, Any
from datetime import datetime
from enum import Enum


class AgentType(Enum):
    """Types of agents that can be managed"""
    CONSULTANT = "consultant"
    BUSINESS_ANALYST = "business_analyst"
    DEVELOPER = "developer"
    QA_TESTER = "qa_tester"
    DATA_ANALYST = "data_analyst"
    CONTENT_CREATOR = "content_creator"
    MARKETING = "marketing"
    SALES = "sales"
    CUSTOMER_SERVICE = "customer_service"
    PROJECT_COORDINATOR = "project_coordinator"


class AgentStatus(Enum):
    """Status of an agent"""
    IDLE = "idle"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    ERROR = "error"


class Agent:
    """Represents a managed agent"""
    
    def __init__(self, agent_id: str, agent_type: AgentType, name: str, 
                 capabilities: List[str], configuration: Dict[str, Any] = None):
        self.agent_id = agent_id
        self.agent_type = agent_type
        self.name = name
        self.capabilities = capabilities
        self.configuration = configuration or {}
        self.status = AgentStatus.IDLE
        self.created_at = datetime.now()
        self.tasks = []
        self.conversation_history = []
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert agent to dictionary representation"""
        return {
            "agent_id": self.agent_id,
            "agent_type": self.agent_type.value,
            "name": self.name,
            "capabilities": self.capabilities,
            "configuration": self.configuration,
            "status": self.status.value,
            "created_at": self.created_at.isoformat(),
            "tasks": self.tasks,
            "conversation_history": self.conversation_history
        }
    
    def assign_task(self, task: Dict[str, Any]):
        """Assign a task to this agent"""
        self.tasks.append(task)
        self.status = AgentStatus.ACTIVE
    
    def complete_task(self, task_id: str, result: Any):
        """Mark a task as completed"""
        for task in self.tasks:
            if task.get("id") == task_id:
                task["status"] = "completed"
                task["result"] = result
                task["completed_at"] = datetime.now().isoformat()
        
        # Check if all tasks are completed
        active_tasks = [t for t in self.tasks if t.get("status") != "completed"]
        if not active_tasks:
            self.status = AgentStatus.IDLE


class ProjectManagerAgent:
    """
    Main Project Manager Agent that coordinates all other agents
    """
    
    def __init__(self, workspace_dir: str = "./workspace"):
        self.workspace_dir = workspace_dir
        self.agents: Dict[str, Agent] = {}
        self.projects: Dict[str, Dict[str, Any]] = {}
        self.client_sessions: Dict[str, Dict[str, Any]] = {}
        self.agent_counter = 0
        self._ensure_workspace()
    
    def _ensure_workspace(self):
        """Ensure workspace directory exists"""
        os.makedirs(self.workspace_dir, exist_ok=True)
        os.makedirs(os.path.join(self.workspace_dir, "agents"), exist_ok=True)
        os.makedirs(os.path.join(self.workspace_dir, "projects"), exist_ok=True)
        os.makedirs(os.path.join(self.workspace_dir, "sessions"), exist_ok=True)
    
    def consult_with_client(self, client_id: str, message: str) -> Dict[str, Any]:
        """
        Consultation interface for interacting with clients
        
        Args:
            client_id: Unique identifier for the client
            message: Client's message or requirement
        
        Returns:
            Response dictionary with analysis and recommendations
        """
        if client_id not in self.client_sessions:
            self.client_sessions[client_id] = {
                "client_id": client_id,
                "started_at": datetime.now().isoformat(),
                "conversation": [],
                "requirements": [],
                "recommendations": []
            }
        
        session = self.client_sessions[client_id]
        session["conversation"].append({
            "timestamp": datetime.now().isoformat(),
            "speaker": "client",
            "message": message
        })
        
        # Analyze client needs
        analysis = self._analyze_client_needs(message)
        
        response = {
            "analysis": analysis,
            "recommendations": self._generate_recommendations(analysis),
            "next_steps": self._suggest_next_steps(analysis)
        }
        
        session["conversation"].append({
            "timestamp": datetime.now().isoformat(),
            "speaker": "project_manager",
            "message": json.dumps(response, indent=2)
        })
        
        self._save_session(client_id)
        
        return response
    
    def _analyze_client_needs(self, message: str) -> Dict[str, Any]:
        """Analyze client message to understand business needs"""
        message_lower = message.lower()
        
        analysis = {
            "business_domain": self._identify_business_domain(message_lower),
            "automation_needs": self._identify_automation_needs(message_lower),
            "required_agents": self._identify_required_agents(message_lower),
            "complexity": self._assess_complexity(message_lower),
            "priority": "high" if any(word in message_lower for word in ["urgent", "asap", "critical"]) else "medium"
        }
        
        return analysis
    
    def _identify_business_domain(self, message: str) -> str:
        """Identify the business domain from the message"""
        domains = {
            "sales": ["sales", "revenue", "leads", "customers", "deals"],
            "marketing": ["marketing", "campaign", "advertising", "brand", "content"],
            "hr": ["hr", "hiring", "recruitment", "employees", "onboarding"],
            "finance": ["finance", "accounting", "budget", "expenses", "payroll"],
            "operations": ["operations", "supply chain", "logistics", "inventory"],
            "customer_service": ["support", "customer service", "tickets", "helpdesk"],
            "c-suite": ["c-suite", "executive", "ceo", "cfo", "cto", "board"]
        }
        
        for domain, keywords in domains.items():
            if any(keyword in message for keyword in keywords):
                return domain
        
        return "general"
    
    def _identify_automation_needs(self, message: str) -> List[str]:
        """Identify specific automation needs"""
        needs = []
        
        automation_patterns = {
            "reporting": ["report", "dashboard", "metrics", "analytics"],
            "communication": ["email", "notification", "alert", "communication"],
            "data_processing": ["data", "process", "transform", "analyze"],
            "workflow": ["workflow", "process", "automation", "pipeline"],
            "integration": ["integrate", "connect", "sync", "api"]
        }
        
        for need, keywords in automation_patterns.items():
            if any(keyword in message for keyword in keywords):
                needs.append(need)
        
        return needs if needs else ["general_automation"]
    
    def _identify_required_agents(self, message: str) -> List[str]:
        """Identify which agents would be needed"""
        required_agents = set()
        
        # Always include business analyst for requirements
        required_agents.add("business_analyst")
        
        agent_keywords = {
            "developer": ["develop", "build", "code", "software"],
            "data_analyst": ["data", "analytics", "analysis", "insights"],
            "marketing": ["marketing", "campaign", "advertising"],
            "sales": ["sales", "leads", "deals", "crm"],
            "customer_service": ["support", "customer service", "tickets"],
            "content_creator": ["content", "write", "blog", "video"]
        }
        
        for agent_type, keywords in agent_keywords.items():
            if any(keyword in message for keyword in keywords):
                required_agents.add(agent_type)
        
        # Always need a project coordinator for complex projects
        if len(required_agents) > 2:
            required_agents.add("project_coordinator")
        
        return list(required_agents)
    
    def _assess_complexity(self, message: str) -> str:
        """Assess project complexity"""
        complexity_indicators = {
            "high": ["complex", "multiple", "integrate", "enterprise", "large scale"],
            "medium": ["moderate", "several", "team", "department"],
            "low": ["simple", "basic", "single", "small"]
        }
        
        for level, indicators in complexity_indicators.items():
            if any(indicator in message for indicator in indicators):
                return level
        
        return "medium"
    
    def _generate_recommendations(self, analysis: Dict[str, Any]) -> List[str]:
        """Generate recommendations based on analysis"""
        recommendations = []
        
        recommendations.append(
            f"Based on your {analysis['business_domain']} needs, "
            f"I recommend a {analysis['complexity']}-complexity solution."
        )
        
        if analysis['automation_needs']:
            needs_str = ", ".join(analysis['automation_needs'])
            recommendations.append(
                f"Focus areas should include: {needs_str}"
            )
        
        recommendations.append(
            f"I will create {len(analysis['required_agents'])} specialized agents "
            f"to handle different aspects of this project."
        )
        
        return recommendations
    
    def _suggest_next_steps(self, analysis: Dict[str, Any]) -> List[str]:
        """Suggest next steps for the project"""
        steps = [
            "1. Create specialized agents for your requirements",
            "2. Gather detailed requirements from stakeholders",
            "3. Design the automation workflow",
            "4. Implement and test the solution",
            "5. Deploy and monitor the system"
        ]
        
        return steps
    
    def create_agent(self, agent_type: AgentType, name: str, 
                    capabilities: List[str], configuration: Dict[str, Any] = None) -> Agent:
        """
        Create a new specialized agent
        
        Args:
            agent_type: Type of agent to create
            name: Human-readable name for the agent
            capabilities: List of capabilities this agent has
            configuration: Optional configuration dictionary
        
        Returns:
            Created Agent instance
        """
        self.agent_counter += 1
        agent_id = f"agent_{agent_type.value}_{self.agent_counter}"
        
        agent = Agent(
            agent_id=agent_id,
            agent_type=agent_type,
            name=name,
            capabilities=capabilities,
            configuration=configuration
        )
        
        self.agents[agent_id] = agent
        self._save_agent(agent)
        
        return agent
    
    def create_project(self, project_name: str, client_id: str, 
                      requirements: List[str]) -> Dict[str, Any]:
        """
        Create a new project based on client requirements
        
        Args:
            project_name: Name of the project
            client_id: Client identifier
            requirements: List of project requirements
        
        Returns:
            Project dictionary with details and assigned agents
        """
        project_id = f"project_{len(self.projects) + 1}"
        
        project = {
            "project_id": project_id,
            "project_name": project_name,
            "client_id": client_id,
            "requirements": requirements,
            "created_at": datetime.now().isoformat(),
            "status": "initiated",
            "assigned_agents": [],
            "tasks": [],
            "milestones": []
        }
        
        self.projects[project_id] = project
        self._save_project(project_id)
        
        return project
    
    def assign_agent_to_project(self, project_id: str, agent_id: str, role: str):
        """Assign an agent to a project"""
        if project_id in self.projects and agent_id in self.agents:
            assignment = {
                "agent_id": agent_id,
                "role": role,
                "assigned_at": datetime.now().isoformat()
            }
            self.projects[project_id]["assigned_agents"].append(assignment)
            self._save_project(project_id)
    
    def create_task(self, project_id: str, task_description: str, 
                   assigned_agent_id: str, priority: str = "medium") -> Dict[str, Any]:
        """Create a task and assign it to an agent"""
        task_id = f"task_{project_id}_{len(self.projects[project_id]['tasks']) + 1}"
        
        task = {
            "id": task_id,
            "description": task_description,
            "assigned_to": assigned_agent_id,
            "priority": priority,
            "status": "pending",
            "created_at": datetime.now().isoformat()
        }
        
        self.projects[project_id]["tasks"].append(task)
        
        if assigned_agent_id in self.agents:
            self.agents[assigned_agent_id].assign_task(task)
        
        self._save_project(project_id)
        return task
    
    def get_project_status(self, project_id: str) -> Dict[str, Any]:
        """Get comprehensive status of a project"""
        if project_id not in self.projects:
            return {"error": "Project not found"}
        
        project = self.projects[project_id]
        
        total_tasks = len(project["tasks"])
        completed_tasks = sum(1 for task in project["tasks"] if task["status"] == "completed")
        
        agent_statuses = []
        for assignment in project["assigned_agents"]:
            agent_id = assignment["agent_id"]
            if agent_id in self.agents:
                agent = self.agents[agent_id]
                agent_statuses.append({
                    "agent_id": agent_id,
                    "agent_name": agent.name,
                    "status": agent.status.value,
                    "tasks_count": len(agent.tasks)
                })
        
        return {
            "project_id": project_id,
            "project_name": project["project_name"],
            "status": project["status"],
            "progress": f"{completed_tasks}/{total_tasks} tasks completed",
            "agents": agent_statuses,
            "created_at": project["created_at"]
        }
    
    def orchestrate_workflow(self, project_id: str, workflow_steps: List[Dict[str, Any]]):
        """
        Orchestrate a workflow by coordinating multiple agents
        
        Args:
            project_id: Project identifier
            workflow_steps: List of workflow steps with agent assignments
        """
        if project_id not in self.projects:
            return {"error": "Project not found"}
        
        for step in workflow_steps:
            task = self.create_task(
                project_id=project_id,
                task_description=step["description"],
                assigned_agent_id=step["agent_id"],
                priority=step.get("priority", "medium")
            )
            
            # Add dependencies if specified
            if "depends_on" in step:
                task["depends_on"] = step["depends_on"]
        
        self.projects[project_id]["status"] = "in_progress"
        self._save_project(project_id)
    
    def _save_agent(self, agent: Agent):
        """Save agent configuration to disk"""
        agent_file = os.path.join(self.workspace_dir, "agents", f"{agent.agent_id}.json")
        with open(agent_file, 'w') as f:
            json.dump(agent.to_dict(), f, indent=2)
    
    def _save_project(self, project_id: str):
        """Save project to disk"""
        project_file = os.path.join(self.workspace_dir, "projects", f"{project_id}.json")
        with open(project_file, 'w') as f:
            json.dump(self.projects[project_id], f, indent=2)
    
    def _save_session(self, client_id: str):
        """Save client session to disk"""
        session_file = os.path.join(self.workspace_dir, "sessions", f"{client_id}.json")
        with open(session_file, 'w') as f:
            json.dump(self.client_sessions[client_id], f, indent=2)
    
    def list_all_agents(self) -> List[Dict[str, Any]]:
        """List all managed agents"""
        return [agent.to_dict() for agent in self.agents.values()]
    
    def list_all_projects(self) -> List[Dict[str, Any]]:
        """List all projects"""
        return list(self.projects.values())
    
    def get_agent_performance(self, agent_id: str) -> Dict[str, Any]:
        """Get performance metrics for an agent"""
        if agent_id not in self.agents:
            return {"error": "Agent not found"}
        
        agent = self.agents[agent_id]
        total_tasks = len(agent.tasks)
        completed_tasks = sum(1 for task in agent.tasks if task.get("status") == "completed")
        
        return {
            "agent_id": agent_id,
            "agent_name": agent.name,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "completion_rate": f"{(completed_tasks/total_tasks*100) if total_tasks > 0 else 0:.1f}%",
            "current_status": agent.status.value
        }


# Example usage and demo functions
def demo_consultation_workflow():
    """Demonstrate a typical consultation and project setup workflow"""
    print("=" * 80)
    print("PROJECT MANAGER AGENT - DEMONSTRATION")
    print("=" * 80)
    
    # Initialize the project manager
    pm = ProjectManagerAgent()
    
    # Simulate client consultation
    print("\n1. CLIENT CONSULTATION")
    print("-" * 80)
    client_message = """
    We're a C-suite team that needs business automation. We want to streamline 
    our reporting process, integrate our sales data with marketing campaigns, 
    and create automated dashboards for executive decision-making.
    """
    
    response = pm.consult_with_client("client_001", client_message)
    print(f"\nClient Request: {client_message.strip()}")
    print(f"\nAnalysis: {json.dumps(response['analysis'], indent=2)}")
    print(f"\nRecommendations:")
    for rec in response['recommendations']:
        print(f"  - {rec}")
    
    # Create specialized agents based on analysis
    print("\n\n2. CREATING SPECIALIZED AGENTS")
    print("-" * 80)
    
    agents_to_create = [
        (AgentType.BUSINESS_ANALYST, "Requirements Analyst", 
         ["requirements gathering", "stakeholder interviews", "documentation"]),
        (AgentType.DATA_ANALYST, "Data Integration Specialist",
         ["data integration", "ETL", "dashboard creation"]),
        (AgentType.DEVELOPER, "Automation Engineer",
         ["API integration", "workflow automation", "system development"]),
        (AgentType.PROJECT_COORDINATOR, "Project Coordinator",
         ["task coordination", "timeline management", "stakeholder communication"])
    ]
    
    created_agents = []
    for agent_type, name, capabilities in agents_to_create:
        agent = pm.create_agent(agent_type, name, capabilities)
        created_agents.append(agent)
        print(f"Created: {agent.name} ({agent.agent_type.value})")
        print(f"  ID: {agent.agent_id}")
        print(f"  Capabilities: {', '.join(agent.capabilities)}")
    
    # Create a project
    print("\n\n3. CREATING PROJECT")
    print("-" * 80)
    
    requirements = [
        "Integrate sales CRM with marketing platform",
        "Create executive dashboard with real-time metrics",
        "Automate weekly reporting to C-suite",
        "Set up data pipeline for analytics"
    ]
    
    project = pm.create_project(
        project_name="C-Suite Business Automation Platform",
        client_id="client_001",
        requirements=requirements
    )
    
    print(f"Project Created: {project['project_name']}")
    print(f"Project ID: {project['project_id']}")
    print(f"\nRequirements:")
    for i, req in enumerate(requirements, 1):
        print(f"  {i}. {req}")
    
    # Assign agents to project
    print("\n\n4. ASSIGNING AGENTS TO PROJECT")
    print("-" * 80)
    
    assignments = [
        (created_agents[0].agent_id, "Requirements & Analysis Lead"),
        (created_agents[1].agent_id, "Data Integration Lead"),
        (created_agents[2].agent_id, "Development Lead"),
        (created_agents[3].agent_id, "Project Coordination")
    ]
    
    for agent_id, role in assignments:
        pm.assign_agent_to_project(project['project_id'], agent_id, role)
        agent = pm.agents[agent_id]
        print(f"Assigned: {agent.name} as {role}")
    
    # Create workflow
    print("\n\n5. ORCHESTRATING WORKFLOW")
    print("-" * 80)
    
    workflow_steps = [
        {
            "description": "Gather detailed requirements from stakeholders",
            "agent_id": created_agents[0].agent_id,
            "priority": "high"
        },
        {
            "description": "Design data integration architecture",
            "agent_id": created_agents[1].agent_id,
            "priority": "high",
            "depends_on": ["task_project_1_1"]
        },
        {
            "description": "Develop API integrations for CRM and marketing platform",
            "agent_id": created_agents[2].agent_id,
            "priority": "high",
            "depends_on": ["task_project_1_2"]
        },
        {
            "description": "Create executive dashboard prototype",
            "agent_id": created_agents[1].agent_id,
            "priority": "medium",
            "depends_on": ["task_project_1_3"]
        },
        {
            "description": "Implement automated reporting system",
            "agent_id": created_agents[2].agent_id,
            "priority": "medium",
            "depends_on": ["task_project_1_4"]
        }
    ]
    
    pm.orchestrate_workflow(project['project_id'], workflow_steps)
    
    print("Workflow orchestrated with the following tasks:")
    for i, step in enumerate(workflow_steps, 1):
        agent = pm.agents[step['agent_id']]
        print(f"  {i}. {step['description']}")
        print(f"     Assigned to: {agent.name}")
        print(f"     Priority: {step['priority']}")
    
    # Show project status
    print("\n\n6. PROJECT STATUS")
    print("-" * 80)
    
    status = pm.get_project_status(project['project_id'])
    print(f"Project: {status['project_name']}")
    print(f"Status: {status['status']}")
    print(f"Progress: {status['progress']}")
    print(f"\nAgent Status:")
    for agent_status in status['agents']:
        print(f"  - {agent_status['agent_name']}: {agent_status['status']} ({agent_status['tasks_count']} tasks)")
    
    # Show agent performance
    print("\n\n7. AGENT PERFORMANCE")
    print("-" * 80)
    
    for agent in created_agents:
        perf = pm.get_agent_performance(agent.agent_id)
        print(f"{perf['agent_name']}:")
        print(f"  Status: {perf['current_status']}")
        print(f"  Tasks: {perf['total_tasks']} assigned, {perf['completed_tasks']} completed")
        print(f"  Completion Rate: {perf['completion_rate']}")
    
    print("\n" + "=" * 80)
    print("DEMONSTRATION COMPLETE")
    print("=" * 80)
    
    return pm


if __name__ == "__main__":
    # Run the demonstration
    demo_consultation_workflow()
