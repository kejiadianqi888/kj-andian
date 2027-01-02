#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""按拓展词库批量生成去 AI 味长文，自动归类，写入 data/bulk2/（每片 1000 篇）。
用法：python3 scripts/bulk_expand.py [限制条数，默认全部]
"""
import csv, json, re, sys, hashlib
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
sys.path.insert(0, str(ROOT / "content"))
import bulk_publish as bp
from expand_topics import TOPICS as NEW_TOPICS
from expand_dims import DIMS
from expand_common import COMMON, FAQS

CSV_PATH = ROOT / "content" / "keywords_expand.csv"
OUT_DIR = ROOT / "data" / "bulk2"
SHARD = 1000

CAT_TOPIC = {
    "改造工程词": "retrofit",
    "高压词": "hv",
    "移动集装箱词": "mobile",
    "计量监控词": "metering",
    "认证标准词": "cert",
    "出口海外词": "export",
    "英文词": "export",
    "中频词": "midfreq",
    "内河航运词": "inland",
    "采购招标词": "tender",
    "运维备件词": "spare",
}

SUFFIX = {
    "retrofit": "改造流程与现场衔接",
    "hv": "高压与低压方案取舍",
    "mobile": "移动式与固定式选择",
    "metering": "计量与监控配置",
    "cert": "认证与试验准备",
    "export": "出口交付要点",
    "midfreq": "400Hz中频供电要点",
    "inland": "内河与趸船条件",
    "tender": "技术条件编写",
    "spare": "备件与检修安排",
}

EN_SUFFIX = {
    "retrofit": "海外改造项目实施要点",
    "hv": "出口高压岸电配置说明",
    "mobile": "出口集装箱式岸电说明",
    "metering": "出口项目计量与监控配置",
    "cert": "出口认证与试验准备",
    "export": "出口交付与标准符合性",
    "midfreq": "出口400Hz中频供电说明",
    "inland": "内河与趸船项目说明",
    "tender": "出口项目技术要求",
    "spare": "出口项目备件与检修",
}

INTRO = [
    [
        "{kw}在实际项目中不是一个孤立问题，它同时牵涉容量、制式、现场条件与运维安排。结合{scene}为{vessel}供电的常见工况，下面按{cap}kVA、{vin}/{fin}转{vout}/{fout}这一典型配置展开，把判断依据和容易忽略的细节讲清楚。",
        "围绕{kw}，工程上通常先定边界再谈设备。边界包括船舶用电清单、码头进线条件、{scene}的安装空间与船端受电装置制式。以{cap}kVA、{vin}/{fin}转{vout}/{fout}为例，把这几项对齐后，容量与配置的选择会清晰很多。",
        "遇到{kw}时，建议先把问题拆成三块：负荷与制式是否匹配、现场是否具备安装与接入条件、运行与维护由谁负责。拆开之后再看{cap}kVA这一档设备在{scene}的具体做法，决策会比笼统比较参数表更有依据。",
    ],
    [
        "本文以{cap}kVA、{vin}/{fin}转{vout}/{fout}作为讨论基准。实际项目应以船舶用电清单、码头上级配电条件和设备技术协议为准，文中数值用于方案估算与配置核对，不能替代施工图设计与现场勘察。",
        "下文涉及的参数按{cap}kVA、{vin}/{fin}转{vout}/{fout}的常规组合给出，用于说明判断方法。{vessel}在{scene}的实际负荷会随作业状态变化，最终配置仍要按实测数据与合同技术条件确定。",
        "为避免混淆，本文统一按{cap}kVA、{vin}/{fin}转{vout}/{fout}的口径描述。{scene}的现场条件与{region}的气候差异会改变具体做法，涉及高压、并网或船级社认可时，应由具备相应条件的单位复核。",
    ],
]

TLDR = [
    [
        "先定边界：船舶用电清单、码头进线条件与船端受电装置制式三项对齐后再谈容量。",
        "按{cap}kVA核算额定电流、开关与电缆，启动冲击与压降要单独校核。",
        "现场重点看安装空间、防腐防凝露、保护联锁与电缆通道，缺一项都会返工。",
    ],
    [
        "容量按靠港同时使用负荷计算，留15%到20%余量，不要简单相加铭牌功率。",
        "制式核对{vin}/{fin}转{vout}/{fout}，接口型式和相数要与船端一致。",
        "运维阶段看巡检记录与备件储备，故障处理顺序决定停机时间长短。",
    ],
    [
        "方案阶段把供电边界、责任界面与验收资料一次定清，后续变更最少。",
        "{scene}安装要预留检修通道与吊装空间，海边项目按C5-M防腐配置。",
        "涉及并网或高压时，保护定值与试验项目必须逐项做实，不能只看图纸。",
    ],
]

FAQ_EXTRA = [
    ("{kw}大概需要多长工期？", "常规低压单机项目从图纸确认到到场约数周，含土建、高压或箱式集成的项目周期更长。具体取决于元器件采购、试验排期与现场停电窗口，建议在合同里把节点写成里程碑。"),
    ("{kw}的投资大概包含哪些部分？", "通常包括设备本体、隔离变压器与插座箱、电缆与管理装置、计量监控、土建基础与安装施工。计划阶段按系统范围估算，比只问设备单价更接近实际投入。"),
    ("{kw}日常需要专职电工值守吗？", "固定式设备一般由码头值班人员按清单操作与巡检即可，高压系统或并网运行需要具备资质的人员。无论哪种方式，送电前检查与告警处置流程都应形成文件并做过演练。"),
]


def parse_attrs(kw, seq):
    """修正版属性解析：先剔除 kVA/kW/Hz 等容量单位，避免 160kVA 被误读成 160kV。"""
    hh = h(kw)
    c = bp.parse_attrs(kw, seq)
    cleaned = re.sub(r"\d+(?:\.\d+)?\s*k(?:VA|W|A)\b", " ", kw, flags=re.I)
    cleaned = re.sub(r"\d+(?:\.\d+)?\s*kVA", " ", cleaned, flags=re.I)
    volts = []
    for m in re.finditer(r"(?<![\d.])(\d+(?:\.\d+)?)\s*(k|K)?V(?![a-zA-Z])", cleaned):
        v = float(m.group(1)) * (1000 if m.group(2) else 1)
        volts.append(v)
    if not volts:
        vin, vout = ("440V", "380V") if "60Hz" in kw else ("380V", "440V")
    else:
        def fmt(x):
            return f"{x/1000:g}kV" if x >= 1000 else f"{int(round(x))}V"
        vin = fmt(volts[0])
        vout = fmt(volts[1]) if len(volts) > 1 else fmt(volts[0])
    c["vin"], c["vout"] = vin, vout
    c["h"] = hh
    return c


def de_repeat(text, kw):
    """同一段落里重复出现关键词时，第二次起改用指代，避免堆词。"""
    if text.count(kw) <= 1:
        return text
    parts = text.split(kw)
    alt = ["该方案", "该项目", "这套配置", "本方案"]
    out = [parts[0]]
    for i, seg in enumerate(parts[1:]):
        out.append(alt[i % len(alt)] + seg)
    return "".join(out)


def h(s):
    return int(hashlib.md5(s.encode("utf-8")).hexdigest(), 16)


def pick(arr, salt=0):
    return arr[salt % len(arr)]


def build_topic_section(c, topic):
    kw = c["kw"]
    if topic not in NEW_TOPICS:
        h2, ps = bp.topic_section(c, topic)
        return {"h2": h2, "p": ps}
    spec = NEW_TOPICS[topic]
    hh = c["h"]
    paras = []
    for i, slot in enumerate(spec["slots"]):
        paras.append(slot[(hh // (7 + i * 3) + c["seq"] * (i + 2)) % len(slot)].format(
            kw=kw, cap=c["cap"], vin=c["vin"], vout=c["vout"], fin=c["fin"], fout=c["fout"],
            vessel=c["vessel"], scene=c["scene"], region=c["region"]))
    return {"h2": spec["h2"].format(kw=kw), "p": paras}


def build_dim_section(c):
    hh = c["h"]
    keys = list(DIMS.keys())
    # 每篇取 3 个维度，避免正文过长；维度与变体都由哈希决定
    picks = []
    for i in range(3):
        k = keys[(hh // (11 + i * 5) + c["seq"] * (3 + i)) % len(keys)]
        if k in picks:
            k = keys[(keys.index(k) + 7) % len(keys)]
        picks.append(k)
    paras = []
    for k in picks:
        paras.append(pick(DIMS[k], (hh // 13 + c["seq"]) % len(DIMS[k])).format(
            kw=c["kw"], cap=c["cap"], vin=c["vin"], vout=c["vout"], fin=c["fin"], fout=c["fout"],
            vessel=c["vessel"], scene=c["scene"], region=c["region"]))
    return {"h2": "技术核对与现场细节", "p": paras}


def title_for(c, topic, cat):
    kw = c["kw"]
    if cat == "英文词":
        return f"{kw}：{EN_SUFFIX.get(topic, '出口项目技术说明')}"
    return f"{kw}：{SUFFIX.get(topic, bp.title_for(kw, c, topic, cat).split('：')[-1])}"


def full_text(a):
    return bp.full_text(a)


def build_article(row):
    seq = int(row["seq"])
    kw = row["keyword"].strip()
    cat = row["category"].strip()
    c = parse_attrs(kw, seq)
    topic = CAT_TOPIC.get(cat)
    if not topic:
        topic = bp.detect_topic(kw, cat)
        if topic in ("price", "supplier", "harmonic", "om", "compare", "install", "policy", "application",
                     "conversion", "selection"):
            pass
        else:
            topic = "selection"
    if cat == "采购招标词" or re.search(r"招标|技术协议|技术规格书|报价单|合同", kw):
        topic = "tender"
    if cat == "运维备件词" or re.search(r"备件|检修|更换周期", kw):
        topic = "spare"
    if re.search(r"400Hz", kw):
        topic = "midfreq"
    if re.search(r"6\.6kV|11kV|3\.3kV|高压", kw):
        topic = "hv"
    cluster = bp.detect_cluster(kw, cat, topic if topic in bp.CLUSTER_NAMES or True else "selection")
    if cluster not in bp.CLUSTER_NAMES:
        cluster = "js"
    if cat == "英文词":
        cluster = "ov"
    title = title_for(c, topic, cat)
    # 描述：围绕关键词 + 参数边界，控制在 88 字内
    base = f"围绕{kw}，说明{c['cap']}kVA、{c['vin']}/{c['fin']}转{c['vout']}/{c['fout']}的配置与现场核对要点。"
    if len(base) > 86:
        base = f"围绕{kw}，说明{c['cap']}kVA、{c['vin']}转{c['vout']}的配置与现场要点。"
    if len(base) > 86:
        base = f"围绕{kw}，说明容量、制式与现场核对要点。"
    desc = base[:86]
    hh = c["h"]
    body = [
        pick(INTRO[0], (hh // 17 + seq) % len(INTRO[0])).format(**{k: c[k] for k in ("kw", "cap", "vin", "vout", "fin", "fout", "vessel", "scene", "region")}),
        pick(INTRO[1], (hh // 19 + seq) % len(INTRO[1])).format(**{k: c[k] for k in ("kw", "cap", "vin", "vout", "fin", "fout", "vessel", "scene", "region")}),
    ]
    body = [de_repeat(x, kw) for x in body]
    tldr = [x.format(**{k: c[k] for k in ("kw", "cap", "vin", "vout", "fin", "fout", "vessel", "scene", "region")})
            for x in pick(TLDR, (hh // 23 + seq) % len(TLDR))]
    kv = {k: c[k] for k in ("kw", "cap", "vin", "vout", "fin", "fout", "vessel", "scene", "region")}
    sections = [build_topic_section(c, topic), build_dim_section(c)]
    for bi, block in enumerate(COMMON):
        h2 = block["h2"][(hh // (31 + bi * 7) + seq) % len(block["h2"])]
        paras = []
        for si, slot in enumerate(block["slots"]):
            paras.append(slot[(hh // (37 + bi * 5 + si * 3) + seq * (bi + 2)) % len(slot)].format(**kv))
        sec = {"h2": h2, "p": paras}
        if block.get("checklists"):
            chk = block["checklists"][(hh // 41 + seq) % len(block["checklists"])]
            sec["ul"] = [x.format(**kv) for x in chk]
        sections.append(sec)
    for sec in sections:
        sec["p"] = [de_repeat(x, kw) for x in sec.get("p", [])]
        if sec.get("ul"):
            sec["ul"] = [x.replace(kw, "该方案") if x.count(kw) else x for x in sec["ul"]]
    faqs = []
    for gi, grp in enumerate(FAQS):
        qq = grp["q"][(hh // (43 + gi * 7) + seq) % len(grp["q"])].format(**kv)
        xx = grp["a"][(hh // (47 + gi * 5) + seq * (gi + 1)) % len(grp["a"])].format(**kv)
        faqs.append((qq, xx))
    # 篇幅兜底：不足 1570 汉字时追加维度段落，最多补 3 段
    def _cjk():
        t = "".join(body) + "".join("".join(x.get("p", [])) + "".join(x.get("ul", [])) for x in sections) + "".join(q + x for q, x in faqs)
        return len(re.findall(r"[\u4e00-\u9fff]", t))

    extra_i = 0
    while _cjk() < 1570 and extra_i < 3:
        k2 = list(DIMS.keys())[(hh // (53 + extra_i * 7) + seq * 5 + extra_i) % len(DIMS.keys())]
        sections[1]["p"].append(de_repeat(pick(DIMS[k2], (hh // 59 + seq + extra_i) % len(DIMS[k2])).format(**kv), kw))
        extra_i += 1

    d = date(2027, 1, 2) - timedelta(days=(seq * 11) % 210)
    img = ["ws-1", "ws-2", "ws-3", "ws-4", "ws-5", "ws-6", "ws-7", "ws-8"][hh % 8]
    return {"slug": f"sp-{seq:05d}", "title": title, "kw": kw, "desc": desc, "img": img, "tldr": tldr,
            "body": body, "sections": sections, "faq": faqs, "cluster": cluster,
            "cluster_name": bp.CLUSTER_NAMES[cluster], "date": d.isoformat()}


def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    rows = list(csv.DictReader(open(CSV_PATH, encoding="utf-8")))
    if limit:
        rows = rows[:limit]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for old in OUT_DIR.glob("news_bulk2_*.json"):
        old.unlink()
    titles, slugs, errs, shard = set(), set(), [], []
    nshard = 0
    lens = []
    for row in rows:
        a = build_article(row)
        txt = full_text(a)
        cjk = len(re.findall(r"[\u4e00-\u9fff]", txt))
        lens.append(cjk)
        if cjk < 1500:
            errs.append((a["slug"], f"cjk={cjk}"))
        if len(a["desc"]) > 90:
            errs.append((a["slug"], f"desc={len(a['desc'])}"))
        if a["title"] in titles:
            errs.append((a["slug"], "dup title"))
        if a["slug"] in slugs:
            errs.append((a["slug"], "dup slug"))
        for ch in bp.BANNED_CHARS:
            if ch in txt or ch in a["title"] or ch in a["desc"]:
                errs.append((a["slug"], f"banned char {ch}"))
        for ph in bp.BANNED_PHRASES:
            if ph in txt or ph in a["title"] or ph in a["desc"]:
                errs.append((a["slug"], f"banned phrase {ph}"))
        if re.search(r"1[3-9]\d{9}|\d{3,4}-\d{7,8}", txt + a["title"] + a["desc"]):
            errs.append((a["slug"], "phone-like"))
        titles.add(a["title"]); slugs.add(a["slug"])
        shard.append(a)
        if len(shard) >= SHARD:
            nshard += 1
            (OUT_DIR / f"news_bulk2_{nshard:02d}.json").write_text(json.dumps(shard, ensure_ascii=False), encoding="utf-8")
            shard = []
    if shard:
        nshard += 1
        (OUT_DIR / f"news_bulk2_{nshard:02d}.json").write_text(json.dumps(shard, ensure_ascii=False), encoding="utf-8")
    lens.sort()
    meta = {"total": len(rows), "shards": nshard, "errors": len(errs), "sample_errors": errs[:20],
            "cjk_min": lens[0] if lens else 0, "cjk_median": lens[len(lens) // 2] if lens else 0,
            "cjk_max": lens[-1] if lens else 0}
    (OUT_DIR / "_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False))
    if errs:
        print("first errors:", errs[:8], file=sys.stderr)


if __name__ == "__main__":
    main()
