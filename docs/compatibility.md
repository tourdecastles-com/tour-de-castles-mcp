# Installation formats and verification

A Skill is a directory of instructions; a portable plugin is a host-specific delivery format. They are separate from OAuth and runtime tool execution.

| Host | Supported delivery to try | Evidence |
|---|---|---|
| Agent Plugins compatible import | Root portable manifest + canonical `streamable-http` remote | Spec 1.0.0; host acceptance separately required |
| Cursor / Grok Build | Native Cursor manifest, `mcp.cursor.json` with `http` | Existing native configuration; host acceptance separately required |
| Codex | Standalone Skill or compatible plugin loader | Static profile passes 8 KB read budget; no live invocation tested |
| OpenClaw | Standalone Skill, references together; authorize separate supported MCP if available | Static read budget passes; portable plugin profile still has limitations |
| OpenCode | Standalone Skill under `.opencode/skills/tourdecastles/` | Static skill profile loads; not a native JS/TS plugin |
| Pi | Standalone Skill using runtime skill installation/loading, preserve references | Static skill profile loads; portable manifest is not a Pi package |

## OpenCode setup (manual, not an automatic installation)

Copy the reviewed Skill directory and its references under a supported local skill directory. With user approval merge this example into the current OpenCode configuration, preserving all other servers and settings:

```json
{
  "$schema": "https://opencode.ai/config.json",
  "mcp": {"servers": {"tour-de-castles": {
    "type": "remote", "url": "https://app.tourdecastles.com/mcp/me"
  }}}
}
```

Authorize in the host, verify the available tools, and begin with a permitted read-only lookup. No credits or saves are authorized by setup. Consult [skills](https://opencode.ai/docs/skills/) and [MCP guidance](https://opencode.ai/docs/mcp-servers/). Runtime compatibility is untested.

## Pi and OpenClaw

Use the standalone Skill installation method documented for the installed host version. Keep references with the Skill. Pi's package format is not interchangeable with Agent Plugins; do not install an unreviewed bridge to simulate MCP support. When a supported remote connector is unavailable, choose sufficient public evidence. OpenClaw's standalone profile now fits its tested read budget; the plugin profile is not certified. No new distribution/package manager dependency is introduced.

## Scanner discrepancy

The [Agent Plugins v1.0.0 transport specification](https://agent-plugin.org/en/plugin-authors/mcp-servers) explicitly requires `streamable-http` for this remote. The native Cursor form uses `http`; `server.json` is the MCP registry form. Preserve the separate native and portable manifests and one remote per format. SkillEvaluator 1.5.0 reports the portable value as invalid and warns of duplicate declarations. Treat the raw report as failing until the tool or package representation is corrected; no broad waiver. The two formats do not authorize any extra endpoint or access. The aggregate security risk in the repository also needs review; standalone Skill already passes the required scan. Static checks do not replace runtime acceptance.
