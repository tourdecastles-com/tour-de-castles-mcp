# TdC evaluation baseline — 2026-12-31

Initial static assessment, source commit `365f6bea701bf8528b4a9292b1330cae86f26a40` (Agent Skill 1.2.4, Agent Plugin 1.0.5). Evaluator 1.5.0, Python 3.12, SkillSpector 2.14.0, Bandit 1.9.4, Gitleaks 8.30.0. Local reports are not publication/registry certification.

| Check | Result |
|---|---|
| Quality-check (Skill) | 89.8/100, B; static threshold 70 reached |
| Correctness / Discoverability / Reliability / Efficiency | 95 / 90 / 85 / 85 (static rubric, not observed agent behavior) |
| Full Tier 1 (Skill) | FAIL: 9/10 applicable checks passed, security findings |
| Full Tier 1 (production plugin package) | FAIL / scanner coverage incomplete; see findings below |
| Standalone harness check | 6 of 7 profiles load; OpenClaw read budget issue |
| Plugin harness check | Codex truncation; OpenCode and Pi manifest packaging unsupported by tested profiles |
| Strict dataset validation | PASS: 22 cases, 19 positive and 3 negative, 22/22 outcome and behavior descriptions |
| Synthetic bundle schema check | PASS, 3/3 |
| Local unit and MCP protocol integration | PASS, 8/8 |
| Repository distribution validator | PASS |
| Tier 2 semantic overlap | NOT RUN (not needed for initial static baseline; model/embeddings provider not configured) |
| Tier 3 live lift, comparative version efficacy | NOT RUN — model credential, Docker and verified network isolation not available |
| Organic ChatGPT/Gemini/Grok/Perplexity | NOT MEASURED by NVIDIA runner |

## Priority findings for next Skill revision

1. **P0: Codex plugin delivery.** Profile reports 25,908-byte SKILL.md, truncated at 8,000 bytes for the Agent Plugins format. Standalone Codex loads it. This is a static harness finding, not a confirmed ChatGPT Web behavior. Make a separate revision, move long guidance into references, keep consent/coverage/IDs/evidence in first 8 KB, and re-evaluate.
2. **P0: Security scan review.** SkillSpector Credential Access PE3 flags lines 363 (SKILL.md) and 50 (references/client-setup.md), both prohibiting display/logging of OAuth credentials. Human reading suggests false positives; verify the exact findings and approved handling, don't remove the safety rule or broadly waive. Additional incomplete scan evidence in full package (binary JPG/reference caveats). Do not present this as proven exploit or publication pass.
3. **P0/P1: packaging compatibility.** Plugin schema validator flags `streamable-http` transport in root mcp.json (accepted values reported by scanner: http, sse, stdio); it also warns about same named remote in root and Cursor manifest. Confirm actual target host specifications and contract before editing either manifest. License file identification and public business contact email PII rule also need human review.
4. **P1: Skill size / progressive disclosure.** Estimated 6,475 tokens; 795-character description; quality checker reports missing exact Purpose, troubleshooting, prerequisite and limitations headings and metadata.tags. Some content exists under numbered headings; don't blindly rewrite solely to satisfy lexical rules.
5. **P1: OpenClaw / OpenCode / Pi.** Static profiles report read-cap/unsupported bundle types. Do not equate Skill delivery with whole plugin delivery or claim support without runtime checks.

## Reproducibility
Source data: first-turn prompts only, W6 through W12 in Agent Discovery Benchmark; template prompts preserved in evals/source-map.json. Adaptation adds identical synthetic lab context. No production API calls, tokens, private conversation records, or real travel assertions. Dataset SHA-256 `34a7e34be783a57a0e9ed60d87cef1d61f39dc5b95cd37ce5f1dfec9b58a51e9`. Skill SHA-256 `bef0cbb34003df5b3e93aa3c2dadad1eb7b74f6762c1ba32ca0bdb13aaab1107`.

The test-runner and fixtures are ready for a properly budgeted, isolated live run. The scores above are static and unit/integration observations only; no Skill Lift, organic discovery improvement or real MCP planning performance has been measured. No backend, WAF, quota, pricing, Skill release or published plugin version changed.
