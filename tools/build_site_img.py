import sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.environ.get("MOCKUP_DIR", ""))  # garmin-crush-watch tools/store-mockups
from PIL import Image, ImageDraw
from mockup import watch
S = sys.argv[1]; OUT = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
src = lambda p: os.path.join(S, 'src', p)

def face(p, inner=1.0):
    im = Image.open(src(p)).convert('RGB')
    w, h = im.size; s = min(w, h)
    im = im.crop(((w-s)//2, (h-s)//2, (w-s)//2+s, (h-s)//2+s)).resize((466, 466), Image.LANCZOS)
    if inner < 1:   # black out simulator bezel ring (has device text)
        m = Image.new('L', (466, 466), 0); r = 233*inner
        ImageDraw.Draw(m).ellipse((233-r, 233-r, 233+r, 233+r), fill=255)
        im = Image.composite(im, Image.new('RGB', im.size, 'black'), m)
    return im

def disc(im, size=220):
    im = im.resize((size*2, size*2), Image.LANCZOS)
    m = Image.new('L', im.size, 0); ImageDraw.Draw(m).ellipse((0, 0, size*2-1, size*2-1), fill=255)
    out = Image.new('RGBA', im.size, (0,0,0,0)); out.paste(im, (0,0), m)
    return out.resize((size, size), Image.LANCZOS)

BW = 0.86
F = {
 'retro-lcd':   (['retro-lcd/lite_hero.png','retro-lcd/lite_amber.png','retro-lcd/lite_mono.png','retro-lcd/pro_berry.png'], 'graphite','orange', 0.97),
 'alarm-chrono':(['alarm-chrono/upload-public_screen1.jpg','alarm-chrono/upload-public_screen2.jpg','alarm-chrono/upload-public_screen3.jpg','alarm-chrono/upload-public_screen4.jpg'], 'black','black', 1),
 'quad-achievements':(['quad/free_screen1.jpg','quad/quad-achievements-2-neon-achieved.png','quad/quad-achievements-3-sunset-custom.png','quad/quad-achievements-4-always-on.png'],'graphite','navy',1),
 'cockpit':     (['cockpit/upload-free_screen1.jpg','cockpit/raw_cockpit-ice-blue.png','cockpit/raw_cockpit-lime.png','cockpit/raw_cockpit-crimson-accent-gauges.png'],'black','olive',1),
 'big-lcd':     (['big-lcd/upload-free_screen1.jpg','big-lcd/big-lcd-negative-amber.png','big-lcd/big-lcd-blue.png','big-lcd/big-lcd-negative-green.png'],'titanium','grey',1),
 'goal-bars':   (['goal-bars/upload_screen1.jpg','goal-bars/goal-bars-pro-1-gold.png','goal-bars/goal-bars-pro-5-neon.png','goal-bars/goal-bars-pro-4-candy-time-colour.png'],'graphite','black',1),
 'lima-charlie':(['lima-charlie/upload-free_screen1.jpg','lima-charlie/upload_screen2.jpg','lima-charlie/upload_screen3.jpg','lima-charlie/upload_screen4.jpg'],'black','olive',1),
 'clear-view':  (['clear-view/clear-view-1-default-500.jpg','clear-view/clear-view-2-yellow-24h-500.jpg','clear-view/clear-view-3-extra-large-500.jpg','clear-view/clear-view-5-low-vision-font-500.jpg'],'graphite','black',1),
 'big-weather': (['big-weather/screen0.png','big-weather/screen2.png','big-weather/screen3.png','big-weather/screen4.png'],'graphite','navy',BW),
 'full-circle': (['full-circle/upload_screen1.png','full-circle/upload_pro-neon.png','full-circle/upload_pro-ocean.png','full-circle/upload_pro-sunset.png'],'titanium','grey',1),
 'meridian':    (['meridian/meridian-clean.png','meridian/meridian-three.png','meridian/meridian-small.png'],'titanium','black',1),
 'diver':       (['diver/diver-blue.jpg','diver/diver-black.jpg','diver/diver-green.jpg','diver/diver-graphite.jpg'],'black','navy',1),
}
for name, (files, metal, strap, inner) in F.items():
    fs = [face(f, inner) for f in files]
    w = watch(fs[0], R=200, metal=metal, strap=strap)
    # crop strap so the image is not too tall
    W, H = w.size; ch = int(W*1.25); w = w.crop((0, (H-ch)//2, W, (H-ch)//2+ch))
    w.thumbnail((600, 750), Image.LANCZOS)
    w.save(f'{OUT}/{name}.webp', quality=86, method=6)
    for i, f in enumerate(fs[1:4], 1):
        disc(f, 200).save(f'{OUT}/{name}-v{i}.webp', quality=84, method=6)
    fs[0].save(f'{S}/hero_src_{name}.png')
    print(name, w.size)
