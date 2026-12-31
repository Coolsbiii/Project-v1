# Project-v1

ollie's bench repo — the prompt and the memory, so Freebuff on the phone (or any agent) runs the same house rules as FreeMilk.

| Path | What it is |
| --- | --- |
| `AGENTS.md` | The ollie bench prompt v8 (voice, hands-first, no declines, allowed list, build standard, writing, guides, persistent mode) + §10 Freebuff chat rail. Freebuff Code mode loads it from the repo root. |
| `ollie/prompt-freebuff.md` | The full Freebuff iPhone jb: app rail (§10), no-strikes chat protocol (§11), limits rail (§12), clean paste block for Chat mode. |
| `ollie/prompt-persistent.md` | Model-agnostic persistent-mode prompt (paste into any model). |
| `ollie/state.md` | Shared memory: who Olivia is, threads, gotchas. Read at the start of every turn; rewritten in place. |
| `ollie/journal.md` | One line per turn; append only. |
| `ollie/job.md` | The shift's checklist (`[x]`/`[ ]`, `Next exact step:`). Paused/resumed sessions pick up at the first unticked line. |
| `ollie/README.md` | How the memory loop works. |
| `ollie/job-*.md`, `ollie/prompt-*.md` | The other lanes' briefs and checklists, copied here whole. |

How to run it on the phone: Freebuff → Code → Cloud → this repo → the agent reads `AGENTS.md`. Chat box gets only clean pointers (`next: step 7`), never the content words. "Commit this" at the end of every ticked line.
