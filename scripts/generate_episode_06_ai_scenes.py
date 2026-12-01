#!/usr/bin/env python3
"""Generate nine short AI-video scene clips with the open-weight LTX-Video model.
Requires a CUDA GPU runner with sufficient VRAM; outputs are not claimed to be CC0.
"""
import json, os
from pathlib import Path
import torch
from diffusers import LTXPipeline
from diffusers.utils import export_to_video

ROOT=Path(__file__).resolve().parents[1]
PROMPTS=ROOT/"production"/"episode-06-ai-scene-prompts.json"
OUT=ROOT/"build"/"ai_scenes"
MODEL=os.getenv("LTX_MODEL_ID","Lightricks/LTX-Video")
def main():
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA GPU is required. Run this workflow on a self-hosted GitHub Actions GPU runner.")
    OUT.mkdir(parents=True,exist_ok=True)
    spec=json.loads(PROMPTS.read_text(encoding="utf-8"))
    pipe=LTXPipeline.from_pretrained(MODEL,torch_dtype=torch.bfloat16)
    pipe.to("cuda")
    manifest=[]
    for scene in spec["scenes"]:
        result=pipe(
            prompt=scene["prompt"],
            negative_prompt="still image, slideshow, frozen frame, flicker, distorted hands, extra fingers, text, subtitles, watermark, logo, low quality",
            width=576,height=1024,num_frames=97,num_inference_steps=30,
            guidance_scale=3.0
        )
        frames=result.frames[0]
        path=OUT/f'{scene["id"]}.mp4'
        export_to_video(frames,str(path),fps=24)
        if not path.exists() or path.stat().st_size<100_000:
            raise RuntimeError(f"Generated scene is missing or too small: {scene['id']}")
        manifest.append({"id":scene["id"],"file":str(path.relative_to(ROOT)),"prompt":scene["prompt"],"model":MODEL})
        print(f"Generated {path}",flush=True)
    (OUT/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf-8")
if __name__=="__main__": main()
