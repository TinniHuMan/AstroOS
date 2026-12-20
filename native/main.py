import sys
from datetime import datetime

from PySide6.QtCore import Qt, QTimer, QDir
from PySide6.QtGui import QFont, QAction
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QLabel, QPushButton, QVBoxLayout,
    QHBoxLayout, QFrame, QGridLayout, QLineEdit, QFileSystemModel, QTreeView,
    QDialog, QMessageBox, QMenu, QStatusBar
)


STYLE = """
QWidget {
    color: #edf4ff;
    font-family: "Noto Sans", "DejaVu Sans";
    font-size: 14px;
}
QMainWindow, QWidget#desktop {
    background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
        stop:0 #071426, stop:0.55 #102b4b, stop:1 #071426);
}
QFrame#topbar {
    background: rgba(5, 13, 27, 225);
    border: 1px solid #244365;
    border-radius: 13px;
}
QFrame#dock {
    background: rgba(5, 13, 27, 235);
    border: 1px solid #315477;
    border-radius: 19px;
}
QPushButton {
    background: #173657;
    border: 1px solid #315a80;
    border-radius: 10px;
    padding: 9px 14px;
}
QPushButton:hover { background: #24517b; }
QPushButton:pressed { background: #102a45; }
QPushButton#dockButton {
    min-width: 54px; min-height: 48px;
    font-size: 22px; padding: 5px;
}
QPushButton#primary {
    background: #1677d2;
    border-color: #3997ed;
    font-weight: 600;
}
QLabel#brand { font-size: 17px; font-weight: 700; color: #8dcaff; }
QLabel#clock { color: #c9dcf2; font-weight: 600; }
QLabel#welcome { font-size: 34px; font-weight: 700; }
QLabel#subtitle { color: #a9c0d9; font-size: 15px; }
QLineEdit, QTreeView {
    background: #0b1b2e;
    border: 1px solid #315477;
    border-radius: 8px;
    padding: 7px;
    selection-background-color: #176fc0;
}
QMenu {
    background: #10243b; border: 1px solid #315477;
    padding: 6px;
}
QMenu::item { padding: 9px 28px; border-radius: 6px; }
QMenu::item:selected { background: #24517b; }
"""


class AppWindow(QMainWindow):
    def __init__(self, title, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.resize(760, 500)
        self.setMinimumSize(420, 300)
        self.setStyleSheet("""
            QMainWindow { background: #0d2035; }
            QWidget { color: #edf4ff; font-size: 14px; }
            QLabel#heading { font-size: 23px; font-weight: 700; }
            QLineEdit, QTreeView {
                background: #081727; border: 1px solid #315477;
                border-radius: 7px; padding: 6px;
            }
        """)
        self.statusBar().showMessage("Astro OS · Native Preview")


class FileManager(AppWindow):
    def __init__(self):
        super().__init__("Файловий менеджер — Astro OS")
        model = QFileSystemModel(self)
        model.setRootPath(QDir.homePath())
        tree = QTreeView()
        tree.setModel(model)
        tree.setRootIndex(model.index(QDir.homePath()))
        tree.setColumnWidth(0, 260)
        self.setCentralWidget(tree)


class SettingsWindow(AppWindow):
    def __init__(self):
        super().__init__("Налаштування — Astro OS")
        root = QWidget()
        layout = QVBoxLayout(root)
        heading = QLabel("Налаштування Astro OS")
        heading.setObjectName("heading")
        layout.addWidget(heading)
        layout.addWidget(QLabel("Початковий центр налаштувань системи."))
        layout.addWidget(QLabel("• Зовнішній вигляд\n• Мова та регіон\n• Екран і масштаб\n• Інформація про систему"))
        layout.addStretch()
        self.setCentralWidget(root)


class AboutWindow(AppWindow):
    def __init__(self):
        super().__init__("Про Astro OS")
        root = QWidget()
        layout = QVBoxLayout(root)
        heading = QLabel("Astro OS")
        heading.setObjectName("heading")
        layout.addWidget(heading)
        layout.addWidget(QLabel("Експериментальне графічне середовище на базі Linux."))
        layout.addWidget(QLabel("Версія прототипу: 0.1 · Інтерфейс: українська"))
        layout.addStretch()
        self.setCentralWidget(root)


class Desktop(QWidget):
    def __init__(self):
        super().__init__()
        self.setObjectName("desktop")
        self.windows = []

        outer = QVBoxLayout(self)
        outer.setContentsMargins(22, 16, 22, 18)
        outer.setSpacing(0)

        top = QFrame()
        top.setObjectName("topbar")
        top_layout = QHBoxLayout(top)
        top_layout.setContentsMargins(16, 8, 16, 8)

        brand = QLabel("✦  ASTRO OS")
        brand.setObjectName("brand")
        top_layout.addWidget(brand)
        top_layout.addStretch()

        self.clock = QLabel()
        self.clock.setObjectName("clock")
        top_layout.addWidget(self.clock)
        outer.addWidget(top)

        center = QVBoxLayout()
        center.addStretch()
        welcome = QLabel("Вітаємо в Astro OS")
        welcome.setObjectName("welcome")
        welcome.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle = QLabel("Твій простір. Твої правила.")
        subtitle.setObjectName("subtitle")
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        center.addWidget(welcome)
        center.addWidget(subtitle)
        center.addSpacing(18)

        launch = QPushButton("Відкрити меню застосунків")
        launch.setObjectName("primary")
        launch.setFixedWidth(250)
        launch.clicked.connect(self.show_launcher)
        center.addWidget(launch, alignment=Qt.AlignmentFlag.AlignHCenter)
        center.addStretch()
        outer.addLayout(center, 1)

        dock = QFrame()
        dock.setObjectName("dock")
        dock_layout = QHBoxLayout(dock)
        dock_layout.setContentsMargins(12, 8, 12, 8)
        dock_layout.setSpacing(8)

        apps = [
            ("✦", "Меню", self.show_launcher),
            ("▣", "Файли", self.open_files),
            ("⚙", "Налаштування", self.open_settings),
            ("ⓘ", "Про систему", self.open_about),
        ]
        for symbol, tooltip, callback in apps:
            button = QPushButton(symbol)
            button.setObjectName("dockButton")
            button.setToolTip(tooltip)
            button.clicked.connect(callback)
            dock_layout.addWidget(button)

        outer.addWidget(dock, alignment=Qt.AlignmentFlag.AlignHCenter)
        self.update_clock()
        timer = QTimer(self)
        timer.timeout.connect(self.update_clock)
        timer.start(1000)

    def update_clock(self):
        self.clock.setText(datetime.now().strftime("%d.%m.%Y   %H:%M"))

    def keep_window(self, window):
        self.windows.append(window)
        window.show()
        window.raise_()
        window.activateWindow()

    def open_files(self):
        self.keep_window(FileManager())

    def open_settings(self):
        self.keep_window(SettingsWindow())

    def open_about(self):
        self.keep_window(AboutWindow())

    def show_launcher(self):
        menu = QMenu(self)
        menu.addAction("Файловий менеджер", self.open_files)
        menu.addAction("Налаштування", self.open_settings)
        menu.addAction("Про Astro OS", self.open_about)
        menu.addSeparator()
        menu.addAction("Вийти з Astro OS", QApplication.instance().quit)
        menu.exec(self.mapToGlobal(self.rect().center()))


class AstroOS(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Astro OS")
        self.setCentralWidget(Desktop())
        self.setStyleSheet(STYLE)
        self.setMinimumSize(900, 600)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Astro OS")
    app.setOrganizationName("Astro")
    app.setFont(QFont("Noto Sans", 10))

    desktop = AstroOS()
    desktop.showFullScreen()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
