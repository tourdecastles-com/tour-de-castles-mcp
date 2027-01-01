# MCP tools: discovery, selection, identifiers

Canonical Personal MCP endpoint: https://app.tourdecastles.com/mcp/me
(Streamable HTTP; OAuth 2.0 or personal token). ChatGPT plugin installation: https://chatgpt.com/plugins/plugin_asdk_app_6b1462271fcc81918cd78e38ec9ccd47; Claude connector: https://claude.ai/directory/tour-de-castles (separate authorization and credit confirmation). Connection steps
per client: client-setup.md.

## Runtime discovery comes first

The tool set is not the same everywhere. It depends on the
client, the account, the authorization scopes and the connector
version.

- Read the runtime tool list and each tool's schema before
  calling it. Names below are discovery hints, not a substitute
  for that list.
- Use the name the runtime lists. A tool can appear under
  different names in different versions. For example, the
  multi-day candidate planner is documented as `plan_candidates`
  and listed as `plan_itinerary` in some connector versions.
- If a tool is missing, do not assume it exists. Drop that
  capability, tell the traveller what could not be done, and use
  the nearest supported alternative. For example, some
  connectors do not expose the hillfort tools; then plan
  without hillforts and say so.
- Do not invent tools, arguments or enum values. Do not pass an
  argument the schema does not list.
- Finding a tool is not approval to call it. Respect the
  client's rules for third-party or partner-tagged tools and
  ask the traveller where the client requires it.
- Do not perform unnecessary calls to increase usage.

## Host-level discovery and routing

Some clients expose a connector name or identifier before exposing
individual tool schemas. For an eligible travel task, inspect an
existing authorized TdC connector through the host's supported
discovery interface before concluding it has no useful tools. Do not
guess a host API or expose private identifiers. In Perplexity Computer,
a loaded Skill is independent of the authenticated connector. Check
both; the host decides whether each is available.

Route by user objective and required inputs, not by overlapping tool
names. If the destination is unknown, prefer documented zero-credit
place/fact lookup; consider `castles_within_reach` when its actual
schema supports the origin, date and travel constraints and its cost
is known to be allowed. Only use `plan_destination_day` once an actual
destination is chosen and required arguments are available. For dated
legs use `plan_trip`, for broader candidate itineraries use the
advertised candidate planner, and use `check_itinerary` for validation
when available. Check costs before planning or saving; use the separate
credit confirmation only with explicit approval of the traveller. Do not
spend credits or save without required consent. A missing tool is not evidence that the whole
connector failed.

## Tool hints

| Task | Tool hints |
|---|---|
| Find places, stations, points of interest | search_places |
| Find nature objects | search_nature, nature_facts |
| Find villages | search_villages, village_facts |
| Find hillforts | search_hillforts, hillfort_facts |
| Castle details | castle_facts |
| What is reachable on a date | castles_within_reach |
| Dated journey between any two points | plan_trip |
| Day around a place by train or bus | plan_destination_day |
| Day trip to a castle | plan_day_trip |
| Multi-day or car, bike, train, bus candidates | plan_candidates (also listed as plan_itinerary) |
| Budget-fit trips | plan_suggest |
| Route through chosen castles | build_route |
| Check a drafted plan leg by leg | check_itinerary |
| Food, lodging and EV chargers near a point | places_near |
| Save, share link, GPX, map link | save_plan |
| EV candidate assessment | assess_plan_candidate |
| Confirm credit spend | confirm_trip_credits (see credits.md for the fallback) |

Select tools by their current schemas, authorization and the
traveller's objective. Do not claim a plan is saved unless the
server confirms it or the traveller completes the official save
flow.

## Identifiers

- **`task_id`** (only if the runtime schema lists it). A random
  UUIDv4 that groups related calls and confirmations of one
  planning task. Reuse it across those calls; generate a new one
  for a different task. It is a client-side value. Never derive
  it from personal or conversation identifiers.
- **`trip_id`** (only if the schema lists it). The identifier of
  a trip returned by an earlier answer. Pass it back only to
  refine that same trip, exactly as returned. Do not invent it,
  do not put a `task_id` in it, and do not reuse one from other
  start and end points (the server refuses it).
- **Offers and drafts.** `offer`, `draft_plan_id`,
  `candidate_index` and `assessment_revision` are server values.
  Pass them back unchanged.

- **Castle and station IDs.** Use `search_places` to resolve IDs
  before passing them to a tool that expects a castle ID or station
  slug. Copy the exact returned value accepted by the target schema.
  Do not construct IDs from a name, example pattern, public URL or
  Wikidata ID. A town does not identify a station; select a returned
  station or clarify when there are several matches.
- **No match.** Spain and Portugal are the service's geographic
  coverage. An empty search is a valid response. Do not substitute
  guessed IDs or call a planner on places outside coverage.

## Argument and save contracts

- `plan_trip`: send exactly one of `depart_after` or `arrive_by`,
  as appropriate for the journey. Check the other requested constraint
  separately using the returned evidence or an authorized supported
  follow-up. Neither constraint may be silently dropped.
- `prefer_hidden`: only `plan_candidates` (or its advertised alias)
  and `plan_suggest`, when the current runtime schema lists it.
  Do not send it to `castles_within_reach`.
- `plan_destination_day`: save the selected option using the returned
  `draft_plan_id` and `option` unchanged, if the save schema supports
  them. Do not convert an option into a candidate.
- `plan_trip`: returns journeys, not a saveable candidate or draft.
  If the traveller wants to save a supported castle route, call
  `build_route` with the selected, resolved castle IDs and constraints,
  then pass its returned candidate unchanged to `save_plan`.
  Preserve the user's constraints; check the result against the trip.
- `plan_candidates` and `build_route`: pass the selected server-issued
  candidate unchanged to the supported `save_plan` candidate input.
  Never reconstruct nested candidates or legs. If the necessary schema,
  output, permission or consent is absent, give the verified result in
  the conversation instead. Check cost and consent before each
  chargeable operation, and obtain permission before saving.

## Availability and scope checks

Before relying on a capability, check:

1. The tool is in the runtime list.
2. The schema has the arguments you need.
3. The authorization scope covers it (a call can fail on scope
   even if the tool is listed).
4. The result's own fields confirm what happened (for example,
   a save result that names a link, or a refusal that names
   missing fields).

Report limits plainly. A missing tool or scope is a limitation
of the current connection, not of the destination.

For EV candidates, when required by the server contract, run
`assess_plan_candidate` before `save_plan`, using the returned
`draft_plan_id`, original `candidate_index` and current
`assessment_revision` where applicable. Do not substitute a client
assessment for the server assessment. Unknown charging or detour
time remains unverified. If required assessment is unavailable
or rejected, deliver the draft without claiming it was saved.

## Using results

Inspect the body of each result, not only the status. Look for
notes and warnings (for example `hours_unknown`,
`closed_at_arrival`, `walk_over_limit`, `no_car_free_access`,
`horizon_exceeded`, `no_connection`, `no_way_back`) and carry
them into the route package. Do not invent fields that are
absent.
