#!/usr/bin/env bash
set -e
pip install -r requirements.txt
pyinstaller --noconsole --onefile --name "ScientificFigureAtlas" --add-data "index.html:." main.py
echo "Build complete! Binary located in dist/ScientificFigureAtlas"
