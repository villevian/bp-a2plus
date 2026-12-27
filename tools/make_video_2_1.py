"""Render the 2.1 news videos: one narrator (Google AI Studio track), one infographic slide per sentence, burned-in subtitles. Light theme.
Usage: python3 make_video_2_1.py miltech OUT.mp4 VOICE.mp3 (saas: add its CUTS first)"""
import sys, os, subprocess, tempfile, textwrap
from PIL import Image, ImageDraw, ImageFont
import b1_2_1_scripts as S

VER, OUT, VOICE = sys.argv[1:4]
ITEMS = S.MILTECH if VER == "miltech" else S.SAAS
W, H = 1280, 720
BG, INK, ACC, ACC2, MUTE = (250, 248, 245), (35, 31, 32), (232, 137, 74), (251, 234, 219), (110, 110, 115)
F = lambda w, sz: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-%s.otf" % w, sz)
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
tmp = tempfile.mkdtemp()

def emoji(ch, size):
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((80, 80), ch, font=EMO, embedded_color=True, anchor="mm")
    bb = im.getbbox() or (0, 0, 160, 160); im = im.crop(bb)
    r = size / max(im.size); return im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS)

def drone(size):
    s = 4; im = Image.new("RGBA", (size * s, size * s), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = size * s / 2; R = size * s
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        x, y = c + dx * R * .3, c + dy * R * .3
        d.line((c, c, x, y), fill=(70, 75, 90), width=int(R * .05))
        d.ellipse((x - R * .17, y - R * .06, x + R * .17, y + R * .06), outline=ACC, width=int(R * .025))
        d.ellipse((x - R * .04, y - R * .04, x + R * .04, y + R * .04), fill=(70, 75, 90))
    d.rounded_rectangle((c - R * .13, c - R * .1, c + R * .13, c + R * .1), radius=R * .04, fill=(70, 75, 90))
    d.ellipse((c - R * .04, c - R * .03, c + R * .04, c + R * .05), fill=ACC)
    return im.resize((size, size), Image.LANCZOS)

def icon(ch, size): return drone(size) if ch == "DRONE" else emoji(ch, size)

def base(title):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 64), fill=(255, 255, 255)); d.rectangle((0, 64, W, 68), fill=ACC)
    d.rounded_rectangle((24, 14, 96, 50), radius=6, fill=ACC); d.text((60, 32), "2.1.1", font=F("SemiBold", 20), fill="white", anchor="mm")
    d.text((114, 32), "Business Today", font=F("SemiBold", 24), fill=INK, anchor="lm")
    d.text((W - 28, 32), title, font=F("Regular", 18), fill=MUTE, anchor="rm")
    return im, d

def subtitle(im, d, text):
    lines = textwrap.wrap(text, 72); lh = 34; h = lh * len(lines) + 26; y0 = H - h - 22
    d.rounded_rectangle((60, y0, W - 60, H - 22), radius=14, fill=(255, 255, 255), outline=(225, 222, 218), width=2)
    for i, l in enumerate(lines): d.text((W / 2, y0 + 13 + lh * i + lh / 2), l, font=F("Medium", 25), fill=INK, anchor="mm")
    return y0

def scene(sc, top, bottom):
    im, d = base("Version A · MilTech" if VER == "miltech" else "Version B · SaaSpocalypse")
    cy = (top + bottom) / 2; kind = sc[0]
    if kind == "big":
        d.text((W / 2, cy - 30), sc[1], font=F("Bold", 84), fill=INK, anchor="mm")
        d.text((W / 2, cy + 50), sc[2], font=F("Regular", 32), fill=ACC, anchor="mm")
    elif kind == "icons":
        it = sc[1]; small = len(it) > 4; sz = 70 if small else 150; gap = 30 if small else 90
        labels = [l for _, l in it if l]
        n = len(it); tw = n * sz + (n - 1) * gap; x = (W - tw) / 2; y = cy - sz / 2 - (0 if small else 25)
        for ch, lab in it:
            e = icon(ch, sz); im.paste(e, (int(x + (sz - e.width) / 2), int(y + (sz - e.height) / 2)), e)
            if lab and not small: d.text((x + sz / 2, y + sz + 34), lab, font=F("SemiBold", 30), fill=INK, anchor="mm")
            x += sz + gap
        if small and labels: d.text((W / 2, y + sz + 50), labels[-1], font=F("SemiBold", 34), fill=INK, anchor="mm")
    elif kind == "bars":
        it, title = sc[1], sc[2]; mx = max(v for _, v, _ in it); bw, gap = 200, 120
        tw = len(it) * bw + (len(it) - 1) * gap; x = (W - tw) / 2; floor = bottom - 50; maxh = floor - top - 120
        d.text((W / 2, top + 30), title, font=F("SemiBold", 32), fill=MUTE, anchor="mm")
        for i, (lab, v, vt) in enumerate(it):
            h = max(10, maxh * v / mx)
            d.rounded_rectangle((x, floor - h, x + bw, floor), radius=10, fill=ACC if i == len(it) - 1 else (200, 196, 190))
            d.text((x + bw / 2, floor - h - 30), vt, font=F("Bold", 36), fill=INK, anchor="mm")
            d.text((x + bw / 2, floor + 26), lab, font=F("Medium", 26), fill=MUTE, anchor="mm")
            x += bw + gap
    elif kind == "flow":
        it, cap = sc[1], sc[2]; sz = 130; gap = 150; n = len(it); tw = n * sz + (n - 1) * gap; x = (W - tw) / 2; y = cy - sz / 2 - 30
        for i, (ch, lab) in enumerate(it):
            e = icon(ch, sz); im.paste(e, (int(x + (sz - e.width) / 2), int(y + (sz - e.height) / 2)), e)
            if lab: d.text((x + sz / 2, y + sz + 30), lab, font=F("SemiBold", 26), fill=INK, anchor="mm")
            if i < n - 1:
                ax = x + sz + 25; d.line((ax, y + sz / 2, ax + gap - 50, y + sz / 2), fill=ACC, width=6)
                d.polygon([(ax + gap - 50, y + sz / 2 - 14), (ax + gap - 30, y + sz / 2), (ax + gap - 50, y + sz / 2 + 14)], fill=ACC)
            x += sz + gap
        d.rounded_rectangle((W / 2 - 260, y + sz + 62, W / 2 + 260, y + sz + 112), radius=25, fill=ACC2)
        d.text((W / 2, y + sz + 87), cap, font=F("SemiBold", 28), fill=(196, 100, 42), anchor="mm")
    elif kind == "vs":
        (c1, l1), (c2, l2), cap = sc[1], sc[2], sc[3]; sz = 150; y = cy - sz / 2 - 30
        for xc, ch, lab in ((W / 2 - 260, c1, l1), (W / 2 + 260, c2, l2)):
            e = icon(ch, sz); im.paste(e, (int(xc - e.width / 2), int(y + (sz - e.height) / 2)), e)
            d.text((xc, y + sz + 30), lab, font=F("SemiBold", 27), fill=INK, anchor="mm")
        d.text((W / 2, y + sz / 2), "vs", font=F("Bold", 48), fill=ACC, anchor="mm")
        d.rounded_rectangle((W / 2 - 250, y + sz + 62, W / 2 + 250, y + sz + 112), radius=25, fill=ACC2)
        d.text((W / 2, y + sz + 87), cap, font=F("SemiBold", 28), fill=(196, 100, 42), anchor="mm")
    return im, d

# Voice: one Google AI Studio track (never a local synthesizer). CUTS = second where each next sentence starts.
CUTS = {"miltech": [1.87, 8.40, 14.08, 22.08, 30.26, 38.35, 43.68, 51.52, 54.93, 61.98, 67.20, 71.66, 78.17, 81.06, 87.06, 92.62, 96.97, 102.51, 106.85]}[VER]
LEN = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VOICE], capture_output=True, text=True).stdout) + 0.6
T = [0] + CUTS + [LEN]; assert len(T) == len(ITEMS) + 1
fr = [round(t * 25) for t in T]; segs = []
for i, (text, sc) in enumerate(ITEMS):
    im, d = base(""); y0 = subtitle(im, d, text)
    im, d = scene(sc, 80, y0 - 10); subtitle(im, d, text)
    png = os.path.join(tmp, "%02d.png" % i); im.save(png)
    mp4 = os.path.join(tmp, "%02d.mp4" % i)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "25", "-i", png, "-frames:v", str(fr[i + 1] - fr[i]),
                    "-vf", "fade=t=in:st=0:d=0.25,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-tune", "stillimage", mp4], check=True)
    segs.append(mp4)
lst = os.path.join(tmp, "l.txt"); open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-i", VOICE, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", "loudnorm=I=-16:TP=-1.5,apad=pad_dur=0.6", "-c:a", "aac", "-b:a", "112k", "-ar", "44100", "-shortest", "-movflags", "+faststart", OUT], check=True)
Image.open(os.path.join(tmp, "03.png")).save(OUT.replace(".mp4", "_poster.png"))
