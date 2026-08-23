import cv2 as cv
from mediapipe import Image, ImageFormat

class Camera:
    """OpenCV camera wrapper"""

    def __init__(self):
        self.cap = cv.VideoCapture(0)

    def get_image(self):
        ret, img = self.cap.read()

        if ret:
            rgb = cv.cvtColor(img, cv.COLOR_BGR2RGB)
            return Image(image_format=ImageFormat.SRGB, data=rgb)
        else:
            raise Exception("Can not read image from camera")

    def close(self):
        self.cap.release()
        cv.destroyAllWindows()