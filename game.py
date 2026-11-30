#import stuff
import pygame
from hole1 import Hole1
from hole2 import Hole2
from hole3 import Hole3
from hole4 import Hole4
from hole5 import Hole5
from hole6 import Hole6
from hole7 import Hole7
from hole8 import Hole8
from hole9 import Hole9
import ball
pygame.init()

#bring in constant
TS = 80
WIDTH = 15 * TS
HEIGHT = 8 * TS
SIZE = (WIDTH,HEIGHT)

#build screen
screen = pygame.display.set_mode(SIZE)
#make background
intro_col = (45,100,85)
back_col = (45,100,85)
bg = pygame.Surface(SIZE)
bg.fill(intro_col)
bg2 = pygame.Surface(SIZE)
bg2.fill(back_col)
#load in font
funky_font1 = pygame.font.Font("funky.ttf", size = 100)
funky_font2 = pygame.font.Font("funky.ttf", size = 30)
#render title to surface
title_surface1 = funky_font1.render("Putt Party", True, (255,255,255))
title_rect1 = title_surface1.get_rect()
title_rect1.center = (WIDTH/2, HEIGHT/2 - 175)
title_surface2 = funky_font2.render("Single Player", True, (255,255,255))
title_rect2 = title_surface2.get_rect()
title_rect2.center = (WIDTH/4, (HEIGHT/8) * 5)
title_surface3 = funky_font2.render("Multi Player", True, (255,255,255))
title_rect3 = title_surface3.get_rect()
title_rect3.center = ((WIDTH/4) * 3, (HEIGHT/8) * 5)

#bring in holes
holes = [Hole1(TS), Hole2(TS), Hole3(TS), Hole4(TS), Hole5(TS), Hole6(TS), Hole7(TS), Hole8(TS), Hole9(TS)]
hole_num = 0
hole = holes[hole_num]
#total hits from [player1, player2]
total_hits = [0,0]
#make players
players = 1
#bring in clock
clock = pygame.time.Clock() 

def make_balls(h,num_players):
    balls = []
    if num_players == 1:
        balls.append(ball.Ball("red", h.start_pos))
    else:
        balls.append(ball.Ball("red", (h.start_pos[0], h.start_pos[1] - 18)))
        balls.append(ball.Ball("blue", (h.start_pos[0], h.start_pos[1] + 18)))
    return balls

#Intro screen loop
running = 1
while running:
    #blit background onto screen
    screen.blit(bg,(0,0))
    #blit title to the screen
    screen.blit(title_surface1, title_rect1)
    screen.blit(title_surface2, title_rect2)
    screen.blit(title_surface3, title_rect3)
    #flip screen
    pygame.display.flip()
    #get events
    events = pygame.event.get()
    for e in events:
        if e.type == pygame.QUIT:
            pygame.quit()
        if e.type == pygame.MOUSEBUTTONDOWN:
            if title_rect2.collidepoint(e.pos):
                players = 1
                running = 0
            if title_rect3.collidepoint(e.pos):
                players = 2
                running = 0
                
            
                
#Rounds
if running == 0:
    ball_list = make_balls(hole,players)
        
    #whose turn it is
    turn = 0
    #will be true when ball is rolling
    waiting = False
    show_final = False
    
    running2 = 1
    while running2:
        clock.tick(60)
        #blit background onto screen
        screen.blit(bg2,(0,0))
        #draw hole 1
        hole.draw(screen)
        #draw balls
        for i in ball_list:
            i.draw(screen)
        #whose turn
        current = ball_list[turn]
        #draw hit counts
        for i in ball_list:
            hit_text = funky_font2.render("P" + str(i.player + 1) + "hits:" + str(hole.get_hits(i.player)), True, (255,255,255))
            screen.blit(hit_text, (20 + i.player * 250, 20))
        #show msg when ball goes in hole
        all_done = True
        for i in ball_list:
            if not i.in_hole:
                all_done = False
        if all_done:
            done_text = funky_font2.render("Hole Complete!", True, (255,255,255))
            screen.blit(done_text, done_text.get_rect(center = (WIDTH/2,HEIGHT - 60)))
        #flip screen
        pygame.display.flip()
        #change holes
        if all_done and hole_num < len(holes) - 1:
            #give it a sec
            pygame.time.wait(2000)
            #add the holes hits to total
            for i in ball_list:
                total_hits[i.player] = total_hits[i.player] + hole.get_hits(i.player)
            #switch to next hole and make new balls for hole
            hole_num = hole_num + 1
            hole = holes[hole_num]
            ball_list = make_balls(hole,players)
            turn = 0
            waiting = False
        #last hole is done so go to the final screen
        elif all_done:
            #give it a sec
            pygame.time.wait(2000)
            #add the last holes hits to total
            for i in ball_list:
                total_hits[i.player] = total_hits[i.player] + hole.get_hits(i.player)
            #tell the game to show the final screen and leave the rounds loop
            show_final = True
            running2 = 0
        #get events
        events = pygame.event.get()
        for e in events:
            if e.type == pygame.QUIT:
                running2 = 0
            #hold down on ball
            if e.type == pygame.MOUSEBUTTONDOWN:
                if not current.moving and not current.in_hole and current.click(e.pos):
                    current.start_hold()
            #let go to hit ball
            if e.type == pygame.MOUSEBUTTONUP:
                if current.holding:
                    current.shoot(e.pos)
                    hole.add_hit(current.player)
                    waiting = True
        #move ball and see if fell in hole
        for i in ball_list:
            i.update(hole.walls)
            hole.check_hole(i)
        #change turns
        if waiting and not current.moving:
            waiting = False
            for n in range(1, len(ball_list) + 1):
                next_turn = (turn + n) % len(ball_list)
                if not ball_list[next_turn].in_hole:
                    turn = next_turn
                    break
                
    #Final screen
    if show_final:
        #render the title and scores to surfaces
        final_title = funky_font1.render("Final Score", True, (255,255,255))
        final_title_rect = final_title.get_rect(center = (WIDTH/2, HEIGHT/2 - 150))
        p1_text = funky_font2.render("Player 1: " + str(total_hits[0]) + " hits", True, (255,255,255))
        p2_text = funky_font2.render("Player 2: " + str(total_hits[1]) + " hits", True, (255,255,255))
        #one player gets the exact middle, two players share the middle
        if players == 1:
            p1_rect = p1_text.get_rect(center = (WIDTH/2, HEIGHT/2))
        else:
            p1_rect = p1_text.get_rect(center = (WIDTH/2, HEIGHT/2 - 30))
            p2_rect = p2_text.get_rect(center = (WIDTH/2, HEIGHT/2 + 30))
        
        running3 = 1
        while running3:
            clock.tick(60)
            #blit background onto screen
            screen.blit(bg,(0,0))
            #blit title and scores to the screen
            screen.blit(final_title, final_title_rect)
            screen.blit(p1_text, p1_rect)
            if players == 2:
                screen.blit(p2_text, p2_rect)
            #flip screen
            pygame.display.flip()
            #get events
            events = pygame.event.get()
            for e in events:
                if e.type == pygame.QUIT:
                    running3 = 0

pygame.quit()