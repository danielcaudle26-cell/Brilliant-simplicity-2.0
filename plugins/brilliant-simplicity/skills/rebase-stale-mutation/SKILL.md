---
name: rebase-stale-mutation
description: "Use when a prepared patch, replacement, edit bundle or transaction was based on an earlier receiver state and the destination may have changed before execution, including concurrent edits or version conflicts. Reconcile the still-warranted change with the actual current receiver. Not for abandoned candidates; if an action may already have committed, recover that state first."
---

# Rebase Stale Mutation

## Purpose
Prevent a valid old candidate from becoming an invalid new overwrite when the receiver has advanced.

Ask:
1. **Which receiver state produced the candidate?** Keep its parent identity/version explicit.
2. **Has the authoritative receiver changed?** If not, the candidate may remain valid.
3. **If it changed, what still belongs?** Re-read the current receiver and rebuild/rebase only the intended delta onto that state.

If the authoritative current receiver cannot be read or safely reconstructed, the candidate cannot be truthfully rebased. Hold the mutation or use a supported owner-side path; do not substitute the stale parent for current state.

Do not update only an expected version number on an old complete candidate. Do not treat newer receiver state as a rollback target merely because the older edit is still desirable.

For whole-file replacements or broad mutations, receiver advancement invalidates the old complete snapshot unless the owning system explicitly guarantees merge-safe semantics.

## Exit
When the mutation candidate is derived from the actual current receiver—or has been abandoned—return to ordinary execution.
