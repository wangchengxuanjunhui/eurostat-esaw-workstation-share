# -*- coding: utf-8 -*-
"""Benjamini-Hochberg q values (Wilcoxon p, 3-category family) from stage 2 results."""
import json, os

S2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段2-Eurostat工位类型"
S3 = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-Eurostat工位类型"
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))


def bh(pvals):
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    q = {}
    prev = 1.0
    for rank in range(m, 0, -1):
        k, p = items[rank - 1]
        val = min(prev, p * m / rank)
        q[k] = val
        prev = val
    return q


out = {"families": {}}
fams = {
    "paired_diff_2024": res["table3_paired_diff"]["2024"]["by_cat"],
    "paired_diff_2014": res["table3_paired_diff"]["2014"]["by_cat"],
    "paired_change_D_GE4": res["table4_paired_change"]["D_GE4"]["by_cat"],
    "paired_change_FAT": res["table4_paired_change"]["FAT"]["by_cat"],
}
for name, cats in fams.items():
    p = {k: v["wilcoxon"]["p"] for k, v in cats.items()}
    q = bh(p)
    out["families"][name] = {"wilcoxon_p": p, "bh_q": q}
    print(name, {k: round(v, 6) for k, v in q.items()})

json.dump(out, open(os.path.join(S3, "bh_q_v01.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
print("written bh_q_v01.json")
