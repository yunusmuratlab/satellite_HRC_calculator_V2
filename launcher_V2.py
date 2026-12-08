
import os
import sys
import time
import threading
import webbrowser
from pathlib import Path

# Streamlit ayarını, Streamlit import edilmeden önce tanımla
os.environ["STREAMLIT_GLOBAL_DEVELOPMENT_MODE"] = "false"

import streamlit.web.cli as stcli

# Uygulama dosyasının konumu
if getattr(sys, "frozen", False):
    base_path = Path(sys._MEIPASS)
else:
    base_path = Path(__file__).parent

app_path = base_path / "satellite_HRC_calculator_V2.py"


def open_browser():
    time.sleep(5)
    webbrowser.open("http://127.0.0.1:8502")


sys.argv = [
    "streamlit",
    "run",
    str(app_path),
    "--server.address=127.0.0.1",
    "--server.port=8502",
    "--server.headless=true",
    "--server.enableCORS=false",
    "--browser.gatherUsageStats=false",
]

threading.Thread(target=open_browser, daemon=True).start()

stcli.main()