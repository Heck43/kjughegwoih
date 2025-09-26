import subprocess
import sys
import keyboard
from PyQt6.QtWidgets import QApplication, QMainWindow, QPushButton, QHBoxLayout, QWidget
from PyQt6.QtCore import Qt, QSize, QPoint
from PyQt6.QtGui import QFont

class MusicWidget(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Music Widget")
        self.setFixedSize(180, 60)  # Компактный размер
        self.setWindowFlags(Qt.WindowType.FramelessWindowHint | Qt.WindowType.WindowStaysOnBottomHint | Qt.WindowType.Tool)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)  # Прозрачный фон

        # Стили для тёмной темы
        self.setStyleSheet("""
            QMainWindow {
                background-color: rgba(28, 37, 38, 200);
                border-radius: 10px;
            }
            QPushButton {
                background-color: #3C4F50;
                color: #E0FBFC;
                border: none;
                border-radius: 8px;
                padding: 5px;
                font-size: 14px;
                font-family: Arial;
            }
            QPushButton:hover {
                background-color: #98C1D9;
            }
        """)

        # Центральный виджет и layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QHBoxLayout(central_widget)
        layout.setContentsMargins(10, 10, 10, 10)
        layout.setSpacing(5)

        # Кнопки с Unicode-иконками
        btn_prev = QPushButton("◄◄")
        btn_prev.setFixedSize(50, 40)
        btn_prev.clicked.connect(self.prev_track)
        layout.addWidget(btn_prev)

        btn_playpause = QPushButton("▶/❚❚")
        btn_playpause.setFixedSize(50, 40)
        btn_playpause.clicked.connect(self.play_pause)
        layout.addWidget(btn_playpause)

        btn_next = QPushButton("►►")
        btn_next.setFixedSize(50, 40)
        btn_next.clicked.connect(self.next_track)
        layout.addWidget(btn_next)

        # Устанавливаем начальную позицию
        self.move(QPoint(810, 620))  # Появляется в левом верхнем углу

        # Перетаскивание
        self.old_pos = None
        self.setMouseTracking(True)  # Включаем отслеживание мыши

        # Настраиваем глобальные горячие клавиши
        keyboard.add_hotkey("ctrl + right", self.next_track)
        keyboard.add_hotkey("ctrl + left", self.prev_track)
        keyboard.add_hotkey("ctrl + space", self.play_pause)

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton and not self.childAt(event.position().toPoint()):
            self.old_pos = event.position().toPoint()

    def mouseMoveEvent(self, event):
        if self.old_pos is not None and not self.childAt(event.position().toPoint()):
            delta = event.position().toPoint() - self.old_pos
            self.move(self.x() + delta.x(), self.y() + delta.y())
            self.old_pos = event.position().toPoint()

    def mouseReleaseEvent(self, event):
        self.old_pos = None

    def send_media_command(self, command):
        try:
            subprocess.run(["adb", "shell", "cmd", "media_session", "dispatch", command], check=True)
            print(f"Команда '{command}' отправлена успешно.")
        except subprocess.CalledProcessError as e:
            print(f"Ошибка: {e}. Убедись, что ADB установлен и устройство подключено.")

    def next_track(self):
        self.send_media_command("next")

    def prev_track(self):
        self.send_media_command("previous")

    def play_pause(self):
        self.send_media_command("play-pause")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = MusicWidget()
    widget.show()
    sys.exit(app.exec())