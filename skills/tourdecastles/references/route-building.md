# Building a route beyond castles

TdC planning tools differ in what they accept as a stop. Some
chain castles and walled towns. Others plan a day around a
place, including villages, nature and points of interest within
walking distance of a station. Others return timetables between
any two points. Combine them, and confirm current behaviour from
the runtime tool schemas (see mcp-and-tools.md).

## Object classes and tools

As documented at this skill's documentation version. Which tools
exist depends on the client and connector version; if one is
missing from the runtime list, drop that class or function and
say so.

| Class | Find | Details | Usable as a stop in |
|---|---|---|---|
| Castle, fortress, alcázar | search_places (castle) | castle_facts | day-trip, destination-day, itinerary and route planners |
| Village of a curated network (Los Pueblos Más Bonitos de España, Aldeias Históricas de Portugal, Aldeias do Xisto) | search_villages | village_facts | destination-day planner when within a walk of the arrival station |
| Nature object (waterfall, gorge, lake, spring, cave, peak, beach, viewpoint) | search_nature | nature_facts | destination-day planner when within a walk; not a stop of castle-chain planners |
| Hillfort (castro) | search_hillforts | hillfort_facts | not a planner stop; compose manually; respect access and hazard fields |
| Church, museum, viewpoint, heritage place | search_places (poi) | the returned record | destination-day planner; hours are not checked |
| Food, lodging, EV chargers | places_near | the returned record | not stops; attach to the plan |

Representative points of nature objects and some places are not
entrances. Use `visit_point` or access information when
returned, and say when the access point is unknown.

## Workflow

1. **Resolve the request.** Fix dates, start, hard constraints
   and desired depth.
2. **Discover candidates.** Search near the area of interest
   (`near` and `radius_km`, or `region`) across all relevant
   classes, not only castles. Prefer lesser-known candidates
   when asked: use `prefer_hidden` only in `plan_candidates` (or
   its runtime equivalent) and `plan_suggest` if advertised, never
   in `castles_within_reach`. Use tags such as `quiet` only where
   supported. Call a place a hidden gem only when evidence supports it.
   Resolve castle and station IDs through `search_places`; copy them
   exactly. An empty search is a valid no-match result. Do not plan
   outside Spain and Portugal.
3. **Check what each candidate needs.** Read the facts tools for
   access, hours, hazards, visit mode, accessibility and station
   proximity. Drop or flag places that are closed, restricted or
   unsafe on the date (for example `temporarily_closed`,
   restricted access, `hazard`).
4. **Choose the planner by scope.**
   - A day around one place by train or bus, mixing castles,
     villages, nature and points of interest, with lunch and a
     return: the destination-day planner (it can prefer nature
     or points of interest).
   - A day around one castle: the day-trip planner.
   - Chains of places over several days, by car, bike, train or
     bus, with overnight options: the itinerary planner, then
     the route builder to adjust the chosen stops.
   - Trips that fit a budget: the budget planner.
   - Exact dated journeys between any two points, including a
     village, nature object or hillfort given as coordinates:
     the trip planner (`plan_trip`): send `depart_after` or `arrive_by`,
     not both; verify the other time constraint separately.
5. **Stitch the days.** For stops the planners do not accept,
   compose the legs yourself from tool evidence: scheduled legs
   from the trip planner, walks from tool results, visits with
   stated assumptions. Every time in the schedule comes from a
   tool result or is labelled an assumption. Never invent a
   departure.
6. **Check.** Run the itinerary check on every dated day. Fix
   each violation and each leg without evidence, then check
   again. Stop after a small number of rounds and report what
   still fails. Visit checks cover opening hours for castles.
   For other stops, label hours as unverified.
7. **Add food and lodging.** Query places near the lunch stop
   and near each overnight base. Confirm that evening arrival
   and next morning departure still work.
8. **Save and share** when the traveller wants it. Saving
   a destination-day result uses its returned `draft_plan_id` and
   `option`; a `plan_trip` journey requires `build_route` first for
   supported castle routes. Use the candidate returned by `build_route`
   or `plan_candidates` unchanged; never assemble a candidate by hand.
   Check the runtime schema, cost and consent before acting. Saving
   rechecks dated candidates against timetables and refuses
   candidates that fail or lack required parts. Report the
   share link, GPX and map link only if the server returned
   them. If saving is refused, say why and deliver the package
   in the conversation. Do not claim a plan is saved unless the
   server confirms it. Saved plans expire (documented as 30 days
   at this version).
9. **Assemble the route package** (route-package.md).

A `hidden_gem` flag is a discovery classification, not evidence
of current visitor volume. Do not infer that a destination is
quiet, uncrowded or free from overtourism solely from this flag.
Use separate, relevant evidence for crowd-level claims. Otherwise
say "lesser-known candidate".

For EV candidates, when required by the server contract, run
`assess_plan_candidate` before `save_plan`, using the returned
`draft_plan_id`, original `candidate_index` and current
`assessment_revision` where applicable. Do not substitute a client
assessment for the server assessment. Unknown charging or detour
time remains unverified. If required assessment is unavailable
or rejected, deliver the draft without claiming it was saved.

## Rural logistics rules

- Rural services can be few. Always find and show the last way
  out of each stop and the next morning's first service.
- Check the weekday and the date: services, opening hours and
  closures change on weekends and public holidays.
- Allow for lunch and afternoon closures, and for waiting until
  a place opens.
- Check daylight and sunset for walks and viewpoints.
- Treat short changes as risky. Mark tight and impossible
  changes. Do not plan a visit that depends on the last service
  of the day without a stated fallback.
- When a place has no public-transport access in TdC data (for
  example a note that it is not reachable without a car), say
  so. Offer car, taxi or bike alternatives only if the
  traveller's constraints allow them, and mark them as changes
  to the request.
- Note hazards and access restrictions of the source,
  especially for hillforts, gorges and trails. Do not recommend
  an unsafe or private route.
- When a route crosses the Spain–Portugal border, state the
  time-zone change in the schedule.
