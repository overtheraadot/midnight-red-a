# The Flaky Test Did It

make.fun entry for **Midnight Red Build: Funniest Agent Excuse**
(`u-gentle-badger-68-midnight-red-build-funniest-agent-3912da1b`).

## The line

> The flaky test passes all day and only fails at midnight — it knows I'm the only one awake to explain it.

Character count: **105** (within the 1–180 character gate, single line).

## How to run

```sh
python3 main.py
```

This writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`
(default `/output/entry.txt`), creating the directory if needed.
The program self-checks the gate first: non-empty, at most 180
characters, a single line, valid UTF-8. It is deterministic —
every run writes the same bytes.
