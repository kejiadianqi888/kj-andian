#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""推送 dist/urls.json 全部 URL 到 IndexNow（Bing / Yandex / Seznam 等）与 Google Indexing 提示。"""
import json, sys, urllib.request, urllib.error
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = "a1f6c3d9e84b47a2b0c5d7e9f3a6b8c2"
HOST = "andian.kjpwr.com"
BASE = "https://andian.kjpwr.com"
ENDPOINTS = ["https://api.indexnow.org/indexnow", "https://www.bing.com/indexnow"]
BATCH = 500


def post(url, payload):
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": "andian-indexnow/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        return repr(e)


def main():
    p = ROOT / "dist" / "urls.json"
    if not p.exists():
        print("urls.json not found; run build first"); return
    _d = json.loads(p.read_text(encoding="utf-8"))
    urls = [x["loc"] if isinstance(x, dict) else str(x) for x in (_d.get("urls", _d) if isinstance(_d, dict) else _d)]
    only_new = "--changed" in sys.argv
    if only_new:
        # 仅推当天新增（按 lastmod 为今天的条目）
        from datetime import date
        t = date.today().isoformat()
        _d = json.loads(p.read_text(encoding="utf-8"))
        urls = [x["loc"] for x in (_d.get("urls", []) if isinstance(_d, dict) else _d) if isinstance(x, dict) and str(x.get("lastmod", "")).startswith(t)]
    print("urls:", len(urls))
    ok = total = 0
    for i in range(0, len(urls), BATCH):
        chunk = urls[i:i + BATCH]
        payload = {"host": HOST, "key": KEY, "keyLocation": f"{BASE}/{KEY}.txt", "urlList": chunk}
        for ep in ENDPOINTS:
            st = post(ep, payload); total += 1
            if st in (200, 202): ok += 1
            print(ep, len(chunk), "->", st)
    print(f"indexnow done ok={ok}/{total}")


if __name__ == "__main__":
    main()
