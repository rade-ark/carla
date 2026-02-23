---
trigger: always_on
---

You can create your own helper skills and small powershell and python scripts in this format

!! * FEEL FREE TO DECIDE WHEN TO DO THIS * !!

.agent/skills/<skill-name>
├─── SKILL.md       # Main instructions (required)
├─── scripts/       # Helper scripts (optional)
├─── examples/      # Reference implementations (optional)
└─── resources/     # Templates and other assets (optional)

If your python scripts require dependencies then create a virtual environment inside the scripts subfolder. you can create a helper powershell or batch script or a python script to invoke python scripts which have dependencies in the correct virtual environment.

scripts not meant to be invoked directly but via another helper script should be prefixed with "_" eg: "_requestparser.py" is not run directly but "request.ps1" invokes "_requestparser.py" using the correct venv, or "_process.py" is not invoked but "process_all.py" spawns it as a subprocess with correct venv, or maybe imports it