import cv2
import mediapipe as mp
from wait_for_next_round import *
from random_card import *
from indentify_object import *
import numpy as np
import random

while True:
    screen.fill((0, 0, 0))
    wait_hands_up()
    show_text('Next round')
    card, answer = new_card()
    show_card(card)

    item = None
    while item is None:
        item = item_in_hand()

    if item == answer:
        show_text('right')
    else:
        show_text('wrong')