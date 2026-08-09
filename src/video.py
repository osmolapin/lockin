import os
import random
import sys
from pathlib import Path

import vlc
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget


class Player:
    def __init__(self):
        self.paths = self.get_video_files()

    def play_video(self):
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)

        window = QMainWindow()
        video_widget = QWidget()

        window.setCentralWidget(video_widget)
        window.showFullScreen()

        self.player = vlc.MediaPlayer(random.choice(self.paths))
        self.player.set_nsobject(int(video_widget.winId()))

        self.window = window
        self.app = app

        timer = QTimer()
        timer.timeout.connect(self.check_video)
        timer.start(100)

        self.player.play()

        app.exec()

        timer.stop()
        self.player.stop()


    def check_video(self):
        state = self.player.get_state()

        if state == vlc.State.Ended:
            self.window.close()
            self.app.quit()

    def get_video_files(self) -> list:
        folder_path = Path(__file__).parent.parent / "videos"

        video_files = []
        for file in os.listdir(folder_path):
            if file.lower().endswith(".mp4"):
                video_files.append(os.path.join(folder_path, file))

        if not video_files:
            raise FileNotFoundError(f"No video files found in {folder_path}")

        return video_files