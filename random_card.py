import pygame
import random
import sys
import cv2
import numpy as np

pygame.init()
screen = pygame.display.set_mode((800, 600))

img0 = pygame.image.load('Cards/card_0.png').convert_alpha()
img1 = pygame.image.load('Cards/card_1.png').convert_alpha()
img2 = pygame.image.load('Cards/card_2.png').convert_alpha()
img3 = pygame.image.load('Cards/card_3.png').convert_alpha()
img4 = pygame.image.load('Cards/card_4.png').convert_alpha()
img5 = pygame.image.load('Cards/card_5.png').convert_alpha()
img6 = pygame.image.load('Cards/card_6.png').convert_alpha()
img7 = pygame.image.load('Cards/card_7.png').convert_alpha()
img8 = pygame.image.load('Cards/card_8.png').convert_alpha()
img9 = pygame.image.load('Cards/card_9.png').convert_alpha()
img10 = pygame.image.load('Cards/card_10.png').convert_alpha()
img11 = pygame.image.load('Cards/card_11.png').convert_alpha()
img12 = pygame.image.load('Cards/card_12.png').convert_alpha()
img13 = pygame.image.load('Cards/card_13.png').convert_alpha()
img14 = pygame.image.load('Cards/card_14.png').convert_alpha()
img15 = pygame.image.load('Cards/card_15.png').convert_alpha()
img16 = pygame.image.load('Cards/card_16.png').convert_alpha()
img17 = pygame.image.load('Cards/card_17.png').convert_alpha()
img18 = pygame.image.load('Cards/card_18.png').convert_alpha()
img19 = pygame.image.load('Cards/card_19.png').convert_alpha()

loaded_images = [img0, img1, img2, img3, img4,
    img5, img6, img7, img8, img9,
    img10, img11, img12, img13, img14,
    img15, img16, img17, img18, img19]
#new 10 random cards
img20 = pygame.image.load('Cards/card_20.png').convert_alpha()
img21 = pygame.image.load('Cards/card_21.png').convert_alpha()
img22 = pygame.image.load('Cards/card_22.png').convert_alpha()
img23 = pygame.image.load('Cards/card_23.png').convert_alpha()
img24 = pygame.image.load('Cards/card_24.png').convert_alpha()
img25 = pygame.image.load('Cards/card_25.png').convert_alpha()
img26 = pygame.image.load('Cards/card_26.png').convert_alpha()
img27 = pygame.image.load('Cards/card_27.png').convert_alpha()
loaded_images += [img20, img21, img22, img23, img24, img25, img26, img27]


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


loaded_images = [cut_white_background(s) for s in loaded_images]

random_img = random.choice(loaded_images)
rotated_image = pygame.transform.rotate(random_img, 90)
image_rect = rotated_image.get_rect(center=(400, 300))

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

    screen.fill((0, 0, 0))
    screen.blit(rotated_image, image_rect)
    pygame.display.flip()

pygame.quit()
sys.exit()