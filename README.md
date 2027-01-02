# andian.kjpwr.com 船用岸电变频电源专题站

山东科嘉电气「船用岸电变频电源」中英文静态专题站，GitHub Pages 托管，自动构建、自动发布、自动推送 IndexNow。

## 结构
- `content/products.py` 四大系列（ASL/ASH/ASM/ASF）、30 型号、12 类部件
- `content/scenes.py` 16 场景、16 方案、8 服务、10 案例、10 资讯栏目、12 资料、FAQ、术语
- `content/enrich.py` 中文长文补充与栏目导语
- `scripts/build.py` 生成器（中文根目录 + `/en/` 英文站、分片 sitemap、llms/ai/geo）
- `scripts/en_pages.py` 英文站页面
- `scripts/tpl.py` 版式 CSS/JS/页头页脚/漂浮客服
- `scripts/daily_publish.py` 每日 10 篇不重复技术文章 → `data/news_auto.json`
- `scripts/batch_keywords.py` 按「岸电变频电源」相关关键词批量生成文章（47 篇一批）
- `scripts/push_indexnow.py`、`scripts/seo_audit.py`、`scripts/make_brochure.py`
- `img/` 已处理 WebP 素材（源图在 `img/src/`，不入库）

## 本地运行
```
python3 scripts/build.py        # 生成 dist/
python3 scripts/seo_audit.py    # 质量巡检
python3 scripts/daily_publish.py 10
python3 scripts/batch_keywords.py  # 按岸电变频电源关键词批量补充
python3 scripts/make_brochure.py  # 需 reportlab
```

## 自动发布
- `.github/workflows/build.yml`：push 或手动触发 → 构建 → Pages 部署 → IndexNow 推送
- `.github/workflows/daily.yml`：每天 06:20（北京时间）生成 10 篇并触发构建

## 域名与邮箱
- 自定义域：`andian.kjpwr.com`（`dist/CNAME`）；西部数码解析 `andian` CNAME → `kejiadianqi888.github.io`
- 询盘表单：FormSubmit → `15820090586@163.com`（首次需点激活邮件）

## 相关站点 / Related sites

- 主站 Product & technical site: https://demo.sdkjdq.com/
- 公司双语站 Bilingual site: https://a.kjpwr.com/
- DC/DC 直流变换专题: https://dcdc.kjpwr.com/
- 船用岸电变频电源: https://andian.kjpwr.com/
- 50/60Hz 变频变压专题: https://freq.kjpwr.com/
- 企业官网 Corporate site: https://www.kjpwr.com/
- 选型与对比: https://why.kjpwr.com/
- 功率电源产品: https://power.sdkjdq.com/
- 技术文章站: https://new.sdkjdq.com/ · https://w2.sdkjdq.com/ · https://w3.sdkjdq.com/ · https://w4.sdkjdq.com/
