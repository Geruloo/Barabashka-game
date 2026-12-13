from lobbywindow import*
lobby()
import cv2
import pygame
from wait_for_next_round import*
from random_card import*
from indentify_object import*

def play(name):
    pygame.mixer.music.load('sounds/'+name+'.mp3')
    pygame.mixer.music.play()

cv2.namedWindow('camera',cv2.WINDOW_NORMAL)
cv2.resizeWindow('camera',half,int(half*cap.get(cv2.CAP_PROP_FRAME_HEIGHT)/cap.get(cv2.CAP_PROP_FRAME_WIDTH)))
cv2.moveWindow('camera',0,0)

while points[0]<10 and points[1]<10:
    wait_hands_up()
    play('new_round')
    show_text('Next round',(0,170,255))
    card,answer=new_card()
    show_card(card)
    item,player=wait_item()
    if item==answer:
        play('right_ans')
        show_text('right',(0,220,0))
    else:
        show_text('wrong',(255,50,50),'correct: '+answer,(255,220,0))
        if player==1:
            player=2
        else:
            player=1
    points[player-1]+=1
    show_text('point to player '+str(player),(255,220,0))

play('win_player'+str(player))
show_text('player '+str(player)+' wins!',(255,215,0))

