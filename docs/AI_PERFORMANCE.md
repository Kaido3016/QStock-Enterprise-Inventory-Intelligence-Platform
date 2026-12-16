# QStock AI Performance & Cost

This document distinguishes the existing offline microbenchmark from live end-to-end performance measurements.

## Existing deterministic fast paths

- SQL templates bypass the LLM for known query shapes.
- Simple aggregate/list responses can bypass answer-generation LLM calls.
- Ollama uses an explicit read timeout and HTTP connection pooling.
- Ollama keeps the model alive for 30 minutes between requests.
- Qwen thinking is disabled for deterministic SQL/answer workloads.
- SQL and answer context/token budgets are configurable.

## Metrics collector

backend/src/ai/performance.py provides a bounded, thread-safe, process-local collector for aggregate:
- request count;
- total latency p50/p95;
- LLM call count;
- input/output token totals;
- estimated cost;
- deterministic-answer rate;
- SQL-template hit rate.

The collector is in memory and resets when the process restarts. It is not, by itself, a durable monitoring or production telemetry backend. It must never receive prompts, SQL, user IDs, emails, or other PII.

## Offline microbenchmark

Run from backend/:

~~~bash
python scripts/benchmark_ai_performance.py --iterations 1000 --warmup 100
~~~

The script runs six fixed English/French intent examples, including a follow-up with history and measures intent-classification latency. It makes no network, LLM, or database calls. It is useful as a deterministic fast-path regression check, but it is **not** an end-to-end benchmark and does not measure live provider latency, database latency, answer quality, concurrency, or production throughput.

Record the commit SHA, Python version, OS, hardware, and raw output when comparing runs. The default run collects 6,000 measured samples after 600 warm-up calls. This remains a microbenchmark of one local function, not a service-level percentile.

## Live end-to-end benchmark still required

For a representative isolated deployment, collect at least 100 requests per workload class and report:

| Metric | Suggested target / reporting rule |
|---|---|
| p50 and p95 total latency | Report measured values separately for deterministic and LLM-backed requests |
| LLM calls per request | Report by request category |
| Input/output tokens | Report provider-reported counts where available |
| Estimated cost | State provider, model, pricing date, and calculation |
| Template hit rate | Report for the measured workload mix |
| Error / timeout rate | Report counts and denominator |
| Concurrency | Record virtual users, arrival rate, and duration |
| Database latency | Measure separately from model latency |

The earlier p50/p95 thresholds of 2 s and 5 s are **proposed targets**, not measured results or validated SLOs. Do not present them as achieved performance.

LLM-backed latency depends on provider, model, hardware, network, prompt size, and concurrency. It must be measured in the actual target environment. Do not infer it from the five-case offline microbenchmark.

## Cost accounting

For providers that expose token usage, populate AIRequestMetric.input_tokens and output_tokens, then calculate cost using the provider/model price table applicable to the measurement date. Never hard-code a stale price into application correctness logic.

## Performance regression rule

For the same workload, compare p50/p95 latency, LLM calls, token consumption, and error rate. Document model/configuration changes and do not merge a material regression without an explicit reason.
