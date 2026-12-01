#!/usr/bin/env python3
"""Render Episode 06 with real moving Wikimedia Commons footage and Nepali narration."""
import asyncio, json, subprocess
from pathlib import Path
import edge_tts
from render_episode_06 import SCENES, ROOT, OUT, FPS, VOICE, duration, stamp

def run(cmd):
 subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
async def main():
 footage=json.loads((OUT/"footage_credits.json").read_text(encoding="utf-8"))
 by_scene={}
 for item in footage:
  # filenames begin with the scene index
  idx=int(Path(item["path"]).name.split("_",1)[0])
  by_scene.setdefault(idx,[]).append(ROOT/item["path"])
 if len(by_scene)<len(SCENES): raise RuntimeError("Real footage is missing for one or more scenes.")
 (OUT/"audio").mkdir(parents=True,exist_ok=True)
 scene_videos=[]; audio_files=[]; subtitles=[]; timeline=0.0
 for si,(title,sentences) in enumerate(SCENES,1):
  sentence_audio=[]; scene_len=0.0
  for sj,sentence in enumerate(sentences,1):
   mp3=OUT/"audio"/f"real_s{si:02d}_{sj:02d}.mp3"
   await edge_tts.Communicate(sentence,VOICE,rate="+0%").save(str(mp3))
   d=duration(mp3); sentence_audio.append((mp3,d,sentence)); scene_len+=d
  listfile=OUT/f"real_audio_scene_{si:02d}.txt"
  listfile.write_text("".join(f"file '{p.resolve()}'\n" for p,_,_ in sentence_audio),encoding="utf-8")
  aud=OUT/f"real_scene_{si:02d}.m4a"
  run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listfile),"-c:a","aac","-b:a","192k",str(aud)])
  audio_files.append(aud)
  clips=by_scene[si]
  concat=[]
  remaining=scene_len
  for ci,clip in enumerate(clips):
   if remaining<=0: break
   clipdur=duration(clip)
   take=min(remaining,clipdur)
   out=OUT/f"real_scene_{si:02d}_clip_{ci:02d}.mp4"
   run(["ffmpeg","-y","-i",str(clip),"-t",f"{take:.3f}","-vf","scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p","-an","-c:v","libx264","-preset","veryfast","-crf","22","-movflags","+faststart",str(out)])
   concat.append(out); remaining-=take
  if remaining>0:
   raise RuntimeError(f"Footage for scene {si} is {remaining:.1f}s too short; refusing to loop or freeze stock video.")
  listv=OUT/f"real_scene_{si:02d}_videos.txt"
  listv.write_text("".join(f"file '{p.resolve()}'\n" for p in concat),encoding="utf-8")
  sv=OUT/f"real_scene_{si:02d}.mp4"
  run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listv),"-c","copy",str(sv)])
  scene_videos.append(sv)
  cursor=timeline
  for mp3,d,sentence in sentence_audio:
   subtitles.append(f"{len(subtitles)+1}\n{stamp(cursor)} --> {stamp(cursor+d)}\n{sentence}\n"); cursor+=d
  timeline+=scene_len
 vlist=OUT/"real_videos.txt"; vlist.write_text("".join(f"file '{p.resolve()}'\n" for p in scene_videos),encoding="utf-8")
 alist=OUT/"real_audios.txt"; alist.write_text("".join(f"file '{p.resolve()}'\n" for p in audio_files),encoding="utf-8")
 run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(vlist),"-c","copy",str(OUT/"real_picture.mp4")])
 run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(alist),"-c:a","aac","-b:a","192k",str(OUT/"real_narration.m4a")])
 srt=OUT/"real_subtitles.srt"; srt.write_text("\n".join(subtitles),encoding="utf-8")
 final=ROOT/"GLOBAL-AI-WORLD-Episode-06-REAL-FOOTAGE.mp4"
 run(["ffmpeg","-y","-i",str(OUT/"real_picture.mp4"),"-i",str(OUT/"real_narration.m4a"),"-vf",f"subtitles={srt}:force_style='FontName=Noto Sans Devanagari,FontSize=22,Outline=2,Shadow=1,Alignment=2,MarginV=60'","-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(final)])
 print(f"Rendered real-footage documentary: {final}; duration={timeline:.1f}s; source clips={len(footage)}")
if __name__=="__main__": asyncio.run(main())
