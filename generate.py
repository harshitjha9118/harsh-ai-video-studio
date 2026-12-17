import os, subprocess as s
from pathlib import Path
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
def run(*args): s.run(args,check=True)
p=Path("output"); p.mkdir(exist_ok=True)
topic=os.environ["TOPIC"]
mid="Qwen/Qwen2.5-1.5B-Instruct"
t=AutoTokenizer.from_pretrained(mid)
m=AutoModelForCausalLM.from_pretrained(mid)
x=t(t.apply_chat_template([{"role":"user","content":"Write only a factual 65-word Hindi Devanagari narration for a tech short. Start with a compelling question, give actionable steps, end with a short subscribe CTA. No headings or stage directions. Topic: "+topic}],tokenize=False,add_generation_prompt=True),return_tensors="pt")
with torch.inference_mode(): y=m.generate(**x,max_new_tokens=180,do_sample=False)
script=t.decode(y[0][x.input_ids.shape[1]:],skip_special_tokens=True).strip()
if not script: raise ValueError("Empty script")
(p/"script.txt").write_text(script)
run("edge-tts","--voice",os.environ["VOICE"],"--text",script,"--write-media",str(p/"voice.mp3"),"--write-subtitles",str(p/"voice.srt"))
keywords=topic.lower()
mode="cyber" if any(k in keywords for k in ["cyber","security","password","hack","scam","सुरक्षा","पासवर्ड","फ्रॉड"]) else "ai" if any(k in keywords for k in ["ai "," ai","chatgpt","robot","gemini","एआई","रोबोट"]) or keywords.startswith("ai") else "android"
run("c++","-std=c++20","-O3","scene.cpp","-o","scene")
with s.Popen(["./scene",mode],stdout=s.PIPE) as proc:
    s.run(["ffmpeg","-y","-f","image2pipe","-framerate","24","-i","pipe:0","-an","-c:v","libx264","-pix_fmt","yuv420p","loop.mp4"],stdin=proc.stdout,check=True)
    if proc.wait(): raise RuntimeError("Renderer failed")
run("ffmpeg","-y","-stream_loop","-1","-i","loop.mp4","-i",str(p/"voice.mp3"),"-vf","scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,subtitles=output/voice.srt:force_style='FontName=Noto Sans Devanagari,FontSize=20,Alignment=2,MarginV=48,PrimaryColour=&H0000FFFF,OutlineColour=&H00000000,Outline=2,Bold=1',fps=30","-map","0:v","-map","1:a","-c:v","libx264","-preset","veryfast","-c:a","aac","-shortest","-movflags","+faststart",str(p/"final.mp4"))
run("ffprobe","-v","error","-show_streams",str(p/"final.mp4"))
