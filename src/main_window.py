from PyQt6 import QtCore, QtGui, QtWidgets
from base_window import BaseWindow, ROOT_DIR
from calendar_window import CalendarWindow
from user_info_window import InfoWindow


class MainWindow(BaseWindow):
    def __init__(self, user=None):
        super().__init__("main_menu.ui", "Dashboard — Student Portal")
        self.user = user or {
            "full_name": "Lebohang Ramatlapeng",
            "student_id": "18855105",
        }
        self.windows = {}

        logo = ROOT_DIR / "assets" / "logo.png"
        if logo.exists():
            pixmap = QtGui.QPixmap(str(logo)).scaled(
                120,
                120,
                QtCore.Qt.AspectRatioMode.KeepAspectRatio,
                QtCore.Qt.TransformationMode.SmoothTransformation,
            )
            self.logoLabel.setPixmap(pixmap)

        self.welcomeLabel.setText(f"Welcome, {self.user['full_name']}!")
        self.infoButton.clicked.connect(
            lambda: self.open_window("info", lambda: InfoWindow(self.user))
        )
        self.calenderButton.clicked.connect(
            lambda: self.open_window("calendar", CalendarWindow)
        )
        self.quitButton.clicked.connect(QtWidgets.QApplication.quit)

    def open_window(self, key, create_fn):
        win = self.windows.get(key)
        if not win or not win.isVisible():
            win = create_fn()
            self.windows[key] = win
        win.show()
        win.raise_()
        win.activateWindow()