import os
import pygame
import random
import cv2
import numpy as np
from answers import answers

def cut_white_background(surface):
    arr=pygame.surfarray.array3d(surface).transpose(1,0,2)
    gray=cv2.cvtColor(arr,cv2.COLOR_RGB2GRAY)
    _,thresh=cv2.threshold(gray,240,255,cv2.THRESH_BINARY_INV)
    contours,_=cv2.findContours(thresh,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    mask=np.zeros(gray.shape,dtype=np.uint8)
    cv2.drawContours(mask,contours,-1,255,thickness=cv2.FILLED)
    rgba=np.dstack([arr,mask])
    return pygame.image.frombuffer(rgba.tobytes(),(rgba.shape[1],rgba.shape[0]),"RGBA").convert_alpha()

def new_card():
    number=random.choice(list(answers))
    card=pygame.image.load(f'Cards/card_{number}.png')
    card=cut_white_background(card)
    k=min(screen.get_height()/card.get_width(),screen.get_width()/card.get_height())*0.95
    card=pygame.transform.rotozoom(card,90,k)
    return card,answers[number]

pygame.init()
info=pygame.display.Info()
half=info.current_w//2
os.environ['SDL_VIDEO_WINDOW_POS']=str(half)+',30'
screen=pygame.display.set_mode((half,info.current_h-80))
font=pygame.font.SysFont('arial',100)

def show_card(card):
    screen.fill((0,0,0))
    screen.blit(card,card.get_rect(center=screen.get_rect().center))
    pygame.display.flip()

def show_text(text,color=(255,255,255),text2='',color2=(255,255,255)):
    screen.fill((0,0,0))
    x,y=screen.get_rect().center
    if text2!='':
        y-=60
        picture=font.render(text2,True,color2)
        screen.blit(picture,picture.get_rect(center=(x,y+120)))
    picture=font.render(text,True,color)
    screen.blit(picture,picture.get_rect(center=(x,y)))
    pygame.display.flip()
    pygame.time.wait(2000)
