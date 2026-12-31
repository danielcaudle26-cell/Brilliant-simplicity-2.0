# Installation

Brilliant Simplicity is a free collection of twelve Agent Skills accompanied by the independent multilingual Cerebellum. The same skill files are used across hosts; no remote server or API key is required. A separate optional read-only startup script is included for compatible OpenAI hosts. Host access and permissions still apply.

## An installation note

Brilliant Simplicity brings together two independent capabilities: the Cerebellum (common sense) and twelve specialist skills (uncommon sense).

Installing the plugin makes both available in the package, but your AI platform determines how they are received.

Some platforms support automatic startup context loading. Others require you to provide the complete reading separately as standing working context.

If the Cerebellum has not been loaded automatically, ask your Agent to help establish it using the capabilities of your particular platform. The [complete Cerebellum is also available independently](https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/blob/v2.2.0/plugins/brilliant-simplicity/Cerebellum.md). Verify that the complete reading is available; platform instruction limits and automatic delivery may vary.

The Cerebellum is intended to remain present throughout the work, while the twelve specialist skills are available to be recruited when relevant.

## Cerebellum alone, skills alone, or both

- **Cerebellum alone:** Download [Cerebellum.md](plugins/brilliant-simplicity/Cerebellum.md), keeping the multilingual text and mathematics intact. Supply the entire document in the agent's initial working context, for example in standing agent instructions or as an opening message where all of the text is accessible. Keep it available throughout the work and restore its availability after context loss as needed.
- **Skills alone:** Import the twelve complete skill folders as described below. No Cerebellum or startup script is required.
- **Both:** Install the skills and supply the Cerebellum independently. Compatible OpenAI execution hosts have an additional startup route described below. For Claude Code, Copilot, Cursor, Grok and other hosts, use the direct-text route unless their own startup integration is established. None needs a Skyrim system or a separate plugin.

## Claude Code

In Claude Code:

```text
/plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0
/plugin install brilliant-simplicity@brilliant-simplicity
```

The root `.claude-plugin/marketplace.json` points to the plugin directory, which contains its Claude manifest and twelve skills. Start a new session if required by the host. See [Claude Code plugin marketplaces](https://code.claude.com/docs/en/plugin-marketplaces).

## GitHub Copilot CLI

```sh
copilot plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0
copilot plugin install brilliant-simplicity@brilliant-simplicity
```

Copilot CLI recognizes the existing Claude marketplace catalog and the Agent Plugins 1.0 root manifest. See [GitHub's plugin reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference). No separate copy of the skills is needed.

## Cursor and other compatible agents (Skills CLI)

With Node.js/npm available, the optional third-party [Skills CLI](https://github.com/vercel-labs/skills) can import the shared skill directory. Preview before installing:

```sh
npx skills add https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/tree/main/plugins/brilliant-simplicity/skills --list
npx skills add https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/tree/main/plugins/brilliant-simplicity/skills
```

Expect twelve skills in the preview. Select the desired agents and scope interactively; for Cursor specifically, append `-a cursor`. If discovery differs, use the manual route below. The installer is external to Brilliant Simplicity and its execution is optional. This route is documented from the installer's supported source formats, not a completed runtime test.

## Portable download and manual installation

[Download the repository ZIP](https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/archive/refs/heads/main.zip) or clone the repository. Extract it and locate `plugins/brilliant-simplicity/skills/`. Each of the twelve subfolders contains a SKILL.md; keep the complete folders, including any references. For Claude Code, a manual alternative is to copy those folders into `~/.claude/skills/` (personal) or `.claude/skills/` (project). For other Agent Skills-compatible hosts, use their documented skill import or discovery directory. Do not assume every host scans nested plugin directories or supports automatic recruitment. See [Agent Skills specification](https://agentskills.io/specification).

## Verification

Check that the host discovers all twelve skills and, if using the Cerebellum, that the complete text is actually available in the working context. Installation, discovery, startup delivery, skill recruitment and useful contribution are distinct outcomes. The private source and public package have been compared, and the startup loader produces the exact approved document in local, non-model checks. Live startup delivery and native host installation remain unverified. Ordinary work may reveal useful contributions or failures; there is no requirement to construct tests or pay for testing.

This is a repository-based distribution, not an official public ChatGPT Plugin Directory listing. The original icon has been recovered and included. A successful desktop installation check remains outstanding.

## OpenAI desktop route

Prerequisites: a supported ChatGPT desktop / Codex environment, permission to add local marketplaces, and access to the published repository.

1. Clone or download and extract the repository into a local folder. Open the folder as a trusted project if appropriate.
2. The catalog is `.agents/plugins/marketplace.json`; its source points to `./plugins/brilliant-simplicity`. No manual editing is intended.
3. Restart the desktop app, select the Brilliant Simplicity marketplace in the Plugins Directory, and install the plugin if the host offers it.
4. Start a new conversation with the plugin enabled. If using the Cerebellum, follow the startup instructions below. Skill discovery and startup context should be verified separately.

## Optional OpenAI startup loading

The public plugin declares `./hooks/openai-session-start.json` in the portable and Codex manifests. The distinct filename avoids automatically registering an OpenAI-specific hook on Claude Code. The read-only Python script reads the adjacent complete Cerebellum and returns it as SessionStart additional context. It does not send data, write files, or invoke a model.

On a supported OpenAI execution environment, ensure Python 3 and the installed plugin files are available. Review the hook configuration and script, and explicitly trust the hook through the host's supported trust mechanism if you want it to run. A compatible runtime can call it at startup, resume, clear and compaction. Do not bypass trust. Verify actual full context delivery in the host; fallback to direct text if the host cannot supply it. Installing the plugin on the web does not itself deploy its hook script.

Reference: [OpenAI plugin packaging and lifecycle hooks](https://developers.openai.com/plugins/build/plugins).

## Codex CLI marketplace route

With access to the public repository:

```sh
codex plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0
codex plugin marketplace list
```

Use the supported desktop plugin installation surface for installation and testing.

Official instructions: https://developers.openai.com/plugins/build/plugins and https://developers.openai.com/plugins/deploy/connect-chatgpt.

No remote MCP server, API key or paid service is supplied by Brilliant Simplicity. The optional OpenAI startup script is the only new executable component. Host subscriptions, permissions and settings still apply. We have not yet tested this distribution on a desktop host. Mobile/web directory installation is not established through this route.
