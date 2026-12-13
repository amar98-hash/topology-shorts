"""Validate a vertical video and optionally attach recorded narration."""
import argparse, json, subprocess
from pathlib import Path
p = argparse.ArgumentParser()
p.add_argument("video",type=Path)
p.add_argument("--audio",type=Path)
p.add_argument("--output",type=Path)
a = p.parse_args()
def probe(path):
    return json.loads(subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(path)]))
info = probe(a.video)
v = next(s for s in info["streams"] if s["codec_type"]=="video")
duration = float(info["format"]["duration"])
print(f"{v['width']} x {v['height']}, {v['avg_frame_rate']} fps, {duration:.2f} s, {v['codec_name']}, {v.get('pix_fmt')}")
if v['width']*16 != v['height']*9 or not 59.8<=duration<=60.2:
    raise SystemExit("Expected a 9:16 video of approximately 60 seconds.")
if (v['width'],v['height']) != (1080,1920):
    print("Warning: preview resolution, not final 1080x1920.")
if a.audio:
    audio_duration = float(probe(a.audio)["format"]["duration"])
    if audio_duration > duration + .05:
        raise SystemExit("Narration is longer than the animation. Edit timing first.")
    out = a.output or a.video.with_name(a.video.stem+"_upload.mp4")
    if out.resolve()==a.video.resolve():
        raise SystemExit("Choose a different output file.")
    out.parent.mkdir(parents=True,exist_ok=True)
    subprocess.run(["ffmpeg","-n","-i",str(a.video),"-i",str(a.audio),"-map","0:v:0","-map","1:a:0","-c:v","copy","-c:a","aac","-b:a","192k","-af","apad","-t",f"{duration:.6f}","-movflags","+faststart",str(out)],check=True)
    print("Upload file:",out)
