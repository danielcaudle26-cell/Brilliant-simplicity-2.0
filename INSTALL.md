# Installation

Brilliant Simplicity is a free collection of twelve Agent Skills. The same skill files are used across hosts; no remote server, API key or executable script is supplied. Host access and permissions still apply.

## Claude Code

In Claude Code:

```text
/plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0
/plugin install brilliant-simplicity@brilliant-simplicity
```

The root `.claude-plugin/marketplace.json` points to the plugin directory, which contains its Claude manifest and twelve skills. Start a new session if required by the host. See [Claude Code plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces).

## Portable download and manual installation

[Download the repository ZIP](https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/archive/refs/heads/main.zip) or clone the repository. Extract it and locate `plugins/brilliant-simplicity/skills/`. Each of the twelve subfolders contains a SKILL.md; keep the complete folders, including any references. For Claude Code, a manual alternative is to copy those folders into `~/.claude/skills/` (personal) or `.claude/skills/` (project). For other Agent Skills-compatible hosts, use their documented skill import or discovery directory. Do not assume every host scans nested plugin directories or supports automatic recruitment. See [Agent Skills specification](https://agentskills.io/specification).

## Verification

Check that the host discovers all twelve skills. Try an ordinary task and a task where a relevant skill could help, without naming the skill. Separately test explicit invocation if supported. Installation, discovery, automatic recruitment and useful contribution are distinct outcomes. These routes have been structurally prepared but native host installation and automatic recruitment have not yet been verified. No paid testing is required by the project.

This is a repository-based distribution, not an official public ChatGPT Plugin Directory listing. The original icon has been recovered and included. A successful desktop installation check remains outstanding.

## OpenAI desktop route

Prerequisites: a supported ChatGPT desktop / Codex environment, permission to add local marketplaces, and access to the published repository.

1. Clone or download and extract the repository into a local folder. Open the folder as a trusted project if appropriate.
2. The catalog is `.agents/plugins/marketplace.json`; its source points to `./plugins/brilliant-simplicity`. No manual editing is intended.
3. Restart the desktop app, select the Brilliant Simplicity marketplace in the Plugins Directory, and install the plugin if the host offers it.
4. Start a new conversation with the plugin enabled. Try a task where weighing evidence or developing understanding genuinely matters. Also try an ordinary task that does not need specialized support. Check actual useful behavior, not merely whether a skill is named.

## Codex CLI marketplace route

With access to the public repository:

```sh
codex plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0
codex plugin marketplace list
```

Use the supported desktop plugin installation surface for installation and testing.

Official instructions: https://developers.openai.com/plugins/build/plugins and https://developers.openai.com/plugins/deploy/connect-chatgpt.

No remote MCP server, API key, paid service or executable script is supplied by Brilliant Simplicity. Host subscriptions, permissions and settings still apply. We have not yet tested this distribution on a desktop host. Mobile/web directory installation is not established through this route.
