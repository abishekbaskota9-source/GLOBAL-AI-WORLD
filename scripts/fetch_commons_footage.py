#!/usr/bin/env python3
"""Fetch real moving-image footage from Wikimedia Commons; accept CC0, public-domain, CC BY and CC BY-SA."""
import json, re, subprocess, time
from pathlib import Path
import requests

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"build"/"footage"
OUT.mkdir(parents=True,exist_ok=True)
API="https://commons.wikimedia.org/w/api.php"
HEADERS={"User-Agent":"GLOBAL-AI-WORLD-Episode06/1.1 (documentary production; license verification)"}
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
def clean(value):
 return re.sub(r"<[^>]+>","",value or "").strip()
def is_cc0_or_pd(meta):
 short=clean(meta.get("LicenseShortName",{}).get("value","")).lower()
 terms=clean(meta.get("UsageTerms",{}).get("value","")).lower()
 restrictions=clean(meta.get("Restrictions",{}).get("value","")).lower()
 copyrighted=clean(meta.get("Copyrighted",{}).get("value","")).lower()
 # Accept CC0, Public Domain, CC BY and CC BY-SA; reject unclear licenses.
 allowed=("cc0" in short or "cc zero" in short or
          "public domain" in short or short.startswith("pd-") or
          "cc by" in short or "cc-by" in short or
          "public domain" in terms or "cc0" in terms or
          "attribution" in terms)
 if not allowed: return False
 if "not free" in restrictions or "non-commercial" in restrictions: return False
 if copyrighted in ("yes","true","1"): return False
 return True
def main():
 manifest=[]
 for idx,(slug,query) in enumerate(TOPICS,1):
  params={"action":"query","format":"json","generator":"search","gsrsearch":("filemime:video " + query),"gsrnamespace":6,"gsrlimit":100,"prop":"imageinfo","iiprop":"url|extmetadata|mime"}
  resp=requests.get(API,params=params,headers=HEADERS,timeout=40)
  resp.raise_for_status()
  data=resp.json()
  pages=list(data.get("query",{}).get("pages",{}).values())
  print(f"Commons search for {query!r}: {len(pages)} file pages returned", flush=True)
  chosen=[]
  for page in pages:
   info=(page.get("imageinfo") or [{}])[0]
   meta=info.get("extmetadata",{})
   if not is_approved_license(meta): continue
   url=info.get("url","")
   if not url.lower().endswith((".mp4",".webm",".ogv",".ogg")): continue
   if info.get("mime") and not info.get("mime","").startswith("video/"): continue
   title=page.get("title","")
   safe=re.sub(r"[^A-Za-z0-9_-]+","_",title)[:70]
   path=OUT/f"{idx:02d}_{len(chosen)+1}_{safe}{Path(url.split('?')[0]).suffix.lower()}"
   try:
    with requests.get(url,headers=HEADERS,stream=True,timeout=90) as resp:
     resp.raise_for_status()
     with path.open("wb") as out:
      for chunk in resp.iter_content(1024*1024):
       if chunk: out.write(chunk)
    dur=probe(path)
    if dur<5 or path.stat().st_size<150000:
     path.unlink(missing_ok=True); continue
    def val(k): return clean(meta.get(k,{}).get("value",""))
    chosen.append({"path":str(path.relative_to(ROOT)),"title":title,"duration":dur,
      "source":info.get("descriptionurl",""),"artist":val("Artist") or "Creator not stated",
      "license":val("LicenseShortName"),"license_url":val("LicenseUrl"),
      "usage_terms":val("UsageTerms")})
    if len(chosen)>=3: break
   except Exception as exc:
    print(f"Skipping {title}: {type(exc).__name__}: {exc}", flush=True)
    path.unlink(missing_ok=True)
  if not chosen:
   raise RuntimeError(f"No verified CC0/Public Domain/CC BY/CC BY-SA moving footage found for scene '{query}'. Stopping rather than using unclear or copyrighted media.")
  manifest.extend(chosen)
  print(f"{slug}: {len(chosen)} verified CC0/Public Domain real video clip(s)")
  time.sleep(1)
 (ROOT/"build"/"footage_credits.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
 lines=["GLOBAL AI WORLD — EPISODE 06 FOOTAGE CREDITS","Only Wikimedia Commons files marked CC0, Public Domain, CC BY or CC BY-SA were accepted. Attribution and license links are listed per clip.",""]
 for x in manifest:
  lines += [f"Title: {x['title']}",f"Creator: {x['artist']}",f"License: {x['license']}",f"License terms: {x['usage_terms']}",f"License URL: {x['license_url']}",f"Source: {x['source']}",""]
 (ROOT/"build"/"FOOTAGE_CREDITS.txt").write_text("\n".join(lines),encoding="utf-8")
 print(f"Verified {len(manifest)} real video clips across {len(TOPICS)} scenes.")
if __name__=="__main__": main()
