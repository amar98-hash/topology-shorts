# Topology Shorts Studio

**Theme:** clean light theme (white background, black text, dark accent colors).

A reusable 9:16 Manim Community Edition animation project for visual topology and mathematical physics. Windows PowerShell + VS Code + Python 3.12 + uv. Episode 001: a circle and square boundary, with an explicit homeomorphism.

## Install on Windows

In PowerShell, run (skip already installed programs):

```powershell
winget install --id astral-sh.uv -e
winget install --id MiKTeX.MiKTeX -e
winget install --id Gyan.FFmpeg -e
winget install --id Git.Git -e
winget install --id Microsoft.VisualStudioCode -e
```

Open a new terminal after installation. In MiKTeX Console, update the package database and enable automatic installation of missing packages (or approve prompts during the first MathTex render). No separate FFmpeg installation is generally needed for Manim's internal encoder; this project uses its CLI for audio and validation. If winget IDs change, use the official installers at https://docs.manim.community/en/stable/installation.html and https://ffmpeg.org/download.html.

From the extracted project directory:

```powershell
uv python install 3.12
uv sync
uv run python tools/doctor.py
uv run python tools/render.py --scene SmokeTest --mode preview --open
code .
```

Install the Microsoft Python and Pylance VS Code extensions. Select `.venv/Scripts/python.exe` as your interpreter. `uv sync` creates the virtual environment and lockfile; commit the lockfile to Git after the first successful sync.

## Render

```powershell
uv run python tools/render.py --mode preview --open
uv run python tools/render.py --mode final
uv run python tools/publish.py exports/Homeomorphism_final.mp4
```

Preview: 540x960 @30 fps. Final: 1080x1920 @60 fps. Both 9:16. All render paths are under `media/`; copies appear in `exports/`. VS Code Ctrl+Shift+B runs the preview task. The Cairo renderer is the default for reliable 2D math. The scene runs for 60 seconds by construction.

## Narration / captions

Read `episodes/001_homeomorphism/narration.md`. Record your own voice in Audacity or another editor, export WAV as `assets/audio/001.wav`, then:

```powershell
uv run python tools/publish.py exports/Homeomorphism_final.mp4 --audio assets/audio/001.wav
```

This creates `exports/Homeomorphism_final_upload.mp4` with AAC audio and unchanged video. Shorter recordings are padded with silence; longer recordings are rejected rather than truncated. Edit the provided SRT to match the actual recording, then upload it in YouTube Studio as subtitles. The SRT is a starting caption track, not a verbatim transcript. Always review the MP4 on a phone before publishing.

## Add an episode

Add a new class deriving from `ShortScene` to `scenes.py` (or create a new Python file at project root and pass `--file`). Keep shared typography, colors, and layout helpers in `style.py`. Add the script and caption file under `episodes/002_<topic>/`. Render with `--scene YourSceneName`. `ShortScene.safe_guides()` can display an illustrative content-safe rectangle while developing; remove it from final videos. YouTube's overlays vary, so this is not an official safe-area specification.

The visual coordinate system is 9 by 16 logical units. The main content is shifted left slightly to avoid the right-side UI. Use `at(mob, y)` and `fit(mob)` to keep labels readable. Keep important content around y=-5 to +6.

## Git

```powershell
git init
git add .
git commit -m "Initialize visual topology animation studio"
```

Create an empty GitHub repository, then use its own URL with `git remote add origin ...` and `git push -u origin main` after `git branch -M main`. Generated media and raw voice recordings are ignored by default.

## Status and references

Manim is pinned to 0.22.1, the version in the current official documentation at project creation. The starter is source code, not an installed environment; run `doctor.py` and `SmokeTest` on your machine before production. 
- https://docs.manim.community/en/stable/installation/uv.html
- https://docs.manim.community/en/stable/guides/configuration.html
- https://support.google.com/youtube/answer/15424877
