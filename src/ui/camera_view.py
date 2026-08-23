import cv2 as cv

def show_rgb_image(window_name: str, image):
    """Show image, converting RGB to BGR format"""

    cv.imshow(window_name, cv.cvtColor(image, cv.COLOR_RGB2BGR))

def key_pressed(key) -> bool:
    """
    Checks if desired key is pressed.
    :param key: Key pressed
    :return: True or False depending on key
    """

    if cv.waitKey(1) == ord(key):
        return True
    else:
        return False