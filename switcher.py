import sys
import subprocess
import ctypes
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout,
                                QHBoxLayout, QPushButton, QLabel, QMessageBox)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont


def is_admin():
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False


def run_as_admin():
    if not is_admin():
        ctypes.windll.shell32.ShellExecuteW(
            None, "runas", sys.executable, " ".join(sys.argv), None, 1
        )
        sys.exit()


class SwitcherWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        QTimer.singleShot(100, self.update_status)

    def init_ui(self):
        self.setWindowTitle("Docker & LeiDian 9 Switcher")
        self.setFixedSize(450, 300)

        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)
        main_layout.setSpacing(20)

        title_label = QLabel("Docker & LeiDian 9 Switcher")
        title_font = QFont("Arial", 16, QFont.Bold)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setStyleSheet("color: #000000;")
        main_layout.addWidget(title_label)

        self.status_label = QLabel("Current Status: Loading...")
        status_font = QFont("Arial", 11)
        self.status_label.setFont(status_font)
        self.status_label.setAlignment(Qt.AlignCenter)
        self.status_label.setStyleSheet("padding: 10px; background-color: #f0f0f0; border-radius: 5px; color: #000000;")
        main_layout.addWidget(self.status_label)

        button_layout = QVBoxLayout()
        button_layout.setSpacing(10)

        self.docker_btn = QPushButton("Enable Docker/WSL Mode")
        self.docker_btn.setMinimumHeight(40)
        self.docker_btn.setStyleSheet("""
            QPushButton {
                background-color: #0078d4;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #106ebe;
            }
            QPushButton:pressed {
                background-color: #005a9e;
            }
        """)
        self.docker_btn.clicked.connect(self.enable_docker)
        button_layout.addWidget(self.docker_btn)

        self.leidian_btn = QPushButton("Enable LeiDian Mode")
        self.leidian_btn.setMinimumHeight(40)
        self.leidian_btn.setStyleSheet("""
            QPushButton {
                background-color: #16c60c;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #13a10e;
            }
            QPushButton:pressed {
                background-color: #107c10;
            }
        """)
        self.leidian_btn.clicked.connect(self.enable_leidian)
        button_layout.addWidget(self.leidian_btn)

        self.refresh_btn = QPushButton("Refresh Status")
        self.refresh_btn.setMinimumHeight(35)
        self.refresh_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                border-radius: 5px;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
            QPushButton:pressed {
                background-color: #545b62;
            }
        """)
        self.refresh_btn.clicked.connect(self.update_status)
        button_layout.addWidget(self.refresh_btn)

        main_layout.addLayout(button_layout)

        info_label = QLabel("Note: Restart required after switching")
        info_font = QFont("Arial", 9)
        info_label.setFont(info_font)
        info_label.setAlignment(Qt.AlignCenter)
        info_label.setStyleSheet("color: #555555;")
        main_layout.addWidget(info_label)

        main_layout.addStretch()

        central_widget.setLayout(main_layout)

    def get_hyperv_status(self):
        try:
            result = subprocess.run(
                ["bcdedit", "/enum", "{current}"],
                capture_output=True,
                text=True,
                check=True
            )
            output = result.stdout

            if "hypervisorlaunchtype" in output.lower():
                if "auto" in output.lower():
                    return "Docker/WSL Mode (Hyper-V Enabled)"
                elif "off" in output.lower():
                    return "LeiDian Mode (Hyper-V Disabled)"
            return "Unknown"
        except:
            return "Error reading status"

    def update_status(self):
        status = self.get_hyperv_status()
        self.status_label.setText(f"Current Status: {status}")

    def enable_docker(self):
        try:
            subprocess.run(
                ["bcdedit", "/set", "hypervisorlaunchtype", "auto"],
                check=True,
                capture_output=True
            )
            QMessageBox.information(
                self,
                "Success",
                "Docker/WSL mode enabled.\nPlease restart your computer."
            )
            self.update_status()
        except subprocess.CalledProcessError as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Failed to enable Docker mode:\n{e}"
            )

    def enable_leidian(self):
        try:
            subprocess.run(
                ["bcdedit", "/set", "hypervisorlaunchtype", "off"],
                check=True,
                capture_output=True
            )
            QMessageBox.information(
                self,
                "Success",
                "LeiDian mode enabled.\nPlease restart your computer."
            )
            self.update_status()
        except subprocess.CalledProcessError as e:
            QMessageBox.critical(
                self,
                "Error",
                f"Failed to enable LeiDian mode:\n{e}"
            )


if __name__ == "__main__":
    run_as_admin()
    app = QApplication(sys.argv)
    window = SwitcherWindow()
    window.show()
    sys.exit(app.exec())
