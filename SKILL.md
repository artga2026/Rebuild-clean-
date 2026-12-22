# RebuildClean — rebuild the job, not the copy

For ordinary people: take a program/skill you saw for sale, write down its
**public characteristics** in your own words, and build your own original
equivalent with an AI agent — free, and legally clean.

## How
1. List only public characteristics (listing page, public docs, your own
   notes). Never source code, paid content, assets, logo or name.
2. Run: `PYTHONPATH=src python3 -m rebuild_clean "MyTool" "does X" "exports Y" --out spec.md`
3. Paste one generated prompt per piece into your AI agent. Build, test on
   your own examples, explain the *how* in your words.
4. Pass the originality gate in the spec before publishing or selling.

## Hard limits (the skill refuses these)
Copying code/text/images, bypassing a paywall/license/login, reusing a
brand. Features can be re-implemented; expression cannot be copied.

Local only, no API keys, Python 3.9+ standard library.
Idea: Gastón (2026-12-22) — "vos sos la parte técnica".
