import sys
import os
agentchat_src = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../autogen-official/python/packages/autogen-agentchat/src'))
ext_src = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../autogen-official/python/packages/autogen-ext/src'))
for p in [agentchat_src, ext_src]:
    if p not in sys.path:
        sys.path.insert(0, p)

from autogen_agentchat.agents import AssistantAgent
from tools.nmap_tool import run_nmap
from groq import Groq


class ReconAgent(AssistantAgent):
    def __init__(self, apis, lab_scope, tools_config):
        groq_api = apis.get('groq', [''])[0]
        google_api = apis.get('gemini', [''])[0]

        # Initialize Groq client
        self.groq_client = Groq(api_key=groq_api)
        super().__init__(
            name="ReconAgent",
            model_client=self.groq_client,  # Pass Groq client as model_client
            system_message="You are a reconnaissance specialist. Your goal is to perform network scans and enumeration on the targets defined in the scope. You must use the 'run_nmap_scan' tool to gather information about open ports, services, and versions. Once you have the results, clearly state that reconnaissance is complete and pass the findings on for vulnerability analysis."
        )
        self.lab_scope = lab_scope
        self.tools_config = tools_config
        self.results = None
        self.local_tools = {}
        self.local_tools['run_nmap_scan'] = self.run_nmap_scan

    def run_nmap_scan(self, targets):
        if not targets:
            print("[ReconAgent] No targets provided for scan.")
            return {}
        try:
            return run_nmap(targets)
        except Exception as e:
            print(f"[ReconAgent] Nmap scan failed: {e}")
            return {"error": str(e)}

    def run(self, task):
        targets = self.lab_scope.get('allowed_targets', [])
        self.results = self.run_nmap_scan(targets)
        print(f"[ReconAgent] Scan results: {self.results}")
        return self.results

    def get_results(self):
        return self.results
