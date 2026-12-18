"""Desktop launcher for the bundled Streamlit app."""
import os
import sys
import threading
import time
import webbrowser
from pathlib import Path


def main():
    if getattr(sys, "frozen", False):
        root = Path(sys._MEIPASS)
    else:
        root = Path(__file__).resolve().parent
    app_file = root / "guitar_ai_app.py"
    os.environ.setdefault("STREAMLIT_SERVER_HEADLESS", "true")
    os.environ.setdefault("STREAMLIT_BROWSER_GATHER_USAGE_STATS", "false")
    os.environ.setdefault("STREAMLIT_SERVER_ADDRESS", "127.0.0.1")
    os.environ.setdefault("STREAMLIT_SERVER_PORT", "8501")
    os.environ.setdefault("STREAMLIT_SERVER_FILE_WATCHER_TYPE", "none")

    def open_browser():
        time.sleep(2.5)
        webbrowser.open("http://127.0.0.1:8501")

    threading.Thread(target=open_browser, daemon=True).start()
    from streamlit.web import cli as stcli
    sys.argv = ["streamlit", "run", str(app_file), "--server.address=127.0.0.1", "--server.port=8501", "--server.headless=true", "--browser.gatherUsageStats=false"]
    stcli.main()


if __name__ == "__main__":
    main()
