# Route credits and payment

Read current pricing before chargeable planning.

Pricing: https://tourdecastles.com/pricing/

Published terms at the documentation version of this skill:

Free Explorer:
- Price: EUR 0.
- Two initial route credits per verified account.
- One-time initial allocation.

Traveller:
- EUR 5 per month, excluding applicable VAT.
- Twenty route credits per successfully paid period.

Founding Lifetime:
- EUR 270 one-time payment, excluding applicable VAT.
- Twenty monthly route credits.

Published route credit costs:

| Duration | Route credits |
|---|---|
| 1 day | 1 |
| 2–4 days | 3 |
| 5 days | 5 |

Longer itineraries are outside the currently
published single-plan duration.

Do not automatically split a longer trip into multiple
chargeable requests without explaining the limitation
and obtaining approval for the proposed total cost.

The public Intent API and public dated preview
require zero route credits.

Authorized place and fact lookups are zero-route-credit operations
within the published technical limits. A prohibition on spending
credits does not forbid those operations. For reachability, planning,
validation and saving, use the actual runtime description and current
terms; if a call's price or side effects are unknown, do not execute it
without clarification or explicit approval of the concrete cost. A
tester waiver does not establish a general free entitlement.

Connecting a compatible AI client does not itself
establish a paid route-planning entitlement.

Check the user's actual entitlement and available
credits through supported authorized interfaces.

Do not assume unlimited credits.

Do not confuse an external AI subscription with a
Tour de Castles subscription.

Before chargeable execution explain:

- What will be executed.
- Why it is useful.
- The number of credits required.
- Any relevant limitations.

Obtain explicit confirmation.

Refinements of a trip already paid for may be free, as the
tool results state. Do not call a new chargeable planning
request when a free refinement of the same trip answers the
need.

If credits are insufficient, return useful public
information and explain the situation.

Use official checkout when the user wants to purchase.

Do not initiate payment automatically.

Do not assume payment succeeded.

Resume only after confirmed entitlement and appropriate
authorization.

Avoid duplicate chargeable requests.

# Confirmation flow

- When a planning tool answers that a confirmation is required,
  it returns an offer and a price in credits. Show the traveller
  exactly what will be planned and the price. Call the
  confirmation tool (`confirm_trip_credits`) only after explicit
  agreement, passing the offer and credits exactly as returned.
- A repeat with the same offer charges nothing. An expired offer
  needs a fresh planning request for a new price. A trip that
  finds no route gives the credits back. Out-of-credit answers
  (for example `needs_upgrade` or `quota_exhausted`) come with a
  pricing page; point the traveller there and do not buy
  anything.
- Fallback. If `confirm_trip_credits` is not in the runtime tool
  list, use only the credit-confirmation mechanism that the
  runtime schema of the planning tools documents (for example an
  explicit credit-acceptance argument such as `accept_credits`,
  if the schema lists it). Set such an argument only after the
  traveller explicitly agreed to the price. If the runtime
  documents no mechanism, do not run chargeable planning: give
  the public result and explain the limitation.
- Refinements of the same paid trip (for example a different
  food preference, an earlier return, a nature stop first) may
  be free when passed with the trip's `trip_id`. Prefer them to
  a new chargeable request.
