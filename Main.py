import cv2
import mediapipe as mp
import numpy as np
import random
colors = {
    'red': {
        'bgr': (0, 0, 255),
        'hsv_lower': [(0, 100, 100), (170, 100, 100)],
        'hsv_upper': [(10, 255, 255), (180, 255, 255)]
    },
    'green': {
        'bgr': (0, 255, 0),
        'hsv_lower': [(40, 50, 50)],
        'hsv_upper': [(80, 255, 255)]
    },
    'blue': {
        'bgr': (255, 0, 0),
        'hsv_lower': [(100, 150, 50)],
        'hsv_upper': [(140, 255, 255)]
    },
    'yellow': {
        'bgr': (0, 255, 255),
        'hsv_lower': [(20, 100, 100)],
        'hsv_upper': [(35, 255, 255)]
    },
    'magenta'  : {
        'bgr': (255, 0, 255),
        'hsv_lower': [(140, 50, 50)],
        'hsv_upper': [(170, 255, 255)]
    }
}
