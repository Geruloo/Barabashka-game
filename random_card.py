import pygame
import random
import sys
import cv2
import numpy as np
from answers import answers

def cut_white_background(surface, threshold=240):
    arr = pygame.surfarray.array3d(surface)
    arr = np.transpose(arr, (1, 0, 2))
    bgr = cv2.cvtColor(arr, cv2.COLOR_RGB2BGR)

    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    _, thresh = cv2.threshold(gray, threshold, 255, cv2.THRESH_BINARY_INV)

    contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    mask = np.zeros(gray.shape, dtype=np.uint8)
    cv2.drawContours(mask, contours, -1, 255, thickness=cv2.FILLED)

    rgba = np.dstack([arr, mask])
    return pygame.image.frombuffer(rgba.tobytes(), (rgba.shape[1], rgba.shape[0]), "RGBA").convert_alpha()

def new_card():
    number = random.randint(1, len(answers))
    card = pygame.image.load(f'Cards/card_{number}.png')
    card = cut_white_background(card)
    card = pygame.transform.rotate(card, 90)
    return card, answers[number]

pygame.init()
screen = pygame.display.set_mode((800, 600))

card, answer = new_card()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            card, answer = new_card()

    screen.fill((0, 0, 0))
    screen.blit(card, card.get_rect(center=(400, 300)))
    pygame.display.flip()

pygame.quit()
sys.exit()