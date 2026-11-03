# QStock — SQL Accuracy and Business Impact Evidence

**Repository:** https://github.com/Kaido3016/QStock-Enterprise-Inventory-Intelligence-Platform  
**Purpose:** Document the basis, interpretation, and verification requirements for QStock's reported AI and operational metrics.

## Executive summary

QStock's project records report the following results:

| Metric | Reported result | Evidence type |
|---|---:|---|
| Natural-language-to-SQL execution accuracy | 90% across 200 test questions | Historical benchmark claim; requires the matching frozen run artifacts to independently reproduce |
| Time spent on inventory work | 80% reduction | Reported organizational outcome; requires baseline and post-deployment measurement records for independent audit |
| Lost inventory items | 95% reduction | Reported organizational outcome; requires comparable before/after inventory records for independent audit |
| Users supported | 250+ | Organizational deployment/adoption claim |
| Inventory items managed | 10,000+ | Platform scale claim |

These metrics describe different things. The SQL benchmark is a software evaluation; the time and lost-item figures are operational outcomes. Neither should be presented as proof of the other.

## 1. SQL execution accuracy

### Reported result

The project has reported **90% SQL execution accuracy across 200 test questions** for a particular evaluation run.

### What the metric should mean

For a defensible benchmark, define a question as successful only when the system's generated query safely executes and returns the expected result under the benchmark's declared scoring rules. The report must explicitly state whether it scores:

- successful SQL execution only;
- successful execution plus correct result rows; or
- exact SQL/result matching versus semantic equivalence.

These are not interchangeable measures. In particular, SQL that executes successfully can still answer the user's question incorrectly.

### Calculation

Use the exact frozen benchmark run to calculate:

`SQL execution accuracy = (questions passing the declared execution criteria / questions evaluated) \times 100%`

For 200 questions, a 90% result corresponds to 180 passing questions out of 200 **only if all 200 questions were scored once using the same binary pass/fail rule**. The numerator must be taken from the actual raw results, not inferred from a rounded percentage.

### Reproduction checklist

To substantiate the 90% claim, retain and publish:

1. The exact 200-question dataset and its version or SHA-256 hash.
2. The evaluation command and environment/dependency versions.
3. The model/provider and configuration used, with secrets excluded.
4. Per-question outcomes, including failures and error categories.
5. The scoring implementation and the exact definition of a pass.
6. The raw JSON/CSV result, generated summary report, run timestamp, and commit SHA.
7. A clean rerun showing that the report can be regenerated from the frozen inputs.

Do not substitute a later holdout or development-set result for the historical 200-question result. Fresh holdout scores answer a different question and must be reported separately. A dataset whose expected answers were authored by the project developer should be labelled as such; it is not an independently human-reviewed benchmark unless such review actually occurred.

**Evidence status:** This document records the reported 90% result; it does not itself reproduce or independently certify that result. Attach the matching benchmark artifacts before describing it as independently reproducible.

## 2. Inventory-work time reduction

### Reported result

QStock's organizational outcome is reported as **80% less time spent on inventory work**.

### Calculation required for audit

Use comparable measurements from before and after deployment:

`Time reduction (%) = (baseline time - post-deployment time) / baseline time × 100`

Define the included tasks, measurement period, number of users or transactions, and whether the measure is average or total time. Keep the raw observations and calculation sheet. For example, an 80% reduction means the measured post-deployment time is 20% of the comparable baseline time; it does not mean an 80% increase in productivity under every possible definition.

**Evidence status:** Reported organizational outcome. A reviewer should be able to inspect dated baseline and post-deployment records, task definitions, sample sizes, and calculation methodology. Do not publish confidential employee or organizational data; use appropriately aggregated or redacted evidence.

## 3. Reduction in lost inventory items

### Reported result

QStock's organizational outcome is reported as **95% fewer lost items**.

### Calculation required for audit

`Lost-item reduction (%) = (baseline lost-item count - post-deployment lost-item count) / baseline lost-item count × 100`

Use equivalent time windows and comparable inventory scope before and after deployment. Document what qualifies as a “lost item,” how duplicate records are handled, and whether inventory volume or reporting practices changed. Include the underlying aggregate counts and dates so a reviewer can recalculate the percentage. If the baseline count is zero, this percentage calculation is not defined.

**Evidence status:** Reported organizational outcome. The percentage should be described as independently verified only if the underlying records and calculation have actually been reviewed.

## 4. How to present these metrics responsibly

Recommended resume wording, subject to retaining the evidence described above:

> Built and evaluated QStock's natural-language-to-SQL inventory assistant; project records report 90% SQL execution accuracy on a 200-question benchmark. The platform supports 250+ users and 10,000+ inventory items, with reported organizational outcomes of 80% less inventory-work time and 95% fewer lost items.

Short GitHub summary:

> Reported benchmark: 90% SQL execution accuracy on 200 test questions. Reported organizational outcomes: 80% less time spent on inventory work and 95% fewer lost items. See the evidence and measurement notes in this document.

Avoid describing business outcomes as causal effects proven by the benchmark. Avoid calling a metric independently audited, independently validated, or reproducible until the relevant evidence has been reviewed or the benchmark has been rerun from frozen artifacts.

## 5. Evidence package to add

Recommended files:

- `evaluation/datasets/phase2_nl_sql.json` — frozen benchmark input, if this is the exact dataset used for the 200-question result.
- `evaluation/results/phase2_benchmark.json` — raw per-question results and run metadata.
- `evaluation/reports/phase2_report.md` — generated summary, scoring definitions, and limitations.
- `docs/evidence/business-impact-methodology.md` — redacted measurement method and before/after aggregate counts.
- `evaluation/README.md` — exact commands to reproduce the benchmark.

Only add artifacts that actually exist and correspond to the reported run. Do not generate synthetic results and present them as historical evidence. Keep credentials, personal information, and confidential organizational records out of public commits.
