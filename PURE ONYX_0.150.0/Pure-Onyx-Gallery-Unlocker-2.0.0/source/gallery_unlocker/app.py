from __future__ import annotations

import ctypes
import logging
import sys
from pathlib import Path

from . import APP_NAME, __version__, bridge, logfile, settings

log = logging.getLogger(__name__)

UI_INDEX = Path(__file__).resolve().parent / "ui" / "index.html"
WEBVIEW2_DOWNLOAD = "https://go.microsoft.com/fwlink/p/?LinkId=2124703"
SAVE_FILE_TYPES = ("Pure Onyx save (*.save)", "All files (*.*)")


def app_dir() -> Path:
    return Path(sys.argv[0]).resolve().parent


def message_box(text: str) -> None:
    ctypes.windll.user32.MessageBoxW(None, text, APP_NAME, 0x10)


def main() -> int:
    import webview

    data = settings.app_data_dir()
    logfile.start_logging(data / "logs")
    if not UI_INDEX.is_file():
        message_box("The window files are missing (gallery_unlocker\\ui).\n\n"
                    "Running from source? Start it with \"START (from source).bat\".")
        return 1

    windows: list = []

    def pick(kind: int, **options) -> str | None:
        chosen = windows[0].create_file_dialog(kind, **options)
        return chosen[0] if chosen else None

    api = bridge.Api(
        app_dir=app_dir(),
        data_dir=data,
        pick_folder=lambda: pick(webview.FileDialog.FOLDER),
        pick_file=lambda: pick(webview.FileDialog.OPEN, file_types=SAVE_FILE_TYPES),
        close_window=lambda: windows[0].destroy(),
    )
    windows.append(webview.create_window(
        f"{APP_NAME} {__version__}", str(UI_INDEX), js_api=api,
        width=1100, height=800, min_size=(860, 640), background_color="#07090A", text_select=True,
    ))
    try:
        webview.start(http_server=True, private_mode=True)
    except Exception:
        log.exception("The window couldn't start")
        message_box("The window couldn't open.\n\n"
                    "This tool needs Microsoft Edge WebView2. Windows 11 has it built in. "
                    f"On Windows 10 you may need to install it first:\n{WEBVIEW2_DOWNLOAD}\n\n"
                    f"Details are in the log folder:\n{data / 'logs'}")
        return 1
    return 0
