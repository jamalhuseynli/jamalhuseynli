# Payments | One checkout, two denominators

**Decision for the payments team** · Investigate app timeouts first. Keep the web flow under observation. A blanket increase in retries could inflate traffic and introduce duplicate charges if authorization status is unknown.

## Weekly management brief

| KPI | Week 1 | Week 2 | Change |
|---|---:|---:|---:|
| Unique payments | 6,000 | 6,000 | 0 |
| Attempts | 6,091 | 6,347 | +256 |
| Approved attempts / all attempts | 92.68% | 86.56% | −6.12 pp |
| Completed payments / unique payments | 94.08% | 91.57% | −2.52 pp |
| Payments recovered on retry | 70 | 287 | +217 |
| Completed payments | 5,645 | 5,494 | −151 |

Changes use raw counts before rounding. App completions fell by 169 while web gained 18. On the app, unresolved first-attempt timeouts rose from 37 to 197, accounting for 160 of the 169 additional incomplete payments. The remaining nine were declines.

**Example** · A timeout followed by an approval counts as one success across two attempts (50%) and one completed payment out of one (100%). Payment IDs do not identify people.

## Process map

```mermaid
flowchart TD
 A[First authorization] --> B{Outcome}
 B -->|Approved| C[Completed once]
 B -->|Declined| D[Incomplete]
 B -->|Timeout| E{Retry recorded?}
 E -->|No| D
 E -->|Yes| F{Second outcome}
 F -->|Approved| C
 F -->|Timeout| D
```

## Next investigation
Request timestamps, gateway response codes and app versions. Check whether timeouts cluster around a release. Reconcile unknown outcomes with the processor before any retry. Track completion per payment alongside retries per payment and duplicate approvals.

## Reproduce
Run `python run.py` with Python 3.10+ in this directory. The script creates [attempts.csv](attempts.csv), runs [analysis.sql](analysis.sql) in SQLite, checks unique attempt keys, sequence continuity, consistent order attributes, single approvals and amount reconciliation, then exports [metrics.csv](metrics.csv). In Excel, filter metrics to All or to individual channels to avoid double counting.

**Definitions** · Each row is one authorization attempt. Amounts use integer qəpik (100 per AZN). A payment is complete if any attempt is approved. Approved volume counts the amount once. Timeouts count first attempts only. Recovered means approved on retry. Each payment stays in its original week.

**Limits** · Fictional data, seed 555. The generator deliberately raises app timeout probability in week 2. At most one retry is allowed. Real timeout outcomes can be ambiguous. No settlement, customer retention or actual bank performance can be inferred.
