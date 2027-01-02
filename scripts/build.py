#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""andian.kjpwr.com 船用岸电变频电源专题站 静态生成器
生成 dist/：中文站 + /en/ 英文站、分片 sitemap、llms/ai/geo 数据索引、JSON-LD、询盘表单。
"""
import json, os, re, shutil, sys, html, math, hashlib
from datetime import date, datetime
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))
sys.path.insert(0, str(ROOT / "scripts"))
import tpl
from products import C, SERIES, PARTS, all_models
from scenes import SCENES, SOLUTIONS, SERVICES, CASES, CLUSTERS, FAQ_POOL, RESOURCES, TERMS
import enrich
import en_pages

DIST = ROOT / "dist"
SITE = C["site"]
TODAY = date.today().isoformat()
INDEXNOW_KEY = "a1f6c3d9e84b47a2b0c5d7e9f3a6b8c2"
URLS = []          # (loc, lastmod, changefreq, priority)
EN_URLS = set()
ZH_URLS = set()

def esc(s):
    return html.escape(str(s), quote=True)

def strip_tags(s):
    return re.sub(r"<[^>]+>", "", s)

def cjk_len(s):
    """正文有效字数：中文按字计，英文按词计。"""
    t = strip_tags(s)
    zh = len(re.findall(r"[\u4e00-\u9fff]", t))
    en = len(re.findall(r"[A-Za-z]+", t))
    return zh + en // 2

# ------------------------------------------------------------------ 页面框架
REDIRECT_JS = """<script>(function(){try{
 if(/bot|spider|crawler|googlebot|bingbot|baiduspider|yandex/i.test(navigator.userAgent))return;
 var ck=document.cookie.match(/(?:^|; )lang=([^;]+)/);if(ck)return;
 var tz='';try{tz=Intl.DateTimeFormat().resolvedOptions().timeZone||''}catch(e){}
 var lang=(navigator.language||'zh-CN').toLowerCase();
 if(tz&&tz.indexOf('Shanghai')<0&&tz.indexOf('Chongqing')<0&&tz.indexOf('Hong_Kong')<0&&tz.indexOf('Taipei')<0&&lang.indexOf('zh')<0){
   document.cookie='lang=en;path=/;max-age=31536000';location.replace('/en/');return;
 }
 if(!tz&&lang.indexOf('zh')<0){document.cookie='lang=en;path=/;max-age=31536000';location.replace('/en/');return;}
 fetch('https://ipapi.co/json/',{signal:AbortSignal.timeout?AbortSignal.timeout(1800):undefined}).then(function(r){return r.json()}).then(function(d){
   if(d&&d.country_code&&d.country_code!=='CN'){document.cookie='lang=en;path=/;max-age=31536000';location.replace('/en/');}
   else{document.cookie='lang=zh;path=/;max-age=604800';}
 }).catch(function(){});
}catch(e){}})();</script>"""

def alt_urls(path):
    """返回 (zh_path, en_path)。path 为去掉语言前缀的逻辑路径，如 'products/' 或 ''。"""
    p = path.lstrip("/")
    if p.startswith("en/") or p == "en":
        p = p[2:].lstrip("/")
    return "/" + p, "/en/" + p

def page(lang, path, title, desc, body, kw="", jsonld=None, canonical=None, banner=None, noindex=False, og_type=None, published=None, og_section=None, extra_head=""):
    """lang: zh|en; path: 站内绝对路径（zh 以 / 开头；en 以 / 开头，不含 /en 前缀，会自动加）"""
    p = path
    if lang == "en" and not p.startswith("/en/"):
        p = "/en" + (p if p.startswith("/") else "/" + p)
    if not p.endswith("/") and "." not in p.split("/")[-1]:
        p += "/"
    if p == "/en":
        p = "/en/"
    loc = SITE + p
    if lang == "en":
        EN_URLS.add(loc)
    else:
        ZH_URLS.add(loc)
    zh_p = p[3:] if p.startswith("/en/") else p
    if zh_p == "":
        zh_p = "/"
    en_p = "/en" + zh_p if zh_p != "/" else "/en/"
    if zh_p.startswith("/news/") and zh_p != "/news/":
        en_p = "/en/news/"
    if zh_p.startswith("/sitemap"):
        en_p = "/en/"
    alts = f'<link rel="alternate" hreflang="zh-CN" href="{SITE}{zh_p}"><link rel="alternate" hreflang="en" href="{SITE}{en_p}"><link rel="alternate" hreflang="x-default" href="{SITE}{zh_p}">'
    ld = ""
    for obj in (jsonld or []):
        ld += '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False) + "</script>"
    org_ld = {"@context": "https://schema.org", "@type": "Organization", "name": C["name"], "alternateName": [C["name_en"], "科嘉电气"], "url": SITE,
              "logo": SITE + "/img/logo.png", "telephone": C["phone_en"], "email": C["email"],
              "address": {"@type": "PostalAddress", "streetAddress": C["addr"], "addressLocality": "济南市", "addressRegion": "山东省", "addressCountry": "CN"}}
    if lang == "en":
        head_title = title
        if len(head_title) > 68:
            head_title = head_title.split("|")[0].strip()
        if len(desc) > 158:
            cut = desc[:155].rsplit(" ", 1)[0].rstrip(".,;:")
            desc = cut + "."
        html_lang = "en"
    else:
        head_title = title
        html_lang = "zh-CN"
    og_article = ""
    if (og_type or "website") == "article" and published:
        pub_iso = f"{published}T00:00:00+08:00"
        og_article = (f'<meta property="article:published_time" content="{pub_iso}">'
                      f'<meta property="article:modified_time" content="{pub_iso}">'
                      f'<meta property="article:section" content="{esc(og_section or "岸电技术")}">'
                      f'<meta property="article:author" content="{esc(C["name"] + "岸电技术团队")}">')
    return f'''<!DOCTYPE html><html lang="{html_lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(head_title)}</title><meta name="description" content="{esc(desc)}"><meta name="keywords" content="{esc(kw)}">
<link rel="canonical" href="{loc}">{alts}<meta name="robots" content="{'noindex' if noindex else 'index,follow'}">
<meta property="og:type" content="{og_type or 'website'}"><meta property="og:site_name" content="{esc(C['name'] if lang=='zh' else C['name_en'])}"><meta property="og:title" content="{esc(head_title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{loc}">{og_article}
<meta property="og:image" content="{SITE}/img/{banner or 'hero-1'}.webp"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:locale" content="{'zh_CN' if lang=='zh' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(head_title)}"><meta name="twitter:description" content="{esc(desc)}"><meta name="twitter:image" content="{SITE}/img/{banner or 'hero-1'}.webp">
<meta name="theme-color" content="#0057a6">
<link rel="icon" href="/img/logo.png"><link rel="stylesheet" href="/assets/site.css"><script type="application/ld+json">{json.dumps(org_ld, ensure_ascii=False)}</script>{ld}{extra_head}
</head><body>{tpl.header(lang, p[3:] if lang=="en" and p.startswith("/en/") else p, C)}<main>{body}</main>{tpl.footer(lang, C)}<script src="/assets/site.js" defer></script></body></html>'''

def write(url, content):
    """url 以 / 开头；目录式 URL 写 index.html"""
    u = url
    if u.endswith("/"):
        f = DIST / u.strip("/") / "index.html"
    else:
        f = DIST / u.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(content, encoding="utf-8")

def add_url(loc, prio="0.6", freq="weekly", lastmod=None):
    URLS.append((loc, lastmod or TODAY, freq, prio))

def banner(title, sub, crumb, img, extra=""):
    """内页 banner：crumb = [(name, url)]"""
    items = []
    for i, (n, u) in enumerate(crumb):
        items.append(f'<a href="{u}">{esc(n)}</a>' if u else f"<span>{esc(n)}</span>")
    cr = ' <span>/</span> '.join(items)
    return f'''<section class="banner" style="background-image:url(/img/{img}.webp)"><div class="wrap"><div class="crumb">{cr}</div><h1>{esc(title)}</h1><p>{esc(sub)}</p></div></section>'''

def crumb_ld(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + u if u else None} for i, (n, u) in enumerate(items)]}

def faq_ld(qas):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qas]}

def faq_html(qas, open_first=False):
    out = ['<div class="fq-list">']
    for i, (q, a) in enumerate(qas):
        op = " open" if (open_first and i == 0) else ""
        out.append(f'<details class="fq"{op}><summary>{esc(q)}</summary><div class="a">{esc(a)}</div></details>')
    out.append("</div>")
    return "".join(out)

def cta_band(lang, title=None, sub=None, href=None):
    if lang == "zh":
        title = title or "需要岸电选型建议与报价？"
        sub = sub or "告诉我们船型、靠港容量与码头条件，1 个工作日内给出配置建议与初步报价。"
        href = href or "/contact/"
        b1, b2, t2 = "获取选型方案", "下载产品样册", "/downloads/"
    else:
        title = title or "Need a shore power proposal?"
        sub = sub or "Send vessel type, required kVA and berth conditions — we reply with a configuration proposal within one working day."
        href = href or "/en/contact/"
        b1, b2, t2 = "Get a Proposal", "Download Catalog", "/en/downloads/"
    return f'''<section class="sec"><div class="wrap"><div class="cta"><div><h3>{esc(title)}</h3><p>{esc(sub)}</p></div><div class="btns"><a class="btn o" href="{href}">{b1}</a><a class="btn lt" href="{t2}">{b2}</a></div></div></div></section>'''

def inquiry_form(lang, title=None, sub=None):
    if lang == "zh":
        t = title or "在线询盘"
        s = sub or "提交需求后，系统会把询盘发送到我们的邮箱，工程师会尽快联系您。"
        labels = ["姓名", "公司名称", "联系电话", "邮箱", "船型 / 泊位 / 容量需求", "详细需求"]
        btn = "提交询盘"
        ph = ["请输入姓名", "公司或单位名称", "便于回电的手机或座机", "name@example.com", "如：65000 吨散货船，靠港 300kVA", "请说明电压、频率、数量、现场条件等"]
        opts = ["请选择需求类型", "岸电电源选型报价", "方案设计与改造", "配件与备件", "售后与运维"]
    else:
        t = title or "Online Inquiry"
        s = sub or "Submit your requirement and we will get back to you within one working day."
        labels = ["Name", "Company", "Phone", "Email", "Vessel / Berth / Capacity", "Requirement"]
        btn = "Submit Inquiry"
        ph = ["Your name", "Company name", "Phone or mobile", "name@example.com", "e.g. 65000 DWT bulk carrier, 300 kVA", "Voltage, frequency, quantity, site conditions"]
        opts = ["Select inquiry type", "Shore power quotation", "System design / retrofit", "Spare parts", "Service & O&M"]
    return f'''<div><h2 style="margin:0 0 6px;font-size:22px;color:#10233e">{esc(t)}</h2><p style="margin:0 0 16px;color:#5b6675">{esc(s)}</p>
<form class="iq js-iq" action="https://formsubmit.co/ajax/15820090586@163.com" method="POST">
<input type="hidden" name="_subject" value="[andian.kjpwr.com] {'岸电询盘' if lang == 'zh' else 'Shore Power Inquiry'}"><input type="hidden" name="_template" value="table"><input type="hidden" name="source_page" value="">
<label>{labels[0]}*<input name="name" required placeholder="{ph[0]}"></label>
<label>{labels[1]}<input name="company" placeholder="{ph[1]}"></label>
<label>{labels[2]}*<input name="phone" required placeholder="{ph[2]}"></label>
<label>{labels[3]}<input type="email" name="email" placeholder="{ph[3]}"></label>
<label class="full">{'需求类型' if lang == 'zh' else 'Inquiry type'}<select name="type">{''.join(f'<option>{esc(o)}</option>' for o in opts)}</select></label>
<label class="full">{labels[4]}<input name="vessel" placeholder="{ph[4]}"></label>
<label class="full">{labels[5]}<textarea name="message" placeholder="{ph[5]}"></textarea></label>
<div class="full"><button class="btn" type="submit">{btn}</button></div><div class="msg"></div></form></div>'''

# ------------------------------------------------------------------ 产品计算
def currents(s, cap):
    def i3(u):
        return cap * 1000 / (math.sqrt(3) * u)
    if s["code"] == "ASH":
        rows = [("输入 10kV", 10000), ("输出 6.6kV", 6600), ("输出 11kV", 11000)]
    elif s["code"] == "ASF":
        rows = [("输入 380V", 380), ("输出 200V（线）", 200), ("输出 115V（相）", 115)]
    else:
        rows = [("输入 400V", 400), ("输出 440V", 440), ("输出 400V", 400)]
    return [(n, round(i3(u), 1)) for n, u in rows]

def std_breaker(i):
    for b in [63, 100, 125, 160, 200, 250, 315, 400, 500, 630, 800, 1000, 1250, 1600, 2000, 2500, 3200]:
        if b >= i * 1.25:
            return b
    return 4000

def dims(s, cap):
    sc = s["code"]
    if sc == "ASL":
        if cap <= 50: return "约 800×600×2000mm（宽×深×高）"
        if cap <= 200: return "约 1200×800×2200mm"
        return "约 1600×800×2200mm（多柜组合）"
    if sc == "ASH":
        if cap <= 1000: return "约 3600×1000×2300mm（多柜组合）"
        if cap <= 1600: return "约 4400×1000×2300mm（多柜组合）"
        return "约 5200×1000×2300mm（多柜组合）"
    if sc == "ASM": return "20 英尺标准集装箱 约 6058×2438×2591mm"
    if sc == "ASF":
        if cap <= 80: return "约 800×600×1800mm"
        return "约 1200×800×2000mm"

def series_by_slug(slug):
    return next((s for s in SERIES if s["slug"] == slug), SERIES[0])

def scene_by_slug(slug):
    return next((s for s in SCENES if s["slug"] == slug), None)

def sol_by_slug(slug):
    return next((s for s in SOLUTIONS if s["slug"] == slug), None)

MODELS = all_models()

# ------------------------------------------------------------------ 中文首页
def home_zh():
    slides = [
        ("hero-1", "船用岸电变频电源", "10–2000kVA 低压与高压岸电系统，让靠港船舶停用辅机、安静供电", "/products/"),
        ("hero-3", "岸电系统整站交付", "变频电源 · 隔离变 · 插座箱 · 无缝切换 · 计量监控，一站配齐", "/solutions/"),
        ("p-asm-1", "移动式与集装箱式岸电", "修船厂、干船坞、临时泊位 48 小时快速投运", "/products/mobile-shore-power/"),
    ]
    sl = []
    for i, (img, h, p, u) in enumerate(slides):
        sl.append(f'<div class="slide{" on" if i==0 else ""}" data-bg="/img/{img}.webp" style="background-image:url(/img/{img}.webp)"></div>')
    dots = "".join(f'<i data-slide="{i}" class="{"on" if i==0 else ""}"></i>' for i in range(len(slides)))
    hero = f'''<section class="hero">{''.join(sl)}<div class="mask"></div><div class="wrap txt"><small>SHORE-TO-SHIP POWER · 科嘉电气</small><h1>船用岸电变频电源<br>让港口供电更安静、更高效</h1><p>低压 380/440V 与高压 6.6/11kV、50Hz 与 60Hz 全制式覆盖，10–2000kVA 变频电源、隔离变、插座箱、无缝切换、计量与监控成套供应。</p><div class="btns"><a class="btn o" href="/products/">查看岸电产品</a><a class="btn gh" href="/contact/">免费选型咨询</a></div></div><div class="dots">{dots}</div></section>'''
    quick = '''<div class="quick"><div class="wrap">
<a href="/products/"><b>岸电变频电源</b><span>低压 / 高压 / 移动式 / 400Hz</span></a>
<a href="/solutions/"><b>方案与改造</b><span>50Hz转60Hz · 高压改造 · 无缝切换</span></a>
<a href="/applications/"><b>应用场景</b><span>邮轮 · 集装箱 · 修船厂 · 军港</span></a>
<a href="/resources/capacity-calculator/"><b>容量计算工具</b><span>输入功率快速估算 kVA</span></a>
</div></div>'''
    # 产品卡片
    cards = []
    for s in SERIES:
        cards.append(f'''<a class="card" href="/products/{s['slug']}/"><div class="ph"><img src="/img/{s['img']}.webp" alt="{esc(s['name'])}" width="600" height="450" loading="lazy"></div><div class="bd"><div class="k">{s['caps'][0]}–{s['caps'][-1]}kVA</div><h3>{esc(s['name'])}</h3><p>{esc(s['summary'])}</p><div class="go">查看详情 →</div></div></a>''')
    prod_sec = f'''<section class="sec"><div class="wrap"><div class="sh"><small>Products</small><h2>岸电<span>产品中心</span></h2><p>四条产品线覆盖靠港船舶的全部供电需求，可按容量、电压、频率组合选型。</p></div><div class="grid g4">{''.join(cards)}</div><div class="more-line"><a href="/products/">查看全部产品与关键部件 →</a></div></div></section>'''
    # 解决方案大块
    sols = []
    for s in SOLUTIONS[:4]:
        sols.append(f'''<div class="sol"><div class="sol-img"><img src="/img/{s['img']}.webp" alt="{esc(s['name'])}" loading="lazy"></div><div class="sol-bd"><small>SOLUTIONS</small><h3>{esc(s['name'])}</h3><p>{esc(s['intro'][0])}</p><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in s['principles'][:3])}</ul><div class="btns"><a class="btn" href="/solutions/{s['slug']}/">查看方案</a></div></div></div>''')
    sol_sec = f'''<section class="sec alt"><div class="wrap"><div class="sh"><small>Solutions</small><h2>岸电<span>解决方案</span></h2><p>从变流方式、电压等级到改造与切换，为每个泊位找到合适的方案。</p></div>{''.join(sols)}<div class="more-line"><a href="/solutions/">查看全部解决方案 →</a></div></div></section>'''
    # 场景
    scs = []
    for sc in SCENES[:8]:
        scs.append(f'<a class="scene" href="/applications/{sc["slug"]}/"><img src="/img/{sc["img"]}.webp" alt="{esc(sc["name"])}岸电" loading="lazy"><em>{esc(sc["en"].split("&")[0].strip())}</em><span>{esc(sc["name"])}</span></a>')
    sc_sec = f'''<section class="sec"><div class="wrap"><div class="sh"><small>Applications</small><h2>应用<span>场景</span></h2><p>按港口类型与船型划分的 16 个场景，逐场景给出供电制式、推荐容量与配置清单。</p></div><div class="grid g4">{''.join(scs)}</div><div class="more-line"><a href="/applications/">查看全部应用场景 →</a></div></div></section>'''
    stats = '''<section class="stats"><div class="wrap"><div><b>10–2000kVA</b><span>容量覆盖</span></div><div><b>4 大系列</b><span>低压 / 高压 / 移动式 / 400Hz</span></div><div><b>16 个场景</b><span>港口与船型全覆盖</span></div><div><b>≥96%</b><span>整机效率（额定工况）</span></div></div></section>'''
    # 车间与关于
    about = f'''<section class="sec"><div class="wrap"><div class="sh"><small>About Kejia</small><h2>关于<span>科嘉电气</span></h2></div><div class="two"><div class="prose"><p>山东科嘉电气有限公司专注电力电子变换装置的研发与制造，岸电变频电源覆盖 10–2000kVA，具备柜体集成、系统设计与现场调试能力，为港口集团、修车厂（修船厂）、船东与设计院提供岸电成套设备与方案。</p><p>公司厂区位于济南市章丘区世纪大道 1617 号，设有柜体装配、电气试验与老化测试区域，产品出厂前完成绝缘、耐压、空载、负载与保护动作试验。</p><div class="btns"><a class="btn" href="/about/">了解我们</a><a class="btn lt" style="background:#eef5fc;color:#0057a6" href="/downloads/">下载样册</a></div></div><div class="grid g2"><img src="/img/ws-1.webp" alt="科嘉电气生产车间" style="border-radius:6px" loading="lazy"><img src="/img/ws-3.webp" alt="岸电变频柜内部装配" style="border-radius:6px" loading="lazy"></div></div></div></section>'''
    # 新闻
    news = news_data()
    latest = news[:4]
    ncards = []
    for a in latest:
        ncards.append(f'''<div class="card"><div class="bd" style="border-top:0"><div class="k">{esc(a['date'])} · {esc(a.get('cluster_name','技术文章'))}</div><h3><a href="/news/{a['slug']}.html">{esc(a['title'])}</a></h3><p>{esc(a['desc'])}</p><div class="go"><a href="/news/{a['slug']}.html">阅读全文 →</a></div></div></div>''')
    news_sec = f'''<section class="sec alt"><div class="wrap"><div class="sh"><small>News</small><h2>新闻<span>资讯</span></h2><p>岸电技术文章、选型指南与行业动态，每天更新。</p></div><div class="grid g4">{''.join(ncards)}</div><div class="more-line"><a href="/news/">查看更多资讯 →</a></div></div></section>'''
    band = '''<section class="band"><div class="wrap"><div><h3>岸电产品样册（PDF）免费下载</h3><p>含四大系列参数总表、型号矩阵与选型步骤，可转发给设计院与采购同事。</p></div><a class="btn o" href="/downloads/">立即下载</a></div></section>'''
    # 询盘区块
    inq = f'''<section class="sec"><div class="wrap"><div class="two"><div class="prose"><h2 style="margin-top:0">让工程师帮您选型</h2><p>岸电选型需要综合船型、靠港负荷、供电制式与码头条件。把您的需求告诉我们，工程师会给出容量建议、配置清单与初步报价。</p><ul class="ul"><li>提供船型与用电设备清单，即可开始初步核算</li><li>低压、高压、移动式、400Hz 均可一站配置</li><li>支持码头改造与船端受电改造的技术配合</li></ul><p>咨询热线：<b>{C['phone']}</b>（微信同号）<br>邮箱：{C['email']}</p></div>{inquiry_form('zh')}</div></div></section>'''
    body = hero + quick + prod_sec + sol_sec + sc_sec + stats + about + news_sec + band + inq
    ld = [{"@context": "https://schema.org", "@type": "WebSite", "name": "科嘉电气船用岸电变频电源", "url": SITE + "/", "inLanguage": "zh-CN",
           "potentialAction": {"@type": "SearchAction", "target": SITE + "/sitemap/", "query-input": "required name=q"}},
          {"@context": "https://schema.org", "@type": "Product", "name": "船用岸电变频电源", "brand": {"@type": "Brand", "name": "科嘉电气"},
           "category": "岸电电源", "description": "10–2000kVA 低压与高压岸电变频电源、移动式岸电与 400Hz 船用中频电源", "manufacturer": {"@type": "Organization", "name": C["name"]}}]
    html_str = page("zh", "/", "船用岸电变频电源_岸电系统解决方案_港口岸电设备厂家-科嘉电气",
                    "科嘉电气专注船用岸电变频电源，覆盖 10–2000kVA、低压 380/440V 与高压 6.6/11kV、50Hz/60Hz 变频，提供岸电箱、隔离变、无缝切换与计量监控成套方案，服务邮轮母港、集装箱码头、修船厂等场景。",
                    body, "船用岸电变频电源,岸电变频电源,岸电电源,岸基电源,岸电箱,船用变频电源", ld, banner="hero-1",
                    extra_head=REDIRECT_JS)
    write("/", html_str)
    add_url(SITE + "/", "1.0", "daily")

# ------------------------------------------------------------------ 产品列表 / 系列 / 型号 / 部件
def products_hub(lang):
    if lang == "en": return en_pages.products_hub(globals())
    is_en = lang == "en"
    t = "岸电电源产品中心_低压高压岸电变频电源全系列-科嘉电气" if not is_en else "Shore Power Products | LV & HV Converters, Mobile & 400Hz Units"
    d = ("岸电电源全系列：低压岸电变频电源 10–500kVA、高压岸电 630–2000kVA、移动式/集装箱式 100–630kVA、400Hz 中频电源 30–200kVA，支持按容量、电压、频率三维筛选。") if not is_en else \
        "Shore power product range: low voltage 10–500 kVA, high voltage 630–2000 kVA, mobile/containerized 100–630 kVA and 400Hz marine power 30–200 kVA, plus isolation transformers, socket boxes and monitoring."
    intro = ("岸电电源产品覆盖低压、高压、移动式与 400Hz 中频四条产品线，并配套隔离变压器、插座箱、电缆管理、并网切换、计量与监控等关键部件。选型时先确定船型与供电制式，再按靠港负荷核算容量。",
             "Our shore power range covers low voltage, high voltage, mobile/containerized and 400Hz solutions, together with isolation transformers, socket boxes, cable management, seamless transfer, metering and monitoring.")
    cards = []
    for s in SERIES:
        cards.append(f'''<a class="card" href="/{'' if not is_en else 'en/'}products/{s['slug']}/"><div class="ph"><img src="/img/{s['img']}.webp" alt="{esc(s['en'] if is_en else s['name'])}" loading="lazy"></div><div class="bd"><div class="k">{s['caps'][0]}–{s['caps'][-1]} kVA</div><h3>{esc(s['en'] if is_en else s['name'])}</h3><p>{esc(s['summary_en'] if is_en else s['summary'])}</p><div class="go">{'View details →' if is_en else '查看详情 →'}</div></div></a>''')
    parts = []
    for p in PARTS:
        parts.append(f'''<a class="card" href="/{'' if not is_en else 'en/'}products/{p['slug']}/"><div class="ph"><img src="/img/{p['img']}.webp" alt="{esc(p['en'] if is_en else p['name'])}" loading="lazy"></div><div class="bd"><h3>{esc(p['en'] if is_en else p['name'])}</h3><p>{esc(p['tag'])}</p><div class="go">{'View details →' if is_en else '查看详情 →'}</div></div></a>''')
    if not is_en:
        body = banner("岸电电源产品中心", "四条产品线 + 十二类关键部件，覆盖靠港船舶的全部供电环节", [("首页", "/"), ("产品中心", "")], "p-asl-1")
        body += f'''<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><p>{intro[0]}</p></div></div></section>
<section class="sec alt" style="padding-top:10px"><div class="wrap"><div class="sh"><small>Product Lines</small><h2>四大<span>产品系列</span></h2></div><div class="grid g4">{''.join(cards)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sh"><small>Components</small><h2>关键<span>部件与配套</span></h2><p>岸电系统不是一台柜子，而是由变流、隔离、连接、切换、计量与监控组成的完整链路。</p></div><div class="grid g4">{''.join(parts)}</div></div></section>'''
        body += enrich.zh_hub("products") + cta_band("zh")
        ld = [crumb_ld([("首页", "/"), ("产品中心", "/products/")])]
        write("/products/", page("zh", "/products/", t, d, body, "岸电电源,岸电变频电源,船用变频电源,岸电设备", ld, banner="p-asl-1"))
        add_url(SITE + "/products/", "0.9", "weekly")
    else:
        body = banner("Shore Power Products", "Four product lines and twelve key components covering the complete ship-to-shore power chain", [("Home", "/en/"), ("Products", "")], "p-asl-1")
        body += f'''<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><p>{intro[1]}</p></div></div></section>
<section class="sec alt" style="padding-top:10px"><div class="wrap"><div class="sh"><small>Product Lines</small><h2>Four <span>Product Lines</span></h2></div><div class="grid g4">{''.join(cards)}</div></div></section>
<section class="sec"><div class="wrap"><div class="sh"><small>Components</small><h2>Key <span>Components</span></h2></div><div class="grid g4">{''.join(parts)}</div></div></section>'''
        body += cta_band("en")
        ld = [crumb_ld([("Home", "/en/"), ("Products", "/en/products/")])]
        write("/en/products/", page("en", "/products/", t, d, body, "shore power supply, shore power products, HVSC, LVSC", ld, banner="p-asl-1"))
        add_url(SITE + "/en/products/", "0.8", "weekly")

def series_page(s, lang):
    if lang == "en": return en_pages.series(globals(), s)
    is_en = lang == "en"
    base = "/en" if is_en else ""
    name = s["en"] if is_en else s["name"]
    crumb = [("Home" if is_en else "首页", base + "/"), ("Products" if is_en else "产品中心", base + "/products/"), (name, "")]
    title = (f"{s['en']} | {s['caps'][0]}–{s['caps'][-1]} kVA Shore Power Converter" if is_en else
             f"{s['name']}_{s['vin'].split(' ')[0]}转{s['vout'].split('（')[0]}_参数与选型-科嘉电气")
    desc = s["summary_en"] if is_en else s["summary"]
    gals = "".join(f'<img src="/img/{g}.webp" data-big="/img/{g}.webp" alt="{esc(name)}" loading="lazy">' for g in s["gallery"])
    top = f'''<section class="sec" style="padding-bottom:26px"><div class="wrap"><div class="pd">
<div class="gal"><div class="main"><img id="mainimg" src="/img/{s['gallery'][0]}.webp" alt="{esc(name)}" width="800" height="600"></div><div class="thumbs">{gals}</div></div>
<div class="pinfo"><h2>{esc(name)}</h2><div class="tag">{esc(s['summary_en'] if is_en else s['summary'])}</div>
<div class="kv"><div><b>{'Capacity' if is_en else '容量范围'}</b><span>{s['caps'][0]}–{s['caps'][-1]} kVA</span></div><div><b>Input</b><span>{esc(s['vin'])} / {s['fin']}</span></div><div><b>Output</b><span>{esc(s['vout'])}</span></div><div><b>{'Topology' if is_en else '拓扑结构'}</b><span>{esc(s['topo'])}</span></div></div>
<div class="btns"><a class="btn o" href="{base}/contact/">{'Request a Quote' if is_en else '获取报价'}</a><a class="btn" href="{base}/downloads/">{'Download Catalog' if is_en else '下载样册'}</a><a class="btn lt" style="background:#eef5fc;color:#0057a6" href="{base}/resources/capacity-calculator/">{'Capacity Calculator' if is_en else '容量计算工具'}</a></div></div></div></div></section>'''
    if not is_en:
        hl = "".join(f"<div><b>{esc(h.split('，')[0])}</b>{esc(h)}</div>" for h in s["highlights"][:6])
        intro = "".join(f"<p>{esc(x)}</p>" for x in s["intro"])
        rows = "".join(f'<tr><td><a href="/products/{s["code"].lower()}-{c}kva/">{s["code"]}-{c}</a></td><td>{c} kVA</td><td>{esc(s["vin"])} {s["fin"]}</td><td>{esc(s["vout"])}</td></tr>' for c in s["caps"])
        apps = "".join(f"<li>{esc(a)}</li>" for a in s["apps"])
        notes = "".join(f"<li>{esc(x)}</li>" for x in s["notes"])
        scene_links = "".join(f'<a class="btn lt" style="background:#eef5fc;color:#0057a6;margin:0 8px 8px 0" href="/applications/{sc["slug"]}/">{esc(sc["name"])}</a>' for sc in SCENES if sc["series"] == s["slug"])
        body = banner(name, f"{s['caps'][0]}–{s['caps'][-1]}kVA · {s['vin']} · {s['fin']} → {s['vout']}", crumb, s["img"])
        body += top
        body += f'''<section class="sec" style="padding-top:20px"><div class="wrap"><div class="prose">
<p class="lead">{esc(s['summary'])}</p>{intro}
<h2>核心特点</h2><div class="hl">{hl}</div>
<h2>型号与电气参数</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>型号</th><th>额定容量</th><th>输入</th><th>输出</th></tr></thead><tbody>{rows}</tbody></table></div>
<p class="note">以上为系列通行参数区间，各型号详细参数见对应型号页；特殊制式与容量可按项目定制，以技术协议与出厂试验报告为准。</p>
<h2>适用场景与船型</h2><p>该系列适用于以下船型与码头场景，点击场景可查看对应配置清单：</p><ul class="ul">{apps}</ul><div style="margin:6px 0 20px">{scene_links}</div>
<h2>系统配置要点</h2><ul class="ul">{notes}</ul>
{enrich.zh_series(s)}
<h2>常见问题</h2>{faq_html(s['faq'], True)}
</div></div></section>''' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
        ld = [crumb_ld([("首页", "/"), ("产品中心", "/products/"), (name, f"/products/{s['slug']}/")]),
              {"@context": "https://schema.org", "@type": "Product", "name": name, "sku": s["code"], "brand": {"@type": "Brand", "name": "科嘉电气"}, "category": "岸电电源",
               "description": s["summary"], "manufacturer": {"@type": "Organization", "name": C["name"]},
               "offers": {"@type": "Offer", "priceCurrency": "CNY", "availability": "https://schema.org/InStock", "url": SITE + f"/products/{s['slug']}/"}},
              faq_ld(s["faq"])]
        write(f"/products/{s['slug']}/", page("zh", f"/products/{s['slug']}/", title, desc, body, f"{s['kw']},{s['name']},岸电电源", ld, banner=s["img"]))
        add_url(SITE + f"/products/{s['slug']}/", "0.9", "weekly")
    else:
        hl = "".join(f"<li>{esc(x)}</li>" for x in s["highlights"][:6])
        intro = "".join(f"<p>{esc(x)}</p>" for x in s["intro"][:1])
        rows = "".join(f'<tr><td><a href="/en/products/{s["code"].lower()}-{c}kva/">{s["code"]}-{c}</a></td><td>{c} kVA</td><td>{esc(s["vin"])} {s["fin"]}</td><td>{esc(s["vout"])}</td></tr>' for c in s["caps"])
        apps = "".join(f"<li>{esc(a)}</li>" for a in s["apps"])
        body = banner(name, f"{s['caps'][0]}–{s['caps'][-1]} kVA · {s['vin']} · {s['fin']} → {s['vout']}", crumb, s["img"])
        body += top
        body += f'''<section class="sec" style="padding-top:20px"><div class="wrap"><div class="prose">
<p class="lead">{esc(s['summary_en'])}</p>{intro}
<h2>Key Features</h2><ul class="ul">{hl}</ul>
<h2>Models &amp; Electrical Data</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>Model</th><th>Rated Capacity</th><th>Input</th><th>Output</th></tr></thead><tbody>{rows}</tbody></table></div>
<h2>Typical Applications</h2><ul class="ul">{apps}</ul>
{enrich.zh_series_en(s)}
<h2>FAQ</h2>{faq_html(s['faq_en'], True)}
</div></div></section>''' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
        ld = [crumb_ld([("Home", "/en/"), ("Products", "/en/products/"), (name, f"/en/products/{s['slug']}/")]),
              {"@context": "https://schema.org", "@type": "Product", "name": name, "sku": s["code"], "brand": {"@type": "Brand", "name": "Kejia Electric"}, "description": s["summary_en"]},
              faq_ld(s["faq_en"])]
        write(f"/en/products/{s['slug']}/", page("en", f"/products/{s['slug']}/", title, desc, body, f"{s['kw_en']}, shore power converter", ld, banner=s["img"]))
        add_url(SITE + f"/en/products/{s['slug']}/", "0.8", "weekly")

def model_page(m, lang):
    if lang == "en": return en_pages.model(globals(), m)
    s = m["series"]; cap = m["cap"]; is_en = lang == "en"; base = "/en" if is_en else ""
    code = m["code"]; slug = m["slug"]
    name = f"{code} {cap}kVA " + (s["en"] if is_en else s["name"])
    cur = currents(s, cap)
    cur_rows = "".join(f"<tr><td>{n}</td><td>{v} A</td></tr>" for n, v in cur)
    iin = cur[0][1]
    brk = std_breaker(iin)
    dim = dims(s, cap)
    if not is_en:
        title = f"{cap}kVA {s['name']}（{code}）_参数_价格_选型-科嘉电气"
        desc = f"{code} 型 {cap}kVA {s['name']}：输入 {s['vin']} {s['fin']}，输出 {s['vout']}，{s['topo']}，适用于{'、'.join(s['apps'][:3])}。含参数表、外形参考尺寸、选配与选型要点。"
        same = "".join(f'<a style="display:inline-block;margin:0 8px 8px 0;padding:6px 12px;border:1px solid #d3e2f2;border-radius:4px" href="/products/{s["code"].lower()}-{c}kva/">{s["code"]}-{c}</a>' for c in s["caps"])
        paras = [f"{code} 是 ASL 系列中的 {cap}kVA 机型。" if False else f"{code} 型岸电变频电源的额定容量为 {cap}kVA，输入为 {s['vin']}、{s['fin']}，输出为 {s['vout']}。按额定容量估算，输入侧线电流约 {cur[0][1]}A，输出侧线电流约 {cur[-1][1]}A，进线开关建议不小于 {brk}A（参考值，最终以设计院整定为准）。",
                 f"该机型适用于{'、'.join(s['apps'][:4])}等场景。船上负载以通风、照明、生活用电为主，同时含冷藏、泵组等设备；若存在较大功率的电机直接启动，需按启动电流对 {cap}kVA 容量重新校核，或采取软启动、错峰启动措施。",
                 f"结构上采用{s['topo']}，参考外形尺寸为{dim}。柜体防护等级 IP54，沿海 C5-M 涂装，进出线方式与插座箱位置可在订货时按基础图确定。控制部分提供触摸屏本地操作与 Modbus 通讯接口，可接入码头监控平台。"]
        body = banner(name, f"{cap}kVA · {s['vin']} {s['fin']} → {s['vout']}", [("首页", "/"), ("产品中心", "/products/"), (s["name"], f"/products/{s['slug']}/"), (code, "")], s["img"])
        body += f'''<section class="sec" style="padding-bottom:20px"><div class="wrap"><div class="pd">
<div class="gal"><div class="main"><img id="mainimg" src="/img/{s['gallery'][0]}.webp" alt="{esc(name)}" width="800" height="600"></div><div class="thumbs">{''.join(f'<img src="/img/{g}.webp" data-big="/img/{g}.webp" alt="{esc(name)}" loading="lazy">' for g in s['gallery'])}</div></div>
<div class="pinfo"><h2>{esc(name)}</h2><div class="tag">{cap}kVA 岸电变频电源 · {esc(s['vin'])} → {esc(s['vout'])}</div>
<div class="kv"><div><b>型号</b><span>{code}</span></div><div><b>额定容量</b><span>{cap} kVA</span></div><div><b>输入</b><span>{esc(s['vin'])} {s['fin']}</span></div><div><b>输出</b><span>{esc(s['vout'])}</span></div></div>
<div class="btns"><a class="btn o" href="/contact/">询价 {code}</a><a class="btn" href="/products/{s['slug']}/">查看 {s['name']}系列</a></div></div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose">
<p class="lead">{esc(paras[0])}</p><p>{esc(paras[1])}</p><p>{esc(paras[2])}</p>
<h2>{code} 技术参数</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>参数项</th><th>数值</th></tr></thead><tbody>
<tr><td>额定容量</td><td>{cap} kVA</td></tr><tr><td>输入电压 / 频率</td><td>{esc(s['vin'])} / {s['fin']}</td></tr><tr><td>输出电压 / 频率</td><td>{esc(s['vout'])}</td></tr>
<tr><td>变流拓扑</td><td>{esc(s['topo'])}</td></tr><tr><td>输出频率精度</td><td>±0.1Hz</td></tr><tr><td>输出电压精度</td><td>±1%</td></tr><tr><td>整机效率</td><td>≥96%（额定工况）</td></tr><tr><td>输入功率因数</td><td>≥0.95</td></tr><tr><td>输入电流谐波 THDi</td><td>≤5%（可选购移相级联优化）</td></tr><tr><td>过载能力</td><td>110% 长期 / 125% 1 分钟</td></tr><tr><td>防护等级</td><td>IP54（可定制 IP55）</td></tr><tr><td>参考外形尺寸</td><td>{esc(dim)}</td></tr><tr><td>冷却方式</td><td>强制风冷</td></tr><tr><td>通讯接口</td><td>Modbus RTU / TCP（选配）</td></tr>
</tbody></table></div>
<h2>电流与开关参考</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>回路</th><th>估算电流</th></tr></thead><tbody>{cur_rows}</tbody></table></div>
<p class="note">电流按额定容量与标称电压估算，未计入效率、功率因数与谐波修正；进线开关参考值按 1.25 倍输入电流向上选取，仅用于前期沟通，最终以设计院整定为准。</p>
<h2>适用负载与船型</h2><ul class="ul">{''.join(f'<li>{esc(a)}</li>' for a in s['apps'])}</ul>
<h2>选配与随机文件</h2><ul class="ul"><li>选配：隔离变压器、输入配电柜、插座箱、电缆管理、计量与监控模块</li><li>随机文件：合格证、出厂试验报告、说明书、接线图与装箱单</li><li>交付周期：常规容量按排产计划确定，定制制式需另行评估</li></ul>
<h2>同系列型号对比</h2><div style="margin-bottom:24px">{same}</div>
{enrich.zh_model(dict(m, dim=dim))}
<h2>常见问题</h2>{faq_html(s['faq'][:3] + enrich.zh_model_faq_extra(m), True)}
</div></div></section>''' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh", title=f"询价 {code}")}</div></section>'
        ld = [crumb_ld([("首页", "/"), ("产品中心", "/products/"), (s["name"], f"/products/{s['slug']}/"), (code, f"/products/{slug}/")]),
              {"@context": "https://schema.org", "@type": "Product", "name": f"{code} {cap}kVA {s['name']}", "sku": code, "brand": {"@type": "Brand", "name": "科嘉电气"},
               "category": "岸电电源", "description": desc,
               "additionalProperty": [{"@type": "PropertyValue", "name": "额定容量", "value": f"{cap} kVA"}, {"@type": "PropertyValue", "name": "输入", "value": f"{s['vin']} {s['fin']}"}, {"@type": "PropertyValue", "name": "输出", "value": s["vout"]}],
               "offers": {"@type": "Offer", "priceCurrency": "CNY", "availability": "https://schema.org/InStock", "url": SITE + f"/products/{slug}/"}},
              faq_ld(s["faq"][:3])]
        write(f"/products/{slug}/", page("zh", f"/products/{slug}/", title, desc, body, f"{cap}kVA岸电电源,{code},{s['kw']},岸电变频电源", ld, banner=s["img"]))
        add_url(SITE + f"/products/{slug}/", "0.7", "weekly")
    else:
        title = f"{code} {cap} kVA {s['en']} | Shore Power Converter"
        desc = f"{code} {cap} kVA shore power converter: {s['vin']} {s['fin']} input, {s['vout']} output, {s['topo']}."
        body = banner(name, f"{cap} kVA · {s['vin']} {s['fin']} → {s['vout']}", [("Home", "/en/"), ("Products", "/en/products/"), (s["en"], f"/en/products/{s['slug']}/"), (code, "")], s["img"])
        body += f'''<section class="sec" style="padding-bottom:20px"><div class="wrap"><div class="pd"><div class="gal"><div class="main"><img src="/img/{s['gallery'][0]}.webp" alt="{esc(name)}"></div></div>
<div class="pinfo"><h2>{esc(name)}</h2><div class="tag">{cap} kVA · {esc(s['vin'])} → {esc(s['vout'])}</div><div class="kv"><div><b>Model</b><span>{code}</span></div><div><b>Capacity</b><span>{cap} kVA</span></div><div><b>Input current</b><span>{cur[0][1]} A</span></div><div><b>Output current</b><span>{cur[-1][1]} A</span></div></div>
<div class="btns"><a class="btn o" href="/en/contact/">Request a Quote</a><a class="btn lt" style="background:#eef5fc;color:#0057a6" href="/en/products/{s['slug']}/">View Series</a></div></div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose"><p class="lead">{esc(s['summary_en'])}</p>
<p>The {code} is rated {cap} kVA with {esc(s['vin'])} {s['fin']} input and {esc(s['vout'])} output. Estimated line currents are about {cur[0][1]} A on the input side and {cur[-1][1]} A on the output side; a {brk} A incoming breaker is suggested for pre-selection. Reference cabinet dimensions: {esc(dim)}.</p>
<h2>Technical Data</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>Item</th><th>Value</th></tr></thead><tbody>
<tr><td>Rated capacity</td><td>{cap} kVA</td></tr><tr><td>Input</td><td>{esc(s['vin'])} / {s['fin']}</td></tr><tr><td>Output</td><td>{esc(s['vout'])}</td></tr><tr><td>Topology</td><td>{esc(s['topo'])}</td></tr><tr><td>Frequency accuracy</td><td>±0.1 Hz</td></tr><tr><td>Efficiency</td><td>≥96% at rated load</td></tr><tr><td>Overload</td><td>110% continuous / 125% for 1 min</td></tr><tr><td>Protection</td><td>IP54 (IP55 optional)</td></tr><tr><td>Reference dimensions</td><td>{esc(dim)}</td></tr><tr><td>Cooling</td><td>Forced air</td></tr></tbody></table></div>
<h2>Applications</h2><ul class="ul">{''.join(f'<li>{esc(a)}</li>' for a in s['apps'])}</ul>
{enrich.en_model_extra(m)}
<h2>FAQ</h2>{faq_html(s['faq_en'], True)}</div></div></section>''' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
        ld = [crumb_ld([("Home", "/en/"), ("Products", "/en/products/"), (s["en"], f"/en/products/{s['slug']}/"), (code, f"/en/products/{slug}/")]),
              {"@context": "https://schema.org", "@type": "Product", "name": f"{code} {cap} kVA {s['en']}", "sku": code, "brand": {"@type": "Brand", "name": "Kejia Electric"}, "description": desc}]
        write(f"/en/products/{slug}/", page("en", f"/products/{slug}/", title, desc, body, f"{cap} kVA shore power converter, {code}", ld, banner=s["img"]))
        add_url(SITE + f"/en/products/{slug}/", "0.6", "weekly")

def part_page(p, lang):
    if lang == "en": return en_pages.part(globals(), p)
    is_en = lang == "en"; base = "/en" if is_en else ""
    name = p["en"] if is_en else p["name"]
    crumb = [("Home" if is_en else "首页", base + "/"), ("Products" if is_en else "产品中心", base + "/products/"), (name, "")]
    if not is_en:
        title = f"{p['name']}_{p['tag']}-科嘉电气"
        rows = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in p["params"])
        rel = "".join(f'<li><a href="/products/{s["slug"]}/">{esc(s["name"])}</a>：{s["caps"][0]}–{s["caps"][-1]}kVA</li>' for s in SERIES)
        body = banner(p["name"], p["tag"], crumb, p["img"])
        body += f'''<section class="sec" style="padding-bottom:10px"><div class="wrap"><div class="pd"><div class="gal"><div class="main"><img src="/img/{p['img']}.webp" alt="{esc(name)}"></div></div>
<div class="pinfo"><h2>{esc(name)}</h2><div class="tag">{esc(p['tag'])}</div><div class="btns"><a class="btn o" href="/contact/">获取报价</a><a class="btn" href="/products/">查看全部产品</a></div></div></div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="prose"><p class="lead">{esc(p['intro'][0])}</p>
<h2>产品特点</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in p['features'])}</ul>
<h2>技术参数</h2><div class="tbl-wrap"><table class="pt"><tbody>{rows}</tbody></table></div>
<p class="note">参数为系列通行配置，实际以合同技术协议与出厂资料为准。</p>
<h2>配套关系与选型建议</h2><p>{esc(p['intro'][0])} 该部件与岸电变频电源配套使用，选型时应按岸电电源容量、船型制式、安装位置与环境条件确定规格。</p><ul class="ul">{rel}</ul>
{enrich.zh_part(p)}
<h2>常见问题</h2>{faq_html(p['faq'], True)}</div></div></section>''' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
        ld = [crumb_ld([("首页", "/"), ("产品中心", "/products/"), (name, f"/products/{p['slug']}/")]),
              {"@context": "https://schema.org", "@type": "Product", "name": p["name"], "category": "岸电配套设备", "brand": {"@type": "Brand", "name": "科嘉电气"}, "description": p["tag"]}, faq_ld(p["faq"])]
        write(f"/products/{p['slug']}/", page("zh", f"/products/{p['slug']}/", title, f"{p['name']}：{p['tag']}。科嘉电气岸电配套产品，含技术参数、选型建议与常见问题。", body, f"{p['kw']},岸电配套,岸电设备", ld, banner=p["img"]))
        add_url(SITE + f"/products/{p['slug']}/", "0.8", "weekly")
    else:
        title = f"{p['en']} | {p['tag']}"
        rows = "".join(f"<tr><th>{esc(k)}</th><td>{esc(v)}</td></tr>" for k, v in p["params"])
        body = banner(name, p["tag"], crumb, p["img"])
        body += f'''<section class="sec"><div class="wrap"><div class="pd"><div class="gal"><div class="main"><img src="/img/{p['img']}.webp" alt="{esc(name)}"></div></div>
<div class="pinfo"><h2>{esc(name)}</h2><div class="tag">{esc(p['tag'])}</div><div class="btns"><a class="btn o" href="/en/contact/">Request a Quote</a></div></div></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="prose"><h2>Features</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in p['features'])}</ul>
<h2>Specifications</h2><div class="tbl-wrap"><table class="pt"><tbody>{rows}</tbody></table></div>
{enrich.zh_part_en(p)}
<h2>FAQ</h2>{faq_html(p['faq'][:2], True)}</div></div></section>''' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
        ld = [crumb_ld([("Home", "/en/"), ("Products", "/en/products/"), (name, f"/en/products/{p['slug']}/")])]
        write(f"/en/products/{p['slug']}/", page("en", f"/products/{p['slug']}/", title, p["tag"], body, p["kw"] + ", shore power component", ld, banner=p["img"]))
        add_url(SITE + f"/en/products/{p['slug']}/", "0.6", "weekly")

# ------------------------------------------------------------------ 场景
def scenes_hub(lang):
    if lang == "en": return en_pages.applications_hub(globals())
    is_en = lang == "en"; base = "/en" if is_en else ""
    if not is_en:
        cards = "".join(f'<a class="card" href="/applications/{s["slug"]}/"><div class="ph"><img src="/img/{s["img"]}.webp" alt="{esc(s["name"])}岸电" loading="lazy"></div><div class="bd"><h3>{esc(s["name"])}</h3><p>{esc(s["ship"])} · {esc(s["plan"])}</p><div class="go">查看方案 →</div></div></a>' for s in SCENES)
        body = banner("岸电应用场景", "按港口类型与船型划分的 16 个场景，逐场景给出供电制式与推荐配置", [("首页", "/"), ("应用场景", "")], "hero-1")
        body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>' + enrich.zh_hub("applications") + cta_band("zh")
        ld = [crumb_ld([("首页", "/"), ("应用场景", "/applications/")])]
        write("/applications/", page("zh", "/applications/", "岸电应用场景_邮轮母港_集装箱码头_修船厂岸电方案-科嘉电气", "按港口与船型划分的岸电应用场景：邮轮母港、集装箱码头、散货码头、客滚码头、修船厂、干船坞、造船厂、军港、海工、LNG、内河、渔港、游艇、化学品码头、冷藏箱堆场，逐场景给出供电制式与推荐配置。", body, "港口岸电,岸电应用场景,码头岸电,船舶岸电", ld, banner="hero-1"))
        add_url(SITE + "/applications/", "0.9", "weekly")
    else:
        cards = "".join(f'<a class="card" href="/en/applications/{s["slug"]}/"><div class="ph"><img src="/img/{s["img"]}.webp" alt="{esc(s["en"])}" loading="lazy"></div><div class="bd"><h3>{esc(s["en"])}</h3><p>{esc(s["plan"])}</p><div class="go">View →</div></div></a>' for s in SCENES)
        body = banner("Shore Power Applications", "16 port and vessel scenarios with recommended voltage, capacity and configuration", [("Home", "/en/"), ("Applications", "")], "hero-1")
        body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>' + cta_band("en")
        write("/en/applications/", page("en", "/applications/", "Shore Power Applications | Cruise, Container, Shipyard, Naval", "Shore power application scenarios: cruise terminals, container and bulk terminals, ro-ro, shipyards, dry docks, naval ports, offshore, LNG, inland ports, marinas and more.", body, "shore power applications, cold ironing", [crumb_ld([("Home", "/en/"), ("Applications", "/en/applications/")])], banner="hero-1"))
        add_url(SITE + "/en/applications/", "0.7", "weekly")

def scene_page(sc, lang):
    if lang == "en": return en_pages.scene(globals(), sc)
    is_en = lang == "en"; base = "/en" if is_en else ""
    name = sc["en"] if is_en else sc["name"]
    s = series_by_slug(sc["series"])
    crumb = [("Home" if is_en else "首页", base + "/"), ("Applications" if is_en else "应用场景", base + "/applications/"), (name, "")]
    if not is_en:
        cfg = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in sc["cfg"])
        body = banner(f"{sc['name']}岸电方案", f"{sc['ship']} · {sc['plan']}", crumb, sc["img"])
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{sc['name']}岸电方案面向{sc['ship']}，典型配置为{sc['plan']}，容量参考：{sc['cap']}。</p>
<h2>场景画像与供电制式</h2><div class="tbl-wrap"><table class="pt"><tbody><tr><th>典型船舶 / 设施</th><td>{esc(sc['ship'])}</td></tr><tr><th>推荐方案</th><td>{esc(sc['plan'])}</td></tr><tr><th>容量参考</th><td>{esc(sc['cap'])}</td></tr><tr><th>推荐产品系列</th><td><a href="/products/{s['slug']}/">{esc(s['name'])}</a></td></tr></tbody></table></div>
<h2>这个场景的三大难点</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in sc['pain'])}</ul>
<h2>推荐配置清单</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>设备</th><th>规格 / 型号</th><th>数量</th></tr></thead><tbody>{cfg}</tbody></table></div>
<p class="note">配置为典型方案，数量与规格需按泊位数量、船型与现场条件调整。</p>
<h2>实施要点</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in sc['tips'])}</ul>
{enrich.zh_scene(sc)}
<h2>常见问题</h2>{faq_html(sc['faq'], True)}
<p>相关产品：<a href="/products/{s['slug']}/">{esc(s['name'])}</a>　相关服务：<a href="/service/selection/">选型计算</a>　<a href="/solutions/system-design/">系统设计</a></p>
</div></div></section>''' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
        ld = [crumb_ld([("首页", "/"), ("应用场景", "/applications/"), (sc["name"], f"/applications/{sc['slug']}/")]), faq_ld(sc["faq"])]
        write(f"/applications/{sc['slug']}/", page("zh", f"/applications/{sc['slug']}/", f"{sc['name']}岸电方案_{sc['ship'].split('（')[0]}_制式与配置-科嘉电气", f"{sc['name']}岸电方案：典型{sc['ship']}，推荐{sc['plan']}。含供电制式、容量参考、配置清单、实施要点与常见问题。", body, f"{sc['kw']},{sc['name']}岸电,{sc['name']}岸电改造", ld, banner=sc["img"]))
        add_url(SITE + f"/applications/{sc['slug']}/", "0.8", "weekly")
    else:
        cfg = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in sc["cfg"])
        body = banner(f"{sc['en']} Shore Power", sc["plan"], crumb, sc["img"])
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{sc['en']} shore power: {sc['plan']}, capacity reference {sc['cap']}.</p>
<h2>Scenario</h2><div class="tbl-wrap"><table class="pt"><tbody><tr><th>Typical vessel</th><td>{esc(sc['ship'])}</td></tr><tr><th>Recommended solution</th><td>{esc(sc['plan'])}</td></tr><tr><th>Capacity reference</th><td>{esc(sc['cap'])}</td></tr><tr><th>Product line</th><td><a href="/en/products/{s['slug']}/">{esc(s['en'])}</a></td></tr></tbody></table></div>
<h2>Key Challenges</h2><ul class="ul">{''.join(f'<li>{esc(x)}</li>' for x in sc['pain'])}</ul>
<h2>Typical Configuration</h2><div class="tbl-wrap"><table class="tb"><thead><tr><th>Equipment</th><th>Specification</th><th>Qty</th></tr></thead><tbody>{cfg}</tbody></table></div>
{enrich.zh_scene_en(sc)}
<h2>FAQ</h2>{faq_html(sc['faq'], True)}</div></div></section>''' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
        ld = [crumb_ld([("Home", "/en/"), ("Applications", "/en/applications/"), (sc["en"], f"/en/applications/{sc['slug']}/")])]
        write(f"/en/applications/{sc['slug']}/", page("en", f"/applications/{sc['slug']}/", f"{sc['en']} Shore Power | {sc['plan']}", f"{sc['en']} shore power solution: {sc['plan']}, {sc['cap']}.", body, f"{sc['en']} shore power, cold ironing", ld, banner=sc["img"]))
        add_url(SITE + f"/en/applications/{sc['slug']}/", "0.6", "weekly")

# ------------------------------------------------------------------ 方案
def solutions_hub(lang):
    if lang == "en": return en_pages.solutions_hub(globals())
    is_en = lang == "en"
    if not is_en:
        cards = "".join(f'<a class="card" href="/solutions/{x["slug"]}/"><div class="ph"><img src="/img/{x["img"]}.webp" alt="{esc(x["name"])}" loading="lazy"></div><div class="bd"><h3>{esc(x["name"])}</h3><p>{esc(x["intro"][0])}</p><div class="go">查看方案 →</div></div></a>' for x in SOLUTIONS)
        body = banner("岸电解决方案", "从变流方式、电压等级到改造与切换，16 套方案覆盖岸电项目全流程", [("首页", "/"), ("解决方案", "")], "hero-2")
        body += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards}</div></div></section>' + enrich.zh_hub("solutions") + cta_band("zh")
        write("/solutions/", page("zh", "/solutions/", "岸电系统解决方案_50Hz转60Hz_高压岸电改造_无缝切换-科嘉电气", "岸电系统解决方案：50Hz 转 60Hz、60Hz 转 50Hz、高压/低压岸电改造、老旧码头升级、油改电、船岸无缝切换、系统设计与选型，含原理、配置与实施要点。", body, "船舶岸电系统,岸电方案,岸电改造,岸电系统设计", [crumb_ld([("首页", "/"), ("解决方案", "/solutions/")])], banner="hero-2"))
        add_url(SITE + "/solutions/", "0.9", "weekly")
    else:
        cards = "".join(f'<a class="card" href="/en/solutions/{x["slug"]}/"><div class="ph"><img src="/img/{x["img"]}.webp" alt="{esc(x["en"])}" loading="lazy"></div><div class="bd"><h3>{esc(x["en"])}</h3><div class="go">View →</div></div></a>' for x in SOLUTIONS)
        body = banner("Shore Power Solutions", "16 solutions from frequency conversion and voltage selection to retrofit and seamless transfer", [("Home", "/en/"), ("Solutions", "")], "hero-2")
        body += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards}</div></div></section>' + cta_band("en")
        write("/en/solutions/", page("en", "/solutions/", "Shore Power Solutions | 50/60Hz Conversion, HV Retrofit, Seamless Transfer", "Shore power solutions: 50 Hz to 60 Hz conversion, HV and LV retrofit, legacy terminal upgrade, oil-to-electric, seamless transfer and system design.", body, "shore power solutions, cold ironing system", [crumb_ld([("Home", "/en/"), ("Solutions", "/en/solutions/")])], banner="hero-2"))
        add_url(SITE + "/en/solutions/", "0.7", "weekly")

def solution_page(x, lang):
    if lang == "en": return en_pages.solution(globals(), x)
    is_en = lang == "en"; base = "/en" if is_en else ""
    name = x["en"] if is_en else x["name"]
    s = series_by_slug(x["series"])
    crumb = [("Home" if is_en else "首页", base + "/"), ("Solutions" if is_en else "解决方案", base + "/solutions/"), (name, "")]
    steps = "".join(f"<li>{esc(t)}</li>" for t in x["steps"])
    prins = "".join(f"<li>{esc(t)}</li>" for t in x["principles"])
    deliv = "".join(f"<li>{esc(t)}</li>" for t in x["deliver"])
    if not is_en:
        body = banner(x["name"], f"{x['intro'][0][:44]}…", crumb, x["img"])
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{esc(x['intro'][0])}</p>
<h2>方案原理与组成</h2><ul class="ul">{prins}</ul>
<h2>实施步骤</h2><ol class="steps">{steps}</ol>
<h2>交付物</h2><ul class="ul">{deliv}</ul>
{enrich.zh_solution(x)}
<h2>推荐设备</h2><p>本方案以 <a href="/products/{s['slug']}/">{esc(s['name'])}</a>（{s['caps'][0]}–{s['caps'][-1]}kVA）为核心设备，可按泊位条件配套隔离变压器、插座箱、电缆管理与监控计量装置。相关服务：<a href="/service/design/">方案设计</a>、<a href="/service/installation/">安装调试</a>、<a href="/service/commissioning/">验收检测</a>。</p>
<h2>常见问题</h2>{faq_html(x['faq'], True)}
</div></div></section>''' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
        ld = [crumb_ld([("首页", "/"), ("解决方案", "/solutions/"), (x["name"], f"/solutions/{x['slug']}/")]), faq_ld(x["faq"])]
        write(f"/solutions/{x['slug']}/", page("zh", f"/solutions/{x['slug']}/", f"{x['name']}_原理_配置_实施要点-科嘉电气", f"{x['name']}：{x['intro'][0][:70]}。含方案原理、实施步骤、交付物与常见问题。", body, f"{x['kw']},岸电方案,岸电系统", ld, banner=x["img"]))
        add_url(SITE + f"/solutions/{x['slug']}/", "0.8", "weekly")
    else:
        body = banner(name, x["intro"][0][:80], crumb, x["img"])
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{esc(x['intro'][0])}</p>
<h2>Principle &amp; Composition</h2><ul class="ul">{prins}</ul>
<h2>Implementation Steps</h2><ol class="steps">{steps}</ol>
<h2>Deliverables</h2><ul class="ul">{deliv}</ul>
{enrich.zh_solution_en(x)}
<h2>Recommended Equipment</h2><p><a href="/en/products/{s['slug']}/">{esc(s['en'])}</a></p>
<h2>FAQ</h2>{faq_html(x['faq'], True)}</div></div></section>''' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
        write(f"/en/solutions/{x['slug']}/", page("en", f"/solutions/{x['slug']}/", f"{name} | Shore Power Solution", x["intro"][0][:140], body, f"{name}, shore power solution", [crumb_ld([("Home", "/en/"), ("Solutions", "/en/solutions/"), (name, f"/en/solutions/{x['slug']}/")])], banner=x["img"]))
        add_url(SITE + f"/en/solutions/{x['slug']}/", "0.6", "weekly")

# ------------------------------------------------------------------ 服务
def services_hub(lang):
    if lang == "en": return en_pages.services_hub(globals())
    is_en = lang == "en"
    if not is_en:
        cards = "".join(f'<a class="card" href="/service/{v["slug"]}/"><div class="ph"><img src="/img/{v["img"]}.webp" alt="{esc(v["name"])}" loading="lazy"></div><div class="bd"><h3>{esc(v["name"])}</h3><p>{esc(v["desc"])}</p><div class="go">查看详情 →</div></div></a>' for v in SERVICES)
        body = banner("服务支持", "选型、设计、安装、验收、运维、备件、培训与质保的全生命周期服务", [("首页", "/"), ("服务支持", "")], "ws-5")
        body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>' + enrich.zh_hub("service") + cta_band("zh")
        write("/service/", page("zh", "/service/", "岸电服务支持_选型设计_安装调试_验收运维-科嘉电气", "岸电全生命周期服务：选型计算、方案设计、安装调试、验收检测、运维保养、备件供应、操作培训与质保响应，明确各阶段交付物。", body, "岸电服务,岸电安装调试,岸电验收", [crumb_ld([("首页", "/"), ("服务支持", "/service/")])], banner="ws-5"))
        add_url(SITE + "/service/", "0.7", "monthly")
    else:
        cards = "".join(f'<a class="card" href="/en/service/{v["slug"]}/"><div class="ph"><img src="/img/{v["img"]}.webp" alt="{esc(v["en"])}" loading="lazy"></div><div class="bd"><h3>{esc(v["en"])}</h3><div class="go">View →</div></div></a>' for v in SERVICES)
        body = banner("Service & Support", "Selection, design, commissioning, acceptance, O&M, spare parts, training and warranty", [("Home", "/en/"), ("Service", "")], "ws-5")
        body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>' + cta_band("en")
        write("/en/service/", page("en", "/service/", "Shore Power Service & Support | Commissioning, O&M, Spare Parts", "Full lifecycle shore power service: sizing, system design, installation, commissioning, acceptance, maintenance, spare parts and training.", body, "shore power service", [crumb_ld([("Home", "/en/"), ("Service", "/en/service/")])], banner="ws-5"))
        add_url(SITE + "/en/service/", "0.6", "monthly")

def service_page(v, lang):
    if lang == "en": return en_pages.service(globals(), v)
    is_en = lang == "en"; base = "/en" if is_en else ""
    name = v["en"] if is_en else v["name"]
    crumb = [("Home" if is_en else "首页", base + "/"), ("Service" if is_en else "服务支持", base + "/service/"), (name, "")]
    items = "".join(f"<li>{esc(t)}</li>" for t in v["items"])
    steps = "".join(f"<li>{esc(t)}</li>" for t in v["steps"])
    if not is_en:
        body = banner(v["name"], v["desc"][:52] + "…", crumb, v["img"])
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{esc(v['desc'])}</p>
<h2>服务内容</h2><ul class="ul">{items}</ul>
<h2>服务流程</h2><ol class="steps">{steps}</ol>
<h2>服务说明</h2><p>{esc(v['desc'])} 服务可由码头运营方在设备采购时一并选择，也可在设备投运后按年度签订服务协议。服务范围与响应时效以合同约定为准。</p>
{enrich.zh_service(v)}
<h2>常见问题</h2>{faq_html(v['faq'], True)}</div></div></section>''' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
        write(f"/service/{v['slug']}/", page("zh", f"/service/{v['slug']}/", f"{v['name']}_{v['kw']}_流程与交付-科嘉电气", f"{v['name']}：{v['desc']}", body, f"{v['kw']},岸电服务", [crumb_ld([("首页", "/"), ("服务支持", "/service/"), (v["name"], f"/service/{v['slug']}/")]), faq_ld(v["faq"])], banner=v["img"]))
        add_url(SITE + f"/service/{v['slug']}/", "0.6", "monthly")
    else:
        body = banner(name, v["desc"][:90], crumb, v["img"])
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><h2>Scope</h2><ul class="ul">{items}</ul><h2>Process</h2><ol class="steps">{steps}</ol>{enrich.zh_service_en(v)}<h2>FAQ</h2>{faq_html(v['faq'], True)}</div></div></section>''' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
        write(f"/en/service/{v['slug']}/", page("en", f"/service/{v['slug']}/", f"{name} | Shore Power Service", v["desc"], body, "shore power service", [crumb_ld([("Home", "/en/"), ("Service", "/en/service/"), (name, f"/en/service/{v['slug']}/")])], banner=v["img"]))
        add_url(SITE + f"/en/service/{v['slug']}/", "0.5", "monthly")

# ------------------------------------------------------------------ 案例
def cases_hub(lang):
    if lang == "en": return en_pages.cases_hub(globals())
    is_en = lang == "en"
    if not is_en:
        cards = "".join(f'<a class="card" href="/cases/{c["slug"]}/"><div class="ph"><img src="/img/{c["img"]}.webp" alt="{esc(c["name"])}" loading="lazy"></div><div class="bd"><div class="k">{esc(c["cap"])}</div><h3>{esc(c["name"])}</h3><p>{esc(c["bg"])}</p><div class="go">查看案例 →</div></div></a>' for c in CASES)
        body = banner("工程案例", "按场景与容量整理的岸电项目配置思路（脱敏模板，真实数据以项目授权为准）", [("首页", "/"), ("工程案例", "")], "case-10")
        body += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards}</div></div></section><section class="sec" style="padding-top:0"><div class="wrap"><div class="prose" style="max-width:980px"><h2>怎样参考这些案例</h2><p>案例按场景与容量区间整理，重点在于说明容量如何从负荷清单推导出来、系统为什么这样配置、现场实施时哪些环节容易卡住。真实项目还要看泊位数量、船型变化、供电变压器余量与运营方式，不能把某一案例的容量直接照搬到另一处码头。用于预算时，建议把设备、土建、电缆与安装分别列出估算；用于技术评审时，则先核对电压频率、船岸接口、保护与联锁是否完整。案例为脱敏模板，不代表具体项目的实测数据，具体方案请以设计文件与技术协议为准。</p></div></div></section>' + enrich.zh_hub("cases") + cta_band("zh")
        write("/cases/", page("zh", "/cases/", "岸电工程案例_邮轮母港_集装箱码头_修船厂岸电项目-科嘉电气", "岸电工程案例：邮轮母港高压岸电、集装箱码头岸电改造、修船厂移动式岸电、造船厂系泊试验电源等，按场景与功率区间分类。", body, "岸电工程案例,岸电项目,岸电改造案例", [crumb_ld([("首页", "/"), ("工程案例", "/cases/")])], banner="case-10"))
        add_url(SITE + "/cases/", "0.7", "monthly")
    else:
        cards = "".join(f'<a class="card" href="/en/cases/{c["slug"]}/"><div class="ph"><img src="/img/{c["img"]}.webp" alt="{esc(c["en"])}" loading="lazy"></div><div class="bd"><div class="k">{esc(c["cap"])}</div><h3>{esc(c["en"])}</h3><div class="go">View →</div></div></a>' for c in CASES)
        body = banner("Project Cases", "Reference configurations by scenario and capacity (anonymised templates)", [("Home", "/en/"), ("Cases", "")], "case-10")
        body += f'<section class="sec"><div class="wrap"><div class="grid g3">{cards}</div></div></section>' + cta_band("en")
        write("/en/cases/", page("en", "/cases/", "Shore Power Project Cases | Cruise, Container, Shipyard", "Shore power project cases by scenario and capacity.", body, "shore power cases", [crumb_ld([("Home", "/en/"), ("Cases", "/en/cases/")])], banner="case-10"))
        add_url(SITE + "/en/cases/", "0.5", "monthly")

def case_page(c, lang):
    if lang == "en": return en_pages.case(globals(), c)
    is_en = lang == "en"; base = "/en" if is_en else ""
    name = c["en"] if is_en else c["name"]
    crumb = [("Home" if is_en else "首页", base + "/"), ("Cases" if is_en else "工程案例", base + "/cases/"), (name, "")]
    s = series_by_slug(c["series"]); sc = scene_by_slug(c["scene"])
    bg_img = sc["img"] if sc else c["img"]
    if not is_en:
        tr = lambda arr: "".join(f"<li>{esc(x)}</li>" for x in arr)
        body = banner(c["name"], f"配置容量 {c['cap']} · {s['name']}", crumb, bg_img)
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{esc(c['bg'])}</p>
<div class="grid g2" style="margin-bottom:20px"><img src="/img/{c['img']}.webp" alt="{esc(c['name'])}" style="border-radius:6px" loading="lazy"><img src="/img/{bg_img}.webp" alt="{esc(sc['name'] if sc else '')}" style="border-radius:6px" loading="lazy"></div>
<h2>项目背景</h2><p>{esc(c['bg'])}</p>
<h2>主要难点</h2><ul class="ul">{tr(c['challenge'])}</ul>
<h2>解决方案</h2><ul class="ul">{tr(c['solution'])}</ul>
<h2>运行效果</h2><ul class="ul">{tr(c['result'])}</ul>
<p class="note">{esc(c['note'])}</p>
{enrich.zh_case(c)}
<h2>相关方案与产品</h2><p><a href="/products/{s['slug']}/">{esc(s['name'])}</a>　<a href="/applications/{sc['slug']}/">{esc(sc['name'])}岸电方案</a>　<a href="/solutions/">更多解决方案</a></p>
</div></div></section>''' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
        write(f"/cases/{c['slug']}/", page("zh", f"/cases/{c['slug']}/", f"{c['name'].split('（')[0]}_岸电案例_配置与实施要点-科嘉电气", f"{c['name']}：项目背景、容量配置（{c['cap']}）、系统方案、实施难点与运行效果。脱敏模板，真实数据以授权为准。", body, f"{c['cap']}岸电案例,岸电项目案例,{s['kw']}", [crumb_ld([("首页", "/"), ("工程案例", "/cases/"), (c["name"], f"/cases/{c['slug']}/")])], banner=bg_img))
        add_url(SITE + f"/cases/{c['slug']}/", "0.6", "monthly")
    else:
        body = banner(name, f"{c['cap']} · {s['en']}", crumb, bg_img)
        body += f'''<section class="sec"><div class="wrap"><div class="prose"><p class="lead">{esc(c['bg'])}</p>
<img src="/img/{c['img']}.webp" alt="{esc(name)}" style="border-radius:6px" loading="lazy">
<h2>Challenges</h2><ul class="ul">{''.join(f"<li>{esc(x)}</li>" for x in c['challenge'])}</ul>
<h2>Solution</h2><ul class="ul">{''.join(f"<li>{esc(x)}</li>" for x in c['solution'])}</ul>
<h2>Results</h2><ul class="ul">{''.join(f"<li>{esc(x)}</li>" for x in c['result'])}</ul>
<p class="note">{esc(c['note'])}</p>
{enrich.zh_case_en(c)}</div></div></section>''' + cta_band("en")
        write(f"/en/cases/{c['slug']}/", page("en", f"/cases/{c['slug']}/", f"{name} | Shore Power Case", c["bg"], body, "shore power case", [crumb_ld([("Home", "/en/"), ("Cases", "/en/cases/"), (name, f"/en/cases/{c['slug']}/")])], banner=bg_img))
        add_url(SITE + f"/en/cases/{c['slug']}/", "0.5", "monthly")

# ------------------------------------------------------------------ 资料中心
def resource_article(r):
    """返回中文正文 html 片段 + FAQ 列表（用于 FAQPage）"""
    k = r["kind"]; faqs = []
    if k == "terms":
        rows = "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in TERMS)
        return f'''<p class="lead">{esc(r['summary'])}</p><p>岸电行业里同一件事常有多种叫法，例如“岸电”“岸基供电系统”“冷铁供电”“AMP”，在招标文件、船东方资料与国外标准中可能交替出现。下表整理了常用术语及其中英文对照，便于在方案沟通与文件编写时统一称呼。</p>
<div class="tbl-wrap"><table class="tb"><thead><tr><th>术语</th><th>英文</th><th>说明</th></tr></thead><tbody>{rows}</tbody></table></div>
<p>除术语本身，实际沟通中还会遇到“岸电箱”“岸电桩”“岸电电源柜”等偏口语的说法。它们大多指岸电系统中的某一部件或某一环节，正式文件中建议使用上表的标准表述，避免歧义。</p>''', faqs
    if k == "faq":
        return f'''<p class="lead">{esc(r['summary'])}</p><p>以下问题来自船东、码头运营方与设计单位的常见咨询，按选型、容量、并网、谐波、防腐、验收与运维的顺序整理。</p>{faq_html(FAQ_POOL, True)}''', FAQ_POOL
    if k == "tool":
        return f'''<p class="lead">{esc(r['summary'])}</p>
<div class="tool" id="capcalc"><form id="ccf"><div><label>同时使用的用电设备总功率（kW）</label><input name="kw" type="number" value="300" min="1" step="1"></div>
<div><label>综合功率因数</label><input name="cos" type="number" value="0.8" min="0.5" max="1" step="0.01"></div>
<div><label>负荷率（同时率）</label><input name="load" type="number" value="0.85" min="0.3" max="1" step="0.05"></div>
<div><label>提示</label><input value="容量 = 有功功率 ÷ 功率因数 ÷ 负荷率" readonly></div>
<div class="out" id="ccout">请输入负荷后自动估算</div></form></div>
<h2>计算说明</h2><p>岸电电源容量通常按视在功率（kVA）表示，计算时先把同时使用的设备有功功率相加，再除以综合功率因数得到视在功率，最后除以负荷率（同时率）得到建议容量，并按标准容量档位向上选取。</p>
<ul class="ul"><li>功率因数：船舶综合负荷通常取 0.8 左右，变频设备较多时可取 0.85–0.9</li><li>负荷率：靠港期间设备不会全部同时运行，常取 0.8–0.9；冷藏箱占比高时可取 0.7–0.85</li><li>余量：本工具结果未包含电机启动冲击与容量余量，工程上通常再加 15%–20%</li></ul>
<h2>示例</h2><p>某散货船靠港同时使用负荷 300kW，功率因数 0.8、负荷率 0.85，则视在功率约 441kVA，建议向上选择 500kVA 档位。若船上有 90kW 电机直接启动，还需要按启动电流校核。</p>''', faqs
    if k == "table":
        if r["slug"] == "hv-vs-lv":
            rows = [("单船容量", "500kVA 以下", "630kVA 以上"), ("典型船型", "散货船、渡轮、内河船、渔船", "邮轮、大型集装箱船、LNG 船"), ("电缆与连接", "电流大、根数多、插拔费力", "电压高、电流小、电缆轻、连接快"), ("设备投资", "相对低", "相对高"), ("施工与土建", "改造量小", "需高压区、安全距离与专业运维"), ("船端改造", "较少", "需核对或改造受电装置与保护"), ("运维", "普通电工可维护", "需高压电工资质")]
            tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
            return f'''<p class="lead">{esc(r['summary'])}</p><p>高低压岸电没有绝对的好坏，关键看单船靠港负荷与泊位船型。下表从六个维度对比，可作为方案初选时的参考。</p>
<div class="tbl-wrap"><table class="tb"><thead><tr><th>对比项</th><th>低压岸电</th><th>高压岸电</th></tr></thead><tbody>{tr}</tbody></table></div>
<p>实践中常按“单船负荷 500kVA”作为粗略分界：低于该值且船型固定，低压方案更经济；超过该值或服务邮轮、大型集装箱船，高压方案在电缆重量与连接效率上的优势会盖过投资差异。无论选择哪种方案，都应结合泊位数、船期、供电容量与运维能力综合判断。</p>''', faqs
        rows = [("噪声", "无旋转部件，主要为风机噪声", "辅机与发电机噪声持续"), ("排放", "零排放，改善港区与船员环境", "靠港期间持续排放"), ("度电成本", "电费 + 设备折旧 + 维护", "燃油成本 + 机油 + 维护"), ("可靠性", "依赖电网与设备，配冗余可提高", "单机孤网运行，受限于机组状态"), ("维护", "滤网、风机、板卡定期检查", "机油、滤芯、冷却液、发电机维护")]
        tr = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in rows)
        return f'''<p class="lead">{esc(r['summary'])}</p><p>对船东而言，岸电与船用发电机是两种不同的靠港供电方式。下面的对比从船东最关心的几个角度展开。</p>
<div class="tbl-wrap"><table class="tb"><thead><tr><th>对比项</th><th>变频岸电</th><th>船用柴油发电机</th></tr></thead><tbody>{tr}</tbody></table></div>
<p>经济性上，岸电能否省钱取决于当地电价、柴油价格、靠港时长与设备利用率。港口有岸电优惠政策或使用率要求时，岸电的吸引力会更明显；船东在决策前应结合实际靠港记录测算，而不是简单套用单一数字。</p>''', faqs
    if k == "checklist":
        items = ["设备合格证、出厂试验报告、说明书与装箱单", "竣工图、系统单线图与实际接线一致性", "柜体外观、铭牌、防护与防腐涂层", "绝缘电阻测试（主回路、控制回路）", "接地电阻与等电位连接检查", "相序、输出电压与频率精度", "空载、负载与过载保护动作试验", "插座箱机械联锁与带电指示功能", "谐波与电能质量测试", "计量装置精度与计费数据核对", "并网切换与逆功率保护试验（如配置）", "紧急停机、加热除湿与监控告警联动", "操作与维护培训记录"]
        tr = "".join(f"<tr><td>{i+1}</td><td>{esc(x)}</td><td>□ 合格　□ 不合格</td></tr>" for i, x in enumerate(items))
        return f'''<p class="lead">{esc(r['summary'])}</p><p>验收前建议由施工方、设备方与业主三方共同确认清单，逐项检测并记录数据。下表为通用模板，可按项目实际增删。</p>
<div class="tbl-wrap"><table class="tb"><thead><tr><th>序号</th><th>验收项目</th><th>结果</th></tr></thead><tbody>{tr}</tbody></table></div>
<p>验收资料应与检测记录一并归档，作为后续运维与质保的依据。</p>''', faqs
    if k == "article":
        arts = {
            "standards": [("岸电标准为什么重要", ["岸电涉及船与岸两套系统，接口、保护、通信与安全联锁必须遵循统一规则，否则会出现插头不匹配、保护不配合、送电步骤无法确认等问题。", "国际电工委员会发布的 IEC 80005 系列是高压岸电连接系统的核心标准，包括系统总体要求与数据通信接口；IEC 62613 针对船岸连接器，规定了不同电流等级连接器的结构、试验与标识要求。国内也发布了港口岸电设施建设与船舶受电设施的相关技术要求。", "具体版本号、适用条款与强制范围需结合项目所在地区确认，本文用于建立总体认知，不作为标准条款的替代。"])],
            "wiring": [("典型单线结构", ["低压岸电典型单线由进线开关、变频电源、隔离变压器、出线开关、插座箱与船端受电屏组成；高压系统在此基础上增加高压开关柜、保护与接地开关、船岸信号连接。", "船岸连接需要确认：插头插座插合到位、接地连接可靠、电缆无异常、船端受电装置就绪。只有这些信号全部满足，允许合闸信号才会发出。", "同步并网的方案还需要在控制回路中加入同期检测和逆功率保护，并把合闸窗口限制在相角允许范围内。"])],
            "carbon": [("节油与减排测算方法", ["节油量估算公式：节油量（kg）= 船用辅机每小时油耗（kg/h）× 岸电供电小时数。辅机油耗可按船型与负载率查主机厂资料或估算。", "减排量可按柴油消耗量乘以排放因子估算二氧化碳、氮氧化物与颗粒物；不同研究给出的因子略有差异，应按采用来源标注。", "投资回收期 = 岸电项目总投资 ÷ 年节约费用，年节约费用 = 年节油量 × 油价 + 维护费用节省 − 年电费 − 年运维费用。", "需要注意：靠港时长、岸电使用率、油价与电价都在变化，测算结果应作为决策参考并随参数更新。"])],
            "ship-receiving": [("船端受电装置的基本要求", ["船端受电装置包括受电屏、岸电电缆与插头、保护装置与信号接口，其容量与电压等级需与船舶靠港负荷匹配。", "常见不符合项包括：受电屏容量不足、保护定值与岸端不配合、缺少船岸连接确认信号、插头型式不一致、电缆长度或截面不满足要求。", "船东改造前应确认船级社与港口的相关要求，并在靠泊前与码头方确认接口、制式与操作流程。"])],
            "buying-guide": [("岸电采购的六个要点", ["先确定船型、制式与容量，再谈价格；需求不清时报价无法比较。", "技术规格书要写明输入输出电压频率、容量、过载、谐波、防护等级、通讯接口与随机文件。", "比价时不要只看整机价格，要比较包含隔离变、插座箱、电缆、安装与调试的总投资。", "合同应明确供货范围、交付计划、付款节点、质保期限与响应时效、培训与备件。", "验收条款要与清单对应，保留检测报告与图纸资料。"])],
            "selection-guide": [("船用岸电电源选型步骤", ["第一步：确定船型与供电制式，明确电压、频率与相数。", "第二步：整理靠港负荷清单，包括生活、通风、照明、冷藏、泵组与装卸设备功率。", "第三步：计算视在功率 = 同时使用有功功率 ÷ 功率因数 ÷ 负荷率，并加 15%–20% 余量。", "第四步：校核电机启动冲击，必要时软启动或错峰。", "第五步：确定单机或并联、安装位置与进出线方式，配置隔离变、插座箱、计量与监控。", "第六步：核对上级开关与变压器余量，确认保护整定与谐波要求。"])],
        }
        secs = arts.get(r["slug"], [])
        out = [f'<p class="lead">{esc(r["summary"])}</p>']
        for h, ps in secs:
            out.append(f"<h2>{esc(h)}</h2>" + "".join(f"<p>{esc(p)}</p>" for p in ps))
        extra_res = {
          "buying-guide": "<h2>合同与验收条款</h2><p>采购合同除价格和交期外，建议写明供货范围、技术规格、验收标准、质保期、响应时间与培训安排。若包含土建或安装，需明确界面划分：设备基础的标高与荷载由谁确认、电缆由谁敷设、二次接线由谁完成、调试由谁牵头。条款写得越具体，现场出现理解偏差时越容易解决。质保期内应保留完整的调试记录与故障处理记录，作为后续维护与责任界定的依据。</p>",
          "selection-guide": "<h2>常见选型误区</h2><p>常见的误判包括把船上所有设备铭牌功率直接相加，忽略同时使用系数；只看有功功率而忽略功率因数与负荷率；没有校核大功率电机的启动电流；以及只按容量选设备，没有确认船端电压频率和接口。还有一种情况是为了省钱选刚好覆盖的容量，结果船型略有变化或首期只服务部分泊位，后期扩容既要停机又要增加母线改造费用。预留并联接口与扩展空间，往往比后期改造成本更低。</p>",
          "ship-receiving": "<h2>船端改造如何安排</h2><p>船端改造通常先核对受电屏容量、保护形式与船级社要求，再确认电缆与插头的规格。若船舶短期内没有进厂计划，可以先准备可移动的适配电缆与转换接口，满足常用码头的连接要求。船东与码头方应在首次使用前共同确认送电顺序、急停复位步骤与异常处置流程，并把这些内容写入靠港操作卡片，减少因不熟悉流程导致的延误。</p>",
          "wiring": "<h2>接线与调试检查</h2><p>接线完成后，先核对相序与进线电压，确认控制电源、加热除湿与风机转向正常，再逐路检查输出开关与插座箱的联锁信号。主回路要做绝缘与接地连续性检查，控制回路要逐点核对输入输出信号。负载试验应从低载逐步增加，观察电压频率、电流平衡与温升情况。若配置并网切换功能，还应在调试前确认同期定值与逆功率保护动作值，并进行模拟试验。</p>",
        }
        if r["slug"] in extra_res:
            out.append(extra_res[r["slug"]])
        out.append('<h2>还需要哪些资料</h2><p>可以把具体船型、泊位条件和容量需求发给我们，工程师会按项目情况补充计算书、单线图建议与设备清单。也可以通过下方表单直接提交需求。</p>')
        return "".join(out), faqs
    return f'<p class="lead">{esc(r["summary"])}</p>', faqs

def resources_hub(lang):
    if lang == "en": return en_pages.resources_hub(globals())
    is_en = lang == "en"
    if not is_en:
        cards = "".join(f'<a class="card" href="/resources/{r["slug"]}/"><div class="ph" style="background:#eef5fc;display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700;color:#0057a6;aspect-ratio:4/3">{"工具" if r["kind"]=="tool" else ("FAQ" if r["kind"]=="faq" else ("词表" if r["kind"]=="terms" else ("清单" if r["kind"]=="checklist" else ("对比" if r["kind"]=="table" else "资料"))))}</div><div class="bd"><h3>{esc(r["name"])}</h3><p>{esc(r["summary"])}</p><div class="go">查看详情 →</div></div></a>' for r in RESOURCES)
        body = banner("技术资料中心", "选型手册、容量计算工具、FAQ、术语表、验收清单与标准解读", [("首页", "/"), ("服务支持", "/service/"), ("技术资料", "")], "ws-7")
        body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>' + enrich.zh_hub("resources") + cta_band("zh")
        write("/resources/", page("zh", "/resources/", "岸电技术资料下载_选型手册_接线图_验收清单-科嘉电气", "岸电技术资料：标准规范解读、选型手册、容量计算工具、验收清单模板、常见问题、术语表、节油与碳减排测算，帮助采购与设计人员快速选型。", body, "岸电资料,岸电选型手册,岸电容量计算", [crumb_ld([("首页", "/"), ("技术资料", "/resources/")])], banner="ws-7"))
        add_url(SITE + "/resources/", "0.8", "weekly")
    else:
        cards = "".join(f'<a class="card" href="/en/resources/{r["slug"]}/"><div class="bd"><h3>{esc(r["en"])}</h3><p>{esc(r["summary"])}</p><div class="go">View →</div></div></a>' for r in RESOURCES)
        body = banner("Technical Resources", "Selection handbook, capacity calculator, FAQ, glossary, checklist and standards notes", [("Home", "/en/"), ("Resources", "")], "ws-7")
        body += f'<section class="sec"><div class="wrap"><div class="grid g4">{cards}</div></div></section>' + cta_band("en")
        write("/en/resources/", page("en", "/resources/", "Shore Power Resources | Tools, FAQ and Guides", "Shore power technical resources: capacity calculator, FAQ, glossary, acceptance checklist and standards notes.", body, "shore power resources", [crumb_ld([("Home", "/en/"), ("Resources", "/en/resources/")])], banner="ws-7"))
        add_url(SITE + "/en/resources/", "0.6", "weekly")

def resource_page(r, lang):
    if lang == "en": return en_pages.resource(globals(), r)
    is_en = lang == "en"; base = "/en" if is_en else ""
    if not is_en:
        body_html, faqs = resource_article(r)
        _tail, _tf = enrich.zh_resource_tail(r)
        body_html = body_html + _tail
        faqs = list(faqs) + list(_tf)
        name = r["name"]
        body = banner(name, r["summary"][:56], [("首页", "/"), ("技术资料", "/resources/"), (name, "")], "ws-7")
        body += f'<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px">{body_html}</div></div></section>' + cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
        ld = [crumb_ld([("首页", "/"), ("技术资料", "/resources/"), (name, f"/resources/{r['slug']}/")])]
        if faqs:
            ld.append(faq_ld(faqs))
        write(f"/resources/{r['slug']}/", page("zh", f"/resources/{r['slug']}/", f"{name}_{r['kw']}-科嘉电气", r["summary"], body, f"{r['kw']},岸电资料,岸电技术", ld, banner="ws-7"))
        add_url(SITE + f"/resources/{r['slug']}/", "0.7", "monthly")
    else:
        name = r["en"]
        body = banner(name, r["summary"], [("Home", "/en/"), ("Resources", "/en/resources/"), (name, "")], "ws-7")
        extra = ""
        if r["slug"] == "capacity-calculator":
            extra = '''<div class="tool" id="capcalc"><form id="ccf"><div><label>Total active load (kW)</label><input name="kw" type="number" value="300"></div><div><label>Power factor</label><input name="cos" type="number" value="0.8" step="0.01"></div><div><label>Load factor</label><input name="load" type="number" value="0.85" step="0.05"></div><div><label>Formula</label><input value="kVA = kW ÷ PF ÷ load factor" readonly></div><div class="out" id="ccout"></div></form></div>'''
        elif r["slug"] == "faq":
            extra = faq_html([(q, a) for q, a in FAQ_POOL[:12]], True)
        elif r["slug"] == "glossary":
            extra = '<div class="tbl-wrap"><table class="tb"><thead><tr><th>Term</th><th>English</th><th>Notes</th></tr></thead><tbody>' + "".join(f"<tr><td>{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td></tr>" for a, b, c in TERMS) + "</tbody></table></div>"
        else:
            extra = f"<p>{esc(r['summary'])}</p><p>Please contact our engineers for the detailed document tailored to your vessel type, berth and capacity. We can provide calculation notes, single-line diagram suggestions and an equipment list.</p>"
        body += f'<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px">{extra}</div></div></section>' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
        write(f"/en/resources/{r['slug']}/", page("en", f"/resources/{r['slug']}/", f"{name} | Shore Power Resources", r["summary"], body, "shore power resources", [crumb_ld([("Home", "/en/"), ("Resources", "/en/resources/"), (name, f"/en/resources/{r['slug']}/")])], banner="ws-7"))
        add_url(SITE + f"/en/resources/{r['slug']}/", "0.5", "monthly")

# ------------------------------------------------------------------ 新闻
_NEWS_CACHE = None
_NAV_CACHE = None

def news_data():
    global _NEWS_CACHE
    if _NEWS_CACHE is not None:
        return _NEWS_CACHE
    items = []
    seen = set()
    files = [ROOT / "data" / "news_auto.json", ROOT / "data" / "news_human.json"]
    files += sorted((ROOT / "data" / "bulk").glob("news_bulk_*.json"))
    files += sorted((ROOT / "data" / "bulk2").glob("news_bulk2_*.json"))
    for f in files:
        if not f.exists():
            continue
        for a in json.loads(f.read_text(encoding="utf-8")):
            if a.get("slug") in seen:
                continue
            seen.add(a.get("slug"))
            if a.get("cluster") == "hy海外":
                a = dict(a)
                a["cluster"] = "ov"
            items.append(a)
    items.sort(key=lambda a: (a.get("date", ""), a.get("slug", "")), reverse=True)
    _NEWS_CACHE = items
    return items

NEWS_PER_PAGE = 60


def news_item_html(chunk):
    return "".join(f'<div class="news-item"><div class="dt"><b>{esc(a["date"][8:10])}</b><span>{esc(a["date"][:7])}</span></div><div><h3><a href="/news/{a["slug"]}.html">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p></div></div>' for a in chunk)


def pager_html(total_pages, cur, base):
    if total_pages <= 1:
        return ""
    def u(k):
        return base if k == 0 else f"{base}page/{k+1}/"
    nums = []
    lo = max(0, cur - 3)
    hi = min(total_pages, cur + 4)
    if lo > 0:
        nums.append(f'<a href="{u(0)}">1</a>')
        if lo > 1:
            nums.append('<span style="padding:7px 4px;color:#7b8899">...</span>')
    for k in range(lo, hi):
        nums.append(f'<a class="{"on" if k == cur else ""}" href="{u(k)}">{k+1}</a>')
    if hi < total_pages:
        if hi < total_pages - 1:
            nums.append('<span style="padding:7px 4px;color:#7b8899">...</span>')
        nums.append(f'<a href="{u(total_pages-1)}">{total_pages}</a>')
    prev = f'<a href="{u(cur-1)}">上一页</a>' if cur > 0 else ""
    nxt = f'<a href="{u(cur+1)}">下一页</a>' if cur + 1 < total_pages else ""
    return f'<div class="pager">{prev}{"".join(nums)}{nxt}</div>'


def art_nav(a):
    """按发布时间排序的前后篇，用于文章底部导航。"""
    global _NAV_CACHE
    if _NAV_CACHE is None:
        items = news_data()
        _NAV_CACHE = {}
        for i, x in enumerate(items):
            _NAV_CACHE[x["slug"]] = (items[i + 1] if i + 1 < len(items) else None,
                                     items[i - 1] if i > 0 else None)
    return _NAV_CACHE.get(a["slug"], (None, None))


def itemlist_ld(chunk, base=None):
    return {"@context": "https://schema.org", "@type": "ItemList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": x["title"], "url": SITE + f"/news/{x['slug']}.html"} for i, x in enumerate(chunk)]}


def news_hub():
    news = news_data()
    cards = "".join(f'<div class="card"><div class="bd" style="border-top:0"><div class="k">{esc(a["date"])} · {esc(a.get("cluster_name",""))}</div><h3><a href="/news/{a["slug"]}.html">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p><div class="go"><a href="/news/{a["slug"]}.html">阅读全文 →</a></div></div></div>' for a in news[:12])
    return cards

def news_hub_page(lang):
    if lang == "en": return en_pages.news_hub(globals())
    is_en = lang == "en"
    if not is_en:
        cl = "".join(f'<a class="btn lt" style="background:#eef5fc;color:#0057a6;margin:0 8px 10px 0" href="/news/{c["slug"]}/">{esc(c["name"])}</a>' for c in CLUSTERS)
        news = news_data()
        per = NEWS_PER_PAGE
        chunks = [news[i:i + per] for i in range(0, len(news), per)] or [[]]
        total = len(chunks)
        desc = "岸电行业资讯与技术文章：港口岸电政策、标准动态、选型计算、施工验收与运维知识，每天更新。"
        for i, chunk in enumerate(chunks):
            url = "/news/" if i == 0 else f"/news/page/{i+1}/"
            title = "岸电行业资讯_政策标准_技术文章-科嘉电气" if i == 0 else f"岸电行业资讯_第{i+1}页-科嘉电气"
            body = banner("新闻资讯", "岸电技术文章、选型指南、政策标准与项目动态，每天更新", [("首页", "/"), ("新闻资讯", "" if i == 0 else "/news/"), (f"第{i+1}页", "") if i else ("新闻资讯", "")], "ws-1")
            body += f'<section class="sec"><div class="wrap"><div style="margin-bottom:20px">{cl}</div>{news_item_html(chunk)}{pager_html(total, i, "/news/")}</div></section>'
            body += cta_band("zh")
            write(url, page("zh", url, title, desc, body, "岸电资讯,岸电技术文章,岸电政策", [crumb_ld([("首页", "/"), ("新闻资讯", "/news/")]), itemlist_ld(chunk)], banner="ws-1"))
            add_url(SITE + url, "0.8" if i == 0 else "0.4", "daily" if i == 0 else "weekly")
    else:
        news = news_data()
        items = "".join(f'<div class="news-item"><div class="dt"><b>{esc(a["date"][8:10])}</b><span>{esc(a["date"][:7])}</span></div><div><h3><a href="/news/{a["slug"]}.html">{esc(a["title"])}</a></h3><p>{esc(a["desc"])}</p></div></div>' for a in news[:20])
        body = banner("News & Technical Articles", "Shore power technology, selection guides and industry updates", [("Home", "/en/"), ("News", "")], "ws-1")
        body += f'<section class="sec"><div class="wrap">{items}</div></section>' + cta_band("en")
        write("/en/news/", page("en", "/news/", "Shore Power News & Technical Articles", "Shore power news, technical articles and selection guides.", body, "shore power news", [crumb_ld([("Home", "/en/"), ("News", "/en/news/")])], banner="ws-1"))
        add_url(SITE + "/en/news/", "0.5", "daily")

def cluster_page(c):
    news = [a for a in news_data() if a.get("cluster") == c["slug"]]
    per = NEWS_PER_PAGE
    pgs = [news[i:i + per] for i in range(0, len(news), per)] or [[]]
    items = news_item_html(pgs[0])
    tabs = "".join(f'<a class="btn lt" style="background:{"#0057a6;color:#fff" if x["slug"]==c["slug"] else "#eef5fc;color:#0057a6"};margin:0 8px 10px 0" href="/news/{x["slug"]}/">{esc(x["name"])}</a>' for x in CLUSTERS)
    if not items:
        items = '<p>栏目内容正在整理，欢迎先浏览<a href="/news/">全部资讯</a>。</p>'
    extra_cluster = {
      "faq": "<h2>怎样快速得到可用答案</h2><p>如果问题与具体项目有关，建议把船型、船舶电压频率、靠港负荷清单、泊位数与上级变压器情况整理成一页说明，再对照本栏目的问答逐项核对。多数选型分歧都能追溯到制式不清、负荷统计不全或船岸接口未确认这三类原因。工程人员也可以直接通过页面底部的表单提交需求，我们会按项目条件给出书面配置建议。</p>",
      "gs": "<h2>我们如何开展岸电项目</h2><p>从前期勘查、负荷计算、单线图确认，到柜体装配、出厂试验、运输与现场调试，科嘉电气按项目节点逐项留档。交付资料通常包含出厂试验报告、竣工图、保护定值表、操作维护手册与培训记录。需要了解工厂试验安排或项目进度，可通过联系页面与工程师对接。</p>",
      "hq": "<h2>询价与交付常见疑问</h2><p>客户常问供货周期、质保范围、备件供应与培训安排。一般情况下，标准低压机型在图纸确认后数周内可安排出厂，高压与集装箱式项目需按设计、元器件采购与试验计划排期。质保期内因产品质量导致的问题由厂家负责处理，易损件与人为操作问题按服务条款协商。具体以合同约定为准。</p>",
      "hy": "<h2>行业观察的关注点</h2><p>岸电行业的变化不只体现在设备数量上，更体现在使用率、计费方式与船岸协同上。港口关注供电可靠性与运营收益，船东关注改造成本与使用便利，设备厂家则要解决不同制式、不同船型与沿海环境带来的工程细节。本栏目会持续整理公开政策、标准动态与项目经验，供相关方参考。</p>",
      "ov": "<h2>海外项目的基本门槛</h2><p>海外岸电项目通常对标准符合性、文件语言、认证与交付周期有明确要求。报价前需要确认目的国电网制式、船端接口标准、是否需要第三方检验以及现场安装由谁负责。对于出口设备，英文图纸、试验报告与操作手册是基本配置，必要的认证应按项目所在国要求提前核对，避免设备到港后无法验收。</p>",
      "zc": "<h2>资料准备与使用建议</h2><p>政策与标准类内容适合在项目立项、编制技术规格书和准备验收时查阅。建议把文中提到的标准编号、资料清单与检测项目记下来，与设计院、船东和设备厂家逐项确认。需要说明的是，各地政策与标准版本会更新，正式执行前请以主管部门发布的最新文件和项目合同约定为准。</p>",
    }
    cl_extra = extra_cluster.get(c["slug"], "")
    body = banner(c["name"], c["desc"], [("首页", "/"), ("新闻资讯", "/news/"), (c["name"], "")], "ws-2")
    body += f'<section class="sec" style="padding-bottom:10px"><div class="wrap"><div style="margin-bottom:20px">{tabs}</div>{items}{pager_html(len(pgs), 0, f"/news/{c['slug']}/")}</div></section>'
    extra_cluster2 = {
      "faq": "<p>从现场反馈看，客户问得最多的并不是复杂理论，而是几个直接影响采购与使用的问题：设备容量到底按什么口径算、船端电压频率不匹配怎么办、并网切换是否必须做、沿海环境要不要额外防腐、验收需要准备哪些资料。把这些问题一次说清楚，比反复比较参数表更有用。栏目里的每篇问答都尽量给出直接结论，再补充适用条件和例外情况，便于不同角色按需查阅。<p>需要提醒的是，问答内容用于一般性技术参考，涉及高压系统、船级社要求或并网操作时，仍应由具备相应资质的单位出具设计方案并按规程执行。若遇到栏目尚未覆盖的问题，可以通过联系页面留言，我们会把典型问题整理成新的答复。</p></p>",
      "gs": "<p>工厂在排产时会按项目制式、容量和配置拆分任务：柜体加工与喷涂、铜排与元件装配、二次接线、通电老化与出厂试验。每台设备在出厂前都要完成绝缘、耐压、空载、负载、保护与联锁检查，并保存记录。交付不是把设备运到现场就结束，调试与培训同样影响后续使用，所以我们通常会在发货前与客户确认现场条件、到货计划和调试窗口。<p>设备到场后，服务工程师会按调试计划逐项核对安装状态、接线正确性与保护定值，并对操作人员进行现场培训。培训内容包括送电前检查、插拔顺序、告警识别与紧急停机处置，培训记录随项目资料一并归档。<p>对于需要配合改造的现场，我们也会提前核对开关柜位置、母排接口与二次信号点表，尽量把问题留在图纸阶段解决。项目完成后，相关图纸与记录会按约定移交，方便业主后续维护与扩容。涉及系统联调与试运行的环节，双方现场负责人应共同确认条件后再启动。</p></p></p>",
      "hq": "<p>询价阶段提供的信息越完整，方案与报价越接近实际。建议至少说明船型、船舶电压频率、靠港负荷、泊位数量、安装位置与上级配电条件，并告知是否需要隔离变压器、插座箱、电缆管理、计量计费或并网切换。对于分期实施的项目，也可以在首期就说明后续扩展计划，方便在母排、柜体空间与控制程序上预留条件，减少二次改造带来的停机损失。<p>关于质保与响应，合同通常会约定质保期限、响应时限与备件供应方式。日常使用中保留运行记录与告警记录，有助于快速判断问题原因。易损件如滤网、风机、密封条等建议按现场环境制定更换周期，避免小问题拖成停机故障。<p>若是首次合作，也可以先从小容量单机或备件采购开始，熟悉流程后再推进整套系统。我们更希望客户把真实工况讲清楚，哪怕听起来零散，也比套用模板更有助于给出合适配置。答复会尽量说明依据与假设，便于客户做内部汇报和预算判断。若项目时间较紧，可以在留言中注明期望节点，我们会优先安排对应工程师跟进。</p></p></p>",
      "ov": "<p>与国内项目相比，海外交付多出文件、认证、包装运输与现场协调几个环节。常见做法是在合同签订前确认语言版本、图纸深度、试验见证方式与备件清单，发货前完成英文铭牌、操作手册与装箱文件核对。若项目所在地区对并网、电气安全或船岸连接有额外规定，应提前与当地代理或业主确认，不要等设备到港后再补做，否则容易产生滞港与整改费用。<p>海外项目沟通还要注意时区与文件版本管理。图纸审批、设计变更与发货清单最好通过固定渠道流转并保留记录，重要节点由双方书面确认。这样即便参与人员发生变动，也能追溯历史决定，减少误解和重复劳动。</p></p>",
    }
    if cl_extra:
        body += f'<section class="sec" style="padding-top:0"><div class="wrap"><div class="prose" style="max-width:980px">{cl_extra}{extra_cluster2.get(c["slug"], "")}</div></div></section>'
    body += enrich.zh_cluster(c)
    base = f"/news/{c['slug']}/"
    desc_c = f"{c['name']}栏目：{c['desc']} 科嘉电气岸电专题站持续更新。"
    total = len(pgs)
    for i, chunk in enumerate(pgs):
        if i == 0:
            url_c, b = base, body
            title_c = f"{c['name']}_{c['kw']}-科嘉电气"
        else:
            url_c = f"{base}page/{i+1}/"
            title_c = f"{c['name']}_第{i+1}页-科嘉电气"
            b = banner(c["name"], c["desc"], [("首页", "/"), ("新闻资讯", "/news/"), (c["name"], base), (f"第{i+1}页", "")], "ws-2")
            b += f'<section class="sec" style="padding-bottom:10px"><div class="wrap"><div style="margin-bottom:20px">{tabs}</div>{news_item_html(chunk)}{pager_html(total, i, base)}</div></section>'
            b += cta_band("zh")
        write(url_c, page("zh", url_c, title_c, desc_c, b, f"{c['kw']},{c['name']}", [crumb_ld([("首页", "/"), ("新闻资讯", "/news/"), (c["name"], base)]), itemlist_ld(chunk)], banner="ws-2"))
        add_url(SITE + url_c, "0.6" if i == 0 else "0.4", "daily" if i == 0 else "weekly")

def article_page(a):
    paras = "".join(f"<p>{esc(p)}</p>" for p in a["body"])
    tldr_html = ""
    if a.get("tldr"):
        li = "".join(f"<li>{esc(x)}</li>" for x in a["tldr"])
        tldr_html = f'<div class="tldr" style="background:#f2f8ff;border-left:4px solid #0057a6;padding:14px 20px;margin:18px 0;border-radius:4px"><b style="color:#0d3a70">先看结论</b><ul style="margin:8px 0 0;padding-left:20px">{li}</ul></div>'
    sec_html = ""
    for sec in a.get("sections", []):
        sec_html += f'<h2>{esc(sec["h2"])}</h2>'
        sec_html += "".join(f"<p>{esc(x)}</p>" for x in sec.get("p", []))
        if sec.get("ul"):
            sec_html += '<ul class="ul">' + "".join(f"<li>{esc(x)}</li>" for x in sec["ul"]) + "</ul>"
    faqs = a.get("faq") or []
    author_html = ""
    if a.get("tldr") or a.get("sections"):
        author_html = '<div style="border-top:1px solid #e3e9f1;margin-top:26px;padding-top:14px;color:#5b6675;font-size:14px"><b>作者：</b>山东科嘉电气有限公司岸电技术团队，长期从事岸电变频电源、船用电源系统与港口岸电项目设计、制造与现场调试。</div>'
        cl = a.get("cluster", "js")
        rel = {
            "js": [("/products/low-voltage-shore-power/", "低压岸电变频电源"), ("/products/high-voltage-shore-power/", "高压岸电变频电源"), ("/resources/selection-guide/", "选型指南")],
            "xt": [("/products/", "岸电产品中心"), ("/resources/capacity-calculator/", "容量计算工具"), ("/cases/", "工程案例")],
            "wx": [("/service/", "运维与服务"), ("/resources/checklist/", "验收清单"), ("/products/", "配套部件")],
            "zc": [("/resources/standards/", "岸电标准解读"), ("/resources/checklist/", "验收清单"), ("/downloads/", "产品样册下载")],
            "case": [("/cases/", "工程案例"), ("/solutions/", "解决方案"), ("/applications/", "应用场景")],
            "ov": [("/en/", "English Site"), ("/en/products/", "Products"), ("/en/contact/", "Contact")],
            "faq": [("/resources/faq/", "岸电 FAQ"), ("/resources/glossary/", "术语表"), ("/contact/", "技术咨询")],
        }.get(cl, [("/products/", "岸电产品中心"), ("/solutions/", "解决方案"), ("/contact/", "联系我们")])
        links = "　".join(f'<a href="{u}">{esc(t)}</a>' for u, t in rel)
        author_html += f'<div style="margin-top:10px;font-size:14px"><b>相关阅读：</b>{links}</div>'
    prev_a, next_a = art_nav(a)
    nav_links = []
    if prev_a:
        nav_links.append(f'<a href="/news/{prev_a["slug"]}.html">← 较新一篇：{esc(prev_a["title"])}</a>')
    if next_a:
        nav_links.append(f'<a href="/news/{next_a["slug"]}.html" style="display:block;margin-top:8px">较早一篇：{esc(next_a["title"])} →</a>')
    if nav_links:
        author_html += '<div style="border-top:1px dashed #e3e9f1;margin-top:14px;padding-top:12px;font-size:14px">' + "".join(nav_links) + '</div>'
    body = banner(a["title"], a["desc"], [("首页", "/"), ("新闻资讯", "/news/"), (a.get("cluster_name", "技术文章"), f"/news/{a.get('cluster','js')}/"), ("正文", "")], a.get("img", "ws-3"))
    body += f'<section class="sec"><div class="wrap"><article class="prose" style="max-width:860px;margin:0 auto"><div class="meta">发布时间：{esc(a["date"])} · 栏目：{esc(a.get("cluster_name",""))} · 标签：{esc(a.get("kw",""))}</div>'
    body += tldr_html + paras + sec_html
    if faqs:
        body += '<h2>常见问题</h2>' + faq_html(faqs)
    body += author_html
    body += '<p class="note">本文由科嘉电气岸电技术团队整理，内容为一般性技术说明，具体项目请以设计文件与技术协议为准。</p></article></div></section>'
    body += cta_band("zh") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("zh")}</div></section>'
    full_text = "".join(a.get("body", [])) + "".join("".join(x.get("p", [])) for x in a.get("sections", []))
    ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a["title"], "description": a["desc"], "datePublished": a["date"], "dateModified": a["date"],
           "inLanguage": "zh-CN", "articleSection": a.get("cluster_name", "技术文章"), "keywords": a.get("kw", ""), "wordCount": len(full_text),
           "author": {"@type": "Organization", "name": C["name"] + "岸电技术团队", "url": SITE + "/about/"},
           "publisher": {"@type": "Organization", "name": C["name"], "logo": {"@type": "ImageObject", "url": SITE + "/img/logo.png"}},
           "mainEntityOfPage": {"@type": "WebPage", "@id": SITE + f"/news/{a['slug']}.html"},
           "speakable": {"@type": "SpeakableSpecification", "cssSelector": [".banner h1", ".tldr"]},
           "isPartOf": {"@type": "WebSite", "name": C["name"] + "岸电专题站", "url": SITE + "/"}},
          crumb_ld([("首页", "/"), ("新闻资讯", "/news/"), (a.get("cluster_name", "技术文章"), f"/news/{a.get('cluster','js')}/"), (a["title"], f"/news/{a['slug']}.html")])]
    if faqs:
        ld.append(faq_ld(faqs))
    write(f"/news/{a['slug']}.html", page("zh", f"/news/{a['slug']}.html", a["title"] + "-科嘉电气", a["desc"], body, a.get("kw", ""), ld, banner=a.get("img", "ws-3"), og_type="article", published=a["date"], og_section=a.get("cluster_name", "技术文章")))
    add_url(SITE + f"/news/{a['slug']}.html", "0.5", "monthly", a["date"])

# ------------------------------------------------------------------ 关于/联系/下载/站点地图/404
def about_page():
    body = banner("关于科嘉电气", "专注电力电子变换装置，岸电变频电源与系统集成制造服务商", [("首页", "/"), ("关于我们", "")], "ws-6")
    body += f'''<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px">
<p class="lead">山东科嘉电气有限公司位于济南市章丘区世纪大道 1617 号，专注电力电子变换装置研发制造，船用岸电变频电源覆盖 10–2000kVA，可为港口码头、修船厂、船东与设计院提供岸电成套设备与系统方案。</p>
<h2>我们做什么</h2><p>公司产品包括低压岸电变频电源、高压岸电变频电源、移动式与集装箱式岸电电源、400Hz 船用中频电源，以及隔离变压器、插座箱、电缆管理、并网切换、计量与监控等配套装置。产品广泛应用于邮轮母港、集装箱码头、散货码头、客滚码头、修船厂、干船坞、军港、海工与内河码头等场景。</p>
<h2>制造与试验能力</h2><p>厂区设有柜体装配、电气装配、试验与老化区域，具备柜体加工、铜排制作、元件装配与整机测试能力。产品出厂前完成绝缘、耐压、空载、负载、保护动作与联锁试验，并出具出厂试验报告。车间照片可参见下方实拍。</p>
<div class="grid g2" style="margin:16px 0 24px"><img src="/img/ws-1.webp" alt="科嘉电气生产车间" style="border-radius:6px" loading="lazy"><img src="/img/ws-4.webp" alt="岸电变频柜装配现场" style="border-radius:6px" loading="lazy"><img src="/img/ws-7.webp" alt="成排岸电设备待出厂" style="border-radius:6px" loading="lazy"><img src="/img/ws-8.webp" alt="科嘉电气工厂内景" style="border-radius:6px" loading="lazy"></div>
<h2>质量与服务</h2><ul class="ul"><li>按项目技术协议进行设计与出厂试验，关键器件选用成熟品牌</li><li>提供选型计算、方案设计、安装调试、验收检测、培训与运维支持</li><li>沿海环境按 C5-M 防腐与防凝露要求设计</li></ul>
<h2>联系我们</h2><p>地址：{C['addr']}<br>电话：{C['phone']}（微信同号）<br>邮箱：{C['email']}<br>WhatsApp：{C['whatsapp']}</p>
</div></div></section>''' + enrich.zh_hub("about") + cta_band("zh")
    write("/about/", page("zh", "/about/", "关于科嘉电气_岸电变频电源制造与岸电系统集成", "山东科嘉电气有限公司专注电力电子变换装置研发制造，岸电变频电源覆盖 10–2000kVA，具备柜体集成、系统设计与现场调试能力，服务港口、船厂与船东客户。", body, "科嘉电气,岸电厂家,岸电制造商", [crumb_ld([("首页", "/"), ("关于我们", "/about/")])], banner="ws-6"))
    add_url(SITE + "/about/", "0.6", "monthly")

def contact_page(lang):
    is_en = lang == "en"
    if not is_en:
        body = banner("联系我们", "岸电电源选型与报价咨询，1 个工作日内回复", [("首页", "/"), ("联系我们", "")], "ws-2")
        body += f'''<section class="sec"><div class="wrap"><div class="two"><div class="prose"><h2 style="margin-top:0">联系方式</h2>
<p><b>公司：</b>{C['name']}</p><p><b>地址：</b>{C['addr']}</p><p><b>电话：</b>{C['phone']}（微信同号）</p><p><b>邮箱：</b>{C['email']}</p><p><b>WhatsApp：</b>{C['whatsapp']}</p>
<h3>咨询时建议提供</h3><ul class="ul"><li>船型与靠港时长</li><li>船舶电压、频率与主要负荷</li><li>泊位数量与码头供电条件</li><li>是否需要并网切换、计量或船上改造配合</li></ul>
<img src="/img/qr-wechat.png" alt="科嘉电气微信二维码" width="150" height="150" style="margin-top:10px"></div>{inquiry_form('zh')}</div></div></section><section class="sec" style="padding-top:0"><div class="wrap"><div class="prose" style="max-width:980px"><h2>咨询前可以先准备什么</h2><p>为了让工程师尽快给出可用方案，建议把项目信息整理成简短清单：靠港船型与典型靠港时长、船舶额定电压与频率、主要用电设备与功率、泊位数量与码头布局、上级变压器容量与进线开关规格、是否需要并网切换与计量计费。若手边有船端受电屏照片、单线图或现场平面图，也可以一并发来，有助于减少来回确认。我们通常在一个工作日内回复初步配置思路，涉及高压或集装箱式系统时会先沟通可行性与交付周期。</p><h2>常见咨询问题</h2><ul class="ul"><li>只有一条300kVA散货船靠港，是选低压岸电还是移动式？</li><li>船舶为440V/60Hz，码头只有380V/50Hz，如何转换？</li><li>老旧码头场地狭窄，设备基础与电缆通道如何布置？</li><li>项目需要计量计费或与船端并网切换，报价时需提供哪些资料？</li></ul><p>如果暂时无法整理完整资料，也可以先发来船舶照片、受电屏铭牌和泊位平面图，由工程师协助判断制式与估算容量。对于需要现场勘察的项目，我们可以按区域安排时间，重点查看设备运输通道、基础位置、电缆路径、上级配电室与接地条件，再出具勘察记录和配置建议。</p></div></div></section>''' + enrich.zh_hub("contact")
        write("/contact/", page("zh", "/contact/", "联系科嘉电气_岸电电源选型与报价咨询", "岸电电源选型与报价咨询：提交船型、靠港容量、现有供电制式与码头条件，1 个工作日内给出配置建议与初步报价。", body, "岸电电源报价,岸电选型咨询", [crumb_ld([("首页", "/"), ("联系我们", "/contact/")])], banner="ws-2"))
        add_url(SITE + "/contact/", "0.7", "monthly")
    else:
        body = banner("Contact Us", "Send your vessel type, capacity and berth conditions; we reply within one working day", [("Home", "/en/"), ("Contact", "")], "ws-2")
        body += f'''<section class="sec"><div class="wrap"><div class="two"><div class="prose"><h2 style="margin-top:0">Contact</h2><p><b>Company:</b> {C['name_en']}</p><p><b>Address:</b> {C['addr_en']}</p><p><b>Tel:</b> {C['phone_en']}</p><p><b>Email:</b> {C['email']}</p><p><b>WhatsApp:</b> {C['whatsapp']}</p><img src="/img/qr-wechat.png" alt="WeChat QR" width="150" height="150"></div>{inquiry_form('en')}</div></div></section>'''
        body += '''<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px"><h2>What to include in your enquiry</h2><p>To prepare a useful proposal, tell us the vessel types and typical call duration, the vessel voltage and frequency, the main load list if available, the number of berths and layout, the upstream transformer and incoming switch rating, and whether you need seamless transfer, metering or monitoring. A single-line diagram or site photo also helps.</p><p>We normally reply within one working day with a preliminary configuration and questions, then follow up with a budgetary proposal. For overseas projects, indicate the destination port, applicable standards and required documents.</p><h2>Contact details</h2><p><b>Company:</b> {esc(C['name_en'])}<br><b>Address:</b> {esc(C['addr_en'])}<br><b>Tel / WhatsApp:</b> {esc(C['phone_en'])}<br><b>Email:</b> {esc(C['email'])}</p></div></div></section>'''
        write("/en/contact/", page("en", "/contact/", "Contact Us | Shore Power RFQ", "Contact Shandong Kejia Electric for shore power systems and quotations.", body, "shore power RFQ", [crumb_ld([("Home", "/en/"), ("Contact", "/en/contact/")])], banner="ws-2"))
        add_url(SITE + "/en/contact/", "0.6", "monthly")

def downloads_page(lang):
    is_en = lang == "en"
    res_cards = "".join(f'<li><a href="{"/en" if is_en else ""}/resources/{r["slug"]}/">{esc(r["en"] if is_en else r["name"])}</a> — {esc(r["summary"] if not is_en else "")}</li>' for r in RESOURCES)
    if not is_en:
        body = banner("资料下载", "岸电产品样册 PDF 与在线技术资料", [("首页", "/"), ("资料下载", "")], "ws-3")
        body += f'''<section class="sec"><div class="wrap"><div class="two"><div class="prose"><h2 style="margin-top:0">岸电产品样册（PDF）</h2><p>样册包含四大产品系列参数总表、30 个型号容量矩阵、关键部件说明与选型步骤，可直接下载或转发给设计院、采购同事。</p><div class="btns"><a class="btn o" href="/assets/brochure.pdf" download>下载样册 PDF</a></div><p class="note">样册内容随产品迭代更新，具体参数以合同技术协议与出厂试验报告为准。</p></div>
<div style="border:1px solid #e3e9f1;border-radius:8px;padding:20px;background:#f7fafd"><h3 style="margin-top:0;color:#0d3a70">在线技术资料</h3><ul class="ul">{res_cards}</ul></div></div></div></section>''' + enrich.zh_hub("downloads") + cta_band("zh")
        write("/downloads/", page("zh", "/downloads/", "岸电产品样册下载_技术资料下载-科嘉电气", "下载科嘉电气岸电产品样册 PDF 与在线技术资料：选型手册、容量计算工具、FAQ、术语表、验收清单与标准解读。", body, "岸电样册下载,岸电选型手册,岸电资料下载", [crumb_ld([("首页", "/"), ("资料下载", "/downloads/")])], banner="ws-3"))
        add_url(SITE + "/downloads/", "0.6", "monthly")
    else:
        body = banner("Downloads", "Shore power catalog (PDF) and online technical resources", [("Home", "/en/"), ("Downloads", "")], "ws-3")
        body += '''<section class="sec"><div class="wrap"><div class="prose"><h2 style="margin-top:0">Shore Power Catalog (PDF)</h2><p>The catalog summarises the four converter lines, the 30-model capacity matrix, key components and selection steps. It is written as a general reference for feasibility studies, internal approvals and tender attachments, and can be forwarded to consultants or procurement colleagues.</p><div class="btns"><a class="btn o" href="/assets/brochure.pdf" download>Download Catalog (PDF)</a><a class="btn" href="/en/resources/selection-guide/">Online Selection Guide</a></div><h2>Online technical resources</h2><ul class="ul"><li><a href="/en/resources/selection-guide/">Shore Power Selection Guide</a> — from load list to converter rating</li><li><a href="/en/resources/capacity-calculator/">Capacity Calculator</a> — estimate kVA from active load</li><li><a href="/en/resources/hv-vs-lv/">HV vs LV Shore Power</a> — choosing the voltage level</li><li><a href="/en/resources/checklist/">Acceptance Checklist</a> — tests before handover</li><li><a href="/en/resources/glossary/">Glossary</a> — terminology in specifications</li></ul><p class="note">Catalog contents are updated with product iterations. Project-specific parameters follow the contract technical agreement and factory test report.</p></div></div></section>''' + cta_band("en")
        write("/en/downloads/", page("en", "/downloads/", "Downloads | Shore Power Catalog PDF", "Download the Kejia shore power catalog and technical resources.", body, "shore power catalog", [crumb_ld([("Home", "/en/"), ("Downloads", "/en/downloads/")])], banner="ws-3"))
        add_url(SITE + "/en/downloads/", "0.5", "monthly")

def links_page(lang):
    """合作伙伴与友情链接页：承接 SubmitPR、DodoDirectory 等互链收录，并提供友链交换说明。"""
    is_en = lang == "en"
    if not is_en:
        body = banner("合作伙伴与友情链接", "技术资源、行业目录与互惠链接说明", [("首页", "/"), ("合作伙伴", "")], "hero-2")
        body += """<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px">
<p class="lead">船用岸电变频电源涉及港口电气、船舶配电、电力电子变换与码头运维等多个环节。我们把日常查阅和使用的行业资源、新闻稿发布平台与网址目录整理在本页，方便设计院、船厂、码头运维和采购人员查找；其中部分为互惠合作链接，对方会在其网站展示科嘉电气岸电站点的介绍或徽章链接。</p>
<h2>友情链接与行业资源</h2>
<div class="grid g2" style="margin:16px 0 24px">
  <div class="card"><div class="bd" style="border-top:0"><div class="k">Press Release</div><h3><a href="https://submitpr.org/" target="_blank" rel="noopener">SubmitPR — 免费新闻稿发布</a></h3><p>面向企业技术与产品动态的英文新闻稿发布平台，适合发布岸电新品、项目交付与技术资料更新。</p><p><a href="https://submitpr.org/press-release/kejia-shore-power-vfd-technical-library" target="_blank" rel="noopener">查看科嘉岸电技术资料新闻稿 →</a></p></div></div>
  <div class="card"><div class="bd" style="border-top:0"><div class="k">Web Directory</div><h3><a href="https://dododirectory.com/" target="_blank" rel="noopener">DodoDirectory — 网站目录</a></h3><p>按行业与主题收录企业网站和软件产品的网址目录，便于海外用户与采购人员发现相关制造商。</p></div></div>
</div>
<h2>关于链接交换</h2>
<p>如果贵站从事电力电子、船舶电气、港口码头、工业电源、机电设备或相关工程设计，内容是原创且可持续访问，欢迎与本网站交换友情链接。我们更看重行业相关性和长期维护，而不单纯追求数量。</p>
<ul class="ul">
<li>请先在贵站首页、页脚或专门友链页放置指向 <a href="https://andian.kjpwr.com/">https://andian.kjpwr.com/</a> 的链接，建议锚文本使用“船用岸电变频电源”或“岸电电源”。</li>
<li>把贵站名称、网址、链接所在页面以及简要介绍发送到 <a href="mailto:15820090586@163.com">15820090586@163.com</a>，我们会在 3 个工作日内审核并回复。</li>
<li>链接须为可直接访问的普通超链接，页面能够正常打开、无明显违法或侵权内容；谢绝博彩、成人、恶意跳转及批量垃圾目录。</li>
<li>如后续发现链接失效、站点改版或内容方向变化，双方可随时通过邮件沟通调整。</li>
</ul>
<h2>已经收录的科嘉岸电内容</h2>
<p>除本专题站外，山东科嘉电气还在主站 <a href="https://www.kjpwr.com/">www.kjpwr.com</a> 发布中英文岸电产品与项目资料，欢迎设计院、船厂和港口用户交叉参考。站内技术文章可在<a href="/news/">新闻资讯</a>与<a href="/resources/">技术资料</a>栏目中按主题查找。</p>
<p class="note">本页互惠链接仅作行业信息索引，不代表对其全部内容的背书；链接位置与排序可能根据相关性定期调整。</p>
</div></div></section>""" + cta_band("zh")
        ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": "合作伙伴与友情链接", "url": SITE + "/links/", "inLanguage": "zh-CN", "description": "科嘉电气岸电专题站合作伙伴、行业资源与友情链接交换说明。"},
              crumb_ld([("首页", "/"), ("合作伙伴与友情链接", "/links/")])]
        write("/links/", page("zh", "/links/", "合作伙伴与友情链接-岸电技术资源与链接交换", "科嘉电气岸电专题站合作伙伴与友情链接页，收录行业目录、新闻稿发布平台等资源，并说明岸电、电力电子与港口电气相关网站的友情链接交换方式。", body, "岸电友情链接,岸电合作伙伴,船用岸电资源", ld, banner="hero-2"))
        add_url(SITE + "/links/", "0.3", "monthly")
    else:
        body = banner("Partners & Links", "Industry resources, directories and reciprocal link policy", [("Home", "/en/"), ("Partners", "")], "hero-2")
        body += """<section class="sec"><div class="wrap"><div class="prose" style="max-width:980px">
<p class="lead">Marine shore power projects bring together port electrical engineers, shipyards, vessel operators and power electronics suppliers. This page lists resources and directories we refer to, including reciprocal partners that mention or link to our shore power specialist site from their own websites.</p>
<h2>Partner and industry links</h2>
<div class="grid g2" style="margin:16px 0 24px">
  <div class="card"><div class="bd" style="border-top:0"><div class="k">Press Release</div><h3><a href="https://submitpr.org/" target="_blank" rel="noopener">SubmitPR — Free Press Release Distribution</a></h3><p>A press release platform for company and product announcements, useful for publishing shore power technical updates and new product releases.</p><p><a href="https://submitpr.org/press-release/kejia-shore-power-vfd-technical-library" target="_blank" rel="noopener">Read our shore power technical library release →</a></p></div></div>
  <div class="card"><div class="bd" style="border-top:0"><div class="k">Web Directory</div><h3><a href="https://dododirectory.com/" target="_blank" rel="noopener">DodoDirectory — Website Directory</a></h3><p>A curated website directory for businesses, agencies and software products, helping buyers discover relevant manufacturers and services.</p></div></div>
</div>
<h2>Reciprocal link policy</h2>
<p>We welcome link exchanges with original, maintained websites in power electronics, marine electrical equipment, port infrastructure, industrial power supplies or related engineering fields. Relevance and long-term availability matter more to us than volume.</p>
<ul class="ul">
<li>Place a link to <a href="https://andian.kjpwr.com/en/">https://andian.kjpwr.com/en/</a> on your homepage, footer or dedicated partner page, preferably using the anchor “shore power converter” or “shore-to-ship power”.</li>
<li>Email your site name, URL, the page containing our link and a short description to <a href="mailto:15820090586@163.com">15820090586@163.com</a>. We review requests within three working days.</li>
<li>Links should be ordinary clickable hyperlinks on accessible pages with no unlawful, infringing, gambling, adult or malicious redirect content.</li>
<li>Either side may request an adjustment if a link becomes unavailable or a site changes direction.</li>
</ul>
<p class="note">Reciprocal links are provided as an industry index and do not imply endorsement of every claim on a linked site. Placement may be adjusted periodically for relevance.</p>
</div></div></section>""" + cta_band("en")
        ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": "Partners & Links", "url": SITE + "/en/links/", "inLanguage": "en", "description": "Partner resources and reciprocal link policy for Kejia shore power."},
              crumb_ld([("Home", "/en/"), ("Partners & Links", "/en/links/")])]
        write("/en/links/", page("en", "/links/", "Partners & Links | Shore Power Industry Resources", "Partner resources, website directories and reciprocal link policy for Kejia Electric shore power systems.", body, "shore power partners, reciprocal links", ld, banner="hero-2"))
        add_url(SITE + "/en/links/", "0.3", "monthly")

def sitemap_pages():
    """HTML 网站地图（自动分页，每页 60 条）"""
    items = [(u, os.path.basename(u.rstrip("/")) or "home") for u in sorted(ZH_URLS | EN_URLS)]
    per = 60
    pages = [items[i:i + per] for i in range(0, len(items), per)]
    for i, chunk in enumerate(pages):
        url = "/sitemap/" if i == 0 else f"/sitemap/{i+1}/"
        lis = "".join(f'<li style="padding:8px 0;border-bottom:1px dashed #e1e8f0"><a href="{u}" style="color:#0057a6">{esc(u)}</a></li>' for u, _ in chunk)
        pg = ""
        if len(pages) > 1:
            pg = '<div class="pager">' + "".join(f'<a class="{"on" if k==i else ""}" href="{ "/sitemap/" if k==0 else f"/sitemap/{k+1}/" }">{k+1}</a>' for k in range(len(pages))) + "</div>"
        body = banner("网站地图", f"全站页面索引（第 {i+1} / {len(pages)} 页）", [("首页", "/"), ("网站地图", "")], "hero-2")
        body += f'<section class="sec"><div class="wrap"><ul style="list-style:none;padding:0;margin:0">{lis}</ul>{pg}</div></section>'
        write(url, page("zh", url, f"网站地图 第{i+1}页-科嘉电气岸电专题站", "科嘉电气船用岸电变频电源专题站全站页面索引。", body, "网站地图", [], banner="hero-2"))
    # XML sitemap index + shards of 5000
    shard_size = 5000
    shards = [URLS[i:i + shard_size] for i in range(0, len(URLS), shard_size)]
    lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for i in range(len(shards)):
        lines.append(f"<sitemap><loc>{SITE}/sitemap/sitemap-{i+1}.xml</loc><lastmod>{TODAY}</lastmod></sitemap>")
    lines.append("</sitemapindex>")
    write("/sitemap.xml", "\n".join(lines))
    for i, sh in enumerate(shards):
        x = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
        for loc, lm, fr, pr in sh:
            x.append(f"<url><loc>{esc(loc)}</loc><lastmod>{lm}</lastmod><changefreq>{fr}</changefreq><priority>{pr}</priority></url>")
        x.append("</urlset>")
        write(f"/sitemap/sitemap-{i+1}.xml", "\n".join(x))
    return len(shards), len(URLS)

def data_indexes():
    news = news_data()
    # urls.json 供 IndexNow
    urls = [u[0] for u in URLS]
    write("/urls.json", json.dumps({"site": SITE, "updated": TODAY, "count": len(urls), "urls": urls}, ensure_ascii=False, indent=1))
    # llms.txt
    lines = [f"# {C['name']} 船用岸电变频电源专题站", "", f"> {SITE} — 低压/高压岸电变频电源、移动式岸电、400Hz 船用中频电源与岸电配套部件。", "",
             "## 核心页面", "", f"- [首页]({SITE}/): 产品总览与选型入口", f"- [产品中心]({SITE}/products/): 四大系列 + 12 类部件", f"- [解决方案]({SITE}/solutions/): 16 套岸电方案", f"- [应用场景]({SITE}/applications/): 16 个港口场景", f"- [技术资料]({SITE}/resources/): 选型工具、FAQ、术语表", f"- [联系我们]({SITE}/contact/): 询盘与报价", "", "## 產品系列", ""]
    for s in SERIES:
        lines.append(f"- [{s['name']}]({SITE}/products/{s['slug']}/): {s['caps'][0]}–{s['caps'][-1]}kVA，{s['vin']} {s['fin']} → {s['vout']}")
    lines += ["", "## 联系方式", "", f"- 电话：{C['phone']}", f"- 邮箱：{C['email']}", f"- 地址：{C['addr']}", "", "## Sitemap", "", f"- {SITE}/sitemap.xml"]
    write("/llms.txt", "\n".join(lines))
    write("/ai.txt", f"""User-agent: *
Allow: /

# AI 数据索引
site: {SITE}
language: zh-CN, en
organization: {C['name']}
description: 船用岸电变频电源、岸电系统与配套部件制造商
llms: {SITE}/llms.txt
llms_full: {SITE}/llms-full.txt
geo: {SITE}/geo.json
sitemap: {SITE}/sitemap.xml
""")
    geo = {"site": SITE, "organization": {"name": C["name"], "name_en": C["name_en"], "address": C["addr"], "phone": C["phone_en"], "email": C["email"]},
           "updated": TODAY, "sections": {
               "products": [{"name": s["name"], "url": f"{SITE}/products/{s['slug']}/", "capacity_kva": [s["caps"][0], s["caps"][-1]], "input": s["vin"] + " " + s["fin"], "output": s["vout"]} for s in SERIES],
               "applications": [{"name": sc["name"], "url": f"{SITE}/applications/{sc['slug']}/"} for sc in SCENES],
               "solutions": [{"name": x["name"], "url": f"{SITE}/solutions/{x['slug']}/"} for x in SOLUTIONS],
               "resources": [{"name": r["name"], "url": f"{SITE}/resources/{r['slug']}/"} for r in RESOURCES]},
           "pages": len(urls), "news_count": len(news)}
    write("/geo.json", json.dumps(geo, ensure_ascii=False, indent=1))
    ai_bots = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "anthropic-ai", "PerplexityBot", "Perplexity-User",
               "Google-Extended", "Applebot-Extended", "CCBot", "Amazonbot", "meta-externalagent", "cohere-ai", "YouBot", "Diffbot", "AI2Bot",
               "Timpibot", "Bytespider", "Baiduspider", "Googlebot", "Bingbot"]
    rb = ["User-agent: *", "Allow: /", "Disallow: /urls.json", ""]
    for b in ai_bots:
        rb += [f"User-agent: {b}", "Allow: /", ""]
    rb += [f"Sitemap: {SITE}/sitemap.xml", f"# LLM index: {SITE}/llms.txt", f"# Full index: {SITE}/llms-full.txt"]
    write("/robots.txt", "\n".join(rb) + "\n")
    # llms-full.txt：全站文章/产品/方案/场景索引，便于 AI 抓取一次拿全
    full = [f"# {C['name']} 船用岸电变频电源专题站 - 完整索引", "", f"> {SITE}；更新日期：{TODAY}；共 {len(urls)} 个页面。", ""]
    full += ["## 新闻与技术文章", ""]
    for a in news:
        full.append(f"- [{a['title']}]({SITE}/news/{a['slug']}.html): {a.get('desc','')}")
    full += ["", "## 产品系列与型号", ""]
    for s in SERIES:
        full.append(f"- [{s['name']}]({SITE}/products/{s['slug']}/): {s['caps'][0]}–{s['caps'][-1]}kVA，{s['vin']} {s['fin']} → {s['vout']}")
    for m in MODELS:
        full.append(f"- [{m['code']} {m['cap']}kVA {m['series']['name']}]({SITE}/products/{m['slug']}/)")
    full += ["", "## 解决方案", ""]
    for x in SOLUTIONS:
        full.append(f"- [{x['name']}]({SITE}/solutions/{x['slug']}/)")
    full += ["", "## 应用场景", ""]
    for sc in SCENES:
        full.append(f"- [{sc['name']}]({SITE}/applications/{sc['slug']}/)")
    full += ["", "## 技术资料", ""]
    for r in RESOURCES:
        full.append(f"- [{r['name']}]({SITE}/resources/{r['slug']}/): {r['summary']}")
    full += ["", "## 全部页面 URL", ""] + [f"- {u}" for u in urls]
    write("/llms-full.txt", "\n".join(full))
    write("/indexnow.txt", f"IndexNow key: {INDEXNOW_KEY}\nEndpoint: https://api.indexnow.org/indexnow\nKey location: {SITE}/{INDEXNOW_KEY}.txt\n")
    write(f"/{INDEXNOW_KEY}.txt", INDEXNOW_KEY)

def page_404():
    body = banner("页面未找到", "抱歉，您访问的页面不存在或已调整，请通过以下入口继续浏览。", [("首页", "/")], "hero-2")
    body += '''<section class="sec"><div class="wrap"><div class="prose"><div class="btns"><a class="btn o" href="/">返回首页</a><a class="btn" href="/products/">产品中心</a><a class="btn lt" style="background:#eef5fc;color:#0057a6" href="/sitemap/">网站地图</a></div></div></div></section>'''
    write("/404.html", page("zh", "/404.html", "404 页面未找到-科嘉电气", "页面不存在", body, "", noindex=True))

# ------------------------------------------------------------------ 构建
def build():
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)
    # 静态资源
    (DIST / "assets").mkdir(exist_ok=True)
    (DIST / "assets" / "site.css").write_text(tpl.CSS, encoding="utf-8")
    (DIST / "assets" / "site.js").write_text(tpl.JS, encoding="utf-8")
    shutil.copytree(ROOT / "img", DIST / "img", ignore=shutil.ignore_patterns("src"))
    if (ROOT / "assets" / "brochure.pdf").exists():
        shutil.copy(ROOT / "assets" / "brochure.pdf", DIST / "assets" / "brochure.pdf")
    write("/CNAME", "andian.kjpwr.com\n")

    home_zh()
    products_hub("zh"); products_hub("en")
    for s in SERIES:
        series_page(s, "zh"); series_page(s, "en")
    for p in PARTS:
        part_page(p, "zh"); part_page(p, "en")
    for m in MODELS:
        model_page(m, "zh"); model_page(m, "en")
    scenes_hub("zh"); scenes_hub("en")
    for sc in SCENES:
        scene_page(sc, "zh"); scene_page(sc, "en")
    solutions_hub("zh"); solutions_hub("en")
    for x in SOLUTIONS:
        solution_page(x, "zh"); solution_page(x, "en")
    services_hub("zh"); services_hub("en")
    for v in SERVICES:
        service_page(v, "zh"); service_page(v, "en")
    cases_hub("zh"); cases_hub("en")
    for c in CASES:
        case_page(c, "zh"); case_page(c, "en")
    resources_hub("zh"); resources_hub("en")
    for r in RESOURCES:
        resource_page(r, "zh"); resource_page(r, "en")
    news_hub_page("zh"); news_hub_page("en")
    for c in CLUSTERS:
        cluster_page(c)
    for a in news_data():
        article_page(a)
    about_page(); en_pages.about(globals()); contact_page("zh"); contact_page("en")
    downloads_page("zh"); downloads_page("en")
    links_page("zh"); links_page("en")
    page_404()

    # 英文首页（单独构建）
    notes = [("Shore power capacity: from load list to kVA", "How to move from a vessel load list to a standard converter rating with margin.", "/en/resources/selection-guide/"),
             ("HV or LV: choosing the voltage level", "Practical considerations for selecting low voltage or high voltage shore power.", "/en/resources/hv-vs-lv/"),
             ("Seamless transfer explained", "Synchronising, short-time paralleling and reverse-power protection for uninterrupted supply.", "/en/solutions/seamless-transfer/"),
             ("Acceptance testing checklist", "What to verify before energising a new shore power system.", "/en/resources/checklist/")]
    ncards = "".join(f'<div class="card"><div class="bd" style="border-top:0"><div class="k">Technical Note</div><h3><a href="{u}">{esc(ti)}</a></h3><p>{esc(d)}</p></div></div>' for ti, d, u in notes)
    slides = [("hero-1", "Shore Power Converters", "10–2000 kVA LV & HV shore-to-ship power systems for cruise terminals, container ports and shipyards"),
              ("hero-3", "Complete Shore Power System", "Converter, isolation transformer, socket box, seamless transfer, metering and monitoring from one supplier"),
              ("p-asm-1", "Mobile & Containerized Units", "Fast deployment for shipyards, dry docks and temporary berths")]
    sl = "".join(f'<div class="slide{" on" if i==0 else ""}" data-bg="/img/{img}.webp" style="background-image:url(/img/{img}.webp)"></div>' for i, (img, h, p) in enumerate(slides))
    dots = "".join(f'<i data-slide="{i}" class="{"on" if i==0 else ""}"></i>' for i in range(3))
    hero = f'<section class="hero">{sl}<div class="mask"></div><div class="wrap txt"><small>SHORE-TO-SHIP POWER · KEJIA ELECTRIC</small><h1>Marine Shore Power Converters<br>Cleaner, Quieter Power at Berth</h1><p>Low voltage 380/440 V and high voltage 6.6/11 kV, 50 Hz and 60 Hz, 10–2000 kVA converters with isolation, socket boxes, seamless transfer, metering and monitoring.</p><div class="btns"><a class="btn o" href="/en/products/">Explore Products</a><a class="btn gh" href="/en/contact/">Request a Proposal</a></div></div><div class="dots">{dots}</div></section>'
    cards = "".join(f'<a class="card" href="/en/products/{s["slug"]}/"><div class="ph"><img src="/img/{s["img"]}.webp" alt="{esc(s["en"])}" loading="lazy"></div><div class="bd"><div class="k">{s["caps"][0]}–{s["caps"][-1]} kVA</div><h3>{esc(s["en"])}</h3><p>{esc(s["summary_en"])}</p><div class="go">View details →</div></div></a>' for s in SERIES)
    scs = "".join(f'<a class="scene" href="/en/applications/{sc["slug"]}/"><img src="/img/{sc["img"]}.webp" alt="{esc(sc["en"])}" loading="lazy"><span>{esc(sc["en"])}</span></a>' for sc in SCENES[:8])
    ebody = hero + f'''<section class="sec"><div class="wrap"><div class="sh center"><small>Products</small><h2>Shore Power <span>Products</span></h2></div><div class="grid g4">{cards}</div></div></section>
<section class="sec alt"><div class="wrap"><div class="sh center"><small>Applications</small><h2>Applications <span>Across the Port</span></h2></div><div class="grid g4">{scs}</div><div class="more-line"><a href="/en/applications/">All applications →</a></div></div></section>
<section class="stats"><div class="wrap"><div><b>10–2000 kVA</b><span>Capacity range</span></div><div><b>4 Series</b><span>LV / HV / Mobile / 400Hz</span></div><div><b>16 Scenarios</b><span>Ports and vessels</span></div><div><b>≥96%</b><span>Efficiency at rated load</span></div></div></section>
<section class="sec"><div class="wrap"><div class="sh"><small>News</small><h2>Technical <span>Notes</span></h2></div><div class="grid g4">{ncards}</div><div class="more-line"><a href="/en/news/">All technical notes →</a></div></div></section>''' + cta_band("en") + f'<section class="sec alt" style="padding-top:0"><div class="wrap">{inquiry_form("en")}</div></section>'
    write("/en/", page("en", "/", "Shore Power Supply Manufacturer | Shore-to-Ship Systems", "Marine shore power supply and shore-to-ship power systems: 10–2000 kVA LV/HV converters, 50/60 Hz conversion, connection boxes, seamless transfer and metering.", ebody,
                        "shore power supply, shore-to-ship power, cold ironing, HVSC, 400Hz ground power unit",
                        [{"@context": "https://schema.org", "@type": "WebSite", "name": "Kejia Shore Power", "url": SITE + "/en/", "inLanguage": "en"}], banner="hero-1"))
    add_url(SITE + "/en/", "0.9", "daily")

    nshards, nurls = sitemap_pages()
    data_indexes()
    zh_pages = sum(1 for _ in DIST.rglob("index.html"))
    print(json.dumps({"pages_total_index": zh_pages, "urls": nurls, "sitemap_shards": nshards, "zh_urls": len(ZH_URLS), "en_urls": len(EN_URLS)}, ensure_ascii=False))

if __name__ == "__main__":
    build()
