#!/usr/bin/env python3
"""
Command Line Interface for Project Manager Agent

Provides an interactive CLI for managing agents and automating business processes.
"""

import argparse
import json
import sys
from project_manager_agent import ProjectManagerAgent, AgentType


class ProjectManagerCLI:
    """Command Line Interface for the Project Manager Agent"""
    
    def __init__(self):
        self.pm = ProjectManagerAgent()
        self.current_client_id = None
        self.current_project_id = None
    
    def run_interactive_mode(self):
        """Run in interactive consultation mode"""
        print("=" * 80)
        print("WELCOME TO PROJECT MANAGER AGENT - INTERACTIVE MODE")
        print("=" * 80)
        print("\nI'm your AI Project Manager and Business Consultant.")
        print("I can help you automate business processes and manage agent teams.\n")
        
        # Get client ID
        client_id = input("Enter your client ID (or press Enter for 'client_001'): ").strip()
        self.current_client_id = client_id if client_id else "client_001"
        
        print(f"\nGreat! Working with client: {self.current_client_id}")
        print("\nTell me about your business automation needs...")
        print("(Type 'quit' to exit, 'help' for commands)\n")
        
        while True:
            try:
                user_input = input(f"\n[{self.current_client_id}] > ").strip()
                
                if not user_input:
                    continue
                
                if user_input.lower() == 'quit':
                    print("\nThank you for using Project Manager Agent. Goodbye!")
                    break
                
                if user_input.lower() == 'help':
                    self.show_help()
                    continue
                
                if user_input.lower().startswith('status'):
                    self.show_status()
                    continue
                
                if user_input.lower().startswith('agents'):
                    self.show_agents()
                    continue
                
                if user_input.lower().startswith('projects'):
                    self.show_projects()
                    continue
                
                # Treat as consultation message
                response = self.pm.consult_with_client(self.current_client_id, user_input)
                self.display_consultation_response(response)
                
            except KeyboardInterrupt:
                print("\n\nInterrupted. Type 'quit' to exit.")
            except Exception as e:
                print(f"\nError: {e}")
    
    def display_consultation_response(self, response):
        """Display the consultation response in a user-friendly format"""
        print("\n" + "=" * 80)
        print("ANALYSIS & RECOMMENDATIONS")
        print("=" * 80)
        
        analysis = response['analysis']
        print(f"\nBusiness Domain: {analysis['business_domain'].upper()}")
        print(f"Complexity: {analysis['complexity'].upper()}")
        print(f"Priority: {analysis['priority'].upper()}")
        
        if analysis['automation_needs']:
            print(f"\nAutomation Needs Identified:")
            for need in analysis['automation_needs']:
                print(f"  • {need.replace('_', ' ').title()}")
        
        print(f"\nRecommended Agent Types:")
        for agent_type in analysis['required_agents']:
            print(f"  • {agent_type.value.replace('_', ' ').title()}")
        
        print(f"\n{'Recommendations:':-^80}")
        for i, rec in enumerate(response['recommendations'], 1):
            print(f"{i}. {rec}")
        
        print(f"\n{'Next Steps:':-^80}")
        for step in response['next_steps']:
            print(f"  {step}")
        
        # Offer to create project
        print("\n" + "=" * 80)
        create_project = input("\nWould you like me to create a project for this? (yes/no): ").strip().lower()
        
        if create_project in ['yes', 'y']:
            self.create_project_interactive(analysis)
    
    def create_project_interactive(self, analysis):
        """Interactive project creation"""
        print("\n" + "=" * 80)
        print("PROJECT CREATION")
        print("=" * 80)
        
        project_name = input("\nEnter project name: ").strip()
        if not project_name:
            project_name = f"{analysis['business_domain'].title()} Automation Project"
        
        print("\nEnter requirements (one per line, empty line to finish):")
        requirements = []
        while True:
            req = input(f"  Requirement {len(requirements) + 1}: ").strip()
            if not req:
                break
            requirements.append(req)
        
        if not requirements:
            requirements = [f"Automate {need}" for need in analysis['automation_needs']]
        
        # Create project
        project = self.pm.create_project(project_name, self.current_client_id, requirements)
        self.current_project_id = project['project_id']
        
        print(f"\n✓ Project created: {project['project_name']}")
        print(f"  Project ID: {project['project_id']}")
        
        # Create and assign agents
        create_agents = input("\nCreate recommended agents now? (yes/no): ").strip().lower()
        
        if create_agents in ['yes', 'y']:
            self.create_agents_for_project(analysis, project['project_id'])
    
    def create_agents_for_project(self, analysis, project_id):
        """Create agents based on analysis"""
        print("\n" + "=" * 80)
        print("CREATING AGENTS")
        print("=" * 80)
        
        # Load templates
        try:
            with open('agent_templates.json', 'r') as f:
                templates = json.load(f)
        except:
            templates = {}
        
        created_agents = []
        for agent_type in analysis['required_agents']:
            template = templates.get('agent_templates', {}).get(agent_type.value, {})
            
            name = template.get('name', f"{agent_type.value.replace('_', ' ').title()} Agent")
            capabilities = template.get('capabilities', ['general automation'])
            
            agent = self.pm.create_agent(agent_type, name, capabilities)
            created_agents.append(agent)
            
            print(f"✓ Created: {agent.name}")
            print(f"  ID: {agent.agent_id}")
            print(f"  Capabilities: {', '.join(capabilities)}")
            
            # Assign to project
            role = f"{agent_type.value.replace('_', ' ').title()} Lead"
            self.pm.assign_agent_to_project(project_id, agent.agent_id, role)
            print(f"  Assigned as: {role}\n")
        
        print(f"✓ {len(created_agents)} agents created and assigned to project")
    
    def show_help(self):
        """Show help information"""
        print("\n" + "=" * 80)
        print("AVAILABLE COMMANDS")
        print("=" * 80)
        print("""
        help       - Show this help message
        status     - Show current project status
        agents     - List all agents
        projects   - List all projects
        quit       - Exit the program
        
        Or simply type your business automation needs and I'll analyze them!
        
        Examples:
        - "We need to automate our sales reporting for the C-suite"
        - "Help us integrate our CRM with marketing automation"
        - "Create dashboards for executive decision making"
        """)
    
    def show_status(self):
        """Show current status"""
        if not self.current_project_id:
            print("\nNo active project. Create one first by describing your needs.")
            return
        
        status = self.pm.get_project_status(self.current_project_id)
        
        print("\n" + "=" * 80)
        print("PROJECT STATUS")
        print("=" * 80)
        print(f"\nProject: {status['project_name']}")
        print(f"Status: {status['status']}")
        print(f"Progress: {status['progress']}")
        print(f"\nAgents:")
        for agent in status['agents']:
            print(f"  • {agent['agent_name']}: {agent['status']} ({agent['tasks_count']} tasks)")
    
    def show_agents(self):
        """Show all agents"""
        agents = self.pm.list_all_agents()
        
        print("\n" + "=" * 80)
        print("ALL AGENTS")
        print("=" * 80)
        
        if not agents:
            print("\nNo agents created yet.")
            return
        
        for agent in agents:
            print(f"\n{agent['name']} ({agent['agent_type']})")
            print(f"  ID: {agent['agent_id']}")
            print(f"  Status: {agent['status']}")
            print(f"  Tasks: {len(agent['tasks'])}")
            print(f"  Capabilities: {', '.join(agent['capabilities'])}")
    
    def show_projects(self):
        """Show all projects"""
        projects = self.pm.list_all_projects()
        
        print("\n" + "=" * 80)
        print("ALL PROJECTS")
        print("=" * 80)
        
        if not projects:
            print("\nNo projects created yet.")
            return
        
        for project in projects:
            print(f"\n{project['project_name']}")
            print(f"  ID: {project['project_id']}")
            print(f"  Status: {project['status']}")
            print(f"  Client: {project['client_id']}")
            print(f"  Tasks: {len(project['tasks'])}")
            print(f"  Agents: {len(project['assigned_agents'])}")


def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(
        description="Project Manager Agent - Automate Business Processes",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s interactive          Start interactive consultation mode
  %(prog)s demo                 Run demonstration workflow
  
For more information, visit: https://github.com/kguinternational/Sora2-video-creations
        """
    )
    
    parser.add_argument(
        'mode',
        nargs='?',
        choices=['interactive', 'demo'],
        default='interactive',
        help='Operation mode (default: interactive)'
    )
    
    args = parser.parse_args()
    
    if args.mode == 'demo':
        # Import and run demo
        from project_manager_agent import demo_consultation_workflow
        demo_consultation_workflow()
    else:
        # Run interactive mode
        cli = ProjectManagerCLI()
        cli.run_interactive_mode()


if __name__ == "__main__":
    main()
