#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""拓展岸电关键词库：在既有 17334 条基础上新增 10000 条长尾关键词。
用法：python3 scripts/expand_keywords.py [数量，默认 10000]
输出：content/keywords_expand.csv（seq 从 17335 起，与 keywords_bulk.csv 不重叠）
"""
import csv, hashlib, itertools, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "content" / "keywords_bulk.csv"
OUT = ROOT / "content" / "keywords_expand.csv"

CAPS = ["50", "63", "80", "100", "125", "160", "200", "250", "315", "400", "500", "630", "800",
        "1000", "1250", "1600", "2000", "2500", "3000"]
VOLTS = ["220V", "380V", "400V", "440V", "450V", "480V", "575V", "600V", "690V", "3.3kV", "6.6kV", "11kV"]
FREQS = ["50Hz", "60Hz"]
DIRS = ["50Hz转60Hz", "60Hz转50Hz", "50Hz转400Hz", "60Hz转400Hz"]
VESSELS = ["大型邮轮", "豪华邮轮", "客滚船", "沿海渡轮", "8000TEU集装箱船", "14000TEU集装箱船", "24000TEU集装箱船",
           "好望角型散货船", "VLCC油轮", "化学品船", "LNG运输船", "LPG船", "汽车滚装船", "风电运维船", "拖轮",
           "工程船", "铺管船", "半潜式平台", "FPSO", "科考船", "渔政船", "内河集装箱船", "内河散货船", "游艇",
           "渡驳", "耙吸挖泥船", "起重船", "浮船坞", "滚装客船", "多用途船"]
SCENES = ["邮轮母港", "集装箱码头", "散货码头", "客滚码头", "汽车码头", "油品码头", "化学品码头", "LNG接收站",
          "修船厂", "干船坞", "浮船坞", "内河港区", "长江码头", "珠江码头", "渔港", "海工基地", "风电母港",
          "造船厂舾装码头", "港区锚地", "趸船码头", "滚装码头", "件杂货码头", "矿石码头", "煤炭码头"]
REGIONS = ["青岛", "烟台", "威海", "日照", "东营", "潍坊", "滨州", "大连", "营口", "秦皇岛", "唐山", "天津",
           "连云港", "南通", "太仓", "上海", "宁波", "舟山", "温州", "台州", "福州", "厦门", "泉州", "汕头",
           "深圳", "广州", "珠海", "湛江", "钦州", "北海", "海口", "洋浦", "三亚", "武汉", "宜昌", "九江",
           "芜湖", "南京", "镇江", "江阴", "张家港", "重庆", "泸州", "宜宾", "岳阳", "长沙", "南昌", "合肥",
           "蚌埠", "济宁", "徐州", "杭州", "嘉兴", "绍兴", "湖州", "常州", "泰州", "扬州", "盐城", "锦州",
           "丹东", "盘锦", "黄骅", "曹妃甸", "防城港", "东莞", "江门", "阳江", "茂名", "莆田", "宁德", "漳州"]
PAINS = ["容量不够", "过载跳闸", "谐波超标", "输出电压偏低", "频率不稳", "凝露受潮", "盐雾腐蚀", "风机故障",
         "插头烧蚀", "接地故障", "保护误动", "并网失败", "逆功率告警", "绝缘报警", "高温降额", "启动冲击",
         "电缆压降", "计量误差", "通讯中断", "噪声过大", "柜内积尘", "滤网堵塞", "端子过热", "相序错误",
         "插座制式不匹配", "船岸信号不同步", "监控数据丢失", "雷击损坏", "接触器粘连", "散热不足"]
DOCS = ["技术协议", "招标文件", "技术规格书", "方案设计", "施工图", "单线图", "二次原理图", "负荷计算书",
        "配置清单", "报价单", "验收报告", "竣工资料", "操作规程", "点检表", "备件清单", "培训资料",
        "出厂试验报告", "船级社证书", "型式试验", "绝缘测试记录", "接地测试记录", "能耗测算表",
        "投资回报测算", "运维手册", "巡检记录", "应急预案", "作业指导书", "安全交底文件"]
MARKETS = ["东南亚", "中东", "欧洲", "北美", "南美", "非洲", "日韩", "澳洲", "俄罗斯", "中亚", "南亚", "地中海"]
VESSEL_EN = ["cruise ship", "ro-ro ferry", "container ship", "bulk carrier", "oil tanker", "chemical tanker",
             "LNG carrier", "car carrier", "offshore supply vessel", "tugboat", "dredger", "pipe-laying vessel"]
SCENE_EN = ["cruise terminal", "container terminal", "bulk terminal", "ro-ro terminal", "shipyard",
            "dry dock", "inland port", "fishing port", "LNG terminal", "offshore base", "steel plant jetty"]

BAD_CHARS = ["—", "–", "…", "“", "”", "‘", "’", "→", "←", "↑", "↓", "✓", "✗", "★", "●", "◆", "·"]


def h(s):
    return int(hashlib.md5(s.encode("utf-8")).hexdigest(), 16)


def existing():
    rows = list(csv.DictReader(open(SRC, encoding="utf-8")))
    return rows, {r["keyword"].strip() for r in rows}


def build_candidates():
    """生成候选词，元素为 (keyword, category, intent, priority)。"""
    out = []

    def plausible(kw):
        """电压与容量的工程合理性校验，避免出现 2000kVA 配 220V 这类不成立组合。"""
        kva = re.search(r"(\d+(?:\.\d+)?)\s*kVA", kw, re.I)
        volt = re.search(r"(?<![\d.])(\d+(?:\.\d+)?)\s*(k)?V(?![a-zA-Z])", kw)
        if not kva or not volt:
            return True
        c = float(kva.group(1))
        v = float(volt.group(1)) * (1000 if volt.group(2) else 1)
        if v <= 0 or c <= 0:
            return True
        amp = c * 1000 / (1.732 * v)
        if amp < 25 or amp > 4500:
            return False
        if v >= 3300 and c < 200:
            return False
        if v <= 240 and c > 800:
            return False
        return True

    def add(kw, cat):
        kw = kw.strip()
        if not kw or len(kw) > 60:
            return
        if any(c in kw for c in BAD_CHARS):
            return
        if not plausible(kw):
            return
        out.append((kw, cat))

    # 容量 / 电压 / 制式
    for cap, v, f in itertools.product(CAPS, VOLTS, FREQS):
        add(f"{v}{f}{cap}kVA岸电电源", "容量/电压词")
        add(f"{cap}kVA{v}{f}岸电变频电源", "容量/电压词")
    for cap, d in itertools.product(CAPS, DIRS):
        add(f"{cap}kVA{d}岸电电源", "制式词")
        add(f"{d}岸电电源{cap}kVA配置", "制式词")
    for v, f in itertools.product(VOLTS, FREQS):
        add(f"{v}{f}船用岸电电源", "容量/电压词")
        add(f"{v}{f}岸电变频柜选型", "容量/电压词")

    # 船型
    for ves, cap in itertools.product(VESSELS, CAPS):
        add(f"{ves}{cap}kVA岸电电源", "船型词")
        add(f"{ves}岸电容量配置", "船型词")
    for ves, d in itertools.product(VESSELS, DIRS):
        add(f"{ves}{d}供电方案", "船型词")
    for ves, sc in itertools.product(VESSELS, SCENES):
        add(f"{sc}{ves}岸电改造", "场景词")

    # 场景
    for sc, cap in itertools.product(SCENES, CAPS[4:]):
        add(f"{sc}岸电电源{cap}kVA", "场景词")
        add(f"{sc}岸电系统设计方案", "场景词")

    # 地域
    for reg, cap in itertools.product(REGIONS, CAPS[5:]):
        add(f"{reg}岸电电源{cap}kVA", "地域词")
    for reg, sc in itertools.product(REGIONS, SCENES):
        add(f"{reg}{sc}岸电改造", "地域词")
    PORT_CITIES = REGIONS[:40]
    for reg, pain in itertools.product(PORT_CITIES, PAINS[:20]):
        add(f"{reg}港口岸电{pain}", "地域词")

    # 地域 x 船型 / 电压
    for reg, ves in itertools.product(REGIONS, VESSELS):
        add(f"{reg}{ves}岸电供电方案", "地域词")
    for ves, v in itertools.product(VESSELS, VOLTS):
        add(f"{ves}{v}岸电电源选型", "船型词")
    for reg, cap in itertools.product(REGIONS, CAPS[3:]):
        add(f"{reg}{cap}kVA岸电改造", "地域词")

    # 问题长尾
    for ves, pain in itertools.product(VESSELS, PAINS):
        add(f"{ves}岸电{pain}怎么处理", "问题长尾")
    for sc, pain in itertools.product(SCENES, PAINS):
        add(f"{sc}岸电{pain}原因", "问题长尾")
    for pain in PAINS:
        add(f"岸电{pain}排查思路", "问题长尾")
        add(f"岸电{pain}处理方案", "问题长尾")
        add(f"岸电{pain}原因分析", "问题长尾")
        add(f"岸电{pain}怎么预防", "问题长尾")

    # 改造工程
    for sc in SCENES:
        add(f"{sc}岸电改造施工顺序", "改造工程词")
        add(f"{sc}岸电改造工期安排", "改造工程词")
    for ves in VESSELS:
        add(f"{ves}岸电改造费用构成", "改造工程词")
        add(f"{ves}岸电受电设施改造", "改造工程词")
    for cap in CAPS:
        add(f"老码头岸电改造{cap}kVA方案", "改造工程词")

    # 高压
    for v in ["3.3kV", "6.6kV", "11kV"]:
        add(f"{v}高压岸电电源系统", "高压词")
        add(f"{v}高压岸电变频电源选型", "高压词")
        for sc in SCENES:
            add(f"{sc}{v}高压岸电", "高压词")
    for sc in SCENES[:12]:
        add(f"{sc}高压岸电与低压岸电选择", "高压词")

    # 移动式 / 集装箱式
    for cap in CAPS:
        add(f"集装箱式岸电电源{cap}kVA", "移动集装箱词")
        add(f"移动式岸电电源{cap}kVA租赁", "移动集装箱词")
    for sc in SCENES:
        add(f"{sc}移动式岸电方案", "移动集装箱词")
        add(f"{sc}撬装岸电电源", "移动集装箱词")

    # 计量 / 监控
    for sc in SCENES:
        add(f"{sc}岸电计量计费系统", "计量监控词")
        add(f"{sc}岸电远程监控方案", "计量监控词")
    add("岸电能耗监测平台数据接入", "计量监控词")
    add("岸电计量表精度等级要求", "计量监控词")
    add("岸电无人值守监控告警设置", "计量监控词")
    add("岸电与港口能源管理平台对接", "计量监控词")

    # 认证 / 标准
    for cap in CAPS[6:]:
        add(f"{cap}kVA岸电电源船级社认证", "认证标准词")
    for std in ["IEC 80005", "IEC 62613", "IEEE 1718", "GB/T 37019", "JTS 岸电规范", "CCS 规范", "ABS 规范", "DNV 规范"]:
        add(f"岸电{std}符合性要求", "认证标准词")
    for doc in ["CE认证", "型式试验", "出厂试验报告", "绝缘耐压试验", "防护等级IP验证", "电磁兼容测试",
                "盐雾试验", "温升试验", "短路耐受试验", "保护功能试验"]:
        add(f"岸电电源{doc}怎么准备", "认证标准词")
    for cap in CAPS[6:]:
        add(f"{cap}kVA岸电电源型式试验项目", "认证标准词")
        add(f"{cap}kVA岸电电源出厂试验清单", "认证标准词")

    # 出口 / 海外
    for mk, ves in itertools.product(MARKETS, VESSEL_EN[:8]):
        add(f"岸电电源出口{mk}{ves}项目", "出口海外词")
    for mk in MARKETS:
        add(f"{mk}港口岸电项目设备要求", "出口海外词")
        add(f"{mk}岸电电源认证与电压制式", "出口海外词")
    for cap, v in itertools.product(CAPS[6:], ["400V", "440V", "480V", "690V", "11kV"]):
        add(f"{cap}kVA {v} shore power converter for export", "英文词")

    # 400Hz 中频
    for cap in CAPS:
        add(f"400Hz岸电电源{cap}kVA", "中频词")
    for sc in SCENES[:14]:
        add(f"{sc}400Hz中频电源", "中频词")
    for d in ["60Hz转400Hz", "50Hz转400Hz", "400Hz转60Hz"]:
        add(f"{d}船用电源方案", "中频词")
    add("400Hz航空地面电源与船用中频电源区别", "中频词")
    for cap in CAPS[4:]:
        add(f"{cap}kVA 400Hz中频电源船用", "中频词")
    for ves in VESSELS[:12]:
        add(f"{ves}400Hz中频供电方案", "中频词")
        add(f"{ves}60Hz转400Hz供电", "中频词")

    # 内河
    for reg in REGIONS[30:]:
        add(f"{reg}内河岸电电源", "内河航运词")
        add(f"{reg}趸船岸电改造", "内河航运词")
    for ves in ["内河集装箱船", "内河散货船", "渡驳", "游艇"]:
        add(f"{ves}小容量岸电方案", "内河航运词")
    add("长江干线岸电设施技术要求", "内河航运词")
    add("珠江内河岸电计量方式", "内河航运词")

    # 采购招标
    for sc in SCENES:
        add(f"{sc}岸电招标技术要求", "采购招标词")
        add(f"{sc}岸电采购配置清单", "采购招标词")
    for doc in DOCS:
        add(f"岸电{doc}怎么写", "采购招标词")
        add(f"岸电{doc}模板要点", "采购招标词")

    # 运维备件
    for item in ["风机", "滤网", "接触器", "密封条", "加热除湿器", "熔断器", "电流传感器", "控制板", "触摸屏", "断路器"]:
        add(f"岸电{item}更换周期", "运维备件词")
        add(f"岸电{item}备件选型", "运维备件词")
    for sc in SCENES[:12]:
        add(f"{sc}岸电年度检修项目", "运维备件词")
        add(f"{sc}岸电故障应急处理", "运维备件词")

    # 安全防护
    for t in ["防雷接地", "防爆区域安装", "急停回路设计", "绝缘监测", "五防联锁", "带电插拔防护", "消防联动",
              "安全距离校核", "船岸等电位连接", "接地电阻测试", "漏电保护配置", "高压作业安全措施"]:
        add(f"岸电{t}要求", "安全防护词")
        add(f"岸电{t}现场检查表", "安全防护词")
        add(f"岸电{t}验收要点", "安全防护词")

    # 电缆接口
    for cap in CAPS[6:]:
        add(f"岸电电缆压降计算{cap}kVA", "电缆接口词")
    for t in ["插头插座制式", "电缆管理系统", "电缆卷筒选型", "船岸连接器结构", "电缆载流量校核", "电缆弯曲半径",
              "电缆护套材质选择", "插座箱防护等级", "电缆敷设方式", "电缆中间接头处理"]:
        add(f"岸电{t}", "电缆接口词")
    for cap in CAPS[6:]:
        add(f"{cap}kVA岸电插座箱配置", "电缆接口词")
        add(f"{cap}kVA岸电电缆截面选择", "电缆接口词")

    # 电能质量
    for t in ["谐波实测方法", "功率因数校正", "电压畸变治理", "三相不平衡处理", "闪变与波动", "无功补偿配置",
              "谐波滤波柜选型", "AFE有源前端应用", "多脉整流移相变压器", "电能质量在线监测"]:
        add(f"岸电{t}", "电能质量词")
    for cap in CAPS[6:]:
        add(f"{cap}kVA岸电谐波治理方案", "电能质量词")

    # 英文长尾
    for cap, ves in itertools.product(CAPS[8:], VESSEL_EN):
        add(f"{cap}kVA shore power for {ves}", "英文词")
    for sc in SCENE_EN:
        add(f"{sc} shore power system design", "英文词")
        add(f"{sc} cold ironing retrofit", "英文词")
    for cap in CAPS[8:]:
        add(f"{cap}kVA 60Hz shore power frequency converter", "英文词")
        add(f"{cap}kVA high voltage shore power supply", "英文词")
    for t in ["shore power connection panel", "ship to shore power cable management", "shore power protection relay settings",
              "shore power harmonic mitigation", "shore power commissioning checklist", "shore power containerized unit"]:
        add(t, "英文词")

    # 对比词
    for a, b in [("岸电电源", "柴油发电机"), ("岸电电源", "UPS"), ("高压岸电", "低压岸电"), ("岸电电源", "普通变频器"),
                 ("岸电电源", "隔离变压器"), ("并网切换", "冷切换"), ("多脉整流", "有源前端")]:
        add(f"{a}与{b}区别", "问题长尾")
        add(f"{a}替代{b}可行性", "问题长尾")

    return out


def main():
    want = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
    rows, seen = existing()
    seq0 = max(int(r["seq"]) for r in rows) + 1
    cands = build_candidates()
    # 去重 + 去空 + 与既有词库比对
    uniq, seen2 = [], set()
    for kw, cat in cands:
        if kw in seen or kw in seen2:
            continue
        seen2.add(kw)
        uniq.append((kw, cat))
    rnd = random.Random(20270102)
    rnd.shuffle(uniq)
    # 按类别轮转取样，保证各类型均有覆盖
    by_cat = {}
    for kw, cat in uniq:
        by_cat.setdefault(cat, []).append(kw)
    order = sorted(by_cat, key=lambda c: len(by_cat[c]), reverse=True)
    picked, i = [], 0
    while len(picked) < want:
        moved = False
        for cat in order:
            if i < len(by_cat[cat]):
                picked.append((by_cat[cat][i], cat))
                moved = True
                if len(picked) >= want:
                    break
        if not moved:
            break
        i += 1
    # 打乱最终顺序，避免同类扎堆
    rnd.shuffle(picked)

    def intent_for(kw, cat):
        if re.search(r"价格|报价|多少钱|费用|预算|成本|投资|回收", kw):
            return "交易型"
        if re.search(r"厂家|供应商|品牌|招标|采购|清单|合同", kw):
            return "交易型"
        if re.search(r"选型|容量|配置|怎么选|参数|方案|尺寸|校核|计算", kw):
            return "选型方案型"
        if re.search(r"维护|检修|故障|更换|备件|巡检|应急|保养", kw):
            return "运维服务型"
        if cat in ("英文词", "出口海外词"):
            return "信息了解型"
        return "信息了解型"

    prio = {"容量/电压词": "高", "核心词": "高", "船型词": "中", "场景词": "中", "地域词": "中",
            "问题长尾": "中", "改造工程词": "中", "高压词": "中", "采购招标词": "中"}
    out = []
    for k, (kw, cat) in enumerate(picked):
        out.append({"seq": str(seq0 + k), "keyword": kw, "category": cat,
                    "suggested": "内容页/技术文章", "intent": intent_for(kw, cat), "priority": prio.get(cat, "低")})
    with open(OUT, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["seq", "keyword", "category", "suggested", "intent", "priority"])
        w.writeheader()
        w.writerows(out)
    stats = {}
    for r in out:
        stats[r["category"]] = stats.get(r["category"], 0) + 1
    print(f"generated {len(out)} keywords -> {OUT}")
    print("categories:", sorted(stats.items(), key=lambda x: -x[1]))


if __name__ == "__main__":
    main()
