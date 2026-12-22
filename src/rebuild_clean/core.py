"""RebuildClean: turn PUBLIC characteristics of a tool into an original build spec.

Clean-room rule: only what anyone can see (public listing, docs, your own
notes from using it). Never source code, paid content, assets, branding,
or anything behind a paywall/login you do not own.
"""
from __future__ import annotations
import re

BLOCKED = [
    (r"copiar?\s+(el\s+)?c[oó]digo|copy\s+(the\s+)?(source\s+)?code", "copying source code"),
    (r"saltar?\s+(el\s+)?(paywall|pago|licencia)|bypass\s+(the\s+)?(paywall|license|payment)", "bypassing a paywall/license"),
    (r"clonar?\s+(la\s+)?marca|usar\s+su\s+logo|use\s+their\s+(logo|brand)", "reusing their brand/logo"),
    (r"descargar?\s+el\s+contenido\s+pago|download\s+paid\s+content", "taking paid content"),
]

def check_request(text: str) -> list[str]:
    return [label for pat, label in BLOCKED if re.search(pat, text, re.I)]

def make_spec(name: str, features: list[str], audience: str = "ordinary people, no coding background") -> str:
    features = [f.strip() for f in features if f.strip()]
    if not features:
        raise ValueError("need at least one public characteristic")
    problems = check_request(" ".join(features))
    if problems:
        raise ValueError("clean-room block: " + ", ".join(problems))
    rows = "\n".join(f"| {i}. {f} | describe it in your own words | build it your own way | test it on your own example |"
                     for i, f in enumerate(features, 1))
    prompts = "\n".join(f"{i}. \"Build me an original tool that does this, in plain language: {f}. "
                         f"Explain each step, use no one else's code, text or images, and give me a test I can run.\""
                         for i, f in enumerate(features, 1))
    return f"""# {name} — original rebuild spec (clean-room)

For: {audience}. Built only from public characteristics. Not a copy:
different name, words, design and code; same *job done* for the user.

## What it must do (public characteristics, your words)
| # | Characteristic | Understand it | Build it originally | Prove it |
|---|---|---|---|---|
{rows}

## One prompt per piece (paste into any AI agent)
{prompts}

## Originality gate — all must be YES before publishing/selling
- [ ] Every characteristic came from a public page or my own use, not paid/private content
- [ ] No code, text, images, logo or name copied from the original
- [ ] No paywall, license or login bypassed
- [ ] I can explain how mine works without opening theirs (the *how*, verified)
- [ ] Tested on my own examples, results shown honestly

## Honest limit
Features and ideas can be re-implemented; expression cannot be copied.
If a characteristic only exists inside paid/private material, drop it.
"""
