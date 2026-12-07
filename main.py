"""
Scientific Figure Atlas - Desktop Launcher
Packages index.html into a native desktop window (supports PyInstaller .exe build).
"""
import os
import sys
import webbrowser
from pathlib import Path

def get_resource_path(relative_path: str) -> Path:
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return Path(base_path) / relative_path

def launch():
    html_file = get_resource_path("index.html").resolve()
    try:
        import webview
        webview.create_window(
            title="Scientific Figure Atlas",
            url=html_file.as_uri(),
            width=1360,
            height=860,
            min_size=(960, 640),
        )
        webview.start()
    except ImportError:
        print("pywebview not installed; launching in default system browser...")
        webbrowser.open(html_file.as_uri())

if __name__ == "__main__":
    launch()
