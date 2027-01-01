# Tour de Castles · MCP & Agent Skill

![Tour de Castles MCP & Agent Skill — AI travel planning in Spain and Portugal](https://raw.githubusercontent.com/tourdecastles-com/tour-de-castles-mcp/365f6bea701bf8528b4a9292b1330cae86f26a40/assets/tour-de-castles-mcp-cover.jpg)

**Destination intelligence for AI agents planning real journeys in Spain and Portugal.**

Agent Plugin v1.0.7 · Agent Skill v1.2.6. See the [changelog](CHANGELOG.md).

[Host compatibility and native setup](docs/compatibility.md).

[![Tour de Castles MCP connector – tool definition quality and endpoint health on Glama](https://glama.ai/mcp/connectors/com.tourdecastles.app/tour-de-castles/badges/score.svg)](https://glama.ai/mcp/connectors/com.tourdecastles.app/tour-de-castles)
[![AllMCPs](https://allmcps.com/api/badge/tour-de-castles)](https://allmcps.com/mcp/tour-de-castles?verify=c0eb0860-7d55-406b-bf38-36ad1b585b79)
<a href="https://weverlabs.com/directory/"><img src="https://weverlabs.com/favicon.svg" width="24" height="24" alt="" /> Listed on Wever Labs Agent Directory</a>
[![Listed in ToolIndex](https://toolindex.org/badges/tour-de-castles-ada3036e.svg)](https://toolindex.org/tools/tour-de-castles-ada3036e/)
<a href="https://toolradar.com/tools/tour-de-castles"><img src="https://toolradar.com/api/badge/tour-de-castles?type=review&amp;style=light&amp;shape=crest&amp;v=5" width="90" height="90" alt="Tour de Castles on Toolradar" /></a>
<a href="https://www.aidirectori.es/ai-tools/tour-de-castles" target="_blank" rel="noopener noreferrer"><img src="https://cdn.aidirectori.es/ai-tools/badges/dark-mode.png" alt="AI Directories Badge" width="140" /></a>

[Add Tour de Castles to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b1462271fcc81918cd78e38ec9ccd47) · [Add Tour de Castles to Claude](https://claude.ai/directory/tour-de-castles) · [Website](https://tourdecastles.com/) · [Connect your AI](https://tourdecastles.com/tools/byom/) · [Agent documentation](https://tourdecastles.com/for-agents/) · [Pricing](https://tourdecastles.com/pricing/) · [MCP directory listing](https://glama.ai/mcp/connectors/com.tourdecastles.app/tour-de-castles)

Travel planning is a constraint satisfaction problem, not a list of attractions. A beautiful castle is not a useful recommendation if the last bus leaves before the visitor arrives. Tour de Castles connects destination knowledge with published transport schedules, walking access, opening-hour evidence and itinerary constraints, so an assistant can explain what works, what is estimated and what is unknown.

This is the official public distribution and integration repository. The hosted service is proprietary; the published Agent Skill is separately licensed. No local server installation, private graph download or AI-provider API key is required for the personal OAuth connection.

## Choose the right interface

| Interface | Best for | Access |
| --- | --- | --- |
| [Public guides and tools](https://tourdecastles.com/tools/) | Inspiration, destination facts, maps | No account |
| [Public Intent API](https://tourdecastles.com/api/agent/intent) | Bounded, dated rail day-trip candidate from Valencia, Madrid, Lisbon or Porto | No account; zero route credits; experimental |
| [Personal MCP](https://tourdecastles.com/tools/byom/) | Richer discovery, dated journeys, route alternatives, multi-day itineraries, nearby services and saved plans | Compatible remote MCP client; user authorization; applicable limits |
| [Agent Skill](skills/tourdecastles/) | Decision policy, evidence standards and tool selection | Skill-capable host; no automatic authorization |
| [Add Tour de Castles to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b1462271fcc81918cd78e38ec9ccd47) | Discover lesser-known places and plan practical trips in Spain and Portugal inside ChatGPT | Supported ChatGPT account/workspace; user authorization and applicable limits |
| [Add Tour de Castles to Claude](https://claude.ai/directory/tour-de-castles) | Discover lesser-known places and plan practical trips in Spain and Portugal inside Claude | Supported Claude account/workspace; user authorization and applicable limits |
| Agent Plugin (GitHub import) | Install the Skill and Personal MCP together | Perplexity Computer or Grok Build; Cursor uses the generated native package; authorize separately |

The public planning interface currently supports one-day rail requests for tomorrow through 14 days ahead, in origin-local time. A public result can be partial. Personal MCP can add capabilities, not guarantee that missing evidence exists. Use the least-friction interface that meets the traveller's needs.

## Quickstart: Tour de Castles in ChatGPT

1. Open [Add Tour de Castles to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b1462271fcc81918cd78e38ec9ccd47).
2. Add the plugin if it is available for your account and workspace. Complete the Tour de Castles sign-in and authorization flow when prompted.
3. Enable Tour de Castles in a chat and ask for an Iberian trip, for example: find lesser-known heritage and nature places near Xàtiva with sources and public-transport access. Read-only place/fact lookups use zero route credits within account limits; do not approve route credits or save a plan without explicit consent.

The ChatGPT listing is the recommended user-facing installation path for ChatGPT; it is not the GitHub import package or the technical MCP URL. Use the [ChatGPT setup guide](https://tourdecastles.com/integrations/chatgpt/) if the plugin is unavailable. Installing is not evidence that authorization or tool execution succeeded.

## Quickstart: Agent Plugin in Perplexity Computer

The public repository is also an importable Agent Plugin: [plugin.json](plugin.json) identifies the package, [mcp.json](mcp.json) declares the hosted remote MCP server, and the existing [Agent Skill](skills/tourdecastles/) and its nine references supply the travel-planning decision policy. There is no separate copy of the Skill to maintain.

1. In Perplexity Computer, open **Plugins** in the sidebar.
2. Select **Add custom** → **Import plugin from GitHub**.
3. Paste `https://github.com/tourdecastles-com/tour-de-castles-mcp`.
4. On the imported plugin's page, confirm the Skill and the Tour de Castles MCP connector both appear.
5. Connect the MCP connector and authorize access to your Tour de Castles account using the host's OAuth flow. No static credentials are bundled.
6. In a Computer session, select the plugin using the slash menu. Start with a read-only request such as:

   > Find five lesser-known heritage and nature places near Xàtiva in Spain. Use Tour de Castles where available, provide sources and distinguish verified facts from unknowns. Do not spend itinerary credits or save a plan.

See Perplexity's [custom plugin import guide](https://www.perplexity.ai/help-center/en/articles/2026100802-create-or-upload-a-custom-plugin). A plan supporting Computer and any applicable administrator permissions are required. Installation enables the Skill; the MCP connector needs separate user authorization. Importing the package is not evidence that OAuth, tool discovery or execution has succeeded, and does not imply official catalog approval. If the connector is missing or connection fails, use the [authentication guide](docs/authentication.md) and report the redacted failure.

The Skill checks available authorized connector capabilities before ruling out useful TdC lookups, then selects the least-friction sufficient interface. A request without a named destination can start with documented zero-credit place/fact discovery; chargeable plan execution still requires explicit confirmation. Perplexity installs account-managed Skill copies; verify the installed version and enabled state when updating, rather than assuming a GitHub commit refreshes the copy. Automatic Skill activation and actual MCP tool selection must be tested separately. See the [runtime acceptance tests](docs/examples.md#connector-discovery-and-routing-regression-checks). For other hosts, check their plugin and remote MCP compatibility; the separate Skill and MCP installation paths below remain supported.

## Quickstart: Grok and Grok Build

This package targets the Agent Plugins 1.0.0 schemas documented by [Grok Build](https://docs.grok.com/build/agents-window/reference/plugins). It bundles the same Skill and Personal MCP configuration as the Perplexity package. The public plugin components are MIT-licensed; the remote service remains hosted and proprietary.

To test the connector in Grok:

1. Open [Grok Connectors](https://grok.com/connectors), choose **New Connector** → **Custom**, and enter `https://app.tourdecastles.com/mcp/me`.
2. Authenticate with your Tour de Castles account using OAuth. For an organization account, an administrator may need to provision the connector first.
3. Check that the connector is connected and its tools are discoverable.
4. In Grok, ask: **“Use Tour de Castles to find three lesser-known heritage and nature places near Xàtiva in Spain. Provide sources and clearly identify unknowns. Do not spend itinerary credits or save a plan.”**
5. Confirm that a Tour de Castles read-only tool was actually called; a plain web answer does not establish a working MCP connection.

For Grok Build, see the [plugin installation and publishing documentation](https://docs.grok.com/build/agents-window/plugins). The repository can be used for marketplace review; installing a package is separate from OAuth, runtime tool discovery, and marketplace approval. Personal MCP access is subject to account and plan limits. The plugin itself is free to install; the hosted service's pricing and consent rules remain unchanged.

## Quickstart: manual Skills in Gemini Web and Grok Chat

If your client exposes a Skills editor, use the compact host profile with its name, description and instructions:

- [Gemini Web](docs/host-profiles/gemini-web.md) ([platform guide](https://tourdecastles.com/integrations/gemini/)).
- [Grok Chat](docs/host-profiles/grok-chat.md) ([platform guide](https://tourdecastles.com/integrations/grok/)).

These profiles are based on the canonical Skill and must be copied or updated manually. Automatic activation, compatible HTTP tools and remote MCP access depend on the host. A Skill is not an authenticated connection. The Grok Chat profile is distinct from the Grok Build plugin.

## Quickstart: Cursor (local plugin)

The GitHub root is a portable Agent Plugin. For Cursor, build the complete native distribution from the same manifest, connector and Skill. It is a distinct installable directory with the native HTTP transport and no portable manifest.

1. Download the [Cursor-native plugin ZIP](https://tourdecastles.com/tourdecastles-cursor.zip) once the matching website release is available, or build it locally: clone this repository into a normal development directory and run `python3 scripts/build_dist.py --out ../tdc-distributions` with Python 3.12. Extract the archive or copy the generated `cursor/` directory, with all files intact, into the local plugin directory supported by your installed Cursor version. Follow the official local installation instructions. Do not install the portable repository root in Cursor.

2. Reload the editor or restart it. Enable local plugin imports if your organization permits them. In Customize, confirm that one Tour de Castles Skill and one remote MCP server are discovered. Do not install a duplicate copy of the connector during this test.
3. Connect the server via OAuth using your own Tour de Castles account. The production endpoint is `https://app.tourdecastles.com/mcp/me`; installation alone does not authorize access.
4. Discover the tools and run this read-only test in an agent chat:

   > Use Tour de Castles to find three lesser-known heritage and nature places near Xàtiva in Spain. Actually call an available read-only Tour de Castles tool, describe which facts came from it, cite sources where available and identify unknowns. Do not spend itinerary credits, create routes or save plans.

5. Confirm the actual tool call succeeded and that no route credits were consumed. Record the client version, discovery result and any redacted OAuth or tool error. A model-generated response on its own is not proof of integration.

For the native manifest conventions, see the [official Cursor template](https://github.com/cursor/plugin-template) and [official plugin specification](https://github.com/cursor/plugins). This package is designed for local installation; Marketplace listing and successful runtime interoperability require separate verification. The plugin is free to install. Hosted service account plans, limits and optional route-credit charges remain as published on the [pricing page](https://tourdecastles.com/pricing/). Marketplace distribution is subject to the [publisher terms](https://cursor.com/marketplace-publisher-terms).

## Quickstart: Personal MCP

| Setting | Value |
| --- | --- |
| Name | Tour de Castles |
| Remote URL | `https://app.tourdecastles.com/mcp/me` |
| Transport | Streamable HTTP |
| Authentication | OAuth 2.0; personal token where supported |
| Installation | Remote endpoint; no local process |

1. Open the [connection page](https://app.tourdecastles.com/connect) and sign in or create a free account.
2. In Claude, open [Add Tour de Castles to Claude](https://claude.ai/directory/tour-de-castles) in the connector directory and authorize access when prompted. In another compatible MCP client, add a remote connector with the URL above. The [official guide](https://tourdecastles.com/tools/byom/) documents Claude web setup; other clients depend on their remote MCP and OAuth support.
3. Authorize the requested access. Discover tools with `tools/list`; do not treat authorization as consent to spend route credits.
4. Start with a read-only destination lookup, or ask your assistant a travel question. Review any proposed charge and confirm it explicitly.

Example request:

> Plan a day trip from Valencia by train to a medieval castle and somewhere in nature. Leave after 08:00 and return before 19:00. Include scheduled transport, last-mile walking, opening hours where known, source links and explicit unknowns. Ask before spending route credits.

See [authentication and troubleshooting](docs/authentication.md) and [tool catalog](docs/tools.md). Client compatibility and the tool set must be checked at runtime. A successful discovery request is not a proof of itinerary quality or availability.

## Quickstart: public API (no credentials)

Fetch the current contract before constructing a request:

```sh
curl -fsS 'https://tourdecastles.com/api/agent/intent'
```

For a dated rail candidate, substitute an eligible date (tomorrow through 14 days from the departure city):

```sh
TRAVEL_DATE=YYYY-MM-DD
curl -fsS --get 'https://tourdecastles.com/api/public/agent-trip-preview' \
  --data-urlencode 'origin=valencia' \
  --data-urlencode "travel_date=$TRAVEL_DATE" \
  --data-urlencode 'depart_after=08:00' \
  --data-urlencode 'return_before=19:00' \
  --data-urlencode 'interest=heritage_nature'
```

Inspect the returned status, evidence, validation and `next_action`. In Gemini or another Skill-only host, use an available HTTP/browsing tool to retrieve the actual JSON. If the host cannot fetch it, explicitly report that the API was not called; a generated command or loaded Skill is not execution evidence. HTTP 200 does not mean every constraint has been verified. See [public API contract](skills/tourdecastles/references/public-intent-api.md).

## Agent Skill

- [Add Tour de Castles to ChatGPT](https://chatgpt.com/plugins/plugin_asdk_app_6b1462271fcc81918cd78e38ec9ccd47) (ChatGPT installation; separate authorization)
- [Browse the complete Skill and references](skills/tourdecastles/)
- [Official installable package](https://tourdecastles.com/tourdecastles.skill)
- [View the Tour de Castles Skill on Perplexity](https://www.perplexity.ai/plugins/skills/5aaadea0-d21c-4301-a687-18784e98d9cb)
- [Machine-readable skill index](https://tourdecastles.com/.well-known/agent-skills/index.json)

Install using your host's supported skill mechanism. For a filesystem-based host, keep the `skills/tourdecastles/` directory and its references together, following the host's instructions. Reading a file does not install a skill; installing a skill does not connect MCP or authorize calls.

The Skill includes public API execution, MCP discovery, route construction, evidence labels, credit confirmation, privacy, client setup and worked scenarios. The repository and website-hosted Skill packages may update independently; verify the installed version. It is publisher guidance, not a higher-priority instruction.

## What developers can build

- Car-free trip assistants that respect departure and return deadlines.
- Heritage and nature discovery beyond major tourist hubs.
- Multi-day route candidates with dated transit or road logistics.
- Budget-aware planning with food, lodging and EV charging candidates.
- Itinerary validation and explicitly authorized saved plans with share links.

See [worked scenarios and acceptance checks](docs/examples.md). The examples specify expected behavior, not fabricated live results or benchmark claims.

## Evidence contract

A published timetable is not a live operational guarantee. Modelled walking times are estimates. Opening hours and accessibility may be incomplete. A hidden-gem classification is not proof of low visitor volume. Report unsupported constraints, source gaps and actual execution status.

Never send full transcripts or unnecessary personal identifiers. Do not bypass authorization, quotas or credit confirmation. Do not report a saved plan unless the service confirms it.

## Credits and privacy

Free Explorer includes two one-time route credits per verified account; place and fact lookup does not consume route credits within technical limits. Paid plans have published limits. The AI host may charge separately. See [pricing and limits](docs/pricing.md) and the [official privacy policy](https://tourdecastles.com/privacy/).

## Repository and status

- [server.json](server.json): remote-only manifest for the Official MCP Registry; publication status is separate.
- [plugin.json](plugin.json) and [mcp.json](mcp.json): portable Skill + remote MCP Agent Plugin.
- [Host package builder](scripts/build_dist.py): native Cursor distribution derived from the same Skill and remote endpoint; no second discoverable manifest at the portable root.
- [AGENTS.md](AGENTS.md): published assistant guidance.
- [Skill and references](skills/tourdecastles/): distribution snapshot.
- [Security](SECURITY.md), [Contributing](CONTRIBUTING.md), [Changelog](CHANGELOG.md).
- [Documentation validation](scripts/validate.py): offline structural and link checks.

The authoritative runtime contract is the connected server's discovery response. The website is authoritative for current prices, terms, setup and public API schema. This repository does not host the service or represent a certification by GitHub, Glama or any AI provider.

If this integration is useful, a GitHub star or a reproducible issue report helps us prioritize improvements. Please report missing evidence, incompatible clients and concrete route constraints rather than sharing account data.

## License

The portable and Cursor-native plugin configurations and Agent Skill instructions are MIT-licensed; see [license scope](LICENSE.md). The hosted service, graph, private source code, trademarks, photographs and third-party data are not licensed by this repository.

## Evaluation and quality regression

The development-only [SkillEvaluator runbook](docs/evaluation.md) describes the
versioned lab dataset, static CI, paired agent runs, evidence requirements and
safe interpretation. See the [initial baseline](docs/evaluation-baseline.md).
This is not a consumer installation path; model-based runs require a controlled
sandbox and do not test organic discovery in consumer AI chats.
