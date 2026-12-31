# Brilliant Simplicity 2.2.0 — Uncommon Sense

A free, portable collection of 12 skills for AI-assisted understanding, judgment, action and learning, accompanied by the independent multilingual Cerebellum. The skills support independent reasoning, not a compulsory workflow. No external server, separate account, or other plugin is required by these skills.

## An installation note

Brilliant Simplicity brings together two independent capabilities: the Cerebellum (common sense) and twelve specialist skills (uncommon sense).

Installing the plugin makes both available in the package, but your AI platform determines how they are received.

Some platforms support automatic startup context loading. Others require you to provide the complete reading separately as standing working context.

If the Cerebellum has not been loaded automatically, ask your Agent to help establish it using the capabilities of your particular platform. The [complete Cerebellum is also available independently](https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/blob/v2.2.0/plugins/brilliant-simplicity/Cerebellum.md). Verify that the complete reading is available; platform instruction limits and automatic delivery may vary.

The Cerebellum is intended to remain present throughout the work, while the twelve specialist skills are available to be recruited when relevant.

## What it offers

The collection includes recognizing consequential relationships, following evidence, understanding mechanisms, judging worthwhile actions, finding useful capabilities, carrying meaning between contexts, continuing live work, learning from encounters, realizing consequential change, rebasing stale mutations, recovering uncertain action state, and releasing finished scaffolding.

Brilliant Simplicity emerged from practical collaboration and has shown useful contributions in that setting. It is not a guarantee of correct results or an established improvement in every task or model. Ordinary reasoning is often enough; the skills are available when they can contribute.

## Three ways to use it

- **Cerebellum alone (common sense):** [Open or download the multilingual Cerebellum](plugins/brilliant-simplicity/Cerebellum.md). Supply the entire document at the outset as working context for your agent. It is independent of this plugin and any particular project.
- **Brilliant Simplicity alone (uncommon sense):** Import the twelve folders in [skills/](plugins/brilliant-simplicity/skills) using your host's skill installation method. The original activation descriptions and skill bodies are unchanged.
- **Both together:** Install the plugin or import the twelve skills, and make the full Cerebellum available from the outset. On a compatible OpenAI execution host, the bundled, opt-in, read-only startup hook can supply the text at session start and supported resume, clear and compaction boundaries. The host must have the script files, Python 3, and the user's hook trust. Otherwise supply the document directly in initial working context; installing skills alone does not load it.

The Cerebellum does not need to recognize a specialist trigger to contribute. The skills continue to be available separately when relevant.

**Verification status:** All twelve skill texts and the Cerebellum were checked against the approved private 2.2.0 source. The loader's exact output was verified locally without invoking a model. Actual automatic context delivery, continued use by an agent, public desktop installation and cross-host recruitment are not established by these checks. This is not an official ChatGPT mobile/web directory listing.

## Installation

- **Claude Code:** `/plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0` then `/plugin install brilliant-simplicity@brilliant-simplicity`.
- **Codex:** `codex plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0`, then use the supported plugin installation surface.
- **GitHub Copilot CLI:** `copilot plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0` then `copilot plugin install brilliant-simplicity@brilliant-simplicity`.
- **Cursor and other compatible agents:** `npx skills add https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/tree/main/plugins/brilliant-simplicity/skills` (third-party Skills CLI; preview with `--list`).
- **Manual installation:** [download the repository ZIP](https://github.com/danielcaudle26-cell/Brilliant-simplicity-2.0/archive/refs/heads/main.zip), extract it, and import or copy the twelve folders under `plugins/brilliant-simplicity/skills/` according to your host's instructions.

See [INSTALL.md](INSTALL.md) for details, including manual installation and verification. The installation guide distinguishes package discovery, startup context delivery and use.

## Purpose, licensing and feedback

Read [The Spirit of Brilliant Simplicity](PURPOSE.md). The original written skills, manifests and accompanying original documentation are licensed under [Apache 2.0](LICENSE), to the extent of the owner's licensable rights; see [NOTICE](NOTICE). Third-party materials and artwork are excluded unless expressly licensed. The original work is intended to be free of charge. The license permits adaptation, redistribution and commercial use subject to its terms.

We welcome independent discoveries, beneficial applications, candid feedback and proposed improvements. See [CONTRIBUTING.md](CONTRIBUTING.md). No guarantee of results or ongoing support is made.
