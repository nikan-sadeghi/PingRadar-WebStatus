import sys
import requests
from PyQt6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QLineEdit, QPushButton
)
from PyQt6.QtCore import Qt
import time


class StatusChecker(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Website Status Checker 🌐")
        self.setGeometry(300, 200, 450, 250)

        layout = QVBoxLayout()

        self.title = QLabel("🌐 Website Status Checker")
        self.title.setStyleSheet("font-size:18px; font-weight:bold;")
        layout.addWidget(self.title)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Enter website URL (https://...)")
        layout.addWidget(self.input)

        self.btn = QPushButton("Check Status")
        self.btn.clicked.connect(self.check_status)
        layout.addWidget(self.btn)

        self.result = QLabel("")
        self.result.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.result.setStyleSheet("font-size:14px; margin-top:10px;")
        layout.addWidget(self.result)

        self.setLayout(layout)

        self.setStyleSheet("""
            QWidget {
                background:#0f172a;
                color:white;
                font-family:Arial;
            }
            QLineEdit {
                padding:10px;
                border-radius:8px;
                background:#1e293b;
                border:none;
            }
            QPushButton {
                padding:10px;
                border-radius:8px;
                background:#3b82f6;
            }
            QPushButton:hover {
                background:#2563eb;
            }
        """)

    def check_status(self):
        url = self.input.text().strip()

        if not url:
            self.result.setText("⚠ Please enter a URL")
            return

        try:
            start = time.time()
            response = requests.get(url, timeout=5)
            end = time.time()

            ms = int((end - start) * 1000)

            if response.status_code == 200:
                self.result.setText(f"🟢 ONLINE | {ms} ms")
                self.result.setStyleSheet("color:green; font-size:14px;")
            else:
                self.result.setText(f"🟡 ISSUE | {response.status_code}")
                self.result.setStyleSheet("color:orange;")

        except Exception:
            self.result.setText("🔴 OFFLINE / ERROR")
            self.result.setStyleSheet("color:red;")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StatusChecker()
    window.show()
    sys.exit(app.exec())
