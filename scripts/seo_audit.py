#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""站点质量巡检：标题/描述长度、正文长短、死链、重复标题、canonical/hreflang、sitemap 一致性。"""
import re, json, sys, glob
from collections import Counter
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"
SITE = "https://andian.kjpwr.com"
issues = {"dead": [], "thin": [], "title_long": [], "desc_long": [], "dup_title": [], "hreflang": [], "sitemap": [], "missing_alt": []}


def main_txt(h):
    m = re.search(r'<main>(.*)</main>', h, flags=re.S)
    t = m.group(1) if m else h
    t = re.sub(r'<script.*?</script>', '', t, flags=re.S)
    t = re.sub(r'<style.*?</style>', '', t, flags=re.S)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)


def exists(path):
    p = path.split('#')[0].split('?')[0]
    if not p or p.startswith(('http', 'mailto:', 'tel:', 'javascript:')) or p.startswith('//'):
        return True
    p = unquote(p)
    f = DIST / p.lstrip('/')
    if p.endswith('/'):
        return (f / 'index.html').exists()
    return f.exists() or (f / 'index.html').exists()


def main():
    files = sorted(glob.glob(str(DIST / '**' / '*.html'), recursive=True))
    titles = Counter()
    n = 0
    for fn in files:
        h = open(fn, encoding='utf-8').read()
        rel = '/' + str(Path(fn).relative_to(DIST)).replace('\\', '/')
        if rel == '/404.html':
            continue
        # skip sitemap html pages from content checks
        noindex = 'content="noindex' in h
        lang_en = '<html lang="en"' in h
        t = re.search(r'<title>(.*?)</title>', h, flags=re.S)
        d = re.search(r'<meta name="description" content="(.*?)">', h)
        title = t.group(1) if t else ''
        desc = d.group(1) if d else ''
        if not noindex:
            n += 1
            if len(desc) > 165: issues["desc_long"].append((len(desc), rel))
            if len(title) > 70 and lang_en: issues["title_long"].append((len(title), rel))
            titles[title] += 1
        txt = main_txt(h)
        words = len(re.findall(r'[A-Za-z]+', txt)) if lang_en else len(re.findall(r'[\u4e00-\u9fff]', txt))
        if '/sitemap/' not in rel and not noindex:
            limit = 120 if lang_en else 700
            if words < limit:
                issues["thin"].append((words, rel))
        # links
        for href in re.findall(r'(?:href|src)="([^"]+)"', h):
            if href.startswith(('http://', 'https://')):
                if href.startswith(SITE):
                    p = href.replace(SITE, '') or '/'
                    if not exists(p): issues["dead"].append((rel, href))
                continue
            if not exists(href):
                issues["dead"].append((rel, href))
        # alt
        for img in re.findall(r'<img [^>]*>', h):
            if 'alt=' not in img: issues["missing_alt"].append(rel)
        # hreflang
        if 'hreflang="zh-CN"' not in h or 'hreflang="en"' not in h or 'rel="canonical"' not in h:
            issues["hreflang"].append(rel)
    issues["dead"] = sorted(set(issues["dead"]))
    issues["missing_alt"] = sorted(set(issues["missing_alt"]))
    issues["dup_title"] = [(t, c) for t, c in titles.items() if c > 1]
    # sitemap check
    sm_urls = []
    for sm in glob.glob(str(DIST / 'sitemap' / 'sitemap-*.xml')):
        sm_urls += re.findall(r'<loc>(.*?)</loc>', open(sm, encoding='utf-8').read())
    urls_json = json.loads((DIST / 'urls.json').read_text(encoding='utf-8')) if (DIST / 'urls.json').exists() else []
    jset = {x['loc'] if isinstance(x, dict) else str(x) for x in urls_json.get('urls', urls_json)}
    sset = set(sm_urls)
    if jset != sset:
        issues["sitemap"].append(f"urls.json({len(jset)}) != sitemap({len(sset)}): +{len(jset - sset)} -{len(sset - jset)}")
    print(f"pages checked: {n}, sitemap urls: {len(sm_urls)}, urls.json: {len(jset)}")
    for k, v in issues.items():
        if k == "sitemap":
            print(f"[{k}] {v}")
        else:
            print(f"[{k}] {len(v)}", v[:8])
    (ROOT / "data" / "audit_last.json").write_text(json.dumps(issues, ensure_ascii=False, indent=1), encoding='utf-8')
    bad = sum(len(v) for v in issues.values() if isinstance(v, list))
    print("TOTAL ISSUES:", bad)


if __name__ == "__main__":
    main()
