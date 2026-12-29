#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成岸电产品样册 PDF（assets/brochure.pdf）"""
import sys
from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak
from reportlab.lib.styles import ParagraphStyle

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "content"))
from products import C, SERIES, PARTS, all_models  # noqa
from scenes import SCENES, SOLUTIONS, SERVICES, RESOURCES  # noqa

pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
F = "STSong-Light"
BLUE = colors.HexColor("#0057a6")
DARK = colors.HexColor("#0d3a70")
GREY = colors.HexColor("#5b6675")


def st(name, size, color=colors.black, leading=None, align=0):
    return ParagraphStyle(name=name, fontName=F, fontSize=size, leading=leading or size * 1.5, textColor=color, alignment=align)


class Doc:
    def __init__(self):
        self.story = []

    def h1(self, t):
        self.story.append(Paragraph(t, st("h1", 20, DARK, 28)))
        self.story.append(Spacer(1, 4 * mm))

    def h2(self, t):
        self.story.append(Spacer(1, 3 * mm))
        self.story.append(Paragraph(t, st("h2", 13, BLUE, 20)))
        self.story.append(Spacer(1, 2 * mm))

    def p(self, t, size=9.5, color=colors.black):
        self.story.append(Paragraph(t, st("p", size, color, size * 1.65)))
        self.story.append(Spacer(1, 2 * mm))

    def table(self, rows, widths=None, head=True):
        data = [[Paragraph(str(c), st("c", 8, colors.white if (head and i == 0) else colors.black, 11)) for c in r] for i, r in enumerate(rows)]
        t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
        style = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#c9d6e5")),
                 ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                 ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
                 ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]
        if head:
            style += [("BACKGROUND", (0, 0), (-1, 0), BLUE)]
        t.setStyle(TableStyle(style))
        self.story.append(t)
        self.story.append(Spacer(1, 3 * mm))


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(BLUE)
    canvas.rect(0, A4[1] - 14 * mm, A4[0], 14 * mm, stroke=0, fill=1)
    canvas.setFillColor(colors.white)
    canvas.setFont(F, 10)
    canvas.drawString(16 * mm, A4[1] - 9.2 * mm, "山东科嘉电气有限公司 · 船用岸电变频电源产品样册")
    canvas.setFillColor(GREY)
    canvas.setFont(F, 8)
    canvas.drawString(16 * mm, 9 * mm, f"{C['name']}　{C['addr']}　电话 {C['phone']}　{C['email']}　{C['site']}")
    canvas.drawRightString(A4[0] - 16 * mm, 9 * mm, f"第 {doc.page} 页")
    canvas.restoreState()


def build():
    out = ROOT / "assets" / "brochure.pdf"
    out.parent.mkdir(exist_ok=True)
    doc = SimpleDocTemplate(str(out), pagesize=A4, leftMargin=16 * mm, rightMargin=16 * mm, topMargin=20 * mm, bottomMargin=16 * mm,
                            title="科嘉电气船用岸电变频电源样册", author=C["name"])
    d = Doc()
    # 封面
    d.story.append(Spacer(1, 30 * mm))
    d.p("SHORE-TO-SHIP POWER  ·  KEJIA ELECTRIC", 10, BLUE)
    d.story.append(Paragraph("船用岸电变频电源<br/>产品与选型样册", st("cover", 30, DARK, 42)))
    d.story.append(Spacer(1, 6 * mm))
    d.p("10–2000kVA 低压 / 高压 / 移动式 / 400Hz 中频 · 岸电系统成套供应", 12, GREY)
    d.story.append(Spacer(1, 12 * mm))
    d.table([["产品系列", "容量范围", "输入", "输出", "典型应用"],
             *[[s["name"], f"{s['caps'][0]}–{s['caps'][-1]} kVA", s["vin"] + " " + s["fin"], s["vout"], "、".join(s["apps"][:2])] for s in SERIES]],
            widths=[30 * mm, 24 * mm, 30 * mm, 40 * mm, 54 * mm])
    d.p("备注：本样册为通用版本，具体项目参数以合同技术协议与出厂试验报告为准。", 8.5, GREY)
    d.story.append(PageBreak())
    # 1 关于
    d.h1("01 公司与产品概览")
    d.p(f"{C['name']}位于{C['addr']}，专注电力电子变换装置研发制造。船用岸电变频电源覆盖 10kVA 至 2000kVA，产品包括低压岸电变频电源、高压岸电变频电源、移动式与集装箱式岸电电源、400Hz 船用中频电源，并配套隔离变压器、插座箱、电缆管理、并网切换、计量与监控等装置。")
    d.p("岸电系统的作用是在船舶靠港后停用辅机发电，由岸电承担生活、通风、照明、冷藏与装卸设备负荷，从而降低码头噪声与排气排放。科嘉电气可提供从选型计算、方案设计、设备制造到安装调试、验收培训与运维支持的完整服务。")
    d.h2("产品系列总表")
    d.table([["系列", "容量", "输入", "输出", "拓扑", "特点"],
             ["ASL 低压岸电", "10–500kVA", "380/400V 50Hz", "440V/60Hz（可设 400V/50Hz）", "IGBT 交-直-交双变换", "应用最广，电缆轻便，普通电工可维护"],
             ["ASH 高压岸电", "630–2000kVA", "6.6/10kV 50Hz", "6.6/11kV 60Hz", "功率单元串联多电平 + 移相整流", "大容量、低谐波，适配邮轮与大型集装箱船"],
             ["ASM 移动式", "100–630kVA", "380/400V 50Hz", "440V/60Hz 或 400V/50Hz", "IGBT 双变换 + 集装箱集成", "吊装即用，适合修船厂、干船坞与临时泊位"],
             ["ASF 400Hz", "30–200kVA", "380V 50Hz", "400Hz 115/200V", "高频 SPWM 静变", "军港、航空与船用设备测试"]],
            widths=[22 * mm, 20 * mm, 22 * mm, 34 * mm, 36 * mm, 44 * mm])
    d.story.append(PageBreak())
    # 2 型号矩阵
    d.h1("02 型号系列与容量矩阵（30 个型号）")
    for s in SERIES:
        d.h2(f"{s['name']}（{s['code']}） {s['caps'][0]}–{s['caps'][-1]}kVA")
        d.p(s["summary"], 9)
        caps = s["caps"]
        half = (len(caps) + 1) // 2
        row1 = [f"{s['code']}-{c}kVA" for c in caps[:half]]
        row2 = [f"{s['code']}-{c}kVA" for c in caps[half:]] or [""] * len(row1)
        row1 += [""] * (len(row2) - len(row1))
        d.table([["容量档位", *row1], ["型号", *[f"{s['code']}-{c}" for c in caps[:half]]],
                 ["容量档位", *row2], ["型号", *[f"{s['code']}-{c}" for c in caps[half:]] + [""] * (len(row1) - len(row2))]] if False else
                [["档位"] + [f"{c} kVA" for c in caps[:half]], ["型号"] + [f"{s['code']}-{c}" for c in caps[:half]],
                 ["档位"] + [f"{c} kVA" for c in caps[half:]], ["型号"] + [f"{s['code']}-{c}" for c in caps[half:]]],
                widths=[14 * mm] + [24 * mm] * max(half, len(caps) - half))
        d.p("适用场景：" + "；".join(s["apps"]), 8.5, GREY)
    d.story.append(PageBreak())
    # 3 选型步骤
    d.h1("03 选型步骤与容量计算")
    d.p("第一步：确定船型与供电制式。明确船舶靠港期间使用的电压、频率与相数，常见为 440V/60Hz，部分内河与支线船为 400V/50Hz。")
    d.p("第二步：整理靠港负荷清单，列出生活照明、通风空调、厨房设备、冷藏、泵组与装卸设备的功率，区分连续运行与间歇运行。")
    d.p("第三步：计算视在功率。视在功率（kVA）= 同时使用有功功率（kW）÷ 综合功率因数 ÷ 负荷率。功率因数常取 0.8（变频设备多时可取 0.85），负荷率常取 0.8–0.9。")
    d.p("第四步：加 15%–20% 余量，向上靠近标准容量档位；若最大单台电机功率较大，核算启动冲击与母线压降。")
    d.p("第五步：确定单机或并联、安装位置与进出线方式，配置隔离变压器、插座箱、电缆管理、计量与监控。")
    d.p("第六步：核对上级变压器与进线开关容量，确认保护配合、谐波治理与船端接口。")
    d.h2("计算示例")
    d.table([["项目", "数值"], ["同时使用有功功率", "300 kW"], ["综合功率因数", "0.8"], ["负荷率", "0.85"], ["计算视在功率", "300 ÷ 0.8 ÷ 0.85 ≈ 441 kVA"],
             ["加余量后", "441 × 1.15 ≈ 507 kVA"], ["建议选型", "ASL-500（500kVA）或按并网需求另定"]], widths=[60 * mm, 90 * mm])
    d.p("说明：上表为初选示例，未计入电机启动冲击与电缆压降，最终容量由工程师复核确定。", 8.5, GREY)
    d.story.append(PageBreak())
    # 4 配套
    d.h1("04 关键部件与系统组成")
    d.p("岸电系统不是一台柜子，而是由变流、隔离、连接、切换、计量与监控组成的完整链路。下表列出常见配套部件及其作用。")
    d.table([["部件", "作用 / 说明"]] + [[p["name"], p["tag"] + "。"] for p in PARTS], widths=[42 * mm, 110 * mm])
    d.h2("应用场景（16 类）")
    d.table([["场景", "典型配置", "容量参考"]] + [[sc["name"], sc["plan"], sc["cap"]] for sc in SCENES], widths=[32 * mm, 82 * mm, 38 * mm])
    d.story.append(PageBreak())
    # 5 方案与服务
    d.h1("05 解决方案与服务支持")
    d.h2("解决方案（16 项）")
    d.table([["方案", "要点"]] + [[x["name"], x["intro"][0][:44] + "…"] for x in SOLUTIONS], widths=[46 * mm, 106 * mm])
    d.h2("服务支持（8 项）")
    d.table([["服务", "说明"]] + [[v["name"], v["desc"][:52]] for v in SERVICES], widths=[34 * mm, 118 * mm])
    d.story.append(PageBreak())
    # 6 资料与联系
    d.h1("06 技术资料与联系方式")
    d.h2("在线技术资料")
    d.table([["资料", "说明"]] + [[r["name"], r["summary"][:56]] for r in RESOURCES], widths=[40 * mm, 112 * mm])
    d.h2("联系我们")
    d.p(f"公司：{C['name']}", 10)
    d.p(f"地址：{C['addr']}", 10)
    d.p(f"电话 / 微信：{C['phone']}", 10)
    d.p(f"邮箱：{C['email']}", 10)
    d.p(f"WhatsApp：{C['whatsapp']}", 10)
    d.p(f"官网：{C['site']}", 10)
    d.p("咨询时建议提供：船型与靠港时长、船舶电压与频率、主要用电负荷、泊位数量与码头供电条件、是否需要并网切换或计量计费。", 9, GREY)
    doc.build(d.story, onFirstPage=on_page, onLaterPages=on_page)
    print("brochure ->", out, out.stat().st_size, "bytes")


if __name__ == "__main__":
    build()