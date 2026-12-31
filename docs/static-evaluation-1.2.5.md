# TdC Skill 1.2.5: static evaluation note

Date: 2026-12-31. Scope: free, offline analysis of the compact candidate and its repository with NVIDIA SkillEvaluator 1.5.0 and SkillSpector 2.14.0. No model or production tool requests were made.

| Measurement | 1.2.4 | 1.2.5 |
| --- | ---: | ---: |
| Main instruction file, UTF-8 bytes | 25,908 | 7,951 |
| Static quality score | 89.8 | 100 |
| Standalone target checks | see baseline report | 10/10 |
| Standalone loader profiles | see baseline report | 7/7 |

The new core fits the observed 8,000-byte Codex Agent Plugins budget. That is a static delivery check, not evidence that a consumer assistant activated or followed it. The bundled plugin has only partial harness coverage; OpenClaw is degraded and OpenCode and Pi have other native package formats. Use the standalone Skill where a host supports it.

## Raw repository findings

The initial raw full repository result failed two validators: the mixed portable/native remote declaration and a 74/100 aggregate scanner score. The root was then made a single portable installation format, with the Cursor manifest and remote generated from the same canonical metadata. Tests use normal imports, the documentation points to the complete Skill directory, and validation uses a shared canonical source path. The reworked root passed all 18 applicable checks in the unmodified evaluator, with zero failed or incomplete checks and zero High or Critical findings. Historical failed results remain available as Actions artifacts.

The separate reviewed gate compares every finding of the failed validators to the audit record in `evals/static-review.json`, using the exact message, location, severity, rule and reviewed source digest. It rejects a changed source, new finding, incomplete scan, changed validator set, unexpected evaluator version or unreviewed serious finding. The audit is an engineering review, not certification or a claim that duplicate discovery cannot occur in a live host. The portable transport is defined by the [Agent Plugins specification](https://agent-plugin.org/en/plugin-authors/mcp-servers). No scanner threshold or policy is changed.

To reproduce, install the pinned dependencies and follow the [evaluation runbook](evaluation.md), then run the static entrypoint in a new output directory outside the checkout. The raw exit status and reviewed gate status are intentionally separate:

```sh
python scripts/evaluate.py static --out ../tdc-static
python scripts/review_static.py --out ../tdc-static
```

The latter is diagnostic only. The release gate requires the original native full-package Tier 1 PASS, even when the reviewed findings match. No publication while the native result is FAIL. The initial evaluation is described in the [baseline](evaluation-baseline.md).

## Behavior is not measured

The 22-case lab is ready: 19 relevant cases, three negative controls, identical fixture exposure in the two Skill arms, two repeats, 88 agent trials per host (44 pairs), 176 trials for one version across the two hosts. Comparing two full versions with independent matched runs needs 352 trials, excluding smoke/setup/judging. There are no Tier 3 observations yet. Do not infer activation, MCP invocation, task quality, qualified recommendations, safety rates or lift from static scores. W13 consumer-client tests remain a separate cohort and must retain the actual first answers, client state and observed call evidence.

Do not publish an effectiveness claim until the paired model experiment has been completed and reviewed. See the runbook for isolated execution, provider-side budget caps, scoring and aggregate export.

## Host-specific package experiment

On the same canonical source, a complete portable Agent Plugins installation package and a complete Cursor-native installation package each passed native Tier 1 (17 of 17 applicable checks, 3 not applicable, zero failures or incomplete checks, no High or Critical findings). Each contains the same Skill and nine references and the appropriate unchanged authorized remote configuration. The portable package contains only the portable manifest; the Cursor package contains only the native manifest and its assets. Archive inventory and SHA-256 make the actual distribution verifiable.

Build with `python scripts/build_dist.py --out ../tdc-distributions`; CI runs the native scanner on both exact package directories and retains their ZIPs and raw reports. The current portable root is scanned in full as a separate required check; every distribution must also pass its own native check. Cursor uses the complete generated ZIP or local generated directory, not the portable root. Actual installation, OAuth and tool invocation remain runtime checks; static PASS is not a claim of host acceptance.
