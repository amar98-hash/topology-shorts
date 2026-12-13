"""Render an episode and copy the MP4 to a predictable export path."""
import argparse
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
p = argparse.ArgumentParser()
p.add_argument("--scene", default="Homeomorphism")
p.add_argument("--file", default="scenes.py")
p.add_argument("--mode", choices=("preview", "final"), default="preview")
p.add_argument("--open", action="store_true", help="Open the rendered video")
a = p.parse_args()
resolution, fps = ("540,960", "30") if a.mode == "preview" else ("1080,1920", "60")
media = ROOT / "media" / a.mode
output = f"{a.scene}_{a.mode}"
cmd = [sys.executable,"-m","manim","render","--config_file",str(ROOT/"manim.cfg"),"-r",resolution,"--fps",fps,"--media_dir",str(media),"-o",output]
if a.open:
    cmd.append("-p")
cmd += [str(ROOT/a.file),a.scene]
# Remove only matching prior final files, not cached partial movies.
for old in media.rglob(output+".mp4"):
    old.unlink()
subprocess.run(cmd,cwd=ROOT,check=True)
files = list(media.rglob(output+".mp4"))
if len(files) != 1:
    raise SystemExit(f"Expected one rendered MP4, found {files}")
exports = ROOT/"exports"
exports.mkdir(exist_ok=True)
dest = exports/(output+".mp4")
shutil.copy2(files[0],dest)
print(f"Export: {dest}")
