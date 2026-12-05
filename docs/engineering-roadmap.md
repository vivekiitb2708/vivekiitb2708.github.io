# Engineering roadmap — December 5, 2026

This is a work plan, not a claim that the listed features have shipped. The December 4 verification report remains the baseline for the published portfolio.

## First review branches

- [ChemLab: quantity-aware scoring](https://github.com/vivekiitb2708/chemistry-stem-reasoning-benchmark/pull/1)
- [TraceLab: provenance-aware trace comparison](https://github.com/vivekiitb2708/agent-function-calling-benchmark/pull/1)
- [PreferenceLab: chance-corrected agreement](https://github.com/vivekiitb2708/human-preference-evaluation-studio/pull/1)

These are AI-assisted draft changes pending CI and maintainer review. No live model or independent human results are claimed.

## Project acceptance gates

| Project | Next milestone | Evidence required |
| --- | --- | --- |
| ChemLab | Reviewed multi-step questions and actual model comparison | Worked solutions, raw responses, model IDs and dates |
| TraceLab | Multi-step/parallel tool execution and recovery | Replayable trace logs, negative cases, explicit schema tests |
| PreferenceLab | Blind assignments and adjudication | Consented annotations, independent reviewer protocol, agreement report |
| CodeLab | Expanded diagnostics and isolation design | Regression tests, resource limits, explicit trusted-code boundary |
| FactLab | Public evidence corpus | Source dates, citations, independently reviewed claim labels |
| RiskSignal | Licensed public data and model comparison | Dataset license, leakage checks, validation protocol |
| AlgoScope | New algorithms and property tests | Brute-force oracle comparisons and complexity notes |
| Kinetix | Coupled reversible reactions | Conservation and convergence checks against reference solutions |
| DataLens | Schema-driven data quality | Public data provenance, malformed-input tests, reproducible pipeline |
| SaaS Retention | NRR and cohort economics | Hand-calculated fixtures, SQL reconciliation |
| RetailIQ | RFM and seasonal analysis | Explicit observation window and repeatable queries |
| EvalPulse | Independent extension or learning-only positioning | Original license and attribution preserved; no redundant claims |
| Profile README | Evidence-led featured work | Links to verified revisions and precise descriptions |
| Central portfolio | Case-specific interfaces and updated evidence | Browser verification, accessibility checks, actual experiment results |

## Shared infrastructure and originality

DataLens, RetailIQ, Kinetix and EvalPulse currently share identical frontend common.js and style.css blobs. Intentional shared infrastructure is acceptable; distinguish each interface by its workflow rather than superficial renaming. Preserve third-party attribution, do not rewrite history and do not claim independent personal implementation until verified.

Before publishing any new metrics: run tests, resolve failures, record source revisions, review provenance and validate the deployed demo. Personal ownership exercises must be performed by the maintainer, not generated as completed work.

## Implementation review index

These draft pull requests contain initial functional extensions and regression tests; full acceptance gates remain pending.

- [chemistry-stem-reasoning-benchmark: draft review](https://github.com/vivekiitb2708/chemistry-stem-reasoning-benchmark/pull/1)
- [agent-function-calling-benchmark: draft review](https://github.com/vivekiitb2708/agent-function-calling-benchmark/pull/1)
- [human-preference-evaluation-studio: draft review](https://github.com/vivekiitb2708/human-preference-evaluation-studio/pull/1)
- [coding-agent-evaluation-lab: draft review](https://github.com/vivekiitb2708/coding-agent-evaluation-lab/pull/1)
- [llm-factuality-auditor: draft review](https://github.com/vivekiitb2708/llm-factuality-auditor/pull/1)
- [financial-fraud-detection: draft review](https://github.com/vivekiitb2708/financial-fraud-detection/pull/1)
- [algorithmic-reasoning-lab: draft review](https://github.com/vivekiitb2708/algorithmic-reasoning-lab/pull/1)
- [computational-science-lab: draft review](https://github.com/vivekiitb2708/computational-science-lab/pull/1)
- [python-data-analysis-lab: draft review](https://github.com/vivekiitb2708/python-data-analysis-lab/pull/1)
- [saas-retention-lab: draft review](https://github.com/vivekiitb2708/saas-retention-lab/pull/1)
- [retail-customer-analytics: draft review](https://github.com/vivekiitb2708/retail-customer-analytics/pull/1)
- [llm-evaluation-lab-v2: draft review](https://github.com/vivekiitb2708/llm-evaluation-lab-v2/pull/1)
