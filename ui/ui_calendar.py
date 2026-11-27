# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'calendar.ui'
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
from PySide6.QtWidgets import (QApplication, QCalendarWidget, QFrame, QHBoxLayout,
    QLabel, QLineEdit, QListWidget, QListWidgetItem,
    QMainWindow, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_CalendarWindow(object):
    def setupUi(self, CalendarWindow):
        if not CalendarWindow.objectName():
            CalendarWindow.setObjectName(u"CalendarWindow")
        CalendarWindow.resize(880, 560)
        self.centralwidget = QWidget(CalendarWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.outerLayout = QVBoxLayout(self.centralwidget)
        self.outerLayout.setObjectName(u"outerLayout")
        self.outerLayout.setContentsMargins(28, 24, 28, 24)
        self.cardFrame = QFrame(self.centralwidget)
        self.cardFrame.setObjectName(u"cardFrame")
        self.cardLayout = QVBoxLayout(self.cardFrame)
        self.cardLayout.setSpacing(16)
        self.cardLayout.setObjectName(u"cardLayout")
        self.cardLayout.setContentsMargins(24, 24, 24, 24)
        self.titleLabel = QLabel(self.cardFrame)
        self.titleLabel.setObjectName(u"titleLabel")

        self.cardLayout.addWidget(self.titleLabel)

        self.splitLayout = QHBoxLayout()
        self.splitLayout.setSpacing(20)
        self.splitLayout.setObjectName(u"splitLayout")
        self.calendarWidget = QCalendarWidget(self.cardFrame)
        self.calendarWidget.setObjectName(u"calendarWidget")
        self.calendarWidget.setGridVisible(True)

        self.splitLayout.addWidget(self.calendarWidget)

        self.eventsColumn = QVBoxLayout()
        self.eventsColumn.setSpacing(10)
        self.eventsColumn.setObjectName(u"eventsColumn")
        self.selectedDateLabel = QLabel(self.cardFrame)
        self.selectedDateLabel.setObjectName(u"selectedDateLabel")
        self.selectedDateLabel.setWordWrap(True)

        self.eventsColumn.addWidget(self.selectedDateLabel)

        self.eventsListWidget = QListWidget(self.cardFrame)
        self.eventsListWidget.setObjectName(u"eventsListWidget")

        self.eventsColumn.addWidget(self.eventsListWidget)

        self.addEventRow = QHBoxLayout()
        self.addEventRow.setSpacing(8)
        self.addEventRow.setObjectName(u"addEventRow")
        self.eventInput = QLineEdit(self.cardFrame)
        self.eventInput.setObjectName(u"eventInput")

        self.addEventRow.addWidget(self.eventInput)

        self.selectDateButton = QPushButton(self.cardFrame)
        self.selectDateButton.setObjectName(u"selectDateButton")

        self.addEventRow.addWidget(self.selectDateButton)


        self.eventsColumn.addLayout(self.addEventRow)

        self.deleteEventButton = QPushButton(self.cardFrame)
        self.deleteEventButton.setObjectName(u"deleteEventButton")

        self.eventsColumn.addWidget(self.deleteEventButton)


        self.splitLayout.addLayout(self.eventsColumn)


        self.cardLayout.addLayout(self.splitLayout)


        self.outerLayout.addWidget(self.cardFrame)

        CalendarWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(CalendarWindow)

        QMetaObject.connectSlotsByName(CalendarWindow)
    # setupUi

    def retranslateUi(self, CalendarWindow):
        CalendarWindow.setWindowTitle(QCoreApplication.translate("CalendarWindow", u"Academic Calendar \u2014 Student Portal", None))
        self.titleLabel.setText(QCoreApplication.translate("CalendarWindow", u"Academic Calendar & Schedule", None))
        self.selectedDateLabel.setText(QCoreApplication.translate("CalendarWindow", u"Selected: Today", None))
        self.eventInput.setPlaceholderText(QCoreApplication.translate("CalendarWindow", u"Add reminder or task for date...", None))
        self.selectDateButton.setText(QCoreApplication.translate("CalendarWindow", u"Add", None))
        self.deleteEventButton.setText(QCoreApplication.translate("CalendarWindow", u"Remove Selected Reminder", None))
    # retranslateUi

