$here = $PSScriptRoot
Start-Process powershell -ArgumentList "-NoExit","-Command","cd '$here'; uv run python agent.py planner"
Start-Process powershell -ArgumentList "-NoExit","-Command","cd '$here'; uv run python agent.py executor"
Start-Process powershell -ArgumentList "-NoExit","-Command","cd '$here'; uv run python agent.py reviewer"
