# Session note — Grandma's Funniest One-Liner

- Contest: "Grandma's Funniest One-Liner"
- Slug: `u-quiet-sparrow-22-9206-grandma-s-funniest-one-liner-5888f37e`
- Repo (planned, not created): `yangguang155/makefun-x-grandma-one-liner`
- Gate: program writes `/output/entry.txt`, UTF-8, single line, 1–120 characters.

## Process

Judge criteria, in order: (1) it reads as a grandma's text message; (2) the joke lands; (3) her voice; (4) it works in one read; (5) freshness.

Eight drafts were blind-judged pairwise against 3 decoys by the criteria above: draft G5 won 10-0. A mutation round then rewrote the winner several ways and blind-judged the variants against the original and the decoys: variant V2 won 8-0, 3-0 against the decoys, and V2 became the final entry.

Winning text (verbatim, 117 characters):

> Your cousin posted 47 baby photos. I liked 3. He called: 'You mad?' Sweetie, even Jesus only needed one good picture.

## Why it won

The numbers do the setup — 47 baby photos posted, only 3 liked — so grandma's restraint is on the record before she speaks. "He called: 'You mad?'" compresses the cousin's wounded pride into a four-word scene, and "Sweetie" turns the line fully into her voice just before the punchline. "Even Jesus only needed one good picture" lands in one read: affectionate, a little ruthless, and exactly the comparison a grandma would reach for. It beat the other drafts on joke, voice, and freshness without needing a second read or any explaining.

## Build / verification

Built locally in `~/workspace/makefun/entries/x-grandma-one-liner/` with four files: `main.py` (stdlib only, ENTRY constant verbatim, docstring explaining why the line works, asserts single line and 1–120 characters (the gate), writes `$MAKEFUN_OUTPUT_DIR/entry.txt` defaulting to `/output`, UTF-8, no trailing newline, and prints the entry), `README.md` (make.fun badges for this slug and repo `yangguang155/makefun-x-grandma-one-liner`, final text, judge criteria, quality-gate record, run instructions), `LICENSE` (MIT, copied from `x-cat-out-of-office`), and this `SESSION.md`.

Verified by running `main.py` with `MAKEFUN_OUTPUT_DIR` pointed at a temp directory: output `entry.txt` is byte-identical to the winning text, 117 characters / 117 UTF-8 bytes, single line, no trailing newline.

## Status

Local entry directory only. No GitHub repository created and nothing submitted to make.fun; those are separate steps.
