# Registry publication runbook

Manifest: [server.json](../server.json). The name matches the existing Glama namespace and the domain-based identity `com.tourdecastles.app/tour-de-castles`. Version 1.0.0 matches the published server card at the snapshot date. The manifest is not evidence that the official registry has accepted it.

Use the [official remote-only publishing quickstart](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/quickstart.mdx#remote-only-servers). No npm package is required.

1. Verify the manifest schema against the publisher tool.
2. Verify control of app.tourdecastles.com through supported [domain authentication](https://github.com/modelcontextprotocol/registry/blob/main/docs/modelcontextprotocol-io/authentication.mdx#http-authentication). Keep the signing private key outside this repository.
3. Use `mcp-publisher validate`, authenticate with the appropriate namespace, and publish after review. Do not publish a second identity merely to bypass verification.
4. Verify the exact name via the [official registry API](https://registry.modelcontextprotocol.io/v0.1/servers?search=com.tourdecastles.app%2Ftour-de-castles).
5. Check the [GitHub MCP Registry](https://github.com/mcp) separately. Inclusion and synchronization are not guaranteed.

Do not commit signing keys, OAuth tokens or claims that registration succeeded until the relevant registry confirms it. Automated publication should be added only after namespace ownership and a secure credential strategy are established.
