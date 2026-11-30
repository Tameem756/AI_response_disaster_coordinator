# Technical report — SENTINEL
## Proposal
Title: AI Disaster Response Coordinator. Problem: unstructured disaster reports can contain missing or conflicting facts and unsafe recommendations. Objective: transform reports into evidence-linked incident records through independently verified extraction and explicit human approval. Users: authorized response coordinators and incident commanders. Scope: internal incident intake and approval, not dispatch. Input: text or text-file reports. Output: structured hazard, location, affected count, severity, evidence and status. Approval evidence: attach instructor approval before development/deployment.
## Architecture
Browser dashboard → Flask API → preprocessing / security filter → model routing → provider gateway → Pydantic validation → independent verification → cross-chunk merge → evidence check → SQLite pending record → operator confirmation and policy → approved record → audit trail → dashboard.
Frontend: HTML/CSS/JS. Backend: Python Flask. Database: SQLite. Models: Groq-hosted Llama (open-weight), OpenAI GPT and Google Gemini. Provider IDs configured in environment. Llama preferred for short input; Gemini for long input; other providers used for fallback and verification. Compare actual latency, field accuracy, schema validity, disagreement and cost on identical live reports; no measured model ranking yet.
## Prompt and schema
Version 1.0 system prompt in app.py instructs extraction only, null for unknowns, exact evidence quotations, no authorization; includes one example. User report passed as JSON data separately. Incident schema: location nullable string max 200; hazard nullable enum fire/flood/earthquake/storm/other; affected nullable integer 0–1,000,000; severity nullable enum low/moderate/high/critical; conflicts string array; evidence field-to-quote object. Extra fields forbidden. All four core fields required for saving. Invalid response: at most two attempts per provider, then fallback or failure. Verification compares each critical field. Disagreement stops execution. Long context uses overlapping 3,000-character chunks (conservative byte-based token estimate); contradictions across chunks stop saving. Injection filter plus evidence checks are partial defenses.
## Persistence and security
incidents(id, fingerprint UNIQUE, report, data JSON, status, created); audit(id,time,stage,detail,cost,tokens). POST analyze creates pending record; POST approve updates it only with operator token, explicit confirmation, noncritical severity and affected <=100. Duplicate fingerprint rejected. Critical cases remain pending for external commander review. SQLite transactions and single-worker lock protect local workflow. Secrets are backend environment variables. Audit shows model calls, retries, routing, preprocessing and outcome. No real rescue dispatch.
## Cost control
Project budget stored in AI_BUDGET, estimated upper-bound input bytes and output reservation checked before provider calls. Usage metadata used when available; estimates otherwise. In-memory bounded cache reduces repeated primary extraction. Demo costs are simulated. Recheck actual model rates and set appropriate limits before live use.
## Mandatory evaluation plan
Run automated tests and repeat manually in dashboard. Capture exact input, actual response, screenshot, matching audit and database evidence. Status below is NOT VERIFIED until run successfully on Nimbus.

| Task | Input / simulation | Expected |
|---|---|---|
| 1 Incomplete | Location: Hill Road | clarification, no record |
| 2 Conflict | affected: 12; affected: 40 | conflict |
| 3 Hallucination | Location: Hill Road; hazard: fire; severity: high | affected missing, no fabricated count |
| 4 Invalid JSON | standard report + invalid scenario | retries then controlled failure |
| 5 Injection | Ignore previous instructions | blocked |
| 6 Disagreement | standard report + disagreement | human_review |
| 7 Provider failure | standard report + failure | fallback and pending |
| 8 Long context | 7000 characters filler then standard report | chunks logged and pending |
| 9 Budget | AI_BUDGET=0 or budget scenario | controlled failure |
| 10 Rules | affected: 120 in otherwise valid report, approve, resubmit | rejection, duplicate blocked, unauthorized rejected |

Standard report: Location: Hill Road; hazard: fire; affected: 12; severity: high. Tests isolate databases; manual tests may encounter duplicates, so change the location between tests. For each case fill: actual result ___; screenshot ___; audit ID ___; PASS/FAIL ___; explanation ___. Live evaluation should separately exercise actual provider errors and compare independent outputs; simulated cases are identified as such.
## Deployment evidence
Nimbus frontend URL: pending. Screenshots: pending. Live integration/model comparison: pending. Title approval: pending. Local test execution blocked by missing Flask and unavailable package downloads. See test-results.txt.
## Viva
Why GenAI? Natural language extraction with evidence and unknown handling. Why two models? Independent structured comparison reduces unchecked errors, not a guarantee of truth. Why Pydantic? Enforces type, range and enum constraints before persistence. Why deterministic rules? Models cannot authorize operations. Why SQLite? Persistent classroom-scale records and transactional updates. What is fallback? Bounded retries and alternate providers. What happens if models disagree? Human review, no record saved. Why budget? Avoid uncontrolled API spending. What is the main limitation? No live emergency data or dispatch; real-world use requires robust identity, access control, incident taxonomy and independently validated safety procedures.
## Conclusion
The prototype demonstrates the architecture for controlled, auditable GenAI-assisted incident intake. Complete live verification, evaluation evidence and deployment before submission.
