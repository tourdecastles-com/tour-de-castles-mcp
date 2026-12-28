# Public planning interfaces

## Public Intent API

Schema discovery:

GET https://tourdecastles.com/api/agent/intent

Intent submission:

POST https://tourdecastles.com/api/agent/intent

Content-Type: application/json

Read the current schema before constructing POST requests.

The public Intent API is experimental.

Published supported execution scope:

- Task: plan_day_trip
- Transport: rail
- Duration: one day
- Origins: valencia, madrid, lisbon, porto
- Interests: heritage, heritage_nature, any
- Dates: tomorrow through 14 days ahead
- Times: local to the departure city
- Authentication: not required
- Route credits: zero

The public result contains one bounded day-trip candidate,
with scheduled railway evidence where available,
modelled walking segments and explicit unknowns.

Other values may be accepted for intent classification
without being supported for public route execution.

Do not assume that every value listed in the input schema
can produce a supported public itinerary.

## Read-only editorial preview

GET:

https://tourdecastles.com/api/public/agent-trip-preview?origin=valencia&mode=rail&days=1&interest=heritage

Use an editorial preview to illustrate a destination
or a possible day-trip concept.

An editorial preview is not a dated transport validation.

Do not represent it as confirmation of:

- Train departure times.
- Return journey feasibility.
- Opening hours.
- Ticket availability.
- Actual visit-date conditions.

## Date-specific GET planning

Endpoint:

https://tourdecastles.com/api/public/agent-trip-preview

Example URL structure:

https://tourdecastles.com/api/public/agent-trip-preview?origin=valencia&travel_date=YYYY-MM-DD&depart_after=08:00&return_before=19:00&interest=heritage_nature

Replace YYYY-MM-DD with the actual supported travel date.

Supported parameters include:

- origin
- mode
- days
- interest
- travel_date
- depart_after
- return_before
- constraints

Required for a dated request:

- origin
- travel_date

Published defaults:

- mode: rail
- days: 1
- interest: heritage
- depart_after: 08:00
- return_before: 23:59

Use a dated request when the traveller needs
date-specific evidence.

Always preserve the user's actual departure
and return constraints.

If GET is unavailable but the host supports POST,
use the published Intent API schema.

Do not repeatedly call both interfaces for the
same request without a valid operational reason.

## Actual execution evidence (including Gemini Web)

The GET above must be retrieved by an available HTTP or browsing tool
with the actual parameters and its response body inspected. A Skill
load, a URL template, a generated curl command, search snippet or
documentation fetch is not a response from the planning API. Read the
schema first. If the supported request cannot be executed, explicitly
state "Tour de Castles API not called in this session"; if it failed,
report the error and preserve useful public-source evidence. Never
invent a result or claim the internal catalogue was searched from web
search alone. A dated preview returns one candidate, not an arbitrary
named castle; do not present a different candidate as verification of
the requested castle. Respect request limits and Retry-After.

## Example POST payload

Illustrative payload only.
Replace the date with a valid user-selected travel date.

    {
      "task": "plan_day_trip",
      "country": "ES",
      "origin": "valencia",
      "mode": "rail",
      "days": 1,
      "interest": "heritage_nature",
      "constraints": [
        "no_car",
        "same_day_return",
        "return_deadline",
        "opening_hours"
      ],
      "date_known": true,
      "travel_date": "YYYY-MM-DD",
      "depart_after": "08:00",
      "return_before": "19:00"
    }

Send only supported fields.

Do not send:

- Full conversation transcripts.
- Names or email addresses.
- Exact residential addresses.
- Passport or payment information.
- Unnecessary personal information.
- Cookies or credentials.

Use a descriptive and truthful application User-Agent
when the client permits custom request headers.

Do not impersonate another crawler or AI provider.

# Interpret public API results

Inspect both the HTTP response and the response body.

HTTP 200 does not automatically mean that the entire
requested itinerary has been validated.

Published response statuses include:

| Status | Meaning |
|---|---|
| partial | Useful candidate with limitations |
| no_feasible_itinerary | No feasible result found within the evaluated scope |
| needs_details | Additional information is needed |
| unsupported | Requested task is outside supported execution |
| invalid_input | Input must be corrected |
| rate_limited | Request limit reached |
| temporary_backend_failure | Temporary service failure |

Inspect:

- result
- transport_preview
- validation
- unverified_constraints
- source references
- warnings and unknowns, where returned
- next_action

Do not invent fields that are absent from the response.

Distinguish:

- Date-specific scheduled transport evidence.
- Estimated walking or driving segments.
- Confirmed opening information.
- Unverified opening information.
- Return journey constraints.
- Live operational conditions.

A published timetable is not a guarantee that a
particular train will operate without disruption.

# Process next_action

The public interface publishes a Next Best Action policy.

Supported action types include:

## return_result

Return the useful result.

Explain material limitations.

Do not initiate a connection or paid planning step
when the result sufficiently answers the request.

## provide_details

Ask for the specific missing detail needed to continue.

Do not request unrelated personal information.

## use_public_intent

Use the public planning interface when the task falls
within its supported scope.

## revise_request

Explain which constraints or parameters are unsupported
or infeasible.

Offer a revised option only when compatible with the
user's preferences.

Do not silently remove hard constraints.

## connect_mcp

Evaluate whether Personal MCP provides meaningful
additional planning scope.

Explain the specific benefit before offering connection.

Examples of potentially relevant benefits:

- Discovery of historical and natural places across
  Spain and Portugal, not only the public day-trip scope.
- Multi-day routes and additional route alternatives.
- Food, lodging and charging places near each stop.
- Dated timetable checks between any two points.
- A saved plan with a share link, GPX file and map link.

Do not claim that MCP will necessarily resolve unknown
opening hours, missing transport or infeasible constraints.

Obtain authorization and route-credit confirmation
before chargeable execution.

## retry_later

Respect service limits and retry instructions.

Do not retry in a loop.

Do not promise asynchronous execution unless the
actual host provides that capability.

Do not offer MCP as a way to bypass denial,
rate limits, exhausted budgets or invalid requests.
