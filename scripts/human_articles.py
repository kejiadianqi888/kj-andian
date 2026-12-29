#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成 data/news_human.json：按 GitHub blog-writer 去AI味规范与 GEO 可引用结构组织的岸电专题文章。
用法：python3 scripts/human_articles.py
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from human_articles_data_a import PART_A
from human_articles_data_b import PART_B
from human_articles_data_c import PART_C
from human_articles_expand import EXPAND
from human_articles_expand2 import EXTRA2
EXPAND = {k.lower(): v for k, v in EXPAND.items()}

CLUSTER_NAMES = {
    "js": "技术文章", "xt": "选型指南", "wx": "运维检修", "zc": "政策标准",
    "case": "项目动态", "ov": "海外市场", "faq": "技术问答", "hy": "行业资讯",
    "gs": "公司动态", "hq": "企业问答",
}

BANNED_CHARS = ["—", "–", "…", "“", "”", "‘", "’", "→", "←", "↑", "↓", "✓", "✗", "★", "●", "◆"]
BANNED_PHRASES = [
    "综上所述", "总而言之", "总的来说", "值得注意的是", "值得一提的是", "不难看出", "显而易见",
    "毋庸置疑", "在当今", "随着时代", "赋能", "助力", "一站式", "全方位", "深入探讨", "让我们",
    "接下来", "换句话说", "一言以蔽之", "不可忽视", "众所周知", "众所周知", "首先，", "其次，", "最后，",
    "第一，", "第二，", "第三，", "第四，", "其一是", "其二是", "简而言之", "概括而言",
]


def classify(kw, title, desc=""):
    t = f"{kw} {title} {desc}"
    rules = [
        ("zc", r"IEC|标准|补贴|政策|电价|碳减排|回收期|经济性|法规|验收规范"),
        ("ov", r"出口|海外|认证|CE|船级社|国际项目|目的国"),
        ("wx", r"故障|维护|保养|巡检|检修|维修|排查|寿命|备件|日常保养"),
        ("case", r"邮轮母港|修船厂|内河港口|码头|港区|船厂|船坞|改造方案|工程案例|场景"),
        ("xt", r"选型|容量计算|容量怎么算|价格|报价|询价|过载能力|配置|参数|插座箱|电缆管理|怎么选|怎么配|成本"),
        ("faq", r"为什么|怎么|如何|哪些|多少|吗"),
        ("js", r"区别|原理|谐波|隔离变压器|散热|风冷|液冷|并网|切换|UPS|柴油|发电机|拓扑|保护|效率|动态响应"),
    ]
    for slug, pat in rules:
        if re.search(pat, t):
            return slug
    return "hy"


def cjk_count(text):
    return len(re.findall(r"[\u4e00-\u9fff]", text))


def full_text(a):
    parts = list(a.get("tldr", [])) + list(a.get("body", []))
    for s in a.get("sections", []):
        parts += list(s.get("p", [])) + list(s.get("ul", []))
    for q, x in a.get("faq", []):
        parts += [q, x]
    return "".join(parts)


def ngrams(text, n=8):
    t = re.sub(r"[^\u4e00-\u9fff]", "", text)
    return {t[i:i + n] for i in range(max(0, len(t) - n + 1))}


def jaccard(a, b):
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def main():
    raw = PART_A + PART_B + PART_C
    existing = json.loads((ROOT / "data" / "news_auto.json").read_text(encoding="utf-8"))
    existing_slugs = {x["slug"] for x in existing}
    existing_titles = {x["title"] for x in existing}
    existing_grams = [ngrams(x["title"] + "".join(x.get("body", []))) for x in existing[-47:]]

    out = []
    errors = []
    slugs = set()
    titles = set()
    grams_new = []
    for a in raw:
        a = dict(a)
        a["slug"] = a["slug"].lower()
        if a["slug"] in EXPAND:
            h2, para = EXPAND[a["slug"]]
            a["sections"] = list(a.get("sections", [])) + [{"h2": h2, "p": [para]}]
        if a["slug"] in EXTRA2 and a.get("sections"):
            a["sections"][-1] = dict(a["sections"][-1])
            a["sections"][-1]["p"] = list(a["sections"][-1].get("p", [])) + [EXTRA2[a["slug"]]]
        txt = full_text(a)
        c = cjk_count(txt)
        if c < 1400 or len(txt) < 1620:
            errors.append(f"{a['slug']}: cjk={c}, total={len(txt)} below threshold")
        if a["slug"] in slugs or a["slug"] in existing_slugs:
            errors.append(f"{a['slug']}: duplicate slug")
        if a["title"] in titles or a["title"] in existing_titles:
            errors.append(f"{a['title']}: duplicate title")
        if len(a["desc"]) > 90:
            errors.append(f"{a['slug']}: desc length {len(a['desc'])}")
        for ch in BANNED_CHARS:
            if ch in txt or ch in a["title"] or ch in a["desc"]:
                errors.append(f"{a['slug']}: banned char {ch!r}")
        for ph in BANNED_PHRASES:
            if ph in txt or ph in a["title"]:
                errors.append(f"{a['slug']}: banned phrase {ph}")
        g = ngrams(a["title"] + txt)
        for eg in existing_grams:
            j = jaccard(g, eg)
            if j > 0.30:
                errors.append(f"{a['slug']}: 8-gram similarity {j:.2f} with existing")
                break
        for og, os_ in grams_new:
            j = jaccard(g, og)
            if j > 0.30:
                errors.append(f"{a['slug']}: 8-gram similarity {j:.2f} with {os_}")
                break
        grams_new.append((g, a["slug"]))
        slugs.add(a["slug"])
        titles.add(a["title"])
        a["cluster"] = classify(a.get("kw", ""), a["title"], a.get("desc", ""))
        a["cluster_name"] = CLUSTER_NAMES[a["cluster"]]
        a["date"] = "2026-12-29"
        out.append(a)

    if errors:
        print("VALIDATION ERRORS:")
        for e in errors:
            print(" -", e)
        sys.exit(1)

    dst = ROOT / "data" / "news_human.json"
    dst.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("articles:", len(out))
    print("clusters:", dict(Counter(x["cluster_name"] for x in out)))
    for a in out:
        print(f"{a['slug']:45s} {a['cluster']:5s} cjk={cjk_count(full_text(a))} total={len(full_text(a))}")
    print("saved", dst)


if __name__ == "__main__":
    main()