# Scientific Figure Atlas

An interactive retro-OS desktop & web dashboard for biomedical researchers to explore statistical visualizations, interactive parameter sensitivity, intuitive math breakdowns, and formal mathematical definitions.

## Quick Start

### Option 1: GitHub Pages
Visit https://megthehoffman.github.io/scientific-figure-atlas/.

### Option 2: Instant Browser Launch
Open `index.html` directly in any modern web browser—no server or dependencies required.

### Option 3: Native Desktop App (Python)
```bash
pip install -r requirements.txt
python main.py
```

### Option 4: Build Standalone `.exe`
Run `build_exe.bat` on Windows (or `./build_exe.sh` on macOS/Linux) to bundle `ScientificFigureAtlas.exe` inside `dist/`.

## Extending With New Plots
Add a new entry inside the `CATEGORIES` array in `index.html` and add its canvas rendering branch in `drawFigureCanvas()`.
