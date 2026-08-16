import sys
import time
from pathlib import Path

import cv2 as cv
import mediapipe as mp
import yaml
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

import visualization
from focus import FocusTracker
from video import Player


def main():
    src_folder = Path(__file__).parent
    config_file = src_folder.parent / "config.yml"
    with open(config_file, "r") as f:
        config_data = yaml.load(f, Loader=yaml.FullLoader)


    base_options = python.BaseOptions(
        model_asset_path=str(src_folder.parent / "model" / "face_landmarker.task")
    )
    options = vision.FaceLandmarkerOptions(
        base_options=base_options,
        output_face_blendshapes=True,
        running_mode=vision.RunningMode.VIDEO,
        output_facial_transformation_matrixes=True,
        num_faces=1,
    )
    detector = vision.FaceLandmarker.create_from_options(options)

    debugMode = config_data["debug"]

    cap = cv.VideoCapture(0)
    start_time = time.time()
    focusTracker = FocusTracker(config_data["focus_threshold"],
                                config_data["max_unfocus_time_seconds"], Player())

    while True:
        ret, img = cap.read()

        if not ret:
            print("Can not read image. Exiting...")
            sys.exit()

        image = mp.Image(image_format=mp.ImageFormat.SRGB, data=img)

        timestamp_ms = int((time.time() - start_time) * 1000)
        detection_result = detector.detect_for_video(image, timestamp_ms)

        if detection_result.face_blendshapes:
            focusTracker.determine_focus(detection_result.face_blendshapes)

        if debugMode:
            annotated_image = visualization.draw_landmarks_on_image(image.numpy_view(), detection_result)

            cv.imshow("Facial detection", cv.cvtColor(annotated_image, cv.COLOR_RGB2BGR))

        if cv.waitKey(1) == ord("q"):
            break

    cap.release()
    cv.destroyAllWindows()


if __name__ == "__main__":
    main()
