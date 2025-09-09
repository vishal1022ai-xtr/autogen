# AutoGen Ethical Hacker (Ultra-Agentic Lab)

## Overview
This project is an unstoppable, ultra-agentic ethical hacking automation system built on Microsoft AutoGen, designed for VirtualBox lab environments. It features multi-agent orchestration, recursive sub-agent creation, multi-API failover (Groq + Gemini), Docker sandbox execution, Metasploit & lethal Kali tool integration, and advanced reporting.

## Features
- Multi-agent orchestration (Recon, Vuln, Exploit, Analysis, Executor, Report)
- Recursive custom sub-agents
- Multi-API failover (Groq + Gemini)
- Docker sandbox execution
- Metasploit & lethal Kali tool integration
- Unstoppable execution: retries, fallback, container recovery
- Advanced reporting & audit logs
- Network mapping, dashboard, plugin system, VM management, blue-team mode, compliance mapping, evidence integrity, multi-user collaboration, threat intelligence integration, automated report delivery

## Usage
1. Install dependencies: `pip install -r requirements.txt`
2. Configure API keys, lab scope, and tool paths in `config/`
3. Run: `python main.py`

## Lab Safety
- Only targets defined in `lab_scope.json` are allowed
- All destructive actions are sandboxed and logged
- Use only in isolated VirtualBox lab environments

## Structure
See repo folders for agents, tools, sandbox, LLM, persistence, config, utils, and UI.

---
