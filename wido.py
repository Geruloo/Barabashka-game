import pygame
import random
import sys

pygame.init()
screen = pygame.display.set_mode((800, 600))

img0 = pygame.image.load('img/img.png').convert_alpha()
img1 = pygame.image.load('img/img_1.png').convert_alpha()
img2 = pygame.image.load('img/img_2.png').convert_alpha()
img3 = pygame.image.load('img/img_3.png').convert_alpha()
img4 = pygame.image.load('img/img_4.png').convert_alpha()
img5 = pygame.image.load('img/img_5.png').convert_alpha()
img6 = pygame.image.load('img/img_6.png').convert_alpha()
img7 = pygame.image.load('img/img_7.png').convert_alpha()
img8 = pygame.image.load('img/img_8.png').convert_alpha()
img9 = pygame.image.load('img/img_9.png').convert_alpha()
img10 = pygame.image.load('img/img_10.png').convert_alpha()
img11 = pygame.image.load('img/img_11.png').convert_alpha()
img12 = pygame.image.load('img/img_12.png').convert_alpha()
img13 = pygame.image.load('img/img_13.png').convert_alpha()
img14 = pygame.image.load('img/img_14.png').convert_alpha()
img15 = pygame.image.load('img/img_15.png').convert_alpha()
img16 = pygame.image.load('img/img_16.png').convert_alpha()
img17 = pygame.image.load('img/img_17.png').convert_alpha()
img18 = pygame.image.load('img/img_18.png').convert_alpha()
img19 = pygame.image.load('img/img_19.png').convert_alpha()

loaded_images = [img0, img1, img2, img3, img4,
    img5, img6, img7, img8, img9,
    img10, img11, img12, img13, img14,
    img15, img16, img17, img18, img19]

random_img = random.choice(loaded_images)
rotated_image = pygame.transform.rotate(random_img, 90)
image_rect = rotated_image.get_rect(center=(400, 300))

screen.fill((0, 0, 0))
screen.blit(rotated_image, image_rect)
pygame.display.flip()

pygame.event.pump()
pygame.time.wait(5000)

pygame.quit()
sys.exit()