from PyQt6 import QtCore
from base_window import BaseWindow


class InfoWindow(BaseWindow):
    def __init__(self, user=None):
        super().__init__("user_info.ui", "My Information — Student Portal")
        user = user or {
            "full_name": "Lebohang Ramatlapeng",
            "student_id": "18855105",
        }
        self.nameLabel.setText(user["full_name"])
        self.studentIDLabel.setText(user["student_id"])

        self.timer = QtCore.QTimer(self)
        self.timer.timeout.connect(self.update_clock)
        self.timer.start(1000)
        self.update_clock()

        self.closeButton.clicked.connect(self.close)

    def update_clock(self):
        self.timeLabel.setText(QtCore.QTime.currentTime().toString("hh:mm:ss AP"))

    def closeEvent(self, event):
        self.timer.stop()
        super().closeEvent(event)