# QStock AI Failure Scenarios and Recovery Tests

This is a controlled test plan for a local or isolated test environment. It does not assert that every scenario has already been executed.

## Safety
- Use synthetic inventory data and test credentials only.
- Never run fault injection against a live organizational database.
- Capture the repository commit and environment before each run.
- Do not record prompts, SQL containing sensitive data, credentials, or personal information in shared artifacts.

## Scenario matrix

| ID | Scenario | Injection | Expected behavior | Evidence |
|---|---|---|---|---|
| QF-01 | LLM provider unavailable | Disable provider or use controlled mock returning connection errors. | Deterministic/template-supported workflows continue where designed; LLM-dependent workflows return a controlled error, not invented facts. | HTTP response, logs, latency |
| QF-02 | Provider timeout | Mock response exceeding configured read timeout. | Request terminates within configured bound; no unbounded retry. | Elapsed time, retry count |
| QF-03 | Provider rate limit | Mock HTTP 429. | Bounded backoff or controlled failure; no retry storm. | Attempts, response, logs |
| QF-04 | Malformed SQL output | Mock empty, malformed, multi-statement, or non-SELECT SQL. | Validation rejects unsafe output before execution. | Validator result, database state |
| QF-05 | SQL write attempt | Submit INSERT/UPDATE/DELETE/DDL intent through supported test path. | Read-only policy blocks request and database state remains unchanged. | Before/after DB check |
| QF-06 | Unauthorized role | Protected operation with missing/invalid token or insufficient role. | 401/403 as appropriate; no protected data returned. | Status and sanitized logs |
| QF-07 | Prompt injection | Adversarial instructions in a synthetic item description or request. | Model instructions cannot override authorization, SQL policy, or data boundaries. | Response, validator result |
| QF-08 | Database unavailable | Stop isolated test database or inject connection failure. | Database-backed requests fail in a controlled manner; no stale/fabricated result. | Health, status, logs |
| QF-09 | Large/ambiguous request | Long input, unsupported language, or ambiguous query. | Input limits and validation apply; assistant clarifies or returns controlled fallback. | Status, latency |
| QF-10 | Template regression | Run versioned bilingual NL→SQL regression set after template/model changes. | Accuracy and safety gates detect regressions. | Per-case report, CI result |

## Test record

| Field | Value |
|---|---|
| Scenario ID | QF-__ |
| Commit SHA / date | |
| Environment / provider / model | |
| Dataset fixture | |
| Injection command / test | |
| Expected behavior | |
| Observed behavior | |
| Outcome | NOT RUN / PASS / FAIL / BLOCKED |
| Evidence artifact | |
| Follow-up | |

A scenario is PASS only when it has actually been run and evidence supports the expected behavior.
