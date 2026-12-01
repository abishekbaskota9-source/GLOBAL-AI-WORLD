#!/usr/bin/env python3
"""Build GLOBAL AI WORLD Episode 06 using Edge TTS, Pillow and FFmpeg.

All scenes are original programmatic motion-graphic cards. No paid video API,
third-party footage, or unlicensed media is required.
"""
import asyncio, os, re, subprocess, tempfile
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import edge_tts

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "build"
ASSETS = OUT / "assets"
W, H, FPS = 1080, 1920, 30
VOICE = os.getenv("TTS_VOICE", "ne-NP-SagarNeural")
SCENES = [
("AI अब च्याटबोटमा मात्र सीमित छैन", [
"कृत्रिम बुद्धिमत्ता अब केवल प्रश्नको उत्तर दिने च्याटबोटमा सीमित छैन।",
"अब AI ले योजना बनाउन, विभिन्न उपकरण प्रयोग गर्न, कामका चरणहरू पूरा गर्न र आवश्यक ठाउँमा मानिससँग स्वीकृति माग्न सक्छ।",
"तर यसको वास्तविक प्रभाव के हो? आज हामी AI को बदलिँदो संसारलाई सरल भाषामा बुझ्नेछौँ।"]),
("AI Agents: लक्ष्यदेखि नतिजासम्म", [
"AI agent भन्नाले लक्ष्य बुझेर धेरै चरणमा काम गर्न सक्ने प्रणालीलाई बुझिन्छ।",
"उदाहरणका लागि, ग्राहकको फाराम पढ्ने, विवरण छुट्याउने, जवाफको मस्यौदा बनाउने र CRM मा अपडेट तयार गर्ने काम एउटै workflow मा जोड्न सकिन्छ।",
"तर महत्त्वपूर्ण निर्णय र बाहिर पठाइने सन्देशमा मानव स्वीकृति राख्नु बुद्धिमानी हुन्छ।"]),
("उद्योगमा AI को प्रयोग", [
"व्यवसायहरूले AI लाई ग्राहक सेवा, कागजात प्रशोधन, बिक्री सहयोग, inventory विश्लेषण र आन्तरिक ज्ञान खोजीमा प्रयोग गर्न सक्छन्।",
"यसको अर्थ सबै कर्मचारीलाई हटाउनु होइन।",
"राम्रो प्रयोग भनेको दोहोरिने काम घटाएर मानिसलाई निर्णय, सम्बन्ध र सिर्जनात्मक काममा बढी समय दिनु हो।"]),
("AI को अदृश्य पूर्वाधार", [
"यी प्रणालीहरू चलाउन शक्तिशाली चिप, मेमोरी, नेटवर्क, डाटा सेन्टर र cloud infrastructure चाहिन्छ।",
"मोडेल जति ठूलो वा प्रयोग जति धेरै हुन्छ, computing आवश्यकता पनि त्यति नै महत्त्वपूर्ण हुन्छ।",
"त्यसैले AI को भविष्य software मात्र होइन, hardware र infrastructure को कथा पनि हो।"]),
("ऊर्जा, लागत र दक्षता", [
"AI को विस्तारसँगै ऊर्जा, cooling, पानी, hardware लागत र efficiency बारे प्रश्न उठिरहेका छन्।",
"कम्पनीहरूले केवल ठूलो मोडेल बनाउने होइन, कम लागतमा राम्रो परिणाम दिने प्रणाली पनि खोज्नुपर्छ।",
"प्रयोगकर्ताले पनि आफ्नो कामका लागि आवश्यक क्षमताअनुसार उपयुक्त मोडेल रोज्नुपर्छ।"]),
("सुरक्षा र जिम्मेवार प्रयोग", [
"AI प्रयोग गर्दा privacy, data access, copyright, गलत सूचना र सुरक्षा जोखिमलाई बेवास्ता गर्न मिल्दैन।",
"संवेदनशील कागजात सार्वजनिक उपकरणमा राख्नुअघि नीति जाँच्नुहोस्।",
"Agent लाई आवश्यक न्यूनतम अनुमति मात्र दिनुहोस्, कामको log राख्नुहोस् र महत्त्वपूर्ण निर्णयमा मानव समीक्षा अनिवार्य बनाउनुहोस्।"]),
("व्यवसायको एउटा व्यावहारिक workflow", [
"एउटा सरल business workflow हेरौँ। पहिलो चरणमा ग्राहकले वेबसाइटमा inquiry फाराम भर्छ।",
"दोस्रो चरणमा AI ले inquiry लाई sales, support वा general question भनेर वर्गीकरण गर्छ।",
"तेस्रो चरणमा AI ले जवाफको draft तयार गर्छ। चौथो चरणमा कर्मचारीले समीक्षा गरेर approve गर्छ।",
"अन्तिम चरणमा स्वीकृत विवरण CRM मा सुरक्षित हुन्छ। यही हो AI को उपयोग, तर नियन्त्रण मानिसको हातमा।"]),
("भविष्यका सीप र अवसर", [
"भविष्यमा prompt लेख्न जान्नु मात्र पर्याप्त नहुन सक्छ।",
"समस्या पहिचान, data literacy, workflow design, critical thinking, communication र AI output जाँच्ने क्षमता झन् महत्त्वपूर्ण हुनेछन्।",
"साना व्यवसायले पनि एउटा सानो, स्पष्ट र मापन गर्न सकिने प्रयोगबाट सुरु गर्न सक्छन्।"]),
("तीन कुरा सम्झनुहोस्", [
"आजका तीन कुरा सम्झनुहोस्। AI लाई कामसँग जोड्नुहोस्, जोखिममा मानव नियन्त्रण राख्नुहोस्, र परिणाम मापन गर्नुहोस्।",
"AI बुझौँ, प्रयोग गरौँ, भविष्य निर्माण गरौँ।",
"यो हो GLOBAL AI WORLD — UNDERSTAND AI. USE AI. BUILD THE FUTURE."])
]

def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)

def duration(path):
    p = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(path)],capture_output=True,text=True,check=True)
    return float(p.stdout.strip())

def wrap(draw, text, font, max_width):
    words=text.split(); lines=[]; cur=""
    for word in words:
        trial=(cur+" "+word).strip()
        if draw.textbbox((0,0),trial,font=font)[2] <= max_width: cur=trial
        else:
            if cur: lines.append(cur)
            cur=word
    if cur: lines.append(cur)
    return lines

def make_card(index, title):
    img=Image.new("RGB",(W,H))
    px=img.load()
    for y in range(H):
        t=y/H
        c=(int(5+8*t),int(12+8*t),int(34+34*t))
        for x in range(W): px[x,y]=c
    d=ImageDraw.Draw(img)
    # Abstract circuitry / data-network motif.
    for k in range(12):
        x=70+k*86
        d.line((x,220,x+((k%3)-1)*90,760),fill=(20,48,91),width=3)
        d.ellipse((x-7,740,x+7,754),fill=(42,102,173))
    d.rounded_rectangle((64,100,1016,1820),radius=42,outline=(35,78,130),width=3)
    d.text((100,130),"GLOBAL AI WORLD",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",34),fill=(220,185,95))
    d.text((100,230),f"EPISODE 06  /  SCENE {index:02d}",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",23),fill=(95,177,255))
    font_path="/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
    title_font=ImageFont.truetype(font_path,66)
    y=520
    for line in wrap(d,title,title_font,850):
        d.text((100,y),line,font=title_font,fill=(245,248,255),stroke_width=1,stroke_fill=(245,248,255))
        y+=105
    d.rounded_rectangle((100, y+45, 390, y+58),radius=6,fill=(222,180,82))
    d.text((100, y+140),"UNDERSTAND  •  USE  •  BUILD",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",27),fill=(135,177,224))
    d.text((100,1660),"AI INTELLIGENCE • NEPALI EDITION",font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",22),fill=(130,151,184))
    p=ASSETS/f"scene_{index:02d}.png"; img.save(p); return p

def stamp(sec):
    ms=int(round(sec*1000)); h=ms//3600000; ms%=3600000; m=ms//60000; ms%=60000; s=ms//1000; ms%=1000
    return f"{h:02}:{m:02}:{s:02},{ms:03}"

async def main():
    ASSETS.mkdir(parents=True,exist_ok=True)
    (OUT/"audio").mkdir(parents=True,exist_ok=True)
    font="/usr/share/fonts/truetype/noto/NotoSansDevanagari-Regular.ttf"
    if not Path(font).exists(): raise RuntimeError("Noto Devanagari font not installed")
    all_audio=[]; video_files=[]; subtitles=[]; timeline=0.0
    for si,(title,sentences) in enumerate(SCENES,1):
        card=make_card(si,title)
        sentence_audio=[]; scene_len=0.0
        for sj,sentence in enumerate(sentences,1):
            mp3=OUT/"audio"/f"s{si:02d}_{sj:02d}.mp3"
            await edge_tts.Communicate(sentence,VOICE,rate="+0%").save(str(mp3))
            dur=duration(mp3); sentence_audio.append((mp3,dur,sentence)); scene_len+=dur
        listfile=OUT/f"audio_scene_{si:02d}.txt"
        listfile.write_text("".join(f"file '{p.resolve()}'\n" for p,_,_ in sentence_audio),encoding="utf-8")
        scene_audio=OUT/f"scene_{si:02d}.mp3"
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listfile),"-c:a","libmp3lame","-q:a","3",str(scene_audio)])
        frames=max(1,int(scene_len*FPS))
        scene_video=OUT/f"scene_{si:02d}.mp4"
        # Gentle animated push-in on each original graphic card.
        run(["ffmpeg","-y","-loop","1","-i",str(card),"-t",f"{scene_len:.3f}","-vf",f"scale=1188:2112,zoompan=z='min(zoom+0.00025,1.08)':d={frames}:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps={FPS},format=yuv420p","-an","-c:v","libx264","-preset","veryfast","-crf","22","-r",str(FPS),str(scene_video)])
        video_files.append(scene_video); all_audio.append(scene_audio)
        cursor=timeline
        for mp3,dur,sentence in sentence_audio:
            subtitles.append(f"{len(subtitles)+1}\n{stamp(cursor)} --> {stamp(cursor+dur)}\n{sentence}\n")
            cursor+=dur
        timeline+=scene_len
    vlist=OUT/"videos.txt"; vlist.write_text("".join(f"file '{p.resolve()}'\n" for p in video_files),encoding="utf-8")
    alist=OUT/"audio_all.txt"; alist.write_text("".join(f"file '{p.resolve()}'\n" for p in all_audio),encoding="utf-8")
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(vlist),"-c","copy",str(OUT/"picture.mp4")])
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(alist),"-c:a","aac","-b:a","192k",str(OUT/"narration.m4a")])
    srt=OUT/"subtitles.srt"; srt.write_text("\n".join(subtitles),encoding="utf-8")
    final=ROOT/"GLOBAL-AI-WORLD-Episode-06.mp4"
    run(["ffmpeg","-y","-i",str(OUT/"picture.mp4"),"-i",str(OUT/"narration.m4a"),"-vf",f"subtitles={srt}:force_style='FontName=Noto Sans Devanagari,FontSize=23,Outline=2,Shadow=1,Alignment=2,MarginV=150'","-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-r",str(FPS),"-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(final)])
    print(f"Rendered {final} | duration={timeline:.1f}s | voice={VOICE}")

if __name__=="__main__":
    asyncio.run(main())
