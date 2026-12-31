# Remote MCP authentication

Production endpoint: https://app.tourdecastles.com/mcp/me

Use Streamable HTTP with OAuth 2.0 in a compatible client. Personal tokens are an alternative where supported. Use the [official connection guide](https://tourdecastles.com/tools/byom/) and [account connection page](https://app.tourdecastles.com/connect). The client must implement compatible remote MCP authorization and metadata discovery. No generic client ID or secret is published here.

## Expected flow

1. An unauthenticated protected request receives an authorization challenge.
2. The client discovers protected resource and authorization server metadata.
3. The client performs its supported registration and consent flow.
4. The client obtains authorization and initializes MCP.
5. The client discovers tool schemas and calls only permitted tools.

Keep personal credentials in the secure host-managed authorization flow; report OAuth interoperability defects as such. A previously authorized connection succeeding does not prove a new dynamic registration or refresh flow works.

## Troubleshooting

| Symptom | Action |
| --- | --- |
| 401 | Follow the authorization challenge; check token expiry and intended resource |
| 403 | Check scope and permissions; do not bypass denial |
| Registration/schema validation failure | Capture redacted client version, response field and protocol step; report privately if sensitive |
| 429 | Respect Retry-After and published limits |
| Missing tool | Inspect runtime discovery; use a supported alternative |
| Credits required | Show the offer and ask the traveller before confirming |

Revoke access through the account connection settings or the AI host. Never put tokens, OAuth client secrets or full traces in public issues. See [SECURITY.md](../SECURITY.md) and [client setup reference](../skills/tourdecastles/references/client-setup.md).
