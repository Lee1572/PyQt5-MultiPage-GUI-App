import sys
from pathlib import Path
from PyQt6 import QtWidgets, uic


def get_base_dir():
    if getattr(sys, "frozen", False) and hasattr(sys, "_MEIPASS"):
        return Path(sys._MEIPASS)
    return Path(__file__).resolve().parent.parent


ROOT_DIR = get_base_dir()


class BaseWindow(QtWidgets.QMainWindow):
    def __init__(self, ui_file, title):
        super().__init__()
        uic.loadUi(str(ROOT_DIR / "ui" / ui_file), self)
        self.setWindowTitle(title)
        self.style_buttons()
        self.load_theme()
        self.center_window()

    def style_buttons(self):
        button_roles = {
            "cancelButton": "secondaryButton",
            "closeButton": "secondaryButton",
            "deleteEventButton": "dangerButton",
            "quitButton": "dangerButton",
        }
        for name, role in button_roles.items():
            btn = getattr(self, name, None)
            if btn:
                btn.setObjectName(role)

    def load_theme(self):
        qss_file = ROOT_DIR / "assets" / "style.qss"
        if qss_file.exists():
            self.setStyleSheet(qss_file.read_text(encoding="utf-8"))

    def center_window(self):
        screen = QtWidgets.QApplication.primaryScreen()
        if screen:
            box = self.frameGeometry()
            box.moveCenter(screen.availableGeometry().center())
            self.move(box.topLeft())