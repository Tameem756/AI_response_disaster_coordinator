# SENTINEL — AI Disaster Response Coordinator
CA4 · CSB312 · Generative AI Foundations

## Start locally or in Nimbus VS Code
1. Extract ZIP and open the DisasterResponse folder.
2. `python -m venv .venv` then activate (`.venv\Scripts\activate` on Windows, `source .venv/bin/activate` on Linux).
3. `pip install -r requirements.txt`
4. `python app.py` — open port 8000 in Nimbus or http://localhost:8000 locally.
5. Default demo token: `demo-operator`. Click Analyze incident, inspect result and audit, then Approve.
6. `python -m unittest discover -s tests -v` runs isolated demo evaluations.

## Live AI
Copy `.env.example` to `.env`, set `AI_MODE=live`, set a strong `OPERATOR_TOKEN`, and supply keys for Groq, OpenAI and Gemini. Model IDs are configurable. Confirm current provider model availability, JSON support and prices before use. Demo mode does not call LLMs; it uses a labeled-field parser and simulated failures. Live mode requires actual credentials and successful provider tests. Never commit `.env`.

## Nimbus deployment
Upload project files into an approved Nimbus workspace, install dependencies, configure environment secrets and persistent DATABASE_PATH, then use `gunicorn --workers 1 --threads 4 --bind 0.0.0.0:8000 app:app` (or the platform-assigned port). Publish/forward the frontend port using your Nimbus deployment interface; verify the generated URL, login, live AI calls, database persistence and all evaluation cases. Exact Nimbus deployment controls depend on your account; deployment and title approval are not included. Single worker is required for in-process budget locking. Do not expose demo mode publicly. Use HTTPS and a strong token. This is an academic prototype, not an emergency dispatch service.

## Files
- app.py: Flask API, providers, Pydantic schema, orchestration, SQLite, policy and audit
- static/index.html: responsive dashboard, vanilla HTML/CSS/JS, illustrative SVG terrain
- tests/test_app.py: automated simulated evaluation suite
- docs/REPORT.md: report draft and architecture, viva and evaluation instructions
- docs/test-results.txt: actual local test attempt (blocked by missing dependency)

## Limitations
The map is illustrative, not live GPS, satellite or drone data. No real dispatch or external emergency service integration. Demo tests do not verify real provider behavior. Cost figures are configurable code estimates, not billing guarantees; failed requests conservatively charge reservation estimates, and actual provider usage may differ. Long reports are split with overlap; boundary ambiguities can require clarification. Prompt-injection pattern checks and evidence matching are limited defenses, not complete security guarantees. Shared operator token and SQLite suit a small classroom deployment only. No screenshots, measured live model comparison or deployment URL are fabricated.
