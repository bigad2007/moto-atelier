import json, os, subprocess, sys
sys.path.insert(0, "/workspace/moto-atelier/tools")
from gallery_fetch import search, sheet, safe_id, CACHE

TERMS = {
 "bmw-s1000rr": "BMW S1000RR",
 "bmw-r1300gs": "BMW R1300GS",
 "bmw-r90s": "BMW R90S",
 "ducati-panigale-v4s": "Ducati Panigale V4",
 "ducati-monster": "Ducati Monster 937",
 "ducati-1199-panigale": "Ducati 1199 Panigale",
 "ducati-916": "Ducati 916",
 "honda-fireblade-sp": "Honda CBR1000RR-R Fireblade",
 "honda-cb1000-hornet": "Honda CB1000 Hornet",
 "honda-gold-wing": "Honda Gold Wing GL1800",
 "honda-monkey": "Honda Monkey 125",
 "honda-cb750-four": "Honda CB750 Four",
 "kawasaki-ninja-h2r": "Kawasaki Ninja H2R",
 "kawasaki-ninja-zx10r": "Kawasaki Ninja ZX-10R",
 "kawasaki-ninja-500": "Kawasaki Ninja 500",
 "kawasaki-z900rs": "Kawasaki Z900RS",
 "kawasaki-ninja-h2-2015": "Kawasaki Ninja H2",
 "kawasaki-gpz900r": "Kawasaki GPZ900R",
 "royal-enfield-gt650": "Royal Enfield Continental GT 650",
 "royal-enfield-himalayan": "Royal Enfield Himalayan 450",
 "suzuki-gsxr1000r": "Suzuki GSX-R1000R",
 "suzuki-hayabusa": "Suzuki Hayabusa",
 "suzuki-katana": "Suzuki GSX1100S Katana",
 "triumph-speed-triple": "Triumph Speed Triple 1200",
 "triumph-bonneville-t120": "Triumph Bonneville T120",
 "yamaha-yzf-r9": "Yamaha YZF-R9",
 "yamaha-mt-09": "Yamaha MT-09",
 "yamaha-xsr900": "Yamaha XSR900",
 "yamaha-yzf-r1-2015": "Yamaha YZF-R1 2015",
 "yamaha-vmax": "Yamaha VMAX 1200",
 "yamaha-yzf-r6": "Yamaha YZF-R6",
}

only = sys.argv[1:] or list(TERMS)
for bid in only:
    bid = safe_id(bid)
    term = TERMS[bid]
    try:
        cands = search(term, 60)[:16]
        json.dump(cands, open(os.path.join(CACHE, f"cand-{bid}.json"), "w"), ensure_ascii=False, indent=1)
        p = sheet(cands, os.path.join(CACHE, f"sheet-{bid}.jpg"))
        print(bid, len(cands), "ok")
    except Exception as e:
        print(bid, "FAIL", e)

# also a sheet of the current single photos
from PIL import Image, ImageDraw, ImageFont
ids = sorted(TERMS)
tile = (300, 220)
cols = 4
rows = (len(ids) + cols - 1) // cols
canvas = Image.new("RGB", (cols * tile[0], rows * (tile[1] + 24)), (18, 18, 20))
draw = ImageDraw.Draw(canvas)
font = ImageFont.load_default(size=18)
for i, bid in enumerate(ids):
    cx, cy = (i % cols) * tile[0], (i // cols) * (tile[1] + 24)
    p = f"/workspace/moto-atelier/assets/bikes/{bid}.jpg"
    if os.path.exists(p):
        im = Image.open(p).convert("RGB"); im.thumbnail(tile)
        canvas.paste(im, (cx, cy + 24))
        draw.text((cx + 4, cy + 3), os.path.basename(p), fill=(230, 200, 120), font=font)
canvas.save(os.path.join(CACHE, "sheet-current.jpg"), quality=88)
print("current sheet done")
