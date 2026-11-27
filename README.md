# Multi-Page Student Portal GUI (PyQt6)

A modular, responsive desktop application built with **Python 3** and **PyQt6 (Qt 6.11)** featuring DRY superclass architecture, centralized QSS dark-mode theming, SHA-256 authentication, a real-time `QTimer` clock, and SQLite-backed calendar scheduling.

---

## ✨ Key Features

- **DRY `BaseWindow` Architecture**: Eliminates boilerplate across windows by centralizing `.ui` loading, QSS stylesheet injection, button variant styling, screen centering, and PyInstaller bundle path resolution.
- **Responsive Qt Layouts**: Built with `QVBoxLayout`, `QHBoxLayout`, and `QFormLayout` containers so every card and split-pane view scales smoothly across screen sizes.
- **SQLite3 Data Persistence**: Local relational database (`~/.student_portal/portal.db`) storing SHA-256 hashed user credentials and date-indexed calendar reminders across sessions.
- **Real-Time `QTimer` Clock**: Live second-by-second clock display with clean `closeEvent()` timer cleanup and singleton child-window management.

---

## 🏗️ Project Structure

````text
PyQt5-MultiPage-GUI-App/
├── src/
│   ├── main.py               # Application entry point
│   ├── base_window.py        # Shared BaseWindow superclass (DRY UI & theme loader)
│   ├── database.py           # SQLite3 schema, SHA-256 auth, and event CRUD
│   ├── login_window.py       # Authentication view with Enter-key support
│   ├── main_window.py        # Dashboard navigation with singleton window manager
│   ├── user_info_window.py   # Student profile view with live QTimer clock
│   └── calendar_window.py    # Interactive QCalendarWidget + SQLite event list
├── ui/
│   ├── login.ui              # Responsive login layout
│   ├── main_menu.ui          # Responsive dashboard layout
│   ├── user_info.ui          # Responsive profile layout
│   └── calendar.ui           # Responsive split-pane calendar & reminders layout
├── assets/
│   ├── logo.png              # Application logo
│   └── style.qss             # Centralized dark-slate Qt Style Sheet
├── requirements.txt          # Python dependencies (PyQt6)
└── README.md                 # Project documentation


## 🚀 Getting Started

### Prerequisites
- Python 3.10+
- pip (Python package manager)

### Installation Steps
1. **Clone the repository**
   ```bash
   git clone [https://github.com/Lee1572/PyQt5-MultiPage-GUI-App.git](https://github.com/Lee1572/PyQt5-MultiPage-GUI-App.git)
   cd PyQt5-MultiPage-GUI-App

Install dependencies
pip install -r requirements.txt

Launch the application
python src/main.py

🔐 Demo Credentials
Username: Ramatlapeng

Password: 18855105

📦 Build Standalone Windows Executable
pip install pyinstaller
pyinstaller --noconfirm --onefile --windowed --name "StudentPortal" --add-data "ui;ui" --add-data "assets;assets" src/main.py

🎯 Technical Highlights
Authentication System
Secure login validation

Password masking

Session management

Real-Time Features
Live clock updates using QTimer

Dynamic UI updates

Responsive user interactions

UI/UX Design
Professional interface design with Qt Designer

Consistent styling across all windows

Intuitive navigation flow

Code Quality
Modular architecture

Proper error handling

Clean, documented code

Separation of concerns (UI vs logic)

🛠️ Technologies Used
Python 3 - Core programming language

PyQt5 - GUI framework

Qt Designer - UI layout design

SQLite - (Potential for data persistence)


🎓 Learning Outcomes
PyQt5 Mastery: Advanced GUI development skills

Multi-Window Management: Complex application state handling

Real-Time Programming: QTimer and live data updates

UI/UX Design: Professional interface development

Software Architecture: Modular, maintainable code structure

👨‍💻 Developer
Lebohang Makwala

Email: lebomakwala1572@gmail.com

LinkedIn: www.linkedin.com/in/lebohang-Makwala

GitHub: Lee1572

📄 License
This project is open source and available under the MIT License.

Developed as a demonstration of professional desktop application development with Python and PyQt5.
````
