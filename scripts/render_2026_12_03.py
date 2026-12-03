#!/usr/bin/env python3
"""Free, reproducible GLOBAL AI WORLD 2026-12-03 motion-graphics renderer."""
import json, math, re, subprocess, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CFG = json.loads((ROOT / "production/episode-2026-12-03.json").read_text(encoding="utf-8"))
BUILD = ROOT / "build"
ASSETS = BUILD / "assets"
FONT = "/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
LATIN = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
W, H, FPS = 1080, 1920, 30

def run(args, **kwargs):
    subprocess.run(args, check=True, stdout=subprocess.DEVNULL, **kwargs)

def probe_seconds(path):
    p = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration",
                        "-of","default=noprint_wrappers=1:nokey=1",str(path)],
                       capture_output=True,text=True,check=True)
    return float(p.stdout.strip())

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, fnt, max_width):
    out, line = [], ""
    for word in text.split():
        trial = (line + " " + word).strip()
        if draw.textbbox((0,0), trial, font=fnt)[2] <= max_width:
            line = trial
        else:
            if line: out.append(line)
            line = word
    if line: out.append(line)
    return out

def draw_scene_card(index, scene):
    img = Image.new("RGB", (W,H))
    px = img.load()
    for y in range(H):
        t = y / H
        base = (5, 10, 30 + int(28*t))
        for x in range(W):
            glow = max(0, 1 - math.sqrt(((x-850)/900)**2 + ((y-470)/900)**2))
            px[x,y] = (base[0]+int(4*glow), base[1]+int(12*glow), min(100,base[2]+int(55*glow)))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((48,70,1032,1850), radius=42, outline=(35,76,130), width=3)
    d.text((88,112), CFG["brand"], font=font(LATIN,34), fill=(235,193,102))
    d.text((88,178), "3 DECEMBER 2026  •  GLOBAL AI BRIEFING", font=font(LATIN,20), fill=(115,180,245))
    # Network/circuit motif
    for k in range(10):
        x = 90 + k*98
        d.line((x,330,x+((k%3)-1)*72,470), fill=(25,65,115), width=3)
        d.ellipse((x-7,462,x+7,476), fill=(63,135,210))
    title_font = font(FONT, 66)
    y = 570
    for line in wrap(d, scene["title"], title_font, 860):
        d.text((90,y), line, font=title_font, fill=(245,248,255), stroke_width=1, stroke_fill=(245,248,255))
        y += 104
    d.rounded_rectangle((90,y+34,365,y+48), radius=7, fill=(225,181,82))
    d.text((90,y+105), scene.get("kicker",""), font=font(FONT,28), fill=(130,190,245))
    if scene.get("metrics"):
        chart_top = 1110
        d.text((90,chart_top), "NVIDIA Q3 FY2027  •  USD BILLION", font=font(LATIN,22), fill=(224,190,110))
        maxv = max(m["value"] for m in scene["metrics"])
        for j,m in enumerate(scene["metrics"]):
            yy = chart_top+80+j*150
            d.text((90,yy),m["label"],font=font(LATIN,25),fill=(235,241,255))
            d.rounded_rectangle((90,yy+45,900,yy+98),radius=18,fill=(18,39,72))
            bw = int(790*m["value"]/maxv)
            d.rounded_rectangle((90,yy+45,90+bw,yy+98),radius=18,fill=(44,139,220) if j==0 else (135,91,205))
            d.text((920,yy+48),f'{m["value"]:.1f}',font=font(LATIN,25),fill=(255,220,140))
        d.text((90,chart_top+390),"Source: NVIDIA Q3 FY2027 results • 17 Nov 2026",font=font(LATIN,18),fill=(165,184,210))
    else:
        # Original abstract rings and nodes for scene-specific motion backgrounds
        cx, cy = 790, 1230
        for radius in (100,180,260,340):
            d.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),outline=(20,62,112),width=4)
        for j in range(18):
            a = j*math.pi/9
            x, yy = cx+300*math.cos(a), cy+300*math.sin(a)
            d.ellipse((x-8,yy-8,x+8,yy+8),fill=(56,140,220))
        labels = {
            "brand":["GLOBAL","AI","WORLD"],
            "headline":["OPEN-WEIGHT MODEL","INFERENCE CHIP","AGENTIC WORK"],
            "models":["HYDROGEN","NEON","MODEL CARDS"],
            "workflow":["INPUT","AI CLASSIFY","HUMAN APPROVAL","CRM UPDATE"],
            "business":["INQUIRY","DRAFT","APPROVE","FOLLOW-UP"],
            "safety":["SECURITY","PRIVACY","HUMAN OVERSIGHT"],
            "takeaways":["VERIFY","AUTOMATE","MEASURE"],
            "outro":["UNDERSTAND","USE","BUILD"]
        }.get(scene.get("visual"),["AI","DATA","SYSTEM"])
        yy = 1100
        for lab in labels:
            d.rounded_rectangle((90,yy,620,yy+72),radius=18,outline=(51,117,185),width=2,fill=(9,25,51))
            d.text((120,yy+18),lab,font=font(LATIN,22),fill=(206,226,250))
            yy += 100
    d.text((90,1740),CFG["tagline"],font=font(LATIN,22),fill=(143,170,207))
    p = ASSETS / f"scene_{index:02d}.png"
    img.save(p)
    return p

def make_srt(scene_entries):
    def stamp(seconds):
        ms = int(round(seconds*1000))
        h, ms = divmod(ms,3600000); m, ms = divmod(ms,60000); s, ms = divmod(ms,1000)
        return f"{h:02}:{m:02}:{s:02},{ms:03}"
    cues, n = [], 1
    for start, dur, text in scene_entries:
        parts = [x.strip() for x in re.split(r"(?<=[।?!])\s+",text) if x.strip()]
        weights = [max(1,len(x)) for x in parts]
        total = sum(weights) or 1
        cursor = start
        speech_window = min(dur, dur*0.94)
        for part, weight in zip(parts,weights):
            seg = speech_window*weight/total
            cues.append(f"{n}\n{stamp(cursor)} --> {stamp(cursor+seg)}\n{part}\n")
            n += 1
            cursor += seg
    return "\n".join(cues)

def main():
    BUILD.mkdir(exist_ok=True); ASSETS.mkdir(parents=True,exist_ok=True)
    if not Path(FONT).exists(): raise FileNotFoundError("Noto Devanagari font missing")
    video_list, audio_list, subtitle_entries = [], [], []
    timeline = 0.0
    for i,scene in enumerate(CFG["scenes"],1):
        target = float(scene["duration"])
        card = draw_scene_card(i,scene)
        raw = BUILD/f"voice_{i:02d}.mp3"
        # Free Microsoft Edge Neural TTS: Nepali male voice, measured lecturer/news-documentary delivery.
        subprocess.run(["edge-tts","--voice","ne-NP-SagarNeural","--rate=-8%","--pitch=-2Hz",
                        "--text",scene["narration"],"--write-media",str(raw)],
                       check=True,stdout=subprocess.DEVNULL)
        raw_dur = probe_seconds(raw)
        speed = max(1.0, raw_dur/max(1.0,target-1.0))
        if speed > 1.22:
            raise RuntimeError(f"Scene {i} narration too long ({raw_dur:.1f}s for {target}s); shorten narration.")
        adjusted = BUILD/f"audio_{i:02d}.wav"
        audio_fx = (f"atempo={speed:.5f},apad=pad_dur={target},atrim=duration={target},"
                    "highpass=f=75,lowpass=f=10000,equalizer=f=140:t=q:w=1:g=1.2,"
                    "equalizer=f=2800:t=q:w=1:g=2.0,"
                    "acompressor=threshold=-20dB:ratio=2:attack=18:release=220:makeup=2,"
                    "loudnorm=I=-16:TP=-1.5:LRA=8,alimiter=limit=0.96")
        run(["ffmpeg","-y","-i",str(raw),"-af",audio_fx,
             "-ar","48000","-ac","2","-c:a","pcm_s16le",str(adjusted)])
        audio_list.append(adjusted)
        frames = int(target*FPS)
        clip = BUILD/f"video_{i:02d}.mp4"
        vf = f"scale=1188:2112,zoompan=z='min(zoom+0.00018,1.055)':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s={W}x{H}:fps={FPS},eq=contrast=1.10:saturation=1.12:brightness=-0.018,vignette=PI/5,format=yuv420p"
        run(["ffmpeg","-y","-loop","1","-i",str(card),"-t",str(target),"-vf",vf,"-an",
             "-c:v","libx264","-preset","veryfast","-crf","22","-r",str(FPS),str(clip)])
        video_list.append(clip)
        subtitle_entries.append((timeline,target,scene["narration"]))
        timeline += target
    if abs(timeline-300)>0.001: raise RuntimeError(f"Timeline must equal 300 seconds, got {timeline}")
    vlist=BUILD/"videos.txt"; vlist.write_text("".join(f"file '{p.resolve()}'\n" for p in video_list),encoding="utf-8")
    alist=BUILD/"audios.txt"; alist.write_text("".join(f"file '{p.resolve()}'\n" for p in audio_list),encoding="utf-8")
    picture=BUILD/"picture.mp4"; narration=BUILD/"narration.wav"
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(vlist),"-c","copy",str(picture)])
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(alist),"-c:a","pcm_s16le",str(narration)])
    srt=BUILD/"subtitles.srt"; srt.write_text(make_srt(subtitle_entries),encoding="utf-8")
    music=BUILD/"original_ambient.wav"
    run(["ffmpeg","-y","-f","lavfi","-i","aevalsrc=0.22*sin(2*PI*110*t)+0.08*sin(2*PI*164*t):s=48000:d=300",
         "-af","volume=0.025,afade=t=in:st=0:d=3,afade=t=out:st=295:d=5","-c:a","pcm_s16le",str(music)])
    mixed=BUILD/"mixed.wav"
    run(["ffmpeg","-y","-i",str(narration),"-i",str(music),"-filter_complex",
         "[0:a][1:a]amix=inputs=2:duration=first:weights='1 0.12',alimiter=limit=0.95[a]",
         "-map","[a]","-t","300","-ar","48000",str(mixed)])
    final=ROOT/"GLOBAL-AI-WORLD-2026-12-03-CINEMATIC.mp4"
    subtitle_filter=f"subtitles={srt}:force_style='FontName=Noto Serif Devanagari,FontSize=26,Outline=2,Shadow=1,Alignment=2,MarginV=150'"
    run(["ffmpeg","-y","-i",str(picture),"-i",str(mixed),"-vf",subtitle_filter,
         "-map","0:v:0","-map","1:a:0","-t","300","-c:v","libx264","-preset","medium","-crf","20",
         "-pix_fmt","yuv420p","-r",str(FPS),"-c:a","aac","-b:a","192k","-movflags","+faststart",str(final)])
    actual=probe_seconds(final)
    if not 299.8 <= actual <= 300.2: raise RuntimeError(f"Final duration validation failed: {actual}")
    (BUILD/"source-ledger.csv").write_text(
        "publisher,publication_date,url,claim\n"+
        "".join(f'"{s["publisher"]}",{s["date"]},{s["url"]},"{s["claim"].replace(chr(34), chr(39))}"\n' for s in CFG["sources"]),
        encoding="utf-8")
    print(f"SUCCESS: {final} | {actual:.2f}s | 1080x1920 | 30fps | Nepali Sagar Neural professor-style voice | cinematic color grade | subtitles burned in")

if __name__ == "__main__":
    main()
