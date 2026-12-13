"""Check Python, Manim and optional publishing tools."""
import sys
import shutil
import importlib.metadata
print("Python:", sys.version)
try:
    print("Manim:", importlib.metadata.version("manim"))
    import manim
    print("Manim import: OK")
except Exception as e:
    print("Manim import failed:", e)
    raise SystemExit(1)
missing = []
for tool in ("latex", "dvisvgm", "ffmpeg", "ffprobe", "git"):
    path = shutil.which(tool)
    print(f"{tool}: {path or 'NOT FOUND'}")
    if not path:
        missing.append(tool)
if missing:
    print("Missing tools:", ", ".join(missing))
    raise SystemExit(1)
print("Environment checks passed. Render SmokeTest to verify actual LaTeX and video output.")
