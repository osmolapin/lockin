import time
from mediapipe.tasks.python.components.containers import Category


class FocusDetector:

    def __init__(self, threshold: float, max_unfocus_time_seconds: int):
        self.threshold = threshold
        self.max_unfocus_time_seconds = max_unfocus_time_seconds
        self.unfocusedSince = None


    def determine_focus(self, blendshapes: list[list[Category]]):
        values = self.blendshapes_to_dict(blendshapes)
        if (self.eyesInTheMiddle(values)):
            self.unfocusedSince = None
            print("focusing")
        else:
            if self.unfocusedSince == None:
                self.unfocusedSince = time.time()
            elif time.time() - self.unfocusedSince > self.max_unfocus_time_seconds:
                self.unfocusedSince = None
                print("played video")

            print("not focusing")

    def eyesInTheMiddle(self, values):
        return abs((values["eyeLookInLeft"] + values["eyeLookOutRight"]) - (values["eyeLookInRight"] + values["eyeLookOutLeft"])) < self.threshold

    def blendshapes_to_dict(self, blendshapes: list[list[Category]]) -> dict:
        result = {}
        for i in blendshapes[0]:
            result[i.category_name] = i.score

        return result
