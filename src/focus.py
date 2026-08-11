import time

from mediapipe.tasks.python.components.containers import Category

from video import Player


class FocusTracker:

    def __init__(self, threshold: float, max_unfocus_time_seconds: int):
        self.threshold = threshold
        self.max_unfocus_time_seconds = max_unfocus_time_seconds
        self.player = Player()
        self.unfocusedList = []

    def determine_focus(self, blendshapes: list[list[Category]]) -> bool:
        values = self.blendshapes_to_dict(blendshapes)

        eye_look_in_left = values.get("eyeLookInLeft")
        eye_look_out_left = values.get("eyeLookOutLeft")
        eye_look_in_right = values.get("eyeLookInRight")
        eye_look_out_right = values.get("eyeLookOutRight")

        if (abs((eye_look_in_left + eye_look_out_right) - (eye_look_in_right + eye_look_out_left)) < self.threshold):
            self.unfocusedList.clear()
            print("focusing")
            return True
        else:
            self.unfocusedList.append(time.time())
            print("not focusing")

            if self.unfocusedList[-1] - self.unfocusedList[0] > self.max_unfocus_time_seconds:
                self.player.play_video()

            self.unfocusedList.clear()

            return False

    def blendshapes_to_dict(self, blendshapes: list[list[Category]]) -> dict:
        result = {}
        for i in blendshapes[0]:
            result[i.category_name] = i.score

        return result
