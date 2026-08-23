import config
from vision import face_detector, camera, focus_detector
import time
from ui import camera_view

def main():
    """Main loop of the program"""

    config_data = config.load_config()
    detector = face_detector.create_detector()
    cam = camera.Camera()
    focus = focus_detector.FocusDetector(config_data["focus_threshold"], config_data["max_unfocus_time_seconds"])

    debugMode = config_data["debug"]
    start_time = time.time()

    while True:
        image = cam.get_image()

        timestamp_ms = int((time.time() - start_time) * 1000)
        detection_result = detector.detect_for_video(image, timestamp_ms)

        if (detection_result.face_blendshapes):
            focus.determine_focus(detection_result.face_blendshapes)
            print(detection_result.facial_transformation_matrixes)

        annotated_image = face_detector.draw_landmarks_on_image(image.numpy_view(), detection_result)

        if debugMode:
            camera_view.show_rgb_image("Live image", annotated_image)

        if camera_view.key_pressed("q"):
            break

    cam.close()

if __name__ == "__main__":
    main()