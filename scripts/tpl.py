# -*- coding: utf-8 -*-
"""台达式企业模板：深蓝主色 + 大图解决方案块 + 卡片网格 + 大下拉导航（中文 / 英文）"""

CSS = r"""
:root{--b:#0057a6;--b2:#00417e;--navy:#0a2d5e;--deep:#062044;--acc:#00a651;--cyan:#00a3e0;--ink:#1f2937;--mut:#5b6675;--line:#e3e8ef;--bg:#f4f7fb}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font:15px/1.8 "Microsoft YaHei","PingFang SC","Noto Sans CJK SC",Arial,sans-serif;color:var(--ink);background:#fff}
a{color:inherit;text-decoration:none}img{max-width:100%;height:auto;display:block}
.wrap{width:1200px;max-width:100%;margin:0 auto;padding:0 20px}
.topbar{background:var(--navy);color:#b8c8de;font-size:13px}
.topbar .wrap{display:flex;justify-content:space-between;align-items:center;height:36px;gap:10px}
.topbar a{color:#cfdcee;margin-left:16px}.topbar a:hover{color:#fff}
.topbar .tel{color:#fff;font-weight:700;margin:0}.topbar .tel b{color:#5fd0ff}
.lang a.on{color:#fff;font-weight:700;border-bottom:2px solid #5fd0ff;padding-bottom:2px}
header.hd{position:sticky;top:0;z-index:60;background:#fff;box-shadow:0 1px 0 #e6ebf1,0 4px 18px rgba(9,40,90,.07)}
.hd .wrap{display:flex;align-items:center;height:82px;gap:10px}
.logo{flex:none}.logo img{height:46px;width:auto}
.nav{margin-left:auto;display:flex;height:100%}
.nav .item{position:relative;display:flex}
.nav .item>a{display:flex;align-items:center;padding:0 19px;font-size:16px;color:#1d2b3f;position:relative}
.nav .item>a:after{content:"";position:absolute;left:19px;right:19px;bottom:0;height:3px;background:var(--b);transform:scaleX(0);transition:.2s}
.nav .item:hover>a{color:var(--b)}.nav .item:hover>a:after,.nav .item.on>a:after{transform:scaleX(1)}
.nav .item.on>a{color:var(--b);font-weight:700}
.nav .sub{display:none;position:absolute;left:0;top:82px;min-width:250px;background:#fff;border-top:3px solid var(--b);box-shadow:0 14px 34px rgba(9,40,90,.16);z-index:40;padding:8px 0}
.nav .item:hover .sub{display:block}
.nav .sub.wide{display:none;grid-template-columns:repeat(2,minmax(230px,1fr));min-width:520px;padding:14px 8px}
.nav .item:hover .sub.wide{display:grid}
.nav .sub a{display:block;padding:10px 20px;font-size:14.5px;color:#354559;border-bottom:1px solid #f3f5f8;white-space:nowrap}
.nav .sub.wide a{border-bottom:1px solid #f3f5f8}
.nav .sub a:last-child{border-bottom:0}
.nav .sub a:hover{background:#eef5fc;color:var(--b)}
.menu-btn{display:none;margin-left:auto;width:44px;height:38px;font-size:22px;background:none;border:1px solid var(--line);color:var(--b);border-radius:4px}
.btn{display:inline-block;padding:11px 24px;border-radius:30px;background:var(--b);color:#fff;font-weight:700;border:0;cursor:pointer;font-size:15px;text-align:center;transition:.2s}
.btn:hover{background:var(--b2)}
.btn.o{background:var(--acc)}.btn.o:hover{background:#008a43}
.btn.gh{background:transparent;color:#fff;border:1px solid rgba(255,255,255,.8)}.btn.gh:hover{background:rgba(255,255,255,.15)}
.btn.lt{background:#fff;color:var(--b)}.btn.lt:hover{background:#e9f2fb}
.hd .btn{margin-left:16px;padding:9px 20px;flex:none}
/* 首页轮播 */
.hero{position:relative;height:540px;overflow:hidden;background:var(--deep)}
.hero .slide{position:absolute;inset:0;opacity:0;transition:opacity .9s;background:center/cover no-repeat}
.hero .slide.on{opacity:1}
.hero .mask{position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,32,68,.9) 0%,rgba(9,45,94,.72) 48%,rgba(10,45,94,.18) 100%)}
.hero .txt{position:relative;z-index:2;color:#fff;padding:118px 0 0}
.hero .txt small{display:inline-block;font-size:13px;letter-spacing:3px;color:#7fd6ff;border-left:3px solid var(--cyan);padding-left:10px;margin-bottom:14px}
.hero .txt h1{margin:0 0 14px;font-size:46px;line-height:1.25;font-weight:700;max-width:760px}
.hero .txt p{margin:0 0 28px;font-size:17px;color:#d3e2f5;max-width:680px}
.hero .dots{position:absolute;left:50%;bottom:24px;transform:translateX(-50%);z-index:3;display:flex;gap:25px}
.hero .dots i{width:26px;height:4px;background:rgba(255,255,255,.4);cursor:pointer;display:block;position:relative}
.hero .dots i.on{background:#5fd0ff}
/* 快捷入口条 */
.quick{position:relative;z-index:5;margin-top:-58px}
.quick .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:0;background:#fff;box-shadow:0 10px 30px rgba(9,40,90,.12);border-radius:6px;overflow:hidden}
.quick a{padding:24px 26px;border-right:1px solid #edf1f6;display:flex;flex-direction:column;gap:4px;transition:.2s}
.quick a:last-child{border-right:0}
.quick a:hover{background:var(--b);color:#fff}
.quick a b{font-size:17px}.quick a span{font-size:13px;color:var(--mut)}.quick a:hover span{color:#d5e6f8}
/* 内页 banner */
.banner{position:relative;background:var(--deep) center/cover no-repeat;color:#fff;padding:62px 0 56px;overflow:hidden}
.banner:before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,32,68,.93) 0%,rgba(9,45,94,.8) 55%,rgba(0,87,166,.45) 100%)}
.banner .wrap{position:relative;z-index:2}
.banner .crumb{font-size:13px;color:#93b6df;margin-bottom:12px}
.banner .crumb a{color:#93b6df}.banner .crumb a:hover{color:#fff}
.banner h1{margin:0 0 10px;font-size:34px;line-height:1.35;font-weight:700}
.banner p{margin:0;color:#c6d8ef;max-width:820px}
/* 区块 */
.sec{padding:66px 0}.sec.alt{background:var(--bg)}
.sh{margin-bottom:34px}
.sh.center{text-align:center}
.sh small{display:block;font-size:13px;color:var(--cyan);font-weight:700;letter-spacing:2.5px;text-transform:uppercase;margin-bottom:6px}
.sh h2{margin:0;font-size:29px;color:#10233e;line-height:1.3;font-weight:700}
.sh h2 span{color:var(--b)}
.sh p{margin:10px 0 0;color:var(--mut);max-width:760px}
.sh.center p{margin-left:auto;margin-right:auto}
.grid{display:grid;gap:22px}.g4{grid-template-columns:repeat(4,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g2{grid-template-columns:repeat(2,1fr)}
.card{border:1px solid #e6ebf1;border-radius:6px;background:#fff;overflow:hidden;display:flex;flex-direction:column;transition:.22s}
.card:hover{box-shadow:0 12px 28px rgba(0,64,130,.14);border-color:#bcd4ec;transform:translateY(-3px)}
.card .ph{background:#f7f9fc;aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;overflow:hidden}
.card .ph img{width:100%;height:100%;object-fit:cover;transition:.35s}
.card:hover .ph img{transform:scale(1.04)}
.card .bd{padding:18px 18px 20px;flex:1;display:flex;flex-direction:column;border-top:1px solid #eef2f7}
.card h3{margin:0 0 8px;font-size:17px;color:#13243c;line-height:1.45}
.card:hover h3{color:var(--b)}
.card p{margin:0 0 12px;color:var(--mut);font-size:13.5px;flex:1}
.card .go{color:var(--b);font-weight:700;font-size:13.5px}
.card .k{font-size:12px;color:#8a98a8;margin-bottom:6px}
/* 解决方案大块 */
.sol{display:grid;grid-template-columns:1.05fr 1fr;gap:0;border:1px solid #e6ebf1;border-radius:6px;overflow:hidden;margin-bottom:22px;background:#fff}
.sol:nth-child(even) .sol-img{order:2}
.sol .sol-img{position:relative;min-height:270px;background:#dbe6f3}
.sol .sol-img img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.sol .sol-bd{padding:34px 38px}
.sol .sol-bd small{color:var(--cyan);font-weight:700;letter-spacing:2px;font-size:12.5px}
.sol h3{margin:8px 0 10px;font-size:23px;color:#10233e}
.sol p{margin:0 0 16px;color:#485668}
.sol .ul li{padding:6px 0 6px 22px}
.more-line{text-align:center;margin-top:14px}.more-line a{color:var(--b);font-weight:700}
/* 场景瓦片 */
.scene{position:relative;border-radius:6px;overflow:hidden;aspect-ratio:16/10;background:var(--navy)}
.scene img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.86;transition:.4s}
.scene:hover img{transform:scale(1.05);opacity:.76}
.scene span{position:absolute;left:0;right:0;bottom:0;padding:30px 18px 14px;color:#fff;font-weight:700;font-size:16px;background:linear-gradient(transparent,rgba(5,24,52,.88));z-index:2}
.scene em{position:absolute;top:12px;left:12px;z-index:2;font-style:normal;font-size:12px;color:#fff;background:rgba(0,87,166,.86);padding:3px 10px;border-radius:20px}
/* 数据带 */
.stats{background:linear-gradient(100deg,#062044,#00417e);color:#fff}
.stats .wrap{display:grid;grid-template-columns:repeat(4,1fr);gap:20px;padding-top:44px;padding-bottom:44px}
.stats div{text-align:center}
.stats b{display:block;font-size:34px;color:#5fd0ff;line-height:1.25}
.stats span{font-size:14px;color:#b9cde6}
/* 正文 */
.prose p{margin:0 0 16px;font-size:15.5px;color:#3c4a5c;line-height:1.95}
.prose h2{font-size:22px;color:#0e2a50;margin:34px 0 12px;padding-left:12px;border-left:4px solid var(--b);line-height:1.4}
.prose h3{font-size:18px;color:#123f73;margin:24px 0 8px}
.lead{font-size:16.5px;color:#2b3d52;background:#f2f7fc;border-left:4px solid var(--b);padding:18px 22px;margin:0 0 24px;border-radius:0 4px 4px 0}
.two{display:grid;grid-template-columns:1fr 1fr;gap:34px;align-items:start}
.pt{width:100%;border-collapse:collapse;font-size:14px;margin:10px 0 18px;background:#fff}
.pt th,.pt td{border:1px solid #dde5ee;padding:10px 13px;text-align:left;vertical-align:top}
.pt th{background:#eef4fb;color:#0d3a70;font-weight:700;width:26%}
.pt tr:nth-child(even) td{background:#f9fbfd}
table.tb{width:100%;border-collapse:collapse;font-size:14px;margin:10px 0 22px}
table.tb th{background:var(--navy);color:#fff;padding:10px 12px;text-align:left;font-weight:400}
table.tb td{padding:10px 12px;border-bottom:1px solid #e7edf4}
table.tb tr:nth-child(even) td{background:#f8fafd}
.tbl-wrap{overflow-x:auto}
.note{font-size:13px;color:#7b8794;margin:0 0 16px}
.hl{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin:18px 0 22px}
.hl div{background:#f2f7fc;border-top:3px solid var(--b);padding:14px 16px;font-size:14px;color:#33465c;border-radius:0 0 4px 4px}
.hl div b{display:block;color:#0d3a70;margin-bottom:4px}
.ul{list-style:none;padding:0;margin:0 0 18px}
.ul li{padding:9px 0 9px 24px;position:relative;border-bottom:1px dashed #e1e8f0;color:#3c4a5c}
.ul li:before{content:"";position:absolute;left:2px;top:20px;width:7px;height:7px;background:var(--b);transform:rotate(45deg)}
.steps{counter-reset:s;list-style:none;padding:0;margin:0 0 20px}
.steps li{counter-increment:s;position:relative;padding:12px 0 12px 54px;border-bottom:1px dashed #e1e8f0;color:#3c4a5c}
.steps li:before{content:counter(s);position:absolute;left:0;top:10px;width:32px;height:32px;border-radius:50%;background:var(--b);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center;font-size:14px}
details.fq{border:1px solid #e2e9f1;margin-bottom:10px;background:#fff;border-radius:4px}
details.fq summary{cursor:pointer;padding:15px 44px 15px 18px;font-weight:700;color:#16273d;list-style:none;position:relative}
details.fq summary:after{content:"+";position:absolute;right:16px;top:11px;color:var(--b);font-size:21px}
details.fq[open] summary{color:var(--b);border-bottom:1px solid #eef2f7}
details.fq[open] summary:after{content:"–"}
details.fq .a{padding:14px 18px;color:#46566a}
.fq-list{max-width:960px}
/* 产品详情 */
.pd{display:grid;grid-template-columns:1.05fr 1fr;gap:40px;align-items:start}
.gal .main{border:1px solid #e3e9f1;border-radius:6px;overflow:hidden;background:#fff}
.gal .main img{width:100%;aspect-ratio:4/3;object-fit:contain;background:#fff}
.gal .thumbs{display:flex;gap:10px;margin-top:10px}
.gal .thumbs img{width:96px;height:74px;object-fit:cover;border:1px solid #e3e9f1;border-radius:4px;cursor:pointer;background:#f7f9fc}
.gal .thumbs img:hover{border-color:var(--b)}
.pinfo h2{margin:0 0 8px;font-size:28px;color:#10233e;line-height:1.35}
.pinfo .tag{color:var(--mut);margin:0 0 14px}
.kv{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin:16px 0 18px}
.kv div{background:#f3f8fd;border-left:3px solid var(--b);padding:10px 14px}
.kv b{display:block;color:#0d3a70;font-size:12.5px;font-weight:700}.kv span{font-size:14px;color:#23374e}
.btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:16px}
/* 侧栏 */
.side{display:grid;grid-template-columns:270px 1fr;gap:36px;align-items:start}
.side .box{border:1px solid #e3e9f1;border-radius:6px;overflow:hidden;margin-bottom:18px}
.side .box h3{margin:0;padding:14px 18px;background:var(--navy);color:#fff;font-size:16px}
.side .box a{display:block;padding:11px 18px;border-bottom:1px solid #eff3f8;font-size:14.5px;color:#33465c}
.side .box a:hover,.side .box a.on{background:#eef5fc;color:var(--b);font-weight:700}
.side .box .tel{padding:16px 18px;background:#f2f7fc;font-size:13px;color:#5b6675}
.side .box .tel b{display:block;color:var(--b);font-size:21px}
.crumb2{font-size:13px;color:#7b8794;margin:0 0 16px}
.pager{display:flex;gap:8px;flex-wrap:wrap;margin-top:24px}
.pager a{padding:7px 14px;border:1px solid #d8e1ec;color:#40526a;border-radius:4px}
.pager a.on{background:var(--b);color:#fff;border-color:var(--b)}
/* 资讯 */
.news-item{display:flex;gap:18px;padding:18px 0;border-bottom:1px dashed #dde5ee}
.news-item .dt{flex:none;width:74px;text-align:center;background:#f2f7fc;border-top:3px solid var(--b);padding:8px 0;height:fit-content}
.news-item .dt b{display:block;font-size:24px;color:var(--b);line-height:1.2}.news-item .dt span{font-size:12px;color:var(--mut)}
.news-item h3{margin:0 0 6px;font-size:17.5px}.news-item h3 a:hover{color:var(--b)}
.news-item p{margin:0;color:var(--mut);font-size:14px}
.meta{color:#8b98a8;font-size:13px;margin-bottom:20px;padding-bottom:14px;border-bottom:1px solid #e7edf4}
.tags{display:flex;gap:8px;flex-wrap:wrap;margin:0 0 20px}
.tags a,.tags span{background:#eef5fc;border:1px solid #d3e2f2;color:#14508f;padding:4px 12px;font-size:12.5px;border-radius:20px}
/* 表单 */
.cta{background:linear-gradient(100deg,#062044,#0057a6);color:#fff;padding:40px 44px;border-radius:8px;display:flex;justify-content:space-between;align-items:center;gap:22px;flex-wrap:wrap}
.cta h3{margin:0 0 6px;font-size:24px}.cta p{margin:0;color:#c9dcf2}
.band{background:linear-gradient(100deg,#00417e,#0072ce);color:#fff;padding:46px 0}
.band .wrap{display:flex;justify-content:space-between;align-items:center;gap:20px;flex-wrap:wrap}
.band h3{margin:0 0 6px;font-size:25px}.band p{margin:0;color:#cfe1f5}
form.iq{display:grid;grid-template-columns:1fr 1fr;gap:14px;background:#fff;border:1px solid #e3e9f1;padding:26px;border-radius:8px}
form.iq .full{grid-column:1/-1}
form.iq label{font-size:13px;color:#43556b;display:block;margin-bottom:5px}
form.iq input,form.iq select,form.iq textarea{width:100%;border:1px solid #cfd9e5;border-radius:4px;padding:10px 12px;font:inherit;background:#fbfcfe}
form.iq textarea{min-height:96px}
form.iq .msg{grid-column:1/-1;font-size:14px;color:#12803f;min-height:20px}
/* footer */
footer.ft{background:#0a1f3a;color:#9fb2c9;font-size:13.5px}
.ft .cols{display:grid;grid-template-columns:1.5fr 1fr 1fr 1.15fr;gap:30px;padding:48px 0 30px}
.ft h4{color:#fff;margin:0 0 14px;font-size:15px;padding-left:10px;border-left:3px solid var(--cyan);line-height:1.2}
.ft a{color:#9fb2c9}.ft a:hover{color:#fff}
.ft .qr{width:104px;background:#fff;padding:4px;border-radius:4px}
.ft .idx{display:flex;flex-wrap:wrap;gap:6px 16px;padding:16px 0;border-top:1px solid #1c3757;color:#7f93ab}
.ft .partners{display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px;padding:14px 0;border-top:1px solid #1c3757;color:#7f93ab;font-size:12.5px}
.ft .partners b{color:#b7c7da}
.ft .partners img{display:inline-block;height:42px;width:auto;vertical-align:middle;border-radius:3px}
.ft .idx b{color:#b7c7da}
.ft .bot{border-top:1px solid #1c3757;padding:14px 0 22px;color:#7f93ab;font-size:12.5px}
/* 漂浮客服 */
.kf{position:fixed;right:16px;bottom:24px;z-index:80;display:flex;flex-direction:column;gap:8px;align-items:flex-end}
.kf button,.kf a.k{width:52px;height:52px;border-radius:50%;background:var(--b);color:#fff;border:0;cursor:pointer;display:flex;align-items:center;justify-content:center;font-size:13px;font-weight:700;box-shadow:0 6px 16px rgba(0,64,130,.35);line-height:1.15;text-align:center;padding:0}
.kf a.k.acc{background:var(--acc)}.kf a.k.tel{background:#e8820c}
.kf .panel{display:none;background:#fff;border:1px solid #e3e9f1;padding:14px;box-shadow:0 10px 28px rgba(0,0,0,.16);width:216px;text-align:center;border-radius:6px}
.kf .panel.on{display:block}
.kf .panel b{color:var(--b)}.kf .panel img{width:160px;margin:8px auto}
.tool{display:grid;grid-template-columns:1fr 1fr;gap:16px;background:#fff;border:1px solid #e3e9f1;padding:22px;border-radius:8px}
.tool label{font-size:13px;color:#43556b;display:block;margin-bottom:4px}
.tool input,.tool select{width:100%;padding:9px 10px;border:1px solid #cfd9e5;border-radius:4px;font:inherit}
.tool .out{grid-column:1/-1;background:#eef5fc;border-left:4px solid var(--b);padding:14px 18px;font-size:15px;color:#0d3a70}
.tool .out b{font-size:22px;color:var(--b)}
@media(max-width:1200px){.wrap{width:100%}.hd .wrap{gap:6px}.nav .item>a{padding:0 13px;font-size:15px}}
@media(max-width:1020px){.g4{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(2,1fr)}.two,.pd,.side,.sol{grid-template-columns:1fr}
.sol:nth-child(even) .sol-img{order:0}.ft .cols{grid-template-columns:1fr 1fr}.hl{grid-template-columns:1fr}
.quick .wrap{grid-template-columns:repeat(2,1fr)}
.hd .wrap{height:66px}.logo img{height:36px}.menu-btn{display:block}
.nav{display:none;position:absolute;top:66px;left:0;right:0;background:#fff;border-top:1px solid #e6ebf1;box-shadow:0 12px 20px rgba(0,0,0,.1);flex-direction:column;padding:6px 0;max-height:78vh;overflow:auto}
.nav.on{display:flex}.nav .item{display:block}
.nav .item>a{padding:13px 20px;border-bottom:1px solid #f1f4f8;font-size:16px}
.nav .sub,.nav .sub.wide{position:static;display:block!important;border-top:0;box-shadow:none;min-width:0;padding:0 0 0 22px;grid-template-columns:1fr}
.nav .sub a{padding:9px 14px;font-size:14px;color:#5b6675;white-space:normal}
.hd .btn{display:none}
.hero{height:470px}.hero .txt{padding-top:86px}.hero .txt h1{font-size:32px}.banner h1{font-size:26px}
.stats .wrap{grid-template-columns:repeat(2,1fr)}}
@media(max-width:640px){.g4,.g3,.g2,.quick .wrap,.hl,.kv,.tool,form.iq{grid-template-columns:1fr}
.ft .cols{grid-template-columns:1fr}.topbar .wrap{display:block;height:auto;padding:6px 20px}.topbar .tel{display:inline-block;margin-right:10px}.topbar .lang{float:right}
.hero{height:430px}.hero .txt h1{font-size:26px}.hero .txt p{font-size:15px}
.banner{padding:42px 0 38px}.sec{padding:44px 0}.sh h2{font-size:23px}.cta{padding:28px 24px}.band h3{font-size:21px}}
"""

JS = r"""
document.addEventListener('click',function(e){
 var t=e.target.closest('[data-nav]');if(t){var n=document.getElementById('nav');if(n)n.classList.toggle('on');}
 var sw=e.target.closest('[data-lang]');if(sw){document.cookie='lang='+sw.dataset.lang+';path=/;max-age=31536000';}
 var pv=e.target.closest('[data-panel]');if(pv){document.getElementById('kfpanel').classList.toggle('on');}
 var up=e.target.closest('[data-top]');if(up){window.scrollTo({top:0,behavior:'smooth'});}
 var th=e.target.closest('.thumbs img');if(th){var m=document.getElementById('mainimg');if(m)m.src=th.dataset.big||th.src;document.querySelectorAll('.thumbs img').forEach(function(i){i.style.borderColor='#e3e9f1'});th.style.borderColor='#0057a6';}
 var dt=e.target.closest('[data-slide]');if(dt&&window._show){window._show(+dt.dataset.slide);}
});
(function(){
 var sEls=document.querySelectorAll('.hero .slide'),sDots=document.querySelectorAll('.hero .dots i');
 if(!sEls.length)return;var idx=0;
 function bg(s){if(s&&s.dataset.bg){s.style.backgroundImage="url('"+s.dataset.bg+"')";delete s.dataset.bg;}}
 function show(i){idx=i%sEls.length;sEls.forEach(function(s,k){if(k===idx)bg(s);s.classList.toggle('on',k===idx)});sDots.forEach(function(d,k){d.classList.toggle('on',k===idx)});}
 window._show=show;show(0);setTimeout(function(){for(var k=1;k<sEls.length;k++)bg(sEls[k]);},1200);
 setInterval(function(){show(idx+1)},5500);
})();
document.querySelectorAll('form.js-iq').forEach(function(f){
 f.addEventListener('submit',function(ev){
  ev.preventDefault();var m=f.querySelector('.msg');m.style.color='#1a5fb4';m.textContent='正在提交…';
  var sp=f.querySelector('[name=source_page]');if(sp)sp.value=location.href;
  fetch('https://formsubmit.co/ajax/15820090586@163.com',{method:'POST',headers:{'Accept':'application/json'},body:new FormData(f)})
   .then(function(r){return r.json()}).then(function(r){if(r&&(r.success==='true'||r.success===true)){m.style.color='#12803f';m.textContent='提交成功，我们会在 1 个工作日内与您联系。';f.reset();}else{m.style.color='#b42318';m.textContent='提交失败，请直接致电 15820090586 或发邮件 15820090586@163.com。';}})
   .catch(function(){m.style.color='#b42318';m.textContent='在线提交失败，请直接致电 15820090586 或发邮件 15820090586@163.com。';});
 });
});
(function(){
 var el=document.getElementById('capcalc');if(!el)return;
 var f=document.getElementById('ccf');
 function calc(){
  var kw=parseFloat(f.kw.value)||0, cos=parseFloat(f.cos.value)||0.8, load=parseFloat(f.load.value)||0.85;
  var kva=kw/cos/load; var rec=[125,160,200,250,315,400,500,630,800,1000,1250,1600,2000];
  var pick=rec.find(function(x){return x>=kva})||'多机并联';
  document.getElementById('ccout').innerHTML='估算视在功率约 <b>'+kva.toFixed(0)+' kVA</b>，建议选 <b>'+pick+(pick==='多机并联'?'':' kVA')+'</b> 岸电电源（未计同时率与启动冲击时需另行校核）';
 }
 f.addEventListener('submit',function(e){e.preventDefault();calc();});
 f.addEventListener('change',calc);calc();
})();
"""

NAV_ZH = [
 ("首页", "", []),
 ("产品中心", "products/", [("低压岸电变频电源", "products/low-voltage-shore-power/"), ("高压岸电变频电源", "products/high-voltage-shore-power/"),
                          ("移动式/集装箱式岸电电源", "products/mobile-shore-power/"), ("400Hz 船用中频电源", "products/400hz-marine-power/"),
                          ("岸电变频柜", "products/shore-power-cabinet/"), ("岸电隔离变压器", "products/isolation-transformer/"),
                          ("岸电插座箱", "products/shore-socket-box/"), ("岸电连接与切换装置", "products/seamless-transfer/")]),
 ("解决方案", "solutions/", [("50Hz转60Hz岸电方案", "solutions/50hz-to-60hz/"), ("60Hz转50Hz岸电方案", "solutions/60hz-to-50hz/"),
                          ("高压岸电改造方案", "solutions/hv-shore-power/"), ("低压岸电改造方案", "solutions/lv-shore-power/"),
                          ("老旧码头岸电改造", "solutions/retrofit/"), ("船岸无缝切换方案", "solutions/seamless-transfer/")]),
 ("应用场景", "applications/", [("邮轮母港", "applications/cruise-terminal/"), ("集装箱码头", "applications/container-terminal/"),
                            ("散货码头", "applications/bulk-terminal/"), ("修船厂", "applications/shipyard/"),
                            ("干船坞", "applications/dry-dock/"), ("军港", "applications/naval-port/")]),
 ("服务支持", "service/", [("工程案例", "cases/"), ("资料下载", "resources/"), ("选型计算", "resources/capacity-calculator/"),
                         ("常见问题", "resources/faq/"), ("样册下载", "downloads/")]),
 ("新闻资讯", "news/", []),
 ("关于我们", "about/", []),
 ("联系我们", "contact/", []),
]
NAV_EN = [
 ("Home", "", []),
 ("Products", "products/", [("LV Shore Power", "products/low-voltage-shore-power/"), ("HV Shore Power", "products/high-voltage-shore-power/"),
                          ("Mobile / Container", "products/mobile-shore-power/"), ("400Hz Power", "products/400hz-marine-power/")]),
 ("Solutions", "solutions/", []),
 ("Applications", "applications/", []),
 ("Service", "service/", []),
 ("News", "news/", []),
 ("About", "about/", []),
 ("Contact", "contact/", []),
]


def _on(cur, u):
    c = cur.split("/")[0] if cur else ""
    return " on" if (u.strip("/").split("/")[0] if u else "") == c and (u != "" or c == "") else ""


def header(lang, cur, C):
    if lang == "zh":
        base, root, home = NAV_ZH, "/", "/"
        top_left = f'<a class="tel" href="tel:{C["phone"]}">岸电选型热线：<b>{C["phone"]}</b>（微信同号）</a>'
        top_right = f'<a href="/downloads/">样册下载</a><a href="/resources/">技术资料</a><span class="lang"><a class="on" href="javascript:;" data-lang="zh">中文</a><a href="/en/" data-lang="en">EN</a></span>'
        logo = f'<a class="logo" href="/"><img src="/img/logo.png" alt="山东科嘉电气有限公司 科嘉电气 KEJIA" width="200" height="46"></a>'
        cta = '<a class="btn" href="/contact/">获取选型方案</a>'
    else:
        base, root, home = NAV_EN, "/en/", "/en/"
        top_left = f'<a class="tel" href="tel:{C["phone_en"]}">Shore Power Hotline: <b>{C["phone_en"]}</b></a>'
        top_right = f'<a href="/en/downloads/">Catalog</a><span class="lang"><a href="/" data-lang="zh">中文</a><a class="on" href="javascript:;" data-lang="en">EN</a></span>'
        logo = f'<a class="logo" href="/en/"><img src="/img/logo.png" alt="Shandong Kejia Electric Co., Ltd." width="200" height="46"></a>'
        cta = '<a class="btn" href="/en/contact/">Get a Quote</a>'
    items = []
    for name, url, subs in base:
        if lang == "zh" and url == "news/":
            subs = [("公司动态", "news/gs/"), ("行业资讯", "news/hy/"), ("技术问答", "news/faq/"), ("项目动态", "news/case/")]
        hsub = ""
        if subs:
            wide = " wide" if len(subs) > 4 else ""
            hsub = f'<div class="sub{wide}">' + "".join(f'<a href="{root}{u}">{n}</a>' for n, u in subs) + "</div>"
        items.append(f'<div class="item{_on(cur, url)}"><a href="{root}{url}">{name}</a>{hsub}</div>')
    return f'''<div class="topbar"><div class="wrap"><div>{top_left}</div><div>{top_right}</div></div></div>
<header class="hd"><div class="wrap">{logo}<button class="menu-btn" data-nav aria-label="menu">☰</button><nav class="nav" id="nav">{''.join(items)}</nav>{cta}</div></header>'''


def float_kf(lang, C):
    if lang == "zh":
        return f'''<div class="kf">
<div class="panel" id="kfpanel"><b>微信咨询</b><img src="/img/qr-wechat.png" alt="科嘉电气微信二维码" width="160" height="160"><div>电话 {C["phone"]}</div><div>微信 {C["wechat"]}</div></div>
<button data-panel title="微信咨询">微信</button><a class="k tel" href="tel:{C["phone"]}" title="拨打热线">电话</a><a class="k" href="/downloads/" title="样册下载">样册</a><a class="k" href="/contact/" title="在线询盘">询盘</a><button data-top title="回到顶部">顶部</button></div>'''
    return f'''<div class="kf">
<div class="panel" id="kfpanel"><b>WeChat</b><img src="/img/qr-wechat.png" alt="WeChat QR code" width="160" height="160"><div>Tel {C["phone_en"]}</div><div>WhatsApp {C["whatsapp"]}</div></div>
<button data-panel title="WeChat">WeChat</button><a class="k tel" href="tel:{C["phone_en"]}" title="Call">Call</a><a class="k" href="/en/downloads/" title="Catalog">PDF</a><a class="k" href="/en/contact/" title="Inquiry">RFQ</a><button data-top title="Top">Top</button></div>'''


def footer(lang, C):
    if lang == "zh":
        cols = f'''<div><h4>{C["name"]}</h4><p>地址：{C["addr"]}</p><p>电话：{C["phone"]}（微信同号）</p><p>邮箱：{C["email"]}</p><p>WhatsApp：{C["whatsapp"]}</p></div>
<div><h4>产品中心</h4><div><a href="/products/low-voltage-shore-power/">低压岸电变频电源</a></div><div><a href="/products/high-voltage-shore-power/">高压岸电变频电源</a></div><div><a href="/products/mobile-shore-power/">移动式/集装箱式岸电</a></div><div><a href="/products/400hz-marine-power/">400Hz 船用中频电源</a></div><div><a href="/products/">全部产品</a></div></div>
<div><h4>快速链接</h4><div><a href="/solutions/">解决方案</a></div><div><a href="/applications/">应用场景</a></div><div><a href="/cases/">工程案例</a></div><div><a href="/resources/">技术资料</a></div><div><a href="/downloads/">样册下载</a></div><div><a href="/news/">新闻资讯</a></div><div><a href="/about/">关于我们</a></div><div><a href="/contact/">联系我们</a></div></div>
<div><h4>微信咨询</h4><img class="qr" src="/img/qr-wechat.png" alt="科嘉电气微信二维码" width="104" height="104"><p>扫码加微信，获取选型建议与报价</p><p><a href="/assets/brochure.pdf">岸电产品样册下载（PDF）</a></p></div>'''
        idx = '<a href="/sitemap/">网站地图</a><a href="/sitemap.xml">sitemap.xml</a><a href="/llms.txt">llms.txt</a><a href="/ai.txt">ai.txt</a><a href="/geo.json">geo.json</a><a href="/robots.txt">robots.txt</a><a href="/indexnow.txt">IndexNow</a>'
        partners = f'<b>友情链接：</b><a href="https://submitpr.org/" target="_blank" rel="noopener">SubmitPR 免费新闻稿发布</a><a href="https://dododirectory.com/" target="_blank" rel="noopener">DodoDirectory 网址目录</a><a href="/links/">全部合作伙伴</a><a href="https://dododirectory.com" target="_blank" rel="noopener"><img src="https://dododirectory.com/badge-light.png" alt="Featured on DodoDirectory" width="200" height="54" /></a>'
        bot = f'© 2026 {C["name"]}　版权所有　地址：{C["addr"]}　电话：{C["phone"]}　邮箱：{C["email"]}'
    else:
        cols = f'''<div><h4>{C["name_en"]}</h4><p>{C["addr_en"]}</p><p>Tel: {C["phone_en"]}　WhatsApp: {C["whatsapp"]}</p><p>Email: {C["email"]}</p></div>
<div><h4>Products</h4><div><a href="/en/products/low-voltage-shore-power/">LV Shore Power</a></div><div><a href="/en/products/high-voltage-shore-power/">HV Shore Power</a></div><div><a href="/en/products/mobile-shore-power/">Mobile / Container</a></div><div><a href="/en/products/400hz-marine-power/">400Hz Power</a></div><div><a href="/en/products/">All Products</a></div></div>
<div><h4>Quick Links</h4><div><a href="/en/solutions/">Solutions</a></div><div><a href="/en/applications/">Applications</a></div><div><a href="/en/service/">Service</a></div><div><a href="/en/news/">News</a></div><div><a href="/en/about/">About</a></div><div><a href="/en/contact/">Contact</a></div></div>
<div><h4>Contact</h4><img class="qr" src="/img/qr-wechat.png" alt="WeChat QR" width="104" height="104"><p>Scan WeChat for selection advice</p><p><a href="/assets/brochure.pdf">Shore Power Catalog (PDF)</a></p></div>'''
        idx = '<a href="/sitemap/">Sitemap</a><a href="/sitemap.xml">sitemap.xml</a><a href="/llms.txt">llms.txt</a><a href="/ai.txt">ai.txt</a><a href="/geo.json">geo.json</a>'
        partners = f'<b>Partner links:</b><a href="https://submitpr.org/" target="_blank" rel="noopener">SubmitPR — Free Press Release Distribution</a><a href="https://dododirectory.com/" target="_blank" rel="noopener">DodoDirectory — Website Directory</a><a href="/en/links/">All partners</a><a href="https://dododirectory.com" target="_blank" rel="noopener"><img src="https://dododirectory.com/badge-light.png" alt="Featured on DodoDirectory" width="200" height="54" /></a>'
        bot = f'© 2026 {C["name_en"]}　Tel: {C["phone_en"]}　Email: {C["email"]}'
    return f'''<footer class="ft"><div class="wrap"><div class="cols">{cols}</div><div class="partners">{partners}</div><div class="idx"><b>{'数据索引：' if lang == 'zh' else 'Data index: '}</b>{idx}</div><div class="bot">{bot}</div></div></footer>''' + float_kf(lang, C)