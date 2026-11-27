# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'login.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QFormLayout, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QVBoxLayout, QWidget)

class Ui_LoginWindow(object):
    def setupUi(self, LoginWindow):
        if not LoginWindow.objectName():
            LoginWindow.setObjectName(u"LoginWindow")
        LoginWindow.resize(640, 480)
        self.centralwidget = QWidget(LoginWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.outerLayout = QVBoxLayout(self.centralwidget)
        self.outerLayout.setObjectName(u"outerLayout")
        self.topSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.outerLayout.addItem(self.topSpacer)

        self.horizontalCenterLayout = QHBoxLayout()
        self.horizontalCenterLayout.setObjectName(u"horizontalCenterLayout")
        self.leftSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalCenterLayout.addItem(self.leftSpacer)

        self.cardFrame = QFrame(self.centralwidget)
        self.cardFrame.setObjectName(u"cardFrame")
        self.cardFrame.setMinimumSize(QSize(380, 0))
        self.cardFrame.setMaximumSize(QSize(440, 16777215))
        self.cardLayout = QVBoxLayout(self.cardFrame)
        self.cardLayout.setSpacing(16)
        self.cardLayout.setObjectName(u"cardLayout")
        self.cardLayout.setContentsMargins(28, 28, 28, 28)
        self.titleLabel = QLabel(self.cardFrame)
        self.titleLabel.setObjectName(u"titleLabel")

        self.cardLayout.addWidget(self.titleLabel)

        self.subtitleLabel = QLabel(self.cardFrame)
        self.subtitleLabel.setObjectName(u"subtitleLabel")
        self.subtitleLabel.setWordWrap(True)

        self.cardLayout.addWidget(self.subtitleLabel)

        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.formLayout.setVerticalSpacing(12)
        self.usernameLabel = QLabel(self.cardFrame)
        self.usernameLabel.setObjectName(u"usernameLabel")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.usernameLabel)

        self.usernameLineEdit = QLineEdit(self.cardFrame)
        self.usernameLineEdit.setObjectName(u"usernameLineEdit")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.usernameLineEdit)

        self.passwordLabel = QLabel(self.cardFrame)
        self.passwordLabel.setObjectName(u"passwordLabel")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.passwordLabel)

        self.passwordLineEdit = QLineEdit(self.cardFrame)
        self.passwordLineEdit.setObjectName(u"passwordLineEdit")
        self.passwordLineEdit.setEchoMode(QLineEdit.EchoMode.Password)

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.passwordLineEdit)


        self.cardLayout.addLayout(self.formLayout)

        self.buttonRow = QHBoxLayout()
        self.buttonRow.setSpacing(10)
        self.buttonRow.setObjectName(u"buttonRow")
        self.cancelButton = QPushButton(self.cardFrame)
        self.cancelButton.setObjectName(u"cancelButton")

        self.buttonRow.addWidget(self.cancelButton)

        self.loginButton = QPushButton(self.cardFrame)
        self.loginButton.setObjectName(u"loginButton")

        self.buttonRow.addWidget(self.loginButton)


        self.cardLayout.addLayout(self.buttonRow)


        self.horizontalCenterLayout.addWidget(self.cardFrame)

        self.rightSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalCenterLayout.addItem(self.rightSpacer)


        self.outerLayout.addLayout(self.horizontalCenterLayout)

        self.bottomSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.outerLayout.addItem(self.bottomSpacer)

        LoginWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(LoginWindow)

        QMetaObject.connectSlotsByName(LoginWindow)
    # setupUi

    def retranslateUi(self, LoginWindow):
        LoginWindow.setWindowTitle(QCoreApplication.translate("LoginWindow", u"Sign In \u2014 Student Portal", None))
        self.titleLabel.setText(QCoreApplication.translate("LoginWindow", u"Student Portal", None))
        self.subtitleLabel.setText(QCoreApplication.translate("LoginWindow", u"Sign in with your student credentials to continue.", None))
        self.usernameLabel.setText(QCoreApplication.translate("LoginWindow", u"Username", None))
        self.usernameLineEdit.setPlaceholderText(QCoreApplication.translate("LoginWindow", u"Enter username", None))
        self.passwordLabel.setText(QCoreApplication.translate("LoginWindow", u"Password", None))
        self.passwordLineEdit.setPlaceholderText(QCoreApplication.translate("LoginWindow", u"Enter password", None))
        self.cancelButton.setText(QCoreApplication.translate("LoginWindow", u"Cancel", None))
        self.loginButton.setText(QCoreApplication.translate("LoginWindow", u"Sign In", None))
    # retranslateUi

