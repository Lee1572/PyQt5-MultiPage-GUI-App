from PyQt6 import QtCore, QtWidgets
from base_window import BaseWindow
from database import add_event, delete_event, get_events


class CalendarWindow(BaseWindow):
    def __init__(self):
        super().__init__("calendar.ui", "Academic Calendar — Student Portal")
        self.calendarWidget.selectionChanged.connect(self.refresh_events)
        self.selectDateButton.clicked.connect(self.save_event)
        self.eventInput.returnPressed.connect(self.save_event)
        self.deleteEventButton.clicked.connect(self.remove_event)
        self.refresh_events()

    def selected_iso_date(self):
        return self.calendarWidget.selectedDate().toString(QtCore.Qt.DateFormat.ISODate)

    def selected_long_date(self):
        date = self.calendarWidget.selectedDate()
        return QtCore.QLocale().toString(date, QtCore.QLocale.FormatType.LongFormat)

    def refresh_events(self):
        self.selectedDateLabel.setText(f"Schedule for {self.selected_long_date()}")
        self.eventsListWidget.clear()

        events = get_events(self.selected_iso_date())
        if not events:
            empty_item = QtWidgets.QListWidgetItem("No reminders scheduled for this date.")
            empty_item.setFlags(QtCore.Qt.ItemFlag.NoItemFlags)
            self.eventsListWidget.addItem(empty_item)
            return

        for event in events:
            item = QtWidgets.QListWidgetItem(f"• {event['title']}")
            item.setData(QtCore.Qt.ItemDataRole.UserRole, event["id"])
            self.eventsListWidget.addItem(item)

    def save_event(self):
        title = self.eventInput.text().strip()
        if not title:
            return
        add_event(self.selected_iso_date(), title)
        self.eventInput.clear()
        self.refresh_events()

    def remove_event(self):
        item = self.eventsListWidget.currentItem()
        if not item:
            return
        event_id = item.data(QtCore.Qt.ItemDataRole.UserRole)
        if event_id is not None:
            delete_event(event_id)
            self.refresh_events()