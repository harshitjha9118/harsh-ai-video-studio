import os, subprocess as s
from pathlib import Path
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
def run(*args): s.run(args,check=True)
p=Path("output"); p.mkdir(exist_ok=True)
topic=os.environ["TOPIC"]
mid="Qwen/Qwen2.5-0.5B-Instruct"
t=AutoTokenizer.from_pretrained(mid)
m=AutoModelForCausalLM.from_pretrained(mid)
x=t(t.apply_chat_template([{"role":"user","content":"Write only a 60-word Hindi Devanagari narration for a tech short about: "+topic}],tokenize=False,add_generation_prompt=True),return_tensors="pt")
with torch.inference_mode(): y=m.generate(**x,max_new_tokens=180,do_sample=False)
script=t.decode(y[0][x.input_ids.shape[1]:],skip_special_tokens=True).strip()
if not script: raise ValueError("Empty script")
(p/"script.txt").write_text(script)
run("edge-tts","--voice",os.environ["VOICE"],"--text",script,"--write-media",str(p/"voice.mp3"),"--write-subtitles",str(p/"voice.srt"))
root=Path("cpp-3d-styles/examples/wet-enamel")
run("c++","-std=c++20","-O3","-pthread",str(root/"main.cpp"),"-o","lamp")
with s.Popen(["./lamp","all","480"],stdout=s.PIPE) as proc:
    run("ffmpeg","-y","-f","image2pipe","-framerate","24","-i","pipe:0","-an","-c:v","libx264","-pix_fmt","yuv420p","loop.mp4") if False else s.run(["ffmpeg","-y","-f","image2pipe","-framerate","24","-i","pipe:0","-an","-c:v","libx264","-pix_fmt","yuv420p","loop.mp4"],stdin=proc.stdout,check=True)
    if proc.wait(): raise RuntimeError("Renderer failed")
run("ffmpeg","-y","-stream_loop","-1","-i","loop.mp4","-i",str(p/"voice.mp3"),"-vf","scale=720:1280:force_original_aspect_ratio=decrease,pad=720:1280:(ow-iw)/2:(oh-ih)/2,subtitles=output/voice.srt:force_style='FontName=Noto Sans Devanagari,FontSize=18,Alignment=2,MarginV=40',fps=30","-map","0:v","-map","1:a","-c:v","libx264","-preset","veryfast","-c:a","aac","-shortest","-movflags","+faststart",str(p/"final.mp4"))
run("ffprobe","-v","error","-show_streams",str(p/"final.mp4"))
