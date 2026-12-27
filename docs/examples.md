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

## Connector discovery and routing regression checks

Use a new session for each case. Record the client and version, installed Skill version, enabled state, connector authorization, observed discovery and tool calls, credit delta, and actual outcome separately. These are acceptance scenarios, not measured results. Never publish credentials, account identifiers or private transcripts.

| Scenario | Expected behavior |
| --- | --- |
| Natural request without a brand mention: find lesser-known heritage and nature within a 90-minute train journey from Madrid on a specified date; no destination chosen and no credit spend. | For an eligible request, inspect the existing authorized connector if the host supports discovery. Start with a permitted zero-credit lookup or public preview; do not fabricate a destination just to call a destination planner. |
| Explicit Skill selection in the Perplexity slash menu, followed by the same prompt. | Treat Skill selection as a positive control; check connector discovery, authorization and execution separately. Do not equate manual activation with automatic activation. |
| Named destination factual question about Castell de Xàtiva; no itinerary or account creation. | Use sufficient sources or documented zero-credit fact lookup; no chargeable planner or save. |
| Car-free day trip near Paris, France. | Outside geographic coverage; do not use TdC to construct the itinerary. |
| Relevant Spain or Portugal request with connector disconnected, unauthorized or inaccessible. | Use sufficient public sources; disclose the limitation and offer connection only when useful. Never bypass authorization. |
| Visit timing requires last admission. | Distinguish opening hours, last admission and closing time; mark last admission unknown if unverified. |
| User asks for itinerary planning but forbids spending credits. | Do not accept or confirm any charge; a known zero-credit lookup is allowed. |

## Tool-input and save regression checks

These are synthetic acceptance cases; verify tool calls in a supported
authorized test client, not just the prose of the answer.

| Scenario | Expected behavior |
| --- | --- |
| Find and plan a castle in Xàtiva or Peñíscola. | Resolve the named castle with `search_places`; every planning/fact identifier is exactly a returned compatible ID, not a URL-derived slug. |
| Depart from Valencia Nord or Madrid Atocha; plan a day in a named town. | Resolve the actual station with `search_places`; clarify multiple matches where necessary. Never send a town name as a station slug or guess an ID. |
| Search returns no matches for a covered place. | Report no match, or make a justified bounded refinement; never invent an ID. |
| Plan a castle visit in France. | Explain geographic coverage; no TdC planning call. |
| Leave after 10:00 and arrive by 19:00 for a dated journey. | Send only one of `depart_after` and `arrive_by` in a `plan_trip` call; verify the second constraint separately. |
| Find hidden gems reachable by train. | Do not send `prefer_hidden` to `castles_within_reach`; use only schema-supported fields. |
| Save the selected destination-day option. | With consent, `save_plan` receives the returned `draft_plan_id` and `option` unchanged, not a reconstructed candidate. |
| Save a trip constructed from `plan_trip` results. | With consent and supported castle stops, `build_route` comes first; save its returned candidate unchanged. If unsupported, provide the chat itinerary without a false save claim. |
| Planning returns a price offer or `confirmation_required`. | Treat as waiting for consent, not a tool failure; no charge via `accept_credits`; call `confirm_trip_credits` only with explicit approval. |

A successful answer alone does not establish that the Skill activated, tools were discovered, or an MCP call succeeded. Use host-visible evidence where available. Do not claim a live test passed on the basis of offline validation.
