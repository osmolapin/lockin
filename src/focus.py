from mediapipe.tasks.python.components.containers import Category
import time
import sys

from video import Player


class FocusTracker:
    currentBlendshapes = None
    unfocusedList = []

    def __init__(self, threshold: float):
        self.threshold = threshold
        self.player = Player()

    def determineFocus(self, blendshapes: list[list[Category]]):
        values = self.blendshapesToDict(blendshapes)

        eyeLookInLeft   =   values.get("eyeLookInLeft")
        eyeLookOutLeft  =   values.get("eyeLookOutLeft")
        eyeLookInRight  =   values.get("eyeLookInRight")
        eyeLookOutRight =   values.get("eyeLookOutRight")

        if (abs((eyeLookInLeft + eyeLookOutRight) - (eyeLookInRight + eyeLookOutLeft)) < 0.8):
            self.unfocusedList.clear()
            print("focusing")
        else:
            self.unfocusedList.append(time.time())
            print("not focusing")

            if self.unfocusedList[-1] - self.unfocusedList[0] > 2:
                self.player.play_video()

    def blendshapesToDict(self, blendshapes: list[list[Category]]) -> dict:
        result = {}
        for i in blendshapes[0]:
            result[i.category_name] = i.score

        return result
