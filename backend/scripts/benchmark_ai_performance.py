"""Repeatable offline microbenchmark for QStock's deterministic intent router.

Run from backend/:
    python scripts/benchmark_ai_performance.py --iterations 1000 --warmup 100

This benchmark measures intent classification only. It deliberately makes no
LLM, network, or database calls. It is not an end-to-end API benchmark.
"""

from __future__ import annotations

import argparse
import json
import platform
import statistics
import time
from pathlib import Path
from typing import Iterable

from src.ai.intent import classify_intent


CASES = [
    ("show all laptops", False),
    ("show available Dell laptops", False),
    ("what can you do?", False),
    ("montre-moi tous les ordinateurs Dell", False),
    ("quels articles sont disponibles ?", False),
    ("Seulement ceux disponibles", True),
]


def percentile(values: Iterable[float], p: float) -> float:
    """Return a linearly interpolated percentile in milliseconds."""
    ordered = sorted(values)
    if not ordered:
        return 0.0
    if len(ordered) == 1:
        return float(ordered[0])
    position = (len(ordered) - 1) * p
    lower = int(position)
    upper = min(lower + 1, len(ordered) - 1)
    fraction = position - lower
    return ordered[lower] + (ordered[upper] - ordered[lower]) * fraction


def measure(question: str, has_history: bool) -> float:
    started = time.perf_counter_ns()
    classify_intent(question, has_history=has_history)
    return (time.perf_counter_ns() - started) / 1_000_000


def main() -> None:
    parser = argparse.ArgumentParser(description="Benchmark deterministic QStock intent routing.")
    parser.add_argument("--iterations", type=int, default=1000, help="Measured iterations per case.")
    parser.add_argument("--warmup", type=int, default=100, help="Unmeasured warm-up iterations per case.")
    parser.add_argument(
        "--out",
        default="reports/ai_fast_path_benchmark.json",
        help="JSON report path; use an empty string to print only.",
    )
    args = parser.parse_args()

    if args.iterations < 1:
        parser.error("--iterations must be at least 1")
    if args.warmup < 0:
        parser.error("--warmup cannot be negative")

    all_samples: list[float] = []
    per_case = []

    for question, has_history in CASES:
        for _ in range(args.warmup):
            measure(question, has_history)

        samples = [measure(question, has_history) for _ in range(args.iterations)]
        all_samples.extend(samples)
        per_case.append(
            {
                "question": question,
                "has_history": has_history,
                "samples": len(samples),
                "p50_ms": round(percentile(samples, 0.50), 4),
                "p95_ms": round(percentile(samples, 0.95), 4),
                "mean_ms": round(statistics.mean(samples), 4),
                "min_ms": round(min(samples), 4),
                "max_ms": round(max(samples), 4),
            }
        )

    report = {
        "benchmark": "deterministic_intent_routing",
        "scope": "intent classification only; no LLM, network, database, or API calls",
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "iterations_per_case": args.iterations,
        "warmup_per_case": args.warmup,
        "case_count": len(CASES),
        "sample_count": len(all_samples),
        "overall": {
            "p50_ms": round(percentile(all_samples, 0.50), 4),
            "p95_ms": round(percentile(all_samples, 0.95), 4),
            "mean_ms": round(statistics.mean(all_samples), 4),
            "min_ms": round(min(all_samples), 4),
            "max_ms": round(max(all_samples), 4),
        },
        "cases": per_case,
    }

    print(json.dumps(report, indent=2))
    if args.out:
        output = Path(args.out)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(json.dumps(report, indent=2) + "\\n", encoding="utf-8")
        print(f"Report written to {output}")


if __name__ == "__main__":
    main()
