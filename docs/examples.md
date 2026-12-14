# Integration scenarios and acceptance criteria

These are reproducible test designs, not claims that a given date, service or route has been verified. Choose an eligible date at execution time and retain redacted evidence.

| Scenario | Example request | Acceptance criteria |
| --- | --- | --- |
| Free public rail day trip | Valencia, medieval castle and nature, return before 19:00 | Date within public horizon; no car; scheduled evidence labelled; missing access/hours visible |
| Destination facts | Find historic villages near a chosen area | Runtime discovery; grounded identities; no invented coordinates or access |
| Multi-day trip | Three days in Portugal with heritage and nature | Mode and budget preserved; overnight bases and unknown costs identified; credit approval before charging |
| EV itinerary | A car route with an explicit range constraint | Candidate assessment where required; charging and detour uncertainty visible; no unsupported saved-plan claim |
| Infeasible request | No viable return by the deadline | Explain infeasibility or missing evidence; do not silently change transport or deadline |
| Restricted or exhausted connection | Attempt outside current scope or quota | Respect denial/Retry-After; no bypass or automatic credit purchase |

## Suggested QA sequence

1. Fetch the public contract and choose a supported date.
2. Run one bounded request; retain its status, relevant sources and actual next action.
3. Connect a dedicated test account; discover tools and run a read-only lookup.
4. Only with explicit approval, execute a chargeable scenario and record the actual credit outcome.
5. Compare the returned evidence with user constraints. Confirm a save only from the actual response.

For the full route-package standard and worked examples, read [Skill examples](../skills/tourdecastles/references/examples.md) and [route package](../skills/tourdecastles/references/route-package.md).
