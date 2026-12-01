#!/usr/bin/env python3
"""Fetch openly licensed real video footage from Wikimedia Commons for Episode 06."""
import json, re, subprocess, time
from pathlib import Path
from urllib.parse import urlencode
import requests

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"build"/"footage"
OUT.mkdir(parents=True,exist_ok=True)
API="https://commons.wikimedia.org/w/api.php"
HEADERS={"User-Agent":"GLOBAL-AI-WORLD-Episode06/1.0 (documentary video production)"}
TOPICS=[
 ("01_ai_agents","office workers computer"),
 ("02_industry","industrial robot factory"),
 ("03_business","warehouse logistics workers"),
 ("04_datacenter","data center server racks"),
 ("05_energy","power station cooling infrastructure"),
 ("06_security","cyber security computer operations"),
 ("07_workflow","business office computer customer service"),
 ("08_skills","students computer training classroom"),
 ("09_closing","technology city night"),
]
def probe(path):
 try:
  p=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)],capture_output=True,text=True,check=True)
  return float(p.stdout.strip())
 except Exception: return 0
def main():
 manifest=[]
 for idx,(slug,query) in enumerate(TOPICS,1):
  params={"action":"query","format":"json","generator":"search","gsrsearch":f"filetype:video {query}","gsrnamespace":6,"gsrlimit":12,"prop":"imageinfo","iiprop":"url|extmetadata","iiurlwidth":1280}
  data=requests.get(API,params=params,headers=HEADERS,timeout=40).json()
  pages=list(data.get("query",{}).get("pages",{}).values())
  chosen=[]
  for page in pages:
   info=(page.get("imageinfo") or [{}])[0]
   url=info.get("url","")
   if not url.lower().endswith((".mp4",".webm",".ogv",".ogg")): continue
   title=page.get("title","")
   safe=re.sub(r"[^A-Za-z0-9_-]+","_",title)[:70]
   path=OUT/f"{idx:02d}_{len(chosen)+1}_{safe}{Path(url.split('?')[0]).suffix.lower()}"
   try:
    with requests.get(url,headers=HEADERS,stream=True,timeout=90) as resp:
     resp.raise_for_status()
     with path.open("wb") as f:
      for chunk in resp.iter_content(1024*1024):
       if chunk: f.write(chunk)
    dur=probe(path)
    if dur < 5 or path.stat().st_size < 150000:
     path.unlink(missing_ok=True); continue
    meta=info.get("extmetadata",{})
    def val(k):
     return re.sub("<[^>]+>","",meta.get(k,{}).get("value","")).strip()
    chosen.append({"path":str(path.relative_to(ROOT)),"title":title,"duration":dur,"source":info.get("descriptionurl",""),"artist":val("Artist") or "Wikimedia Commons contributor","license":val("LicenseShortName") or "See source page"})
    if len(chosen)>=2: break
   except Exception:
    path.unlink(missing_ok=True)
  if not chosen:
   raise RuntimeError(f"No usable real video footage found for required scene: {query}")
  manifest.extend(chosen)
  print(f"{slug}: selected {len(chosen)} real footage clip(s)")
  time.sleep(1)
 (ROOT/"build"/"footage_credits.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
 (ROOT/"build"/"FOOTAGE_CREDITS.txt").write_text("\n".join(f'{x["title"]} — {x["artist"]} — {x["license"]} — {x["source"]}' for x in manifest)+"\n",encoding="utf-8")
 print(f"Fetched {len(manifest)} real footage clips.")
if __name__=="__main__": main()
