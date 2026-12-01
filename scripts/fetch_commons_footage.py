#!/usr/bin/env python3
"""Fetch real moving-image footage from Wikimedia Commons with verified reuse licenses."""
import json, re, subprocess, time
from pathlib import Path
import requests

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/"build"/"footage"
OUT.mkdir(parents=True,exist_ok=True)
API="https://commons.wikimedia.org/w/api.php"
HEADERS={"User-Agent":"GLOBAL-AI-WORLD-Episode06/1.2 (documentary production; license verification)"}
TOPICS=[
 ("01_ai_agents","office workers computer",["office work","people using computers","business meeting"]),
 ("02_industry","industrial robot factory",["industrial robots","factory production line","manufacturing"]),
 ("03_business","warehouse logistics workers",["warehouse workers","logistics warehouse","distribution center"]),
 ("04_datacenter","data center server racks",["server room","data center","computer servers"]),
 ("05_energy","power station cooling infrastructure",["power plant","wind turbines","solar power station"]),
 ("06_security","cyber security computer operations",["computer security","network operations center","computer operators"]),
 ("07_workflow","business office computer customer service",["customer service office","call center","office work"]),
 ("08_skills","students computer training classroom",["students computer classroom","computer training","university students"]),
 ("09_closing","technology city night",["city skyline night","technology city","urban traffic night"]),
]
def probe(path):
 try:
  p=subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",str(path)],capture_output=True,text=True,check=True)
  return float(p.stdout.strip())
 except Exception: return 0
def clean(value):
 return re.sub(r"<[^>]+>","",value or "").strip()
def license_info(meta):
 short=clean(meta.get("LicenseShortName",{}).get("value","")).lower()
 restrictions=clean(meta.get("Restrictions",{}).get("value","")).lower()
 copyrighted=clean(meta.get("Copyrighted",{}).get("value","")).lower()
 # Match explicit license labels only; do not infer a license from generic attribution wording.
 approved=("cc0" in short or "cc zero" in short or "public domain" in short or
           short.startswith("pd-") or short.startswith("cc by") or short.startswith("cc-by"))
 if not approved or "non-commercial" in restrictions or "not free" in restrictions:
  return False
 if copyrighted in ("yes","true","1"):
  return False
 return True
def search_pages(session, query):
 params={"action":"query","format":"json","generator":"search",
         "gsrsearch":"filemime:video " + query,"gsrnamespace":6,"gsrlimit":100,
         "prop":"imageinfo","iiprop":"url|extmetadata|mime"}
 r=session.get(API,params=params,headers=HEADERS,timeout=45)
 r.raise_for_status()
 return list(r.json().get("query",{}).get("pages",{}).values())
def main():
 session=requests.Session()
 manifest=[]
 for idx,(slug,query,alternates) in enumerate(TOPICS,1):
  chosen=[]
  seen=set()
  # Try specific phrases first, then broader related searches. Never silently use an unverified license.
  for term in [query]+alternates:
   pages=search_pages(session,term)
   print(f"Commons search {term!r}: {len(pages)} file pages",flush=True)
   for page in pages:
    info=(page.get("imageinfo") or [{}])[0]
    meta=info.get("extmetadata",{})
    url=info.get("url","")
    title=page.get("title","")
    if title in seen or not license_info(meta): continue
    if not url.lower().split("?")[0].endswith((".mp4",".webm",".ogv",".ogg")): continue
    if info.get("mime") and not info.get("mime","").startswith("video/"): continue
    seen.add(title)
    safe=re.sub(r"[^A-Za-z0-9_-]+","_",title)[:70]
    suffix=Path(url.split("?")[0]).suffix.lower()
    path=OUT/f"{idx:02d}_{len(chosen)+1}_{safe}{suffix}"
    try:
     with session.get(url,headers=HEADERS,stream=True,timeout=(20,120)) as resp:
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
     print(f"Accepted {title} — {val('LicenseShortName')}",flush=True)
     if len(chosen)>=3: break
    except Exception as exc:
     print(f"Skipping {title}: {type(exc).__name__}: {exc}",flush=True)
     path.unlink(missing_ok=True)
   if len(chosen)>=3: break
   time.sleep(0.4)
  if not chosen:
   raise RuntimeError(f"No verified CC0/Public Domain/CC BY/CC BY-SA moving footage found for scene '{query}'.")
  manifest.extend(chosen)
  print(f"{slug}: {len(chosen)} verified moving clip(s)",flush=True)
  time.sleep(0.5)
 (ROOT/"build"/"footage_credits.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
 lines=["GLOBAL AI WORLD — EPISODE 06 FOOTAGE CREDITS",
 "Only verified CC0, Public Domain, CC BY or CC BY-SA files are included.",
 "CC BY / CC BY-SA files require attribution; retain the license terms. Cropping, trimming and formatting edits may be applied.", ""]
 for x in manifest:
  lines += [f"Title: {x['title']}",f"Creator: {x['artist']}",f"License: {x['license']}",
            f"License terms: {x['usage_terms']}",f"License URL: {x['license_url']}",f"Source: {x['source']}",""]
 (ROOT/"build"/"FOOTAGE_CREDITS.txt").write_text("\n".join(lines),encoding="utf-8")
 print(f"Verified {len(manifest)} real moving video clips across {len(TOPICS)} scenes.")
if __name__=="__main__": main()
