import json
import os
import sys
from agents.orchestrator_agent import OrchestratorAgent

def load_json(filename):
    path = os.path.join(os.path.dirname(__file__), "config", filename)
    with open(path, "r") as f:
        return json.load(f)

# Add the project root to the Python path to allow imports from other folders
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Add autogen-agentchat src to sys.path for import resolution
agentchat_src = os.path.abspath(os.path.join(os.path.dirname(__file__), '../autogen-official/python/packages/autogen-agentchat/src'))
if agentchat_src not in sys.path:
    sys.path.insert(0, agentchat_src)

apis = load_json("apis.json")
lab_scope = load_json("lab_scope.json")
tools_config = load_json("tools_config.json")

def main():
    orchestrator = OrchestratorAgent(apis, lab_scope, tools_config)
    orchestrator.run_task("Full pentest on lab subnet")

if __name__ == "__main__":
    main()
