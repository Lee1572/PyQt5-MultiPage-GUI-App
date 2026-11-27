# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'main_menu.ui'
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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QLabel,
    QMainWindow, QPushButton, QSizePolicy, QSpacerItem,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(720, 520)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.outerLayout = QVBoxLayout(self.centralwidget)
        self.outerLayout.setObjectName(u"outerLayout")
        self.topSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.outerLayout.addItem(self.topSpacer)

        self.centerRow = QHBoxLayout()
        self.centerRow.setObjectName(u"centerRow")
        self.leftSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.centerRow.addItem(self.leftSpacer)

        self.cardFrame = QFrame(self.centralwidget)
        self.cardFrame.setObjectName(u"cardFrame")
        self.cardFrame.setMinimumSize(QSize(460, 0))
        self.cardFrame.setMaximumSize(QSize(560, 16777215))
        self.cardLayout = QVBoxLayout(self.cardFrame)
        self.cardLayout.setSpacing(18)
        self.cardLayout.setObjectName(u"cardLayout")
        self.cardLayout.setContentsMargins(32, 32, 32, 32)
        self.logoLabel = QLabel(self.cardFrame)
        self.logoLabel.setObjectName(u"logoLabel")
        self.logoLabel.setMinimumSize(QSize(0, 110))
        self.logoLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.cardLayout.addWidget(self.logoLabel)

        self.welcomeLabel = QLabel(self.cardFrame)
        self.welcomeLabel.setObjectName(u"welcomeLabel")
        font = QFont()
        font.setPointSize(15)
        font.setBold(True)
        self.welcomeLabel.setFont(font)
        self.welcomeLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.welcomeLabel.setWordWrap(True)

        self.cardLayout.addWidget(self.welcomeLabel)

        self.subtitleLabel = QLabel(self.cardFrame)
        self.subtitleLabel.setObjectName(u"subtitleLabel")
        self.subtitleLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.subtitleLabel.setWordWrap(True)

        self.cardLayout.addWidget(self.subtitleLabel)

        self.actionRow = QHBoxLayout()
        self.actionRow.setSpacing(12)
        self.actionRow.setObjectName(u"actionRow")
        self.infoButton = QPushButton(self.cardFrame)
        self.infoButton.setObjectName(u"infoButton")

        self.actionRow.addWidget(self.infoButton)

        self.calenderButton = QPushButton(self.cardFrame)
        self.calenderButton.setObjectName(u"calenderButton")

        self.actionRow.addWidget(self.calenderButton)

        self.quitButton = QPushButton(self.cardFrame)
        self.quitButton.setObjectName(u"quitButton")

        self.actionRow.addWidget(self.quitButton)


        self.cardLayout.addLayout(self.actionRow)


        self.centerRow.addWidget(self.cardFrame)

        self.rightSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.centerRow.addItem(self.rightSpacer)


        self.outerLayout.addLayout(self.centerRow)

        self.bottomSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.outerLayout.addItem(self.bottomSpacer)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Dashboard \u2014 Student Portal", None))
        self.logoLabel.setText("")
        self.welcomeLabel.setText(QCoreApplication.translate("MainWindow", u"Welcome, Lebohang Ramatlapeng!", None))
        self.subtitleLabel.setText(QCoreApplication.translate("MainWindow", u"Select a module below to view your student profile or manage dates.", None))
        self.infoButton.setText(QCoreApplication.translate("MainWindow", u"My Information", None))
        self.calenderButton.setText(QCoreApplication.translate("MainWindow", u"Open Calendar", None))
        self.quitButton.setText(QCoreApplication.translate("MainWindow", u"Quit", None))
    # retranslateUi

