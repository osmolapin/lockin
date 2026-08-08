import sys
import vlc

from PySide6.QtWidgets import QApplication, QMainWindow, QWidget
from PySide6.QtCore import QTimer

class Player:
    def __init__(self):
        self.path = "../videos/goggins0.mp4"

    def play_video(self):
        # Reuse an existing QApplication if one already exists,
        # otherwise create one. You can only have ONE QApplication per process.
        app = QApplication.instance()
        created_app = False
        if app is None:
            app = QApplication(sys.argv)
            created_app = True

        window = QMainWindow()
        video_widget = QWidget()

        window.setCentralWidget(video_widget)
        window.showFullScreen()

        self.player = vlc.MediaPlayer(self.path)
        self.player.set_nsobject(int(video_widget.winId()))

        self.window = window
        self.app = app

        timer = QTimer()
        timer.timeout.connect(self.check_video)
        timer.start(100)

        self.player.play()

        # This blocks until app.quit() or window.close() ends this local loop,
        # but it does NOT kill the whole process.
        app.exec()

        # Cleanup after the video window closes
        timer.stop()
        self.player.stop()

        return  # control returns to whatever called play_video()


    def check_video(self):
        state = self.player.get_state()

        if state == vlc.State.Ended:
            self.window.close()
            self.app.quit()
