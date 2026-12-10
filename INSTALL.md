# Installation — release candidate

This is a planned repository-based distribution, not an official public ChatGPT Plugin Directory listing. The original icon has been recovered and included. A successful desktop installation check remains outstanding.

## Supported desktop route

Prerequisites: a supported ChatGPT desktop / Codex environment, permission to add local marketplaces, and access to the published repository.

1. Clone or download and extract the repository into a local folder. Open the folder as a trusted project if appropriate.
2. The catalog is `.agents/plugins/marketplace.json`; its source points to `./plugins/brilliant-simplicity`. No manual editing is intended.
3. Restart the desktop app, select the Brilliant Simplicity marketplace in the Plugins Directory, and install the plugin if the host offers it.
4. Start a new conversation with the plugin enabled. Try a task where weighing evidence or developing understanding genuinely matters. Also try an ordinary task that does not need specialized support. Check actual useful behavior, not merely whether a skill is named.

## Codex CLI marketplace route

After the final repository exists and is accessible:

```sh
codex plugin marketplace add danielcaudle26-cell/Brilliant-simplicity-2.0
codex plugin marketplace list
```

Use the supported desktop plugin installation surface for installation and testing. The repository remains private during preparation.

Official instructions: https://developers.openai.com/plugins/build/plugins and https://developers.openai.com/plugins/deploy/connect-chatgpt.

No remote MCP server, API key, paid service or executable script is supplied by Brilliant Simplicity. Host subscriptions, permissions and settings still apply. We have not yet tested this distribution on a desktop host. Mobile/web directory installation is not established through this route.
