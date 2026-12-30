# Brilliant Simplicity — Uncommon Sense

The accompanying [Cerebellum](Cerebellum.md) is common sense: independent, resident working material. The twelve Brilliant Simplicity skills provide specialist depth when relevant. Neither depends on the other, and neither requires the Skyrim Project.

## Use the Cerebellum

Read the complete document at the outset and keep it available throughout work, reasoning from its relationships rather than repeatedly reciting them. It can be used by itself in any agent environment that accepts the text as working context.

The OpenAI package includes a read-only SessionStart hook for hosts that support plugin lifecycle hooks, have the packaged files and Python 3 available, and allow the user to review and trust the hook. The hook supplies the full document at startup and the supported resume, clear and compaction boundaries. It does not change any of the specialist skill triggers. It reads only the adjacent packaged document, makes no network requests or writes, and cannot establish that a model subsequently used the material.

Installing or enabling the plugin does not itself trust the hook or establish context delivery. Where startup hooks are unavailable or not trusted, supply the exact standalone document directly in the host's initial working context (for example, standing agent instructions or an opening message where the full text is accessible). Keep the existing specialist skills available independently. No skill activation is required to read the standalone document.

No account, external service or project knowledge is needed to use the document.

The public distribution explicitly registers `hooks/openai-session-start.json` in the OpenAI manifests rather than using the default cross-host `hooks/hooks.json` location. Other hosts should use the direct-text route unless their own startup integration is separately established.
