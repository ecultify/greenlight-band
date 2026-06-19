# GreenLight (agents + bridge)

Audit-native compliance clearance desk for regulated financial advertising.
Multi-agent system for the Band of Agents hackathon.

## Architecture
Four coordinating agents run in a Band room:
- Case Desk (planner): opens the case, classifies the product, recruits specialists at runtime
- Claims Analyst: extracts every discrete claim from the creative
- Compliance Reviewer: rules RBI-FPC and ASCI-FIN
- SEBI-AD Specialist: adjudicates securities-advertising rules, recruited only when investment claims appear

The agents run on the Claude Agent SDK. The SEBI-AD ruling is produced by Anthropic Opus 4.8 served through the AI/ML API (api.aimlapi.com) on a LangGraph adapter, invoked by the bridge. This is a genuine cross-framework system: Claude SDK agents coordinate, an AI/ML-served model adjudicates the highest-stakes layer.

## Files
- agent.py: the four Band agents (run: uv run python agent.py <planner|executor|reviewer|sebi>)
- bridge.py: reads the Band room, builds an auditable case record, calls AI/ML API for the SEBI ruling, posts to the dashboard
- rulebooks/: RBI-FPC, ASCI-FIN, SEBI-AD rule definitions

## Dashboard
The companion dashboard renders each case as a downloadable, regulator-ready clearance record with a human sign-off control.

Secrets (.env, agent_config.yaml) are excluded from this repo.
