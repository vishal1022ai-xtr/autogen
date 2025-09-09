from agents.recon_agent import ReconAgent
from agents.vuln_agent import VulnAgent
from agents.exploit_agent import ExploitAgent
from agents.analysis_agent import AnalysisAgent
from agents.executor_agent import ExecutorAgent
from agents.report_agent import ReportAgent

class AgentFactory:
    """
    The AgentFactory is responsible for creating and orchestrating agent teams.
    It can run a standard pentesting workflow or create specialized sub-agent
    teams for complex, emergent sub-tasks.
    """
    def __init__(self, apis, lab_scope, tools_config):
        self.apis = apis
        self.lab_scope = lab_scope
        self.tools_config = tools_config
        self.agents = {}

    def _create_primary_team(self):
        """
        Creates and caches the primary team of agents for a standard workflow.
        """
        if not self.agents:
            print("[AgentFactory] Creating primary agent team...")
            self.agents['recon'] = ReconAgent(self.apis, self.lab_scope, self.tools_config)
            self.agents['vuln'] = VulnAgent(self.apis, self.lab_scope, self.tools_config)
            self.agents['exploit'] = ExploitAgent(self.apis, self.lab_scope, self.tools_config)
            self.agents['analysis'] = AnalysisAgent(self.apis, self.lab_scope, self.tools_config)
            self.agents['executor'] = ExecutorAgent(self.apis, self.lab_scope, self.tools_config)
            self.agents['report'] = ReportAgent(self.apis, self.lab_scope, self.tools_config)

    def create_and_run_sub_team(self, sub_task, context):
        """
        Dynamically creates a specialized sub-team for a specific task.
        This is the entry point for recursive agent behavior.
        
        Example: If a complex web app is found, the AnalysisAgent could call this
        to create a 'WebAppScanAgent' and a 'WebAppExploitAgent'.
        """
        print(f"[AgentFactory] Spawning sub-team for task: {sub_task}")
        # In a real implementation, this would involve creating new, specialized agents
        # and running a sub-workflow. For now, we'll simulate it.
        sub_team_result = {"sub_task": sub_task, "result": "Sub-team completed analysis.", "confidence": 0.95}
        context['history'].append(f"Sub-team executed for: {sub_task}")
        return sub_team_result

    def execute_task_flow(self, context, max_iterations=3):
        """
        Orchestrates the primary agents in a stateful, iterative loop.
        This allows for feedback and self-correction.
        """
        self._create_primary_team()
        
        for i in range(max_iterations):
            print(f"\n[AgentFactory] Starting iteration {i+1}/{max_iterations}")
            
            # 1. Reconnaissance
            if context['recon']['status'] == 'pending':
                print("[AgentFactory] Running Reconnaissance...")
                context['recon']['results'] = self.agents['recon'].run(context['task'])
                context['recon']['status'] = 'complete'
                context['history'].append("Recon complete.")

            # 2. Vulnerability Analysis
            if context['vuln']['status'] == 'pending':
                print("[AgentFactory] Running Vulnerability Analysis...")
                context['vuln']['results'] = self.agents['vuln'].run(context['recon']['results'])
                context['vuln']['status'] = 'complete'
                context['history'].append("Vulnerability analysis complete.")

            # 3. Exploitation
            if context['exploit']['status'] == 'pending':
                print("[AgentFactory] Running Exploitation...")
                context['exploit']['results'] = self.agents['exploit'].run(context['vuln']['results'])
                context['exploit']['status'] = 'complete'
                context['history'].append("Exploitation complete.")

            # 4. AI-driven Analysis & Dynamic Sub-tasking
            if context['analysis']['status'] == 'pending':
                print("[AgentFactory] Running AI Analysis...")
                analysis = self.agents['analysis'].run(context['exploit']['results'])
                # ADVANCED FEATURE: Check if a sub-team is needed
                if analysis.get("requires_specialist"):
                    sub_task_details = analysis.get("details")
                    specialist_results = self.create_and_run_sub_team(sub_task_details, context)
                    analysis['specialist_findings'] = specialist_results
                context['analysis']['results'] = analysis
                context['analysis']['status'] = 'complete'
                context['history'].append("AI analysis complete.")

            # 5. Execution & Reporting (final steps)
            if context['execution']['status'] == 'pending':
                print("[AgentFactory] Running Execution...")
                context['execution']['results'] = self.agents['executor'].run(context['analysis']['results'])
                context['execution']['status'] = 'complete'
                context['history'].append("Execution complete.")

            # If exploitation failed, we could reset parts of the context to try again
            # Example of a feedback loop:
            if not context['exploit']['results']:
                print("[AgentFactory] FEEDBACK LOOP: Exploitation failed. Resetting for another attempt if iterations remain.")
                context['exploit']['status'] = 'pending' # Rerun exploit
                context['vuln']['status'] = 'pending'   # Rerun vuln analysis with potentially new perspective
            else:
                # If successful, break the loop
                break

        # Final Report Generation
        print("[AgentFactory] Running Final Reporting...")
        context['report']['results'] = self.agents['report'].run(context) # Pass the whole context
        context['report']['status'] = 'complete'
        print("[AgentFactory] Workflow finished.")
