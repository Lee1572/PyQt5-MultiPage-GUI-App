from PyQt6 import QtWidgets
from base_window import BaseWindow
from database import check_login
from main_window import MainWindow


class LoginWindow(BaseWindow):
    def __init__(self):
        super().__init__("login.ui", "Sign In — Student Portal")
        self.passwordLineEdit.setEchoMode(QtWidgets.QLineEdit.EchoMode.Password)

        self.loginButton.clicked.connect(self.login)
        self.cancelButton.clicked.connect(self.close)
        self.usernameLineEdit.returnPressed.connect(self.passwordLineEdit.setFocus)
        self.passwordLineEdit.returnPressed.connect(self.login)

    def login(self):
        user = check_login(
            self.usernameLineEdit.text(),
            self.passwordLineEdit.text(),
        )
        if user:
            self.dashboard = MainWindow(user)
            self.dashboard.show()
            self.close()
        else:
            QtWidgets.QMessageBox.warning(
                self, "Login Failed", "Invalid username or password."
            )
            self.passwordLineEdit.clear()
            self.passwordLineEdit.setFocus()