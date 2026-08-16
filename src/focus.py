import time

from mediapipe.tasks.python.components.containers import Category

from video import Player


class FocusTracker:

    def __init__(self, threshold: float, max_unfocus_time_seconds: int, player: Player):
        self.threshold = threshold
        self.max_unfocus_time_seconds = max_unfocus_time_seconds
        self.player = player
        self.unfocusedSince = None

    def determine_focus(self, blendshapes: list[list[Category]]):
        values = self.blendshapes_to_dict(blendshapes)

        isFocused = abs((values["eyeLookInLeft"] + values["eyeLookOutRight"]) - (values["eyeLookInRight"] + values["eyeLookOutLeft"])) < self.threshold

        if (isFocused):
            self.unfocusedSince = None
            print("focusing")
        else:
            if self.unfocusedSince == None:
                self.unfocusedSince = time.time()
            elif time.time() - self.unfocusedSince > self.max_unfocus_time_seconds:
                self.player.play_video()
                self.unfocusedSince = None
                print("played video")

            print("not focusing")

    def blendshapes_to_dict(self, blendshapes: list[list[Category]]) -> dict:
        result = {}
        for i in blendshapes[0]:
            result[i.category_name] = i.score

        return result
