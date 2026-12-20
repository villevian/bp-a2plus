"""A2 8.2 listening video (replaces book audio 8.01): Karen (HR) and Tom (team lead) at ShopFlow choose candidates for a Junior C# Developer.
Voices from AI Studio (Tom: Koda, Karen: Kira), tempo 0.92, one picture per line: speaker avatars + infographic (job ad, candidate cards, comparison, calendar). Light theme.
Answers to 4B are NOT printed on screen in the no-subtitle version (icons only).
Usage: python3 make_video_8_2_studio.py OUT_DIR STUDIO.wav CUTS.json   → 8-2-1.mp4 (no subtitles), 8-2-1-sub.mp4 (subtitles), poster png"""
import sys, os, re, json, subprocess, tempfile, textwrap
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); SRC = sys.argv[2]
W, H = 1280, 720
BG, INK, ACC, ACC2, MUTE, LINE = (248, 249, 252), (31, 42, 68), (59, 125, 216), (227, 238, 251), (107, 115, 135), (223, 227, 234)
GREEN, GREEN2, ORANGE = (35, 130, 74), (231, 246, 236), (214, 120, 40)
F = lambda w, sz: ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-%s.otf" % w, sz)
EMO = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
VOICE = {"K": "bf_emma", "T": "bm_george"}
SPEED = 0.74
_ec = {}

def emoji(ch, size):
    if (ch, size) in _ec: return _ec[(ch, size)]
    im = Image.new("RGBA", (160, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((80, 80), ch, font=EMO, embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox() or (0, 0, 160, 160)); r = size / max(im.size)
    _ec[(ch, size)] = im.resize((max(1, int(im.width * r)), max(1, int(im.height * r))), Image.LANCZOS); return _ec[(ch, size)]

def paste(im, ch, x, y, size):
    e = emoji(ch, size); im.paste(e, (int(x - e.width / 2), int(y - e.height / 2)), e)

# ── scenes ───────────────────────────────────────────────
AD_ESS = [("🧑‍💻", "has worked with C# and .NET"), ("👥", "has worked in a team")]
AD_USE = [("🎓", "a degree in computer science"), ("🛒", "experience in e-commerce"), ("🇬🇧", "English")]
CANDS = {
    "olena": ("Olena Kravets", "👩", [("😊", "very friendly"), ("💬", ""), ("⏳", ""), ("👥", ""), ("🛒", ""), ("🎓", "maths"), ("🗣️", "")]),
    "dmytro": ("Dmytro Bondar", "👨", [("🏢", "knows our company"), ("📊", ""), ("🎧", "tech support"), ("👥", ""), ("📜", "C# course"), ("🚫🎓", ""), ("🗂️", "capstone"), ("🛒", "")]),
    "andriy": ("Andriy Savchuk", "🧔", [("🤝", "team worker"), ("☀️", ""), ("⏳", ""), ("👥", ""), ("🏦", "bank"), ("✈️", "Poland, Germany"), ("🗣️", "")]),
}

def frame(spk):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 64), fill=(255, 255, 255)); d.rectangle((0, 64, W, 67), fill=ACC)
    d.rounded_rectangle((24, 14, 104, 50), radius=6, fill=ACC); d.text((64, 32), "8.2.1", font=F("SemiBold", 20), fill="white", anchor="mm")
    d.text((122, 32), "ShopFlow · Choosing job candidates", font=F("SemiBold", 24), fill=INK, anchor="lm")
    d.text((W - 28, 32), "Business Partner A2", font=F("Regular", 18), fill=MUTE, anchor="rm")
    # speakers column
    for i, (k, name, role, col) in enumerate((("K", "Karen", "HR manager", (196, 84, 120)), ("T", "Tom", "Team lead", (59, 125, 216)))):
        cx, cy = 110, 200 + i * 230; on = spk == k
        if on: d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=ACC2)
        d.ellipse((cx - 54, cy - 54, cx + 54, cy + 54), fill=col if on else (200, 205, 214))
        d.text((cx, cy), k, font=F("Bold", 46), fill="white", anchor="mm")
        d.text((cx, cy + 80), name, font=F("SemiBold", 24), fill=INK if on else MUTE, anchor="mm")
        d.text((cx, cy + 108), role, font=F("Regular", 17), fill=MUTE, anchor="mm")
        if on: paste(im, "🗣️", cx + 62, cy - 48, 40)
    d.line((220, 90, 220, H - 30), fill=LINE, width=2)
    return im, d

def panel(d, x0=250, y0=88, x1=W - 30, y1=H - 26):
    d.rounded_rectangle((x0, y0, x1, y1), radius=18, fill=(255, 255, 255), outline=LINE, width=2)

def sc_title(im, d, st):
    panel(d); cx = (250 + W - 30) / 2
    paste(im, "📢", cx - 210, 250, 110); paste(im, "💼", cx, 250, 110); paste(im, "👥", cx + 210, 250, 110)
    d.text((cx, 380), "30 candidates", font=F("Bold", 54), fill=INK, anchor="mm")
    d.text((cx, 440), "for one vacancy", font=F("Regular", 30), fill=MUTE, anchor="mm")
    d.rounded_rectangle((cx - 230, 490, cx + 230, 545), radius=28, fill=ACC2)
    d.text((cx, 517), "LinkedIn · DOU", font=F("SemiBold", 26), fill=ACC, anchor="mm")

def sc_ad(im, d, st):
    panel(d); x = 290; y = 110
    d.rounded_rectangle((x, y, x + 60, y + 60), radius=12, fill=ACC); d.text((x + 30, y + 30), "SF", font=F("Bold", 24), fill="white", anchor="mm")
    d.text((x + 80, y + 14), "Junior C# Developer", font=F("Bold", 32), fill=INK, anchor="lt")
    d.text((x + 80, y + 52), "ShopFlow · e-commerce platform · Kyiv / remote", font=F("Regular", 20), fill=MUTE, anchor="lt")
    show = st.get("show", 0)
    def block(title, items, yy, col, n):
        d.text((x, yy), title, font=F("Bold", 24), fill=col, anchor="lt")
        for j, (ic, t) in enumerate(items):
            yy2 = yy + 48 + j * 62; on = j < n
            d.rounded_rectangle((x, yy2 - 6, W - 70, yy2 + 46), radius=12, fill=(GREEN2 if col == GREEN else ACC2) if on else (246, 247, 249))
            paste(im, ic, x + 34, yy2 + 20, 36)
            d.text((x + 70, yy2 + 20), t if on else "…", font=F("Medium", 24), fill=INK if on else MUTE, anchor="lm")
            if on: d.text((W - 92, yy2 + 20), "✓", font=F("Bold", 28), fill=col, anchor="rm")
    block("ESSENTIAL", AD_ESS, 205, GREEN, min(show, 2))
    block("USEFUL", AD_USE, 395, ACC, max(0, show - 2))

def sc_cand(im, d, st):
    panel(d); name, face, facts = CANDS[st["who"]]; n = st.get("n", 0); num = {"olena": 1, "dmytro": 2, "andriy": 3}[st["who"]]
    d.text((290, 112), "CANDIDATE %d / 3" % num, font=F("Bold", 20), fill=ACC, anchor="lt")
    d.ellipse((290, 150, 410, 270), fill=ACC2); paste(im, face, 350, 210, 80)
    d.text((440, 180), name, font=F("Bold", 40), fill=INK, anchor="lt")
    d.text((440, 232), "Junior C# Developer · candidate", font=F("Regular", 22), fill=MUTE, anchor="lt")
    cols = 4; bw, bh, gx, gy = 220, 126, 20, 14; x0, y0 = 290, 292
    for j, (ic, lab) in enumerate(facts):
        r, c = divmod(j, cols); x = x0 + c * (bw + gx); y = y0 + r * (bh + gy); on = j < n
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=16, fill=(255, 255, 255) if on else (246, 247, 249), outline=ACC if on else LINE, width=3 if on else 2)
        if on:
            if ic == "🚫🎓": paste(im, "🎓", x + bw / 2, y + 50, 56); d.line((x + bw / 2 - 36, y + 18, x + bw / 2 + 36, y + 82), fill=(200, 60, 60), width=8)
            else: paste(im, ic, x + bw / 2, y + 50, 56)
            d.text((x + bw / 2, y + 104), lab if lab else "?", font=F("SemiBold", 21 if lab else 30), fill=INK if lab else ACC, anchor="mm")
        else:
            d.text((x + bw / 2, y + bh / 2), "…", font=F("Bold", 34), fill=LINE, anchor="mm")

def sc_compare(im, d, st):
    panel(d); cx = (250 + W - 30) / 2
    d.text((cx, 120), "Three candidates — who is the best?", font=F("Bold", 30), fill=INK, anchor="mm")
    for i, key in enumerate(("olena", "dmytro", "andriy")):
        name, face, _ = CANDS[key]; x = 330 + i * 300
        d.rounded_rectangle((x, 170, x + 250, 560), radius=18, fill=(250, 251, 253), outline=LINE, width=2)
        d.ellipse((x + 75, 190, x + 175, 290), fill=ACC2); paste(im, face, x + 125, 240, 66)
        d.text((x + 125, 316), name.split()[0], font=F("Bold", 28), fill=INK, anchor="mm")
        paste(im, "❓", x + 125, 440, 90)
    d.text((cx, 620), "Who would YOU choose? Why?", font=F("SemiBold", 28), fill=ACC, anchor="mm")

def sc_cal(im, d, st):
    panel(d); days = ["Mon", "Tue", "Wed", "Thu", "Fri"]; x0 = 300; bw = 170
    d.text(((250 + W - 30) / 2, 125), "Interviews next week", font=F("Bold", 30), fill=INK, anchor="mm")
    for i, dd in enumerate(days):
        x = x0 + i * (bw + 15); hot = st.get("show", 0) >= (1 if dd == "Mon" else 2 if dd == "Wed" else 99)
        d.rounded_rectangle((x, 175, x + bw, 470), radius=16, fill=ACC2 if hot else (250, 251, 253), outline=ACC if hot else LINE, width=3 if hot else 2)
        d.text((x + bw / 2, 205), dd, font=F("Bold", 26), fill=ACC if hot else MUTE, anchor="mm")
        if hot: paste(im, "🗓️" if dd == "Mon" else "💻", x + bw / 2, 320, 80); d.text((x + bw / 2, 420), "?", font=F("Bold", 40), fill=ACC, anchor="mm")
    if st.get("show", 0) >= 3: paste(im, "📄", (250 + W - 30) / 2 - 40, 545, 60); paste(im, "➡️", (250 + W - 30) / 2 + 40, 545, 50)

SC = {"title": sc_title, "ad": sc_ad, "cand": sc_cand, "compare": sc_compare, "cal": sc_cal}

LINES = [
 ("T", "Hi Karen. Have you got a minute? It's about the Junior C# Developer vacancy.", ("title", {})),
 ("K", "Sure, Tom. We put the advertisement on LinkedIn and DOU last week, and we have thirty candidates!", ("title", {})),
 ("T", "Thirty! That's a lot. Can you choose the best three for me?", ("title", {})),
 ("K", "I already have. But first, let's look at the advertisement again. What is essential for this job?", ("ad", {"show": 0})),
 ("T", "Two things are essential. The candidate has worked with C# and dot NET. And he or she has worked in a team.", ("ad", {"show": 2})),
 ("K", "And what is useful, but not essential?", ("ad", {"show": 2})),
 ("T", "A degree in computer science is useful. Experience in e-commerce is useful too. And English, of course.", ("ad", {"show": 5})),
 ("K", "OK. The first candidate is Olena Kravets. She's very friendly, and she has good communication skills.", ("cand", {"who": "olena", "n": 2})),
 ("T", "How much experience has she got?", ("cand", {"who": "olena", "n": 2})),
 ("K", "She has one year of experience with C sharp. She has worked in a team of six developers.", ("cand", {"who": "olena", "n": 4})),
 ("T", "Has she worked in e-commerce?", ("cand", {"who": "olena", "n": 4})),
 ("K", "Yes, she has. She has worked for an online shop. She has a degree in maths, and she speaks Polish, too.", ("cand", {"who": "olena", "n": 7})),
 ("K", "The second candidate is Dmytro Bondar. He knows a lot about our company, and he has very good analytical skills.", ("cand", {"who": "dmytro", "n": 2})),
 ("T", "Is he a developer?", ("cand", {"who": "dmytro", "n": 2})),
 ("K", "Not yet. He has worked in technical support for three years. He has worked with a development team of ten people. And he has completed a C sharp course.", ("cand", {"who": "dmytro", "n": 5})),
 ("T", "Has he got a degree?", ("cand", {"who": "dmytro", "n": 5})),
 ("K", "No, he hasn't. But he has a great capstone project. And he has worked in e-commerce, like us.", ("cand", {"who": "dmytro", "n": 8})),
 ("K", "The third candidate is Andriy Savchuk. He's a good team worker, and he has a really positive personality.", ("cand", {"who": "andriy", "n": 2})),
 ("T", "And his experience?", ("cand", {"who": "andriy", "n": 2})),
 ("K", "He has two years' experience with dot NET. He has worked in a big team of twenty people in an outsourcing company.", ("cand", {"who": "andriy", "n": 4})),
 ("T", "Has he worked in e-commerce?", ("cand", {"who": "andriy", "n": 4})),
 ("K", "No, he hasn't. He has worked for a bank. But he has travelled for work to Poland and Germany, and he speaks good German.", ("cand", {"who": "andriy", "n": 7})),
 ("T", "They all sound interesting. Who is going to interview them?", ("cal", {"show": 0})),
 ("K", "I'm going to do the first interviews on Monday. Then you can do the technical interviews on Wednesday.", ("cal", {"show": 2})),
 ("T", "Perfect. Send me their CVs, please.", ("cal", {"show": 3})),
 ("K", "I will. So, who do you think is the best candidate?", ("compare", {})),
 ("T", "Hmm. I don't know yet. Let's talk after the interviews.", ("compare", {})),
]
SHOWN = lambda t: t.replace("C sharp", "C#").replace("dot NET", ".NET")

def subtitle(im, d, text, spk):
    lines = textwrap.wrap(("Karen: " if spk == "K" else "Tom: ") + SHOWN(text), 70); lh = 32; h = lh * len(lines) + 22; y0 = H - h - 16
    d.rounded_rectangle((250, y0, W - 30, H - 16), radius=14, fill=(255, 255, 255), outline=ACC, width=2)
    for i, l in enumerate(lines): d.text(((250 + W - 30) / 2, y0 + 11 + lh * i + lh / 2), l, font=F("Medium", 24), fill=INK, anchor="mm")

tmp = tempfile.mkdtemp(); words = 0; total = 0.0
# one Studio track -> tempo 0.92 -> split into LINES by the pause nearest to each expected boundary (by text length)
slow = os.path.join(tmp, "slow.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, "-af", "atempo=0.92", "-ar", "24000", "-ac", "1", slow], check=True)
A, sr = sf.read(slow, dtype="float32")
# cut points (seconds in the ORIGINAL Studio track): DP alignment of lines to pauses (tools/align_cuts.py), checked by pitch (Tom low / Karen higher)
cuts = [c / 0.92 for c in json.load(open(sys.argv[3]))]
cuts[-1] = len(A) / sr
print("cuts:", " ".join("%.1f" % c for c in cuts))
for i in range(len(LINES)):
    a = A[int(cuts[i] * sr):int(cuts[i + 1] * sr)]
    a = np.concatenate([np.zeros(int(sr * .3), np.float32), a, np.zeros(int(sr * .4), np.float32)])
    sf.write(os.path.join(tmp, "%02d.wav" % i), a, sr)
    words += len(SHOWN(LINES[i][1]).split()); total += len(a) / sr
for ver in ("", "-sub"):
    segs = []
    for i, (spk, text, (kind, st)) in enumerate(LINES):
        wav = os.path.join(tmp, "%02d.wav" % i)
        dur = sf.info(wav).duration
        im, d = frame(spk); SC[kind](im, d, st)
        if ver: subtitle(im, d, text, spk)
        png = os.path.join(tmp, "%s%02d.png" % (ver, i)); im.save(png)
        mp4 = os.path.join(tmp, "%s%02d.mp4" % (ver, i))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", png, "-i", wav, "-t", "%.2f" % dur, "-vf", "format=yuv420p", "-r", "25",
                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "28", "-tune", "stillimage", "-c:a", "aac", "-b:a", "96k", "-ar", "44100", "-ac", "1", mp4], check=True)
        segs.append(mp4)
    lst = os.path.join(tmp, "l%s.txt" % ver); open(lst, "w").write("".join("file '%s'\n" % s for s in segs))
    out = os.path.join(OUT, "8-2-1%s.mp4" % ver)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", "-movflags", "+faststart", out], check=True)
Image.open(os.path.join(tmp, "09.png")).save(os.path.join(OUT, "8-2-1_poster.png"))
print("ok · %.0f s · %d words · %.0f wpm overall" % (total, words, words / total * 60), tmp)
