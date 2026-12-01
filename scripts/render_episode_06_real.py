#!/usr/bin/env python3
"""Render real Commons footage with locally synthesized CC0 Nepali Piper narration."""
import json, subprocess
from pathlib import Path
from render_episode_06 import SCENES, ROOT, OUT, duration, stamp

MODEL=ROOT/"build"/"voice"/"ne_NP-chitwan-medium.onnx"
CONFIG=ROOT/"build"/"voice"/"ne_NP-chitwan-medium.onnx.json"
def run(cmd):
 subprocess.run(cmd,check=True,stdout=subprocess.DEVNULL,stderr=subprocess.PIPE)
def main():
 if not MODEL.is_file() or not CONFIG.is_file():
  raise RuntimeError("CC0 Nepali Piper voice model is missing.")
 footage=json.loads((OUT/"footage_credits.json").read_text(encoding="utf-8"))
 by_scene={}
 for item in footage:
  idx=int(Path(item["path"]).name.split("_",1)[0])
  by_scene.setdefault(idx,[]).append(ROOT/item["path"])
 if len(by_scene)<len(SCENES): raise RuntimeError("Verified moving footage missing for one or more scenes.")
 (OUT/"audio").mkdir(parents=True,exist_ok=True)
 scene_videos=[]; audio_files=[]; subtitles=[]; timeline=0.0
 for si,(title,sentences) in enumerate(SCENES,1):
  sentence_audio=[]; scene_len=0.0
  for sj,sentence in enumerate(sentences,1):
   wav=OUT/"audio"/f"piper_s{si:02d}_{sj:02d}.wav"
   proc=subprocess.run(["piper","--model",str(MODEL),"--config",str(CONFIG),"--output_file",str(wav)],
      input=sentence,text=True,capture_output=True)
   if proc.returncode: raise RuntimeError(f"Piper TTS failed: {proc.stderr[-1000:]}")
   d=duration(wav); sentence_audio.append((wav,d,sentence)); scene_len+=d
  listfile=OUT/f"piper_audio_scene_{si:02d}.txt"
  listfile.write_text("".join(f"file '{p.resolve()}'\n" for p,_,_ in sentence_audio),encoding="utf-8")
  aud=OUT/f"piper_scene_{si:02d}.wav"
  run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listfile),"-c:a","pcm_s16le",str(aud)])
  audio_files.append(aud)
  clips=by_scene[si]; concat=[]; remaining=scene_len
  for ci,clip in enumerate(clips):
   if remaining<=0: break
   take=min(remaining,duration(clip))
   out=OUT/f"real_scene_{si:02d}_clip_{ci:02d}.mp4"
   run(["ffmpeg","-y","-i",str(clip),"-t",f"{take:.3f}","-vf","scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p","-an","-c:v","libx264","-preset","veryfast","-crf","22","-movflags","+faststart",str(out)])
   concat.append(out); remaining-=take
  if remaining>0: raise RuntimeError(f"Verified CC0/Public Domain footage for scene {si} is {remaining:.1f}s short; refusing to freeze or loop clips.")
  listv=OUT/f"real_scene_{si:02d}_videos.txt"
  listv.write_text("".join(f"file '{p.resolve()}'\n" for p in concat),encoding="utf-8")
  sv=OUT/f"real_scene_{si:02d}.mp4"
  run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listv),"-c","copy",str(sv)])
  scene_videos.append(sv)
  cursor=timeline
  for wav,d,sentence in sentence_audio:
   subtitles.append(f"{len(subtitles)+1}\n{stamp(cursor)} --> {stamp(cursor+d)}\n{sentence}\n"); cursor+=d
  timeline+=scene_len
 vlist=OUT/"real_videos.txt"; vlist.write_text("".join(f"file '{p.resolve()}'\n" for p in scene_videos),encoding="utf-8")
 alist=OUT/"real_audios.txt"; alist.write_text("".join(f"file '{p.resolve()}'\n" for p in audio_files),encoding="utf-8")
 run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(vlist),"-c","copy",str(OUT/"real_picture.mp4")])
 run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(alist),"-c:a","aac","-b:a","192k",str(OUT/"real_narration.m4a")])
 srt=OUT/"real_subtitles.srt"; srt.write_text("\n".join(subtitles),encoding="utf-8")
 final=ROOT/"GLOBAL-AI-WORLD-Episode-06-REAL-FOOTAGE.mp4"
 run(["ffmpeg","-y","-i",str(OUT/"real_picture.mp4"),"-i",str(OUT/"real_narration.m4a"),"-vf",f"subtitles={srt}:force_style='FontName=Noto Sans Devanagari,FontSize=22,Outline=2,Shadow=1,Alignment=2,MarginV=60'","-map","0:v:0","-map","1:a:0","-c:v","libx264","-preset","medium","-crf","20","-pix_fmt","yuv420p","-r","30","-c:a","aac","-b:a","192k","-shortest","-movflags","+faststart",str(final)])
 (ROOT/"build"/"VOICE_CREDITS.txt").write_text("Narration: locally synthesized Nepali male voice ne_NP-chitwan-medium using Piper TTS. Voice model dataset license: CC0. Model card and license reference: https://github.com/OHF-Voice/piper1-gpl/blob/main/docs/COMMERCIAL_USE.md\nNote: synthetic TTS voice, not a human recording.\n",encoding="utf-8")
 print(f"Rendered documentary: {final}; duration={timeline:.1f}s; verified footage clips={len(footage)}")
if __name__=="__main__": main()
