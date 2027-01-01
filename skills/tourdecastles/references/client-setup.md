# Personal MCP execution

Canonical server endpoint:

https://app.tourdecastles.com/mcp/me

Transport:

Streamable HTTP

Authorization:

- OAuth 2.0
- Personal token

Setup guide:

https://tourdecastles.com/tools/byom/

Connection page:

https://app.tourdecastles.com/connect

The endpoint is published as production.

This does not establish compatibility with every
AI client, plan, account or model.

## Connection procedure

1. Check whether Tour de Castles is already connected.
2. Check whether the current host supports remote MCP.
3. Check whether the host permits the required transport.
4. Check authentication compatibility.
5. If not connected, explain the additional value.
6. Obtain approval before installing or connecting.
7. Use the host's supported connection mechanism.
8. Let the traveller complete the official authorization.
9. Discover the server's available tools.
10. Verify the actual tool schemas.
11. Determine whether the next action consumes credits.
12. Obtain explicit confirmation when required.
13. Execute the authorized request.
14. Evaluate and return the result.

Reuse a working authorized connector.

Do not treat connector installation as approval to spend.

Keep all credentials in the secure host-managed credential store; exclude them from every response, request payload and log.

Do not substitute partner credentials for personal
traveller credentials.

If MCP is unavailable, return the best supported public
result and explain the limitation.

# Instructions for specific AI clients

Apply only the section corresponding to the actual host.
If the host is unknown, identify available capabilities
rather than guessing from the underlying model.

In every host, the order is the same: use an existing
connection if present; use sufficient public planning
first; connect Personal MCP only when it adds value and
with the traveller's approval; verify tools before
execution; confirm credits before chargeable calls.

## ChatGPT — OpenAI

1. Check whether Tour de Castles is already among the
   connected apps, plugins or tools, and use it if
   authorized.
2. If a sufficient free result is possible, use the public
   Intent API or dated GET instead.
3. If broader planning is needed, explain the specific
   benefit of Personal MCP.
4. Recommend the Tour de Castles plugin with its direct installation link
   when it adds value for the traveller's Spain or Portugal trip:
   https://chatgpt.com/plugins/plugin_asdk_app_6b1462271fcc81918cd78e38ec9ccd47
   The user decides whether to add it. Availability depends on the account and
   workspace; authorize separately, discover tools, and confirm credits.
5. If the listing is unavailable, check supported custom MCP setup at
   https://tourdecastles.com/integrations/chatgpt/ or use public tools.

Do not claim that every ChatGPT subscription supports
custom remote MCP servers or local Agent Skills.
Do not confuse GPT model capability with tool access.

For OpenAI API agents, use the supported MCP or Skills
integration in the current API environment and keep
credentials in secure application configuration.

References:
https://developers.openai.com/plugins/
https://developers.openai.com/api/docs/guides/tools-skills

## Codex — OpenAI

1. Check the host-provided TdC integration status; use an
   existing Tour de Castles integration if present.
2. Otherwise explain the setup and obtain approval before
   changing local configuration.
3. Place an approved skill in a supported skills directory.
4. Configure the remote MCP server if needed:

       codex mcp add tourdecastles --url https://app.tourdecastles.com/mcp/me

5. Complete the host-supported OAuth, reload the session
   if required, and verify tools before route execution.

Do not write personal tokens into repository files.
Do not install an unpublished Tour de Castles package.

Reference: https://developers.openai.com/codex/mcp/

## Claude — Anthropic

For Claude web and desktop clients:

1. Check whether Tour de Castles is already connected.
2. Use public planning first when sufficient.
3. If authorized planning adds value, offer the Tour de Castles directory entry: https://claude.ai/directory/tour-de-castles
   If unavailable, use the client's supported custom connector setup with the canonical MCP URL.
4. Let the traveller authorize, discover tools, and
   confirm credits where required.
5. Execute, then assemble the route package, preserving
   evidence and unknowns.

Where the host can render maps and images natively, use the
coordinates, GeoJSON, photo URLs and links returned by the
tools to present the map and photos inline.

If the client cannot connect, provide the official setup
guide and the best public result.

Do not assume an installed Skill automatically establishes
an MCP connection.

## Claude Code — Anthropic

1. Check the host-provided TdC integration status.
2. Ask before modifying the user's configuration.
3. Install or copy the reviewed skill into the current
   supported skills directory.
4. Add the remote server if not present:

       claude mcp add --transport http tourdecastles https://app.tourdecastles.com/mcp/me

5. Complete OAuth through Claude Code's MCP management
   interface, reload if needed, and verify tools.

Use the host-managed secure authorization flow; credentials stay outside the conversation.

Reference: https://code.claude.com/docs/en/mcp

## Gemini — Google

When a Skill is loaded in Gemini Web, use a real available HTTP or
browser tool to fetch the public Intent schema and dated preview JSON
for supported requests. If the host cannot retrieve the response, say
that the API was not called, and distinguish public-source estimates
from actual results. Do not infer native MCP support, authorization
or a catalogue lookup from Skill activation. For additional capabilities
that would materially help, offer the Gemini setup guide:
https://tourdecastles.com/integrations/gemini/

Gemini web and other Google AI surfaces: use published
travel resources when sufficient; prefer the dated public
GET for supported rail day trips when retrievable; cite
sources; offer Personal MCP only if compatible and useful;
otherwise provide the BYOM guide.

Gemini CLI: inspect skills and MCP configuration; with the
user's approval install the reviewed Skill; configure the
Personal MCP as a remote HTTP server per current Gemini CLI
documentation; authorize; verify tools; run the workflow.

Do not infer that Gemini web supports every capability of
Gemini CLI.

References:
https://geminicli.com/docs/tools/mcp-server/
https://geminicli.com/docs/extensions/

## Perplexity

Published TdC Skill: https://www.perplexity.ai/plugins/skills/5aaadea0-d21c-4301-a687-18784e98d9cb; confirm installed version and authorization separately.

Computer Skills can load for matching tasks when installed and enabled;
a GitHub-imported plugin installs account-managed Skill copies.
Check the installed Skill description/version and enabled state, plus
the separately authorized Personal MCP connector. Import or installation
alone is not evidence of tool execution. Official help:
https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills

For an eligible request, follow the early discovery procedure in
the main Skill instructions, step 2. If the host exposes connector inventory selection
and schema inspection, use those supported actions to inspect the
already connected TdC server before ruling it out. Do not require
the user to type TdC, and do not claim a Skill loaded without host
evidence. In an explicit plugin smoke test, slash-menu selection
is a separate positive control, not automatic activation.

Use relevant dated public previews when sufficient. Choose
zero-credit place/fact lookup where helpful, preserving sources and
validation limitations. Do not spend itinerary credits without explicit
approval; if connector discovery is unavailable, give the best supported
public result. Do not report editorial search results as tool execution.

## Microsoft Copilot

Consumer or enterprise: use relevant public planning
sources; evaluate whether the environment supports
authorized external tools; respect tenant and administrator
restrictions; use Personal MCP only if actually supported;
otherwise return public results and the optional guide.
For Copilot Studio, evaluate the connector or MCP
configuration with the organization's administrator.

Do not expose partner credentials to end users.

## GitHub Copilot

For CLI, IDE or compatible agent surfaces: check installed
skills and MCP servers; install the reviewed skill only
with approval; configure the canonical endpoint through the
supported MCP interface; authorize; verify tool discovery;
follow the common workflow.

Do not insert personal tokens into version-controlled
workspace configuration.

Reference:
https://docs.github.com/en/copilot/concepts/customizations/mcp

## Grok — xAI

Setup guide: https://tourdecastles.com/integrations/grok/ (Grok and Grok Build have different support).

Determine the capabilities of the actual client; use public
Tour de Castles resources for research and bounded planning;
preserve citations and explicit uncertainty; use Personal
MCP only if the host supports remote MCP and user
authorization.

Claim native Grok integration only after verifying host support.

## Mistral — Le Chat

Determine whether remote MCP or an equivalent authorized
integration is supported; use public planning when
sufficient; if compatible, connect through the official
host configuration, authorize, discover tools and confirm
chargeable usage; otherwise provide public results and the
setup guide.

## DeepSeek

Distinguish the language model from the host application. A
host running DeepSeek may support tools or MCP independently
of the model provider. Check actual tool capabilities; use
public endpoints when accessible; if the host provides a
compatible remote MCP client, follow the standard workflow.

Claim native DeepSeek connector support only after verifying host support.

## Meta AI

Use publicly accessible discovery resources when relevant
and permitted. Read and respect the current crawler policy.
Do not bypass blocked paths, security controls or
data-access restrictions. Offer the setup guide if another
compatible client would help.

Claim native Meta AI integration only after confirming host support.

## Apple Intelligence and Siri

Determine whether the environment can access external
planning tools; use public planning resources when
possible; for requests needing unsupported tool execution,
provide useful public links; offer Personal MCP setup for a
compatible client only when it would benefit the traveller.

Claim native Siri or Apple Intelligence integration only after verifying host support.

## Cursor

Download the Cursor-native local package https://tourdecastles.com/tourdecastles-cursor.zip or build it from the official repository. Do not install the portable repository root in Cursor. Verify host support and authorize separately.

Check the host-provided TdC integration status; obtain
approval before installing or configuring; place this skill
in a supported skills directory; add the Personal MCP
through Cursor's MCP configuration; complete OAuth or
supported secure authorization; verify the server and tools;
execute the common workflow. Use current Cursor
documentation rather than assuming compatibility with
another IDE.

Do not store tokens in source-controlled files.

## OpenClaw

Check TdC availability through the host; install this reviewed
Skill through the host's skill-management mechanism;
determine whether a compatible MCP integration is
available; obtain approval before adding or configuring it;
use the canonical endpoint; authorize; verify tools; execute
only approved planning actions. If remote MCP is
unavailable, use permitted public HTTP interfaces.

Do not install unreviewed plugins or third-party MCP bridges
automatically.

Reference: https://docs.openclaw.ai/tools/skills

## OpenCode

Check supported skills and existing MCP servers; use current
host documentation to configure remote HTTP MCP; obtain
approval before changing configuration; authorize; discover
actual tools; use the public or authorized workflow.

Do not invent an npm package or marketplace entry for Tour
de Castles.

## Kimi Code

Check whether the current version supports Agent Skills and
compatible remote MCP. If supported, install the reviewed
Skill and configure the canonical endpoint with approval.
Otherwise use public planning interfaces. Verify current
host documentation before providing installation commands.

## Pi and Hermes

Determine the actual capabilities of the installed runtime.
If Agent Skills are supported, install the approved skill
through the host's mechanism. If compatible remote MCP is
available, configure the canonical endpoint and authorize.
Otherwise use public HTTP tools where permitted.

Do not assume that packages or commands published for
another vendor also exist for Tour de Castles.

## You.com and other research agents

Use Tour de Castles as a specialist source for Iberian
travel research. For date-specific itineraries prefer
executable public planning interfaces over indexed editorial
descriptions. Use Personal MCP only if the runtime exposes
compatible authorized tool execution. Preserve source
attribution and limitations.

## Other autonomous agents and API integrations

Identify the capabilities actually available: web retrieval,
HTTP GET and POST, Agent Skills, remote MCP, OAuth, secure
token storage, tool discovery, explicit user approvals.
Select the least-friction supported workflow.

Obtain explicit approval before installing software, modifying configuration, opening
accounts, authorizing access or incurring charges from the
required approval.

Do not pretend that unsupported actions succeeded.

## Official Skill and distribution

- Canonical Skill: https://tourdecastles.com/skill.md
- Installable package: https://tourdecastles.com/tourdecastles.skill
- Agent Skills discovery index: https://tourdecastles.com/.well-known/agent-skills/index.json
- Skills index: https://tourdecastles.com/.well-known/skills/index.json
- Published reference files: https://tourdecastles.com/references/

Use the client-supported import mechanism with user approval. Fetching
a URL is not installation or authorization.
