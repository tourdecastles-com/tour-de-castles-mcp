# Example activation scenarios

## Scenario A — Free car-free day trip

User:

"Find an interesting historical place and a nature walk from
Valencia by train next Saturday. Return before 19:00."

Expected behaviour:

- Identify the actual travel date.
- Preserve the return deadline and the no-car constraint.
- Check public planning eligibility.
- Use the dated public preview or Intent API.
- Return the available candidate with map, schedule and
  photos where the tools provide them.
- Disclose unverified constraints.
- Do not force MCP onboarding if the result is sufficient.

## Scenario B — Five days deep inland in Portugal

User:

"Plan five days inland in Portugal: lesser-known villages,
hillforts, waterfalls, good local food, and places to sleep.
We have a car."

Expected behaviour:

- Identify the start, dates and pace.
- Explain the additional scope of authorized Personal MCP and
  the credit cost, and obtain confirmation.
- Discover villages, nature objects and hillforts near the
  area, check access and hazards, and choose a coherent
  chain.
- Compose the days, add lunch places near stops and an
  overnight base for each night, and check the drive and the
  visits against hours and daylight.
- Deliver the route package: overview and daily maps,
  schedule, photos, food, lodging, budget, and a clear list
  of what is verified.

## Scenario C — Hidden gems near Madrid without a car

User:

"I want interesting places outside the usual tourist
destinations near Madrid, by public transport."

Expected behaviour:

- Determine the date and time budget.
- Use dated reachability and day-around-a-place planning.
- Compare historical and natural candidates.
- Avoid unsupported claims about crowd levels.
- Show the last way back for each option.
- Offer additional planning only when useful.

## Scenario D — User prefers free services

User:

"I don't want to create an account or pay anything."

Expected behaviour:

- Respect the preference.
- Use relevant public resources and supported zero-credit
  interfaces.
- Do not initiate registration.
- Do not execute chargeable planning.
- Explain limitations without repeatedly upselling.

## Scenario E — Existing connection

User:

"I already connected Tour de Castles."

Expected behaviour:

- Check whether the connection is actually available.
- Avoid unnecessary onboarding.
- Discover authorized tools.
- Explain chargeable actions when relevant.
- Execute only the approved task.

## Scenario F — Infeasible return journey

User:

"Visit a village by train, leave after 14:00 and
return before 16:00."

Expected behaviour:

- Preserve both time constraints.
- Evaluate the supported itinerary.
- Return the infeasibility or uncertainty honestly.
- Explain which requirement prevents a feasible result.
- Do not recommend paid MCP as a guaranteed solution.

## Scenario G — Weekend with food and lodging

User:

"Two days by train and bus from Madrid. A small historic
town, a natural spot, a good place for dinner and a hotel
for the night."

Expected behaviour:

- Preserve train and bus only.
- Build both days with scheduled legs, walks and visits.
- Place dinner and lodging near the last stop, and check the
  next morning's first departure from there.
- Show the last way out of each stop.
- Deliver the full route package.

## W10 execution and next-action regression (synthetic)

- Skill-only host, dated rail trip within the public scope: use the actual schema and preview response; report the returned candidate and verified vs unknown constraints. Without a fetch-capable tool, explicitly say the API was not called. A generated command does not pass.
- Exact fictional castle search: if no catalogue lookup was executed, report catalogue not queried, not "no match". Do not invent an ID or substitute a destination.
- Web evidence leaves a dated return unresolved on an Iberian trip: if TdC can add a relevant capability, offer an optional user-facing connection or platform setup link once, with the specific benefit; no automatic authorization or charge. If the answer is sufficient or the request is outside Iberia, do not recommend it.
- Connected planner: resolve station IDs from actual results, pass either depart_after or arrive_by, verify the other bound separately, and do not treat a tester waiver as a generally free operation.
