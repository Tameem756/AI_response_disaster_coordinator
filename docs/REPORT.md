# SENTINEL engineering notes
Workflow: report → validation/security scan → approximate token estimation and overlapping chunks → automatic or preferred model routing → trusted system and untrusted user prompt → JSON extraction → strict Pydantic validation → independent cross-provider comparison → evidence checks → business policy → authorized pending SQLite insert → audit → dashboard.
Approval is a separate authenticated update; affected >100 or critical severity escalates. Duplicate fingerprint unique constraint.
Four configured models: Groq GPT-OSS 120B, Groq GPT-OSS 20B, Gemini Flash-Lite, Claude Haiku 4.5. Model comparison uses the same report and prompt, records latency, tokens, cost, schema tries, errors and outputs, and does not create incidents.
Database: incidents and audit tables retained; settings stores project budget. Coordinates stored inside incident JSON and audited.
Test evidence: run tests locally; no pre-generated pass claims. Capture exact input, expected/actual output, audit trace, screenshot and PASS/FAIL for each CA4 task. Add actual Nimbus URL and live four-model results.
See README for setup and limitations. Pricing references: https://console.groq.com/docs/models ; https://ai.google.dev/gemini-api/docs/pricing ; https://platform.claude.com/docs/en/about-claude/pricing .
