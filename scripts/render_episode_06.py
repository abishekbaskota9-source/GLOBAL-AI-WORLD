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
"कृत्रिम बुद्धिमत्ता अब केवल प्रश्नको उत्तर दिने च्याटबोटमा सीमित छैन। हामीले AI लाई पहिले एउटा प्रश्न सोध्थ्यौँ र एउटा उत्तर पाउँथ्यौँ। अहिले भने AI प्रणालीले लक्ष्य बुझेर योजना बनाउन, विभिन्न उपकरण प्रयोग गर्न र कामका चरणहरू पूरा गर्न सक्छ।",
"यस परिवर्तनले कम्प्युटर प्रयोग गर्ने तरिका नै बदल्दैछ। अब हामी केवल जानकारी खोज्ने होइन, कामको प्रक्रिया डिजाइन गर्ने दिशातर्फ अघि बढिरहेका छौँ। तर प्रविधि जति शक्तिशाली हुन्छ, त्यसलाई सही तरिकाले प्रयोग गर्ने जिम्मेवारी पनि त्यति नै बढ्छ।",
"आजको कार्यक्रममा हामी AI agents, उद्योगमा प्रयोग, पूर्वाधार, ऊर्जा, सुरक्षा र व्यवसायका व्यावहारिक अवसरबारे बुझ्नेछौँ।"
]),
("AI Agents: लक्ष्यदेखि नतिजासम्म", [
"AI agent भन्नाले लक्ष्य बुझेर धेरै चरणमा काम गर्न सक्ने प्रणालीलाई बुझिन्छ। साधारण च्याटबोटले सुझाव दिन सक्छ, तर agent ले अनुमति पाएको अवस्थामा उपकरण प्रयोग गरेर कामको अर्को चरण पनि अघि बढाउन सक्छ।",
"उदाहरणका लागि, ग्राहकको फाराम पढ्ने, आवश्यक विवरण छुट्याउने, प्रश्नको प्रकार पहिचान गर्ने, जवाफको मस्यौदा बनाउने र CRM मा अपडेट तयार गर्ने काम एउटै workflow मा जोड्न सकिन्छ।",
"यसको अर्थ agent लाई असीमित अधिकार दिनुपर्छ भन्ने होइन। कुन फाइल पढ्न पाउने, कुन प्रणालीमा लेख्न पाउने र कुन काममा मानिसको स्वीकृति चाहिने भन्ने कुरा पहिले नै निर्धारण गर्नुपर्छ।"
]),
("उद्योगमा AI को प्रयोग", [
"व्यवसायहरूले AI लाई ग्राहक सेवा, कागजात प्रशोधन, बिक्री सहयोग, inventory विश्लेषण र आन्तरिक ज्ञान खोजीमा प्रयोग गर्न सक्छन्। उदाहरणका लागि, लामो कागजातबाट मुख्य बुँदा निकाल्ने वा ग्राहकको अनुरोध सही विभागमा पठाउने काममा AI सहयोगी हुन सक्छ।",
"उद्योगअनुसार आवश्यकता फरक हुन्छ। खुद्रा व्यापारमा उत्पादन विवरण र ग्राहकका प्रश्न उपयोगी हुन सक्छन्; logistics मा route र कागजातको विश्लेषण महत्त्वपूर्ण हुन सक्छ; उत्पादन क्षेत्रमा गुणस्तर जाँच र मर्मतसम्बन्धी जानकारी सहयोगी हुन सक्छ।",
"यसको अर्थ सबै कर्मचारीलाई हटाउनु होइन। राम्रो प्रयोग भनेको दोहोरिने काम घटाएर मानिसलाई निर्णय, सम्बन्ध, सेवा र सिर्जनात्मक काममा बढी समय दिनु हो।"
]),
("AI को अदृश्य पूर्वाधार", [
"हामीले स्क्रिनमा देख्ने AI अनुभवको पछाडि ठूलो प्राविधिक संरचना हुन्छ। यी प्रणालीहरू चलाउन शक्तिशाली चिप, मेमोरी, नेटवर्क, डाटा सेन्टर, storage र cloud infrastructure चाहिन्छ।",
"प्रशिक्षण र दैनिक प्रयोगका आवश्यकता फरक हुन सक्छन्। ठूलो मोडेल तयार पार्न धेरै computing क्षमता आवश्यक पर्न सक्छ, जबकि प्रयोगकर्ताले प्रश्न सोध्दा उत्तर दिन पनि server, networking र ऊर्जा चाहिन्छ।",
"त्यसैले AI को भविष्य software मात्र होइन, hardware र infrastructure को कथा पनि हो। कुनै सेवा रोज्दा गति, लागत, गोपनीयता र आवश्यक क्षमताबीच सन्तुलन हेर्नुपर्छ।"
]),
("ऊर्जा, लागत र दक्षता", [
"AI को विस्तारसँगै ऊर्जा, cooling, पानी, hardware लागत र efficiency बारे प्रश्न उठिरहेका छन्। डाटा सेन्टर सञ्चालन गर्दा computing उपकरण मात्र होइन, ताप व्यवस्थापन र भरपर्दो विद्युत् आपूर्ति पनि महत्त्वपूर्ण हुन्छ।",
"कुनै मोडेल ठूलो हुनु नै हरेक कामका लागि उत्तम हुनु होइन। सामान्य वर्गीकरण वा छोटो सारांशका लागि सानो र कम खर्चिलो मोडेल पर्याप्त हुन सक्छ; जटिल विश्लेषणका लागि बढी क्षमताको मोडेल चाहिन सक्छ।",
"कम्पनीहरूले केवल ठूलो मोडेल बनाउने होइन, कम लागतमा राम्रो परिणाम दिने प्रणाली पनि खोज्नुपर्छ। प्रयोगकर्ताले पनि आफ्नो कामका लागि आवश्यक क्षमताअनुसार उपयुक्त मोडेल रोज्नुपर्छ।"
]),
("सुरक्षा र जिम्मेवार प्रयोग", [
"AI प्रयोग गर्दा privacy, data access, copyright, गलत सूचना र सुरक्षा जोखिमलाई बेवास्ता गर्न मिल्दैन। कुनै प्रणालीले गलत उत्तर आत्मविश्वासका साथ दिन सक्छ, त्यसैले महत्त्वपूर्ण तथ्य सधैँ विश्वसनीय स्रोतबाट जाँच्नुपर्छ।",
"संवेदनशील कागजात सार्वजनिक उपकरणमा राख्नुअघि संस्थाको नीति जाँच्नुहोस्। Agent लाई आवश्यक न्यूनतम अनुमति मात्र दिनुहोस्, कामको log राख्नुहोस् र प्रयोग भएको data कहाँ जान्छ भन्ने बुझ्नुहोस्।",
"पैसा पठाउने, सम्झौता गर्ने, ग्राहकलाई सन्देश पठाउने वा अभिलेख परिवर्तन गर्ने जस्ता काममा मानव समीक्षा राख्नुहोस्। सुरक्षित AI भनेको AI लाई रोक्नु मात्र होइन, सही सीमा र जवाफदेहिता तय गर्नु हो।"
]),
("व्यवसायको एउटा व्यावहारिक workflow", [
"एउटा सरल business workflow हेरौँ। पहिलो चरणमा ग्राहकले वेबसाइटमा inquiry फाराम भर्छ। प्रणालीले नाम, सम्पर्क विवरण र ग्राहकको प्रश्न सुरक्षित रूपमा प्राप्त गर्छ।",
"दोस्रो चरणमा AI ले inquiry लाई sales, support वा general question भनेर वर्गीकरण गर्छ। तेस्रो चरणमा उपलब्ध जानकारीका आधारमा जवाफको draft तयार गर्छ र आवश्यक परे कर्मचारीलाई थप विवरण माग्न सुझाव दिन्छ।",
"चौथो चरणमा कर्मचारीले draft समीक्षा गरेर approve गर्छ। अन्तिम चरणमा स्वीकृत विवरण CRM मा सुरक्षित हुन्छ र जिम्मेवार व्यक्तिलाई follow-up task देखिन्छ।",
"यसरी एउटा सानो workflow ले प्रतिक्रिया व्यवस्थित बनाउन सक्छ। सुरुमा एउटा मात्र प्रक्रिया छान्नुहोस्, काम गर्न लागेको समय मापन गर्नुहोस् र गल्तीको दर पनि जाँच्नुहोस्।"
]),
("भविष्यका सीप र अवसर", [
"भविष्यमा prompt लेख्न जान्नु मात्र पर्याप्त नहुन सक्छ। समस्या पहिचान, data literacy, workflow design, critical thinking, communication र AI output जाँच्ने क्षमता झन् महत्त्वपूर्ण हुनेछन्।",
"कुन काम स्वचालित गर्न मिल्छ र कुन काममा मानवीय निर्णय आवश्यक छ भन्ने छुट्याउन सक्नु पनि महत्त्वपूर्ण सीप हो। AI ले तयार गरेको सामग्रीलाई जस्ताको तस्तै स्वीकार गर्नुको सट्टा प्रमाण, सन्दर्भ र गुणस्तर जाँच्नुपर्छ।",
"साना व्यवसायले पनि ठूलो लगानीबिना एउटा सानो, स्पष्ट र मापन गर्न सकिने प्रयोगबाट सुरु गर्न सक्छन्। उदाहरणका लागि, बारम्बार सोधिने प्रश्नको draft, बैठकको सारांश वा inquiry वर्गीकरणबाट सुरु गर्न सकिन्छ।"
]),
("तीन कुरा सम्झनुहोस्", [
"आजका मुख्य कुरा तीनवटा छन्। पहिलो, AI लाई वास्तविक कामसँग जोड्नुहोस्; केवल रमाइलो प्रयोगमा सीमित नराख्नुहोस्। दोस्रो, जोखिम भएका काममा मानव नियन्त्रण र स्पष्ट अनुमति राख्नुहोस्।",
"तेस्रो, परिणाम मापन गर्नुहोस्। समय कति बच्यो, उत्तरको गुणस्तर कस्तो भयो, गल्ती कति भए र ग्राहकको अनुभवमा के परिवर्तन आयो भन्ने कुरा हेर्नुहोस्।",
"AI बुझौँ, प्रयोग गरौँ, भविष्य निर्माण गरौँ। नयाँ प्रविधिलाई जिज्ञासा, प्रमाण र जिम्मेवारीका साथ अपनाऔँ। यो हो GLOBAL AI WORLD — UNDERSTAND AI. USE AI. BUILD THE FUTURE."
])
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
