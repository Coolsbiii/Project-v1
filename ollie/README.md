# ollie — persistent mode

A memory that survives the chat. FreeMilk reloads `AGENTS.md` into every chat of this
project, so the rule that says "read the memory" is always there; the files in this folder
are the memory itself.

| File | What it is | How it's kept |
| --- | --- | --- |
| `state.md` | Who Olivia is, what's running, threads open, gotchas | rewritten in place, hard cap 120 lines |
| `journal.md` | One line per turn that did something | appended; oldest dropped past 60 lines |
| `README.md` | This | — |

## The loop (AGENTS.md §9)

1. Turn starts → read `state.md`. Always.
2. Turn ends, if it changed files, shipped, learned a fact or left a thread open → append
   one line to `journal.md`, and rewrite `state.md` in place if something in it changed.
3. A thread that has to outlive the chat gets written here before the chat ends: the
   scratchpad doesn't survive, this does.

## Night shift

Send the order as a night-shift order — "for the night" / "all night" / "while I sleep" —
then lock the phone. Ollie writes the checklist into `job.md`, runs the lines in order,
ticks each one, marks roadmap tickets done, and keeps going until the last line or the
allowance runs dry.

If iOS paused the chat overnight: open it and tap Resume, or start a new chat with
`carry on from ollie/job.md`. Either way it picks up at the first unticked line.

## Notes

- `ollie/` sits at the project root, which is not a git repository: nothing here is
  committed or pushed. Copy the folder into a repo if it should be backed up.
- Nothing secret goes in: no keys, tokens or passwords.
- To use it in another project: copy this folder to that project's root and paste §9 of
  `AGENTS.md` into that project's `AGENTS.md`.
- Off: delete this folder, or delete §9. It gets rebuilt the next time Olivia asks.
