@echo off
pip install -r requirements.txt
pyinstaller --noconsole --onefile --name "ScientificFigureAtlas" --add-data "index.html;." main.py
echo Build complete! Executable is located in dist\ScientificFigureAtlas.exe
pause
