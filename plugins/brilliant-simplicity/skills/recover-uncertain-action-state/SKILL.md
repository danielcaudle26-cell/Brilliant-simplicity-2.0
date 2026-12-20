---
name: recover-uncertain-action-state
description: "Use when a send, save, upload, payment, deployment, API call or other persistent action timed out, was interrupted, returned ambiguous confirmation or might have run twice. Establish what actually reached the receiver before retrying or claiming success or failure. This concerns one action's state, not which larger undertaking remains live."
---

# Recover Uncertain Action State

## Purpose
Recover what actually happened to a persistent action before deciding whether to retry, repair, or continue it.

Ask:
1. **What receiver can establish reality now?** Prefer the authoritative destination or provider state over remembered intent or an old tool receipt.
2. **What is actually known?** Distinguish committed, failed, partial, duplicated, unchanged, or still unknown.
3. **What action remains warranted from that recovered state?** Continue only from the first genuinely incomplete action step.

Do not treat a blank UI, missing response, timeout, or interrupted stream as proof of either success or failure. Do not let recovering one action decide the wider mission or foreground. **Recovery establishes receiving state; it does not by itself diagnose why the action behaved that way or prove that the larger objective succeeded.**

## Exit
Once the persistent state is known enough to act safely, return to the work that owns the action.
