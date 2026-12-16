# QStock AI Evaluation and Business Impact Evidence

This document separates organizational outcomes from AI model evaluation. They measure different things and must not be combined into one accuracy claim.

## Confirmed project outcomes

| Measure | Confirmed result | Meaning |
|---|---:|---|
| User adoption | 250+ users | Organizational users supported |
| Inventory scale | 10,000+ items | Items managed through QStock |
| Inventory-work time | 80% reduction | Confirmed reduction in time spent on inventory work |
| Lost items | 95% fewer | Confirmed decrease in lost items |
| NL→SQL evaluation | 90% SQL execution accuracy | Result across a 200-question test set |

The 80% and 95% values are operational outcomes. The 90% value is a technical evaluation result. Do not describe the latter as 90% answer correctness across every workflow.

## Important distinction: tracked CI suite vs. 200-question result

The repository currently contains a separate offline CI dataset at:

- backend/tests/ai_evaluation/dataset.json
- backend/src/ai/evaluation.py

The committed dataset contains **23 cases**: 17 intent-routing cases and 6 SQL-validation/security cases. It measures deterministic intent classification and whether selected SQL examples pass or fail the SQL guard. It does **not** execute generated SQL against expected result sets, and it is **not** the 200-question NL→SQL evaluation.

The reported **90% SQL execution accuracy across 200 questions** is a separate confirmed evaluation result. The 200-question dataset and its raw per-question report are not currently identified by the tracked 23-case CI harness. Do not claim that running the current CI evaluator reproduces the 90% result.

## SQL evaluation definition

**Reported result:** 90% SQL execution accuracy across a 200-question test set.

SQL execution accuracy should mean that the generated query executes and satisfies the evaluation's correctness criteria. A query that merely parses or executes without error is not necessarily semantically correct. Where expected result sets are available, compare normalized returned values with expected results, not only database execution status.

For a reproducible release report, retain:
- the exact 200-question dataset and its version/checksum;
- language/category distribution (French, English, inventory, procedural, follow-up, edge cases);
- model/provider and model version;
- prompt and query-template versions;
- database schema and fixture version;
- success criteria for each question;
- raw per-question output, generated SQL, execution status, expected result, and correctness decision;
- aggregate accuracy and error breakdown;
- commit SHA, date, environment, and exact command.

Do not publish private inventory records, prompts containing personal data, credentials, or raw customer information. Use a sanitized or synthetic holdout dataset if the original evaluation contains sensitive material.

## Business outcome methodology

The project owner has confirmed the 80% reduction in inventory-work time and 95% fewer lost items. A public case study is stronger when it includes the underlying comparison details, where available:
- baseline and post-adoption measurement periods;
- inventory tasks and user groups included;
- how work time was recorded and aggregated;
- how a lost item was defined and counted;
- whether inventory volume and reporting practices were comparable;
- source of the records and who validated the comparison.

These details strengthen the audit trail; they do not change the confirmed headline outcomes. Do not invent sample sizes, dates, formulas, or measurement instruments.

## Recommended evaluation report format

| Field | Value |
|---|---|
| Repository commit | |
| Dataset version / checksum | |
| Number of questions | 200 |
| Model / provider | |
| Prompt and template version | |
| Database fixture/schema version | |
| Execution command | |
| Correct questions | |
| Accuracy | 90% (reported result; refresh when rerun) |
| Main failure categories | |
| Raw artifact location | |
| Date / environment | |

## Portfolio wording

> QStock's bilingual natural-language inventory assistant achieved **90% SQL execution accuracy across a 200-question evaluation set**. In organizational use, the platform supported **250+ users** managing **10,000+ items**, with confirmed outcomes of **80% less time spent on inventory work** and **95% fewer lost items**.

Keep the three metrics distinct: two operational outcomes and one technical evaluation result.
