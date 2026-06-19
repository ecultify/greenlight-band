#!/usr/bin/env bash
cd "$(dirname "$0")"
for role in planner executor reviewer sebi; do
  uv run python agent.py "$role" > "agent-$role.log" 2>&1 &
  echo "started $role (pid $!)"
done
echo "stop all with: pkill -f agent.py"
