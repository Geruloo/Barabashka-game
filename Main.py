import cv2
import mediapipe as mp
from wait_for_next_round import*
from random_card import*
from indentify_object import*

pl1_points=0
pl2_points=0
while pl1_points<10 and pl2_points<10:
    wait_hands_up()
    show_text('Next round')
    card,answer=new_card()
    show_card(card)
    item,player=wait_item()
    if item==answer:
        show_text('player '+str(player)+' right')
        if player==1:
            pl1_points+=1
        else:
            pl2_points+=1
    else:
        show_text('player '+str(player)+' wrong')
        show_text('correct: '+str(answer))
        if player==1:
            pl2_points+=1
        else:
            pl1_points+=1
    show_text('player 1 points:'+str(pl1_points))
    show_text('player 2 points:'+str(pl2_points))

if pl1_points==10:
    show_text('player 1 wins!')
else:
    show_text('player 2 wins!')
