# Personal MCP tool catalog

This is a discovery map, not a frozen API schema. It reflects the 20 tool names observed in the Glama connection profile on 13 December 2026 and the public [MCP reference](../skills/tourdecastles/references/mcp-and-tools.md). Availability and argument schemas vary with authorization, account and connector version.

| Tool | Purpose |
| --- | --- |
| `search_places` | Find castles, stations and places |
| `castle_facts` | Castle or fortress details |
| `search_nature` | Discover natural places |
| `nature_facts` | Natural-place facts and access evidence |
| `search_villages` | Find historic and curated-network villages |
| `village_facts` | Village details |
| `search_hillforts` | Discover archaeological hillforts |
| `hillfort_facts` | Hillfort identity and visit/access information |
| `castles_within_reach` | Find castles reachable on a date |
| `plan_trip` | Dated rail and bus journeys between places |
| `plan_destination_day` | Plan a day around a destination |
| `plan_day_trip` | Plan a castle day trip |
| `plan_itinerary` | Itinerary candidates, potentially across multiple days or modes |
| `plan_suggest` | Budget-fit trip suggestions |
| `build_route` | Route through selected castles |
| `check_itinerary` | Check draft legs against available evidence |
| `places_near` | Food, lodging and EV chargers near a place |
| `assess_plan_candidate` | Assess draft candidates, including EV requirements where applicable |
| `confirm_trip_credits` | Confirm a specific credit spend after explicit user approval |
| `save_plan` | Save a plan and return share/export links when supported |

The public reference also documents `plan_candidates` as a name for the multi-day candidate planner in some versions. Use the name actually advertised.

## Protocol contract

Initialize with your MCP client's supported protocol, authenticate, then use `tools/list` (including pagination where supplied). Read each returned `inputSchema`, description and annotations. Build `tools/call` arguments only from that schema. Do not fabricate parameter names or assume annotations are a grant of permission.

No authenticated schema dump is included here: exporting one requires an authorized test account, review of publicly distributable metadata and removal of any account-specific fields. Discovery in one connection is not a guarantee of all 20 tools in every client.

## Side effects and evidence

Safe arguments and saving: resolve all castle/station IDs through `search_places`, never invent IDs, and do not plan outside Spain and Portugal or treat empty search as authorization to guess. For `plan_trip`, use `depart_after` or `arrive_by`, not both, and verify the other constraint separately. `prefer_hidden` belongs to the advertised candidate planner or `plan_suggest`, not `castles_within_reach`. Save a destination day by its returned `draft_plan_id` and `option`; for a `plan_trip` journey, use `build_route` first for supported castle routes and pass its candidate unchanged. Never reconstruct candidates from legs. Runtime schemas and user consent govern all calls.

Read-only discovery, planning offers, credit confirmation and saved plans are distinct operations. Place and fact lookup costs zero route credits within published limits. For reachability and other calls, inspect current runtime cost and permissions. If a destination is not chosen, start with relevant place/fact lookup or verified zero-credit origin-based reachability; use destination planning only after the actual destination is known. A planning call may require a confirmation step; inspect the actual response. Never confirm credits automatically, duplicate a chargeable request or claim that a draft is saved. For more detail see [credits](../skills/tourdecastles/references/credits.md), [identifiers](../skills/tourdecastles/references/mcp-and-tools.md) and [route package](../skills/tourdecastles/references/route-package.md).
