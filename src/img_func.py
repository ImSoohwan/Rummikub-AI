import cv2
import numpy as np

def crop_img_by_coord(img, x1, y1, x2, y2):
    '''
    Crop an image by coordinates.

    :param img: openCV image (numpy array)
    :param x1: top left x coordinate
    :param y1: top left y coordinate
    :param x2: bottom right x coordinate
    :param y2: bottom right y coordinate
    '''
    x1, y1, x2, y2 = map(lambda v: int(round(v)), [x1, y1, x2, y2])
    # check bounds
    h, w = img.shape[:2]
    x1 = max(0, min(x1, w))
    x2 = max(0, min(x2, w))
    y1 = max(0, min(y1, h))
    y2 = max(0, min(y2, h))

    # apply cropping
    cropped = img[y1:y2, x1:x2]
    return cropped

def scale_image(img, scale):
    """
    Scale an image by a given factor.
    :param img: openCV image (numpy array)
    :param scale: float, scaling factor (e.g., 2.0 for double size, 0.5 for half size)
    :return: scaled image (numpy array)
    """
    if scale <= 0:
        raise ValueError("scale 값은 0보다 커야 합니다.")

    h, w = img.shape[:2]
    new_w = int(w * scale)
    new_h = int(h * scale)

    # INTER_LINEAR: scale up / INTER_AREA: scale down
    interpolation = cv2.INTER_LINEAR if scale >= 1.0 else cv2.INTER_AREA

    resized = cv2.resize(img, (new_w, new_h), interpolation=interpolation)
    return resized

def get_size(img):
    return img.shape[:2]