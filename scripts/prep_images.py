# -*- coding: utf-8 -*-
"""素材图处理：去他牌标识后的图为源，统一转 WebP、限制尺寸、白底产品图右下角加科嘉品牌水印"""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "img/src"; OUT = ROOT / "img"
OUT.mkdir(exist_ok=True)

MAP = {
 "hero-1":"image22.jpeg","hero-2":"image21.jpeg","hero-3":"image43.jpeg","hero-4":"image4.jpeg",
 "p-asl-1":"image4.jpeg","p-asl-2":"image3.jpeg","p-asl-3":"image7.jpeg","p-asl-4":"image20.jpeg",
 "p-ash-1":"image11.jpeg","p-ash-2":"image12.jpeg","p-ash-3":"image32.jpeg",
 "p-asm-1":"image21.jpeg","p-asm-2":"image22.jpeg","p-asm-3":"image69.jpeg","p-asm-4":"image72.jpeg",
 "p-asf-1":"image36.png","p-asf-2":"image37.jpeg","p-asf-3":"image35.jpeg",
 "part-cabinet":"image5.jpeg","part-cabinet2":"image6.jpeg","part-transformer":"image77.jpeg",
 "part-socket":"image23.jpeg","part-plug":"image24.jpeg","part-cable":"image25.jpeg",
 "part-sync":"image26.jpeg","part-meter":"image27.jpeg","part-monitor":"image28.jpeg",
 "part-filter":"image33.jpeg","part-anticor":"image34.jpeg","part-dist":"image10.jpeg",
 "scene-cruise-terminal":"image72.jpeg","scene-container-terminal":"image21.jpeg","scene-bulk-terminal":"image70.jpeg",
 "scene-ro-ro-terminal":"image22.jpeg","scene-ferry-terminal":"image67.jpeg","scene-shipyard":"image54.jpeg",
 "scene-dry-dock":"image55.jpeg","scene-shipyard-mooring":"image58.jpeg","scene-naval-port":"image57.jpeg",
 "scene-offshore":"image69.jpeg","scene-lng-terminal":"image68.jpeg","scene-inland-port":"image66.jpeg",
 "scene-fishing-port":"image61.jpeg","scene-marina":"image62.jpeg","scene-chemical-terminal":"image50.jpeg",
 "scene-reefer-yard":"image52.jpeg",
 "case-1":"image54.jpeg","case-2":"image56.jpeg","case-3":"image57.jpeg","case-4":"image60.jpeg",
 "case-5":"image61.jpeg","case-6":"image65.jpeg","case-7":"image67.jpeg","case-8":"image68.jpeg",
 "case-9":"image70.jpeg","case-10":"image63_clean.png","case-11":"image64_clean.png",
 "ws-1":"image75.jpeg","ws-2":"image76.jpeg","ws-3":"image77.jpeg","ws-4":"image78.jpeg",
 "ws-5":"image12.jpeg","ws-6":"image43.jpeg","ws-7":"image40.png","ws-8":"image45.png",
 "as-1":"image31.jpeg",
}
# 白底产品图（加品牌水印）
WHITE = set(k for k in MAP if k.startswith(("p-","part-")))
logo = Image.open(SRC/"image2.jpeg").convert("RGB")

def brand(im):
    w,h = im.size
    lw = max(70, int(w*0.17)); lh = int(lw*logo.size[1]/logo.size[0])
    lg = logo.resize((lw,lh))
    # 白底叠加（logo 白底，直接贴右下角）
    pad = int(w*0.025)
    im.paste(lg, (w-lw-pad, h-lh-pad))
    return im

for name, fn in MAP.items():
    p = SRC/fn
    if not p.exists():
        for ext in (".png",".jpeg",".jpg"):
            q = SRC/(fn.rsplit(".",1)[0]+ext)
            if q.exists(): p = q; fn = q.name; break
    im = Image.open(p).convert("RGB")
    if name in WHITE:
        # 仅纯白底图叠加品牌
        w0,h0 = im.size
        corner = im.getpixel((w0-3, h0-3))
        if min(corner) > 240:
            im = brand(im)
    if max(im.size) > 1280:
        im.thumbnail((1280,1280))
    im.save(OUT/f"{name}.webp", "WEBP", quality=84, method=6)

# logo / QR 保留 png
Image.open(SRC/"image2.jpeg").save(OUT/"logo.png")
Image.open(SRC/"image1.jpeg").save(OUT/"qr-wechat.png")
print("done", len(list(OUT.glob('*.webp'))))
