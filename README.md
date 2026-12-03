# SENTINEL — AI Disaster Response Coordinator
Academic prototype. No real emergency dispatch or independent disaster confirmation.

## Safe migration (Windows PowerShell)
1. Stop the old server. Extract this ZIP to a NEW folder. Do not delete the old project.
2. Open the extracted SENTINEL_Upgrade directory in VS Code.
3. Create a virtual environment (`python -m venv venv`), then `.\venv\Scripts\activate`.
4. Install dependencies: `python -m pip install -r requirements.txt`.
5. Copy `.env.example` to `.env` (`Copy-Item .env.example .env`). Start with demo mode and a separate `demo.db`.
6. Run `python -m unittest discover -s tests -v`. These tests use temporary databases and demo mode.
7. Run `python -m flask --app backend.app run --port 8001`. Open http://127.0.0.1:8001/ and enter `demo-operator`, then Connect.
8. For live mode, stop the server. Copy your old `.env` (from old root or old backend folder) to the new project root, privately. Set `AI_MODE=live`, `DATABASE_PATH=disaster.db`, and a strong `OPERATOR_TOKEN`. Copy old `disaster.db` into new root while old server is stopped. Add `ANTHROPIC_API_KEY` and `ANTHROPIC_MODEL` if you have access. Preserve other model settings. Restart. Check saved incidents and coordinates before deleting any old files.
9. Use a new unique incident for live testing. Comparison spends budget. Missing credentials are reported, not replaced with fake results.

## Nimbus
Run from the extracted project root after installing requirements. Set secrets privately as environment variables or in an ignored .env file. Use `python -m flask --app backend.app run --host 0.0.0.0 --port 5000` for the academic workspace preview or `gunicorn --bind 0.0.0.0:5000 --workers 1 --threads 4 --timeout 300 backend.app:app` on Linux. Expose the configured port using Nimbus's own UI. Relative API and static paths are used for proxy hosting; open the preview with a trailing slash. Verify the public URL, credential access and persistent storage on Nimbus. No Nimbus deployment was performed by the package author.
Keep one worker because in-process budget locking and cache do not coordinate across processes. SQLite must be on persistent writable storage. Do not use the demo token on a public deployment.

## Files
- backend/app.py: Flask API, gateway, validation, orchestration, SQLite, Geoapify, audit
- frontend/index.html, style.css, script.js: green dashboard, map, AI engineering console
- tests/test_app.py: evaluation and extra integration tests
- docs/REPORT.md: implementation/evaluation notes

## Limitations
- Four model adapters, not four verified live calls. Claude requires an Anthropic API key and possibly credits. Model availability and actual billing depend on your account; configured costs are estimates. The demo uses deterministic simulation rather than live AI.
- Token estimation uses a common tokenizer (byte fallback), not exact tokenization for every provider. Long inputs are chunked with overlap.
- Workflow logs are returned after completion, not streamed; sensitive report text appears in authorized audit details. Use fictional inputs for public academic demo.
- Project-level budget and cache control are implemented. Separate user accounts, per-user budgets and resumable server-side clarification drafts are not implemented. Missing details can be corrected and resubmitted.
- Manual confirmation does not prove that a disaster occurred or that coordinates are exact. No dispatch.
- Existing incidents schema preserved; settings table added automatically. Older audit records may not include detailed metrics.
- Public map tiles require internet. API keys are not shipped.
- The package is reconstructed from earlier shared source, not a verified copy of the latest local project. UI is preserved from the recovered map-first design, but identical pixel layout is not guaranteed.
