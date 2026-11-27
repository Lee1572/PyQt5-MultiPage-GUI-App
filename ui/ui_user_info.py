# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'user_info.ui'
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
    QLabel, QMainWindow, QPushButton, QSizePolicy,
    QSpacerItem, QVBoxLayout, QWidget)

class Ui_InfoWindow(object):
    def setupUi(self, InfoWindow):
        if not InfoWindow.objectName():
            InfoWindow.setObjectName(u"InfoWindow")
        InfoWindow.resize(640, 460)
        self.centralwidget = QWidget(InfoWindow)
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
        self.cardFrame.setMinimumSize(QSize(420, 0))
        self.cardFrame.setMaximumSize(QSize(500, 16777215))
        self.cardLayout = QVBoxLayout(self.cardFrame)
        self.cardLayout.setSpacing(18)
        self.cardLayout.setObjectName(u"cardLayout")
        self.cardLayout.setContentsMargins(28, 28, 28, 28)
        self.titleLabel = QLabel(self.cardFrame)
        self.titleLabel.setObjectName(u"titleLabel")

        self.cardLayout.addWidget(self.titleLabel)

        self.infoFormLayout = QFormLayout()
        self.infoFormLayout.setObjectName(u"infoFormLayout")
        self.infoFormLayout.setHorizontalSpacing(24)
        self.infoFormLayout.setVerticalSpacing(14)
        self.subtitleLabel = QLabel(self.cardFrame)
        self.subtitleLabel.setObjectName(u"subtitleLabel")

        self.infoFormLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.subtitleLabel)

        self.nameLabel = QLabel(self.cardFrame)
        self.nameLabel.setObjectName(u"nameLabel")

        self.infoFormLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.nameLabel)

        self.studentCaptionLabel = QLabel(self.cardFrame)
        self.studentCaptionLabel.setObjectName(u"studentCaptionLabel")

        self.infoFormLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.studentCaptionLabel)

        self.studentIDLabel = QLabel(self.cardFrame)
        self.studentIDLabel.setObjectName(u"studentIDLabel")

        self.infoFormLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.studentIDLabel)

        self.timeCaptionLabel = QLabel(self.cardFrame)
        self.timeCaptionLabel.setObjectName(u"timeCaptionLabel")

        self.infoFormLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.timeCaptionLabel)

        self.timeLabel = QLabel(self.cardFrame)
        self.timeLabel.setObjectName(u"timeLabel")
        self.timeLabel.setMinimumSize(QSize(160, 0))

        self.infoFormLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.timeLabel)


        self.cardLayout.addLayout(self.infoFormLayout)

        self.closeButton = QPushButton(self.cardFrame)
        self.closeButton.setObjectName(u"closeButton")

        self.cardLayout.addWidget(self.closeButton)


        self.centerRow.addWidget(self.cardFrame)

        self.rightSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.centerRow.addItem(self.rightSpacer)


        self.outerLayout.addLayout(self.centerRow)

        self.bottomSpacer = QSpacerItem(20, 40, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.outerLayout.addItem(self.bottomSpacer)

        InfoWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(InfoWindow)

        QMetaObject.connectSlotsByName(InfoWindow)
    # setupUi

    def retranslateUi(self, InfoWindow):
        InfoWindow.setWindowTitle(QCoreApplication.translate("InfoWindow", u"My Information \u2014 Student Portal", None))
        self.titleLabel.setText(QCoreApplication.translate("InfoWindow", u"Student Profile", None))
        self.subtitleLabel.setText(QCoreApplication.translate("InfoWindow", u"Full Name", None))
        self.nameLabel.setText(QCoreApplication.translate("InfoWindow", u"Lebohang Ramatlapeng", None))
        self.studentCaptionLabel.setText(QCoreApplication.translate("InfoWindow", u"Student Number", None))
        self.studentIDLabel.setText(QCoreApplication.translate("InfoWindow", u"18855105", None))
        self.timeCaptionLabel.setText(QCoreApplication.translate("InfoWindow", u"Current Time", None))
        self.timeLabel.setText(QCoreApplication.translate("InfoWindow", u"00:00:00 AM", None))
        self.closeButton.setText(QCoreApplication.translate("InfoWindow", u"Close", None))
    # retranslateUi

