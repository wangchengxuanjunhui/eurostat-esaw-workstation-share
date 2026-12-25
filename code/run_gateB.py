# -*- coding: utf-8 -*-
"""Gate B adversarial self-review for round-011 candidate 1 (Eurostat ESAW workstation type composition and severity gradient).
Calls deepseek-v4-pro with the full v0.1 manuscript and the four mandatory gate
questions, saves prompt to gateB_prompt.txt, reply to gateB_raw_reply.txt and
usage metadata to gateB_meta.json. Key read at runtime, never logged."""
import json
import os
import re
import sys
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
MS = os.path.join(BASE, "Manuscript_draft_v0.1.md")

PROMPT_HEAD = """You are an adversarial peer reviewer for the Journal of Safety Research (Elsevier, SCI(E), safety science/engineering). \
Review the manuscript below as if you were a critical referee seeing it for the first time. \
Be concrete, terse, and evidence-grounded; do not invent literature or numbers. English only.

The manuscript is a descriptive ecological analysis of the workstation type composition of recorded non-fatal \
(>3 days absence, D_GE4) and fatal (FAT) occupational accidents in 31 European countries, 2014-2024, using the \
Eurostat ESAW table hsw_ph3_01. The main denominator is the sum of the three classified workstation categories \
(usual workplace within the establishment USU_IN; occasional or mobile workstation including travel on behalf of \
the employer OCC_MOB_JRNY; other OTH), restricted to country-years with a no-information share (NSP) of at most 20%; \
the reported total is an alternative denominator. All shares are classified-category shares, not population or \
employment risks. Data on workstation type (wrkstat) are distinct from working environment (wrkenv), deviation, \
contact mode, body part and occupation, and several companion ESAW analyses are under review elsewhere; \
the manuscript is intended for double-anonymized review.

Answer the FOUR gate questions explicitly, each in 2-4 sentences:
1. Contribution in one sentence: is it supported by the evidence actually shown?
2. How much stronger is it than the simplest reasonable benchmark (e.g. a plain table of national workstation-type shares by severity, or the official Eurostat EU aggregate table), and does the main analysis contain the appropriate comparison?
3. Do the conclusions exceed what the evidence supports (especially any causal, policy, "first", or "prevention priority" claim)?
4. Would Journal of Safety Research send it for review / accept its scope, and what would reviewers demand?

Then list problems as P0 (must fix before submission), P1 (should fix), P2 (nice to have), each item tight.
Finally give: Verdict = Accept / Minor revision / Major revision / Reject (before submission), and the top 3 concrete fixes.

Keep the whole answer under 1100 words. Structure:
## Verdict
## Answers to four gate questions
## P0 / P1 / P2 items
## Top 3 fixes

--- MANUSCRIPT (v0.1) ---
"""


def main():
    ms = open(MS, encoding="utf-8").read()
    prompt = PROMPT_HEAD + ms
    open(os.path.join(BASE, "gateB_prompt.txt"), "w", encoding="utf-8").write(prompt)
    key = ""
    cred = os.path.expanduser("~/.dsh/.credentials.yaml")
    if os.path.exists(cred):
        s = open(cred, encoding="utf-8").read()
        m = re.search(r"DEEPSEEK_API_KEY:\s*(\S+)", s)
        if m:
            key = m.group(1).strip().strip('"').strip("'")
    if not key:
        key = os.environ.get("DEEPSEEK_API_KEY", "")
    if not key:
        print("missing DEEPSEEK_API_KEY")
        return 2
    body = {
        "model": "deepseek-v4-pro",
        "messages": [{"role": "user", "content": prompt}],
        "temperature": 0.2,
        "max_tokens": 24000,
    }
    req = urllib.request.Request(
        "https://api.deepseek.com/chat/completions",
        data=json.dumps(body).encode("utf-8"),
        headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=900) as r:
            d = json.load(r)
        text = d["choices"][0]["message"]["content"]
        out = os.path.join(BASE, "gateB_raw_reply.txt")
        open(out, "w", encoding="utf-8").write(text)
        print("OK", len(text), "chars ->", out)
        print("usage:", d.get("usage"))
        print("finish:", d["choices"][0].get("finish_reason"))
        meta = {
            "prompt_chars": len(prompt),
            "reply_chars": len(text),
            "usage": d.get("usage"),
            "finish_reason": d["choices"][0].get("finish_reason"),
        }
        open(os.path.join(BASE, "gateB_meta.json"), "w", encoding="utf-8").write(
            json.dumps(meta, ensure_ascii=False, indent=2)
        )
    except Exception as e:
        print("FAIL", repr(e)[:500])
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
