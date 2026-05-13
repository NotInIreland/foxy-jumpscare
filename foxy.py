import sys
import random
import os

from PyQt6.QtWidgets import QApplication, QLabel, QWidget
from PyQt6.QtCore import Qt, QTimer, QUrl
from PyQt6.QtGui import QMovie
from PyQt6.QtMultimedia import QMediaPlayer, QAudioOutput

# ---------- PATHS + OTHER THINGS ----------
GIF_PATH = os.path.expanduser("~/foxy/foxy.gif")
SOUND_PATH = os.path.expanduser("~/foxy/jumpscare.wav")
os.environ["QT_AUDIO_BACKEND"] = "pulseaudio"
DISPLAY_TIME_MS = 1000

# ---------- CONFIG ----------
#checks every X ms
CHECK_INTERVAL = 1000
#1 in X Chance
X_CHANCE = 100_000

# ---------- THINKING ----------
class Jumpscare(QWidget):
    def __init__(self):
        super().__init__()

        # ---------- WINDOW SETuP ----------
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint |
            Qt.WindowType.WindowStaysOnTopHint |
            Qt.WindowType.Tool
        )

        # ---------- JUMPSCARE GIF ----------
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
        self.label = QLabel(self)
        self.label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label.setScaledContents(True)
        self.label.setStyleSheet("background: transparent;")
        self.movie = QMovie(GIF_PATH)
        self.label.setMovie(self.movie)

        # ---------- JUMPSCARE AUDIO ----------
        self.audio_output = QAudioOutput()
        self.audio_output.setVolume(1.0)
        self.player = QMediaPlayer()
        self.player.setAudioOutput(self.audio_output)
        self.player.setSource(QUrl.fromLocalFile(SOUND_PATH))
        self.active_audio = []

        # ---------- JUMPSCARE ----------
        self.showFullScreen()
        self.player.play()
        self.active_audio.append(self.player)
        QTimer.singleShot(200, self.start_gif)
        QTimer.singleShot(DISPLAY_TIME_MS, self.hide)
        QTimer.singleShot(1200, lambda: self.active_audio.remove(self.player))


#plays the gif
    def start_gif(self):
        self.movie.start()
        self.label.setGeometry(self.rect())

#makes the gif take up the screen
    def resizeEvent(self, event):
        self.label.setGeometry(self.rect())


# ---------- TIMER ----------
class Controller:
    def __init__(self):
        self.timer = QTimer()
        self.timer.timeout.connect(self.roll)
        self.timer.start(CHECK_INTERVAL)
        self.active_scares = []

    def roll(self):
        if random.randint(1, X_CHANCE) == 1:
            scare = Jumpscare()
            scare.show()
            self.active_scares.append(scare)
            QTimer.singleShot(3000, lambda s=scare: self.active_scares.remove(scare))


def main():
    app = QApplication(sys.argv)
    controller = Controller()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
