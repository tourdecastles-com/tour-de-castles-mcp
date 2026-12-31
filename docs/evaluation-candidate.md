# Skill 1.2.5 / Plugin 1.0.6 - static candidate

2026-12-31. No model calls, no production requests. Same evaluator 1.5.0 and fixed W6–W12 dataset as the baseline. The original source is Skill 1.2.4 / Plugin 1.0.5. Comparison using actual local static reports:

| Measure | Baseline | Candidate |
|---|---:|---:|
| Core instructions, bytes | 25,908 | 7,951 |
| Static quality | 89.8 (B) | 100 (A) |
| Standalone required Tier 1 | 9/10 | 10/10 |
| Standalone harness profiles load | 6/7 | 7/7 |
| Codex plugin truncation | observed in profile | no truncation reported |
| Full plugin Tier 1 | FAIL / incomplete | FAIL |
| PII and license checks | FAIL | PASS |
| Standalone high credential findings | 2 | 0 |

The full package retains its valid portable transport; scanner incorrectly expects a native value. Whole-repository static scanner also reports aggregate risk 74/100 in the pre-final rerun despite no individual high security finding: many medium pattern matches in docs and evaluation/test code. Review remains necessary; no change to scanner thresholds or ignored findings. Standalone loading does not fix native plugin availability for Pi/OpenCode; see [compatibility](compatibility.md). No user or data-protection policy changed. Scope and original MIT grant remain limited. The README cover is linked to its unchanged version at the previous source commit, not bundled as a scan-excluded binary.

W13 was read from the benchmark sheet; no completed first answers were present in the inspected rows. No organic lift or live Skill Lift can be reported. Live evaluations deferred at owner request; no model budget or runner is needed for current free checks. No external publication of comparative effectiveness until controlled live tests and review. Static results are not travel accuracy or certification.
