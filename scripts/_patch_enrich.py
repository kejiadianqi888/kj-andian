import re, io, sys
b = 'scripts/build.py'
t = open(b, encoding='utf-8').read()

t = t.replace("from scenes import SCENES, SOLUTIONS, SERVICES, CASES, CLUSTERS, FAQ_POOL, RESOURCES, TERMS",
              "from scenes import SCENES, SOLUTIONS, SERVICES, CASES, CLUSTERS, FAQ_POOL, RESOURCES, TERMS\nimport enrich")

REPL = [
    ("<h2>系统配置要点</h2><ul class=\"ul\">{notes}</ul>\n<h2>常见问题</h2>{faq_html(s['faq'], True)}",
     "<h2>系统配置要点</h2><ul class=\"ul\">{notes}</ul>\n{enrich.zh_series(s)}\n<h2>常见问题</h2>{faq_html(s['faq'], True)}"),
    ("<h2>Typical Applications</h2><ul class=\"ul\">{apps}</ul>\n<h2>FAQ</h2>{faq_html(s['faq_en'], True)}",
     "<h2>Typical Applications</h2><ul class=\"ul\">{apps}</ul>\n{enrich.zh_series_en(s)}\n<h2>FAQ</h2>{faq_html(s['faq_en'], True)}"),
    ("<h2>同系列型号对比</h2><div style=\"margin-bottom:24px\">{same}</div>\n<h2>常见问题</h2>{faq_html(s['faq'][:3], True)}",
     "<h2>同系列型号对比</h2><div style=\"margin-bottom:24px\">{same}</div>\n{enrich.zh_model(dict(m, dim=dim))}\n<h2>常见问题</h2>{faq_html(s['faq'][:3] + enrich.zh_model_faq_extra(m), True)}"),
    ("<h2>Applications</h2><ul class=\"ul\">{''.join(f'<li>{esc(a)}</li>' for a in s['apps'])}</ul>\n<h2>FAQ</h2>{faq_html(s['faq_en'], True)}",
     "<h2>Applications</h2><ul class=\"ul\">{''.join(f'<li>{esc(a)}</li>' for a in s['apps'])}</ul>\n{enrich.en_model_extra(m)}\n<h2>FAQ</h2>{faq_html(s['faq_en'], True)}"),
    ("<h2>配套关系与选型建议</h2><p>{esc(p['intro'][0])} 该部件与岸电变频电源配套使用，选型时应按岸电电源容量、船型制式、安装位置与环境条件确定规格。</p><ul class=\"ul\">{rel}</ul>\n<h2>常见问题</h2>{faq_html(p['faq'], True)}",
     "<h2>配套关系与选型建议</h2><p>{esc(p['intro'][0])} 该部件与岸电变频电源配套使用，选型时应按岸电电源容量、船型制式、安装位置与环境条件确定规格。</p><ul class=\"ul\">{rel}</ul>\n{enrich.zh_part(p)}\n<h2>常见问题</h2>{faq_html(p['faq'], True)}"),
    ("<h2>Specifications</h2><div class=\"tbl-wrap\"><table class=\"pt\"><tbody>{rows}</tbody></table></div>\n<h2>FAQ</h2>{faq_html(p['faq'][:2], True)}",
     "<h2>Specifications</h2><div class=\"tbl-wrap\"><table class=\"pt\"><tbody>{rows}</tbody></table></div>\n{enrich.zh_part_en(p)}\n<h2>FAQ</h2>{faq_html(p['faq'][:2], True)}"),
    ("<h2>实施要点</h2><ul class=\"ul\">{''.join(f'<li>{esc(x)}</li>' for x in sc['tips'])}</ul>\n<h2>常见问题</h2>{faq_html(sc['faq'], True)}",
     "<h2>实施要点</h2><ul class=\"ul\">{''.join(f'<li>{esc(x)}</li>' for x in sc['tips'])}</ul>\n{enrich.zh_scene(sc)}\n<h2>常见问题</h2>{faq_html(sc['faq'], True)}"),
    ("<h2>Typical Configuration</h2><div class=\"tbl-wrap\"><table class=\"tb\"><thead><tr><th>Equipment</th><th>Specification</th><th>Qty</th></tr></thead><tbody>{cfg}</tbody></table></div>\n<h2>FAQ</h2>{faq_html(sc['faq'], True)}",
     "<h2>Typical Configuration</h2><div class=\"tbl-wrap\"><table class=\"tb\"><thead><tr><th>Equipment</th><th>Specification</th><th>Qty</th></tr></thead><tbody>{cfg}</tbody></table></div>\n{enrich.zh_scene_en(sc)}\n<h2>FAQ</h2>{faq_html(sc['faq'], True)}"),
    ("<h2>交付物</h2><ul class=\"ul\">{deliv}</ul>\n<h2>推荐设备</h2>",
     "<h2>交付物</h2><ul class=\"ul\">{deliv}</ul>\n{enrich.zh_solution(x)}\n<h2>推荐设备</h2>"),
    ("<h2>Deliverables</h2><ul class=\"ul\">{deliv}</ul>\n<h2>Recommended Equipment</h2>",
     "<h2>Deliverables</h2><ul class=\"ul\">{deliv}</ul>\n{enrich.zh_solution_en(x)}\n<h2>Recommended Equipment</h2>"),
    ("<h2>服务说明</h2><p>{esc(v['desc'])} 服务可由码头运营方在设备采购时一并选择，也可在设备投运后按年度签订服务协议。服务范围与响应时效以合同约定为准。</p>\n<h2>常见问题</h2>{faq_html(v['faq'], True)}",
     "<h2>服务说明</h2><p>{esc(v['desc'])} 服务可由码头运营方在设备采购时一并选择，也可在设备投运后按年度签订服务协议。服务范围与响应时效以合同约定为准。</p>\n{enrich.zh_service(v)}\n<h2>常见问题</h2>{faq_html(v['faq'], True)}"),
    ("<h2>Scope</h2><ul class=\"ul\">{items}</ul><h2>Process</h2><ol class=\"steps\">{steps}</ol><h2>FAQ</h2>{faq_html(v['faq'], True)}",
     "<h2>Scope</h2><ul class=\"ul\">{items}</ul><h2>Process</h2><ol class=\"steps\">{steps}</ol>{enrich.zh_service_en(v)}<h2>FAQ</h2>{faq_html(v['faq'], True)}"),
    ("<h2>运行效果</h2><ul class=\"ul\">{tr(c['result'])}</ul>\n<p class=\"note\">{esc(c['note'])}</p>",
     "<h2>运行效果</h2><ul class=\"ul\">{tr(c['result'])}</ul>\n<p class=\"note\">{esc(c['note'])}</p>\n{enrich.zh_case(c)}"),
    ("<h2>Results</h2><ul class=\"ul\">{''.join(f\"<li>{esc(x)}</li>\" for x in c['result'])}</ul>\n<p class=\"note\">{esc(c['note'])}</p>",
     "<h2>Results</h2><ul class=\"ul\">{''.join(f\"<li>{esc(x)}</li>\" for x in c['result'])}</ul>\n<p class=\"note\">{esc(c['note'])}</p>\n{enrich.zh_case_en(c)}"),
]
miss = []
for old, new in REPL:
    if old in t:
        t = t.replace(old, new, 1)
    else:
        miss.append(old[:60])
open(b, 'w', encoding='utf-8').write(t)
print("patched", len(REPL) - len(miss), "missed:", miss)
