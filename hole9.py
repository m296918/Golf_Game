#import stuff
import pygame
import math

class Hole9():
    def __init__(self,ts):
        self.ts = ts
        #create file route for tiles
        self.filename = 'putt.png'
        self.sheet = pygame.image.load(self.filename)
        ground = self.sheet.subsurface(pygame.Rect(289, 256, 64, 64))
        self.ground = pygame.transform.scale(ground, (self.ts, self.ts))
        #create file route for block
        self.block = (128, 133, 65, 128)
        self.small_block = (257, 192, 64, 64)
        nrw_block = self.sheet.subsurface(pygame.Rect(385, 248, 32, 128))
        self.narrow_block = pygame.transform.rotozoom(nrw_block, 90, 1)
        #turn block
        self.turn_block = self.sheet.subsurface(pygame.Rect (369, 72, 32, 128))
        #start img
        self.start_img = self.sheet.subsurface(pygame.Rect(129,0,48,48))
        #hole img
        self.hole_img = self.sheet.subsurface(pygame.Rect(321,128,48,48))
        #create row of tiles
        self.top2_row = 1
        self.top_row = 2
        self.bot2_row = 5
        self.first_col = 1
        self.last_col = 10
        self.col2 = 11
        self.col3 = 12
        self.row2 = 1
        self.row3 = 6
        self.bot_row1 = 5
        self.bot_row2 = 6
        # position for the start and hole
        y_center = self.top_row * self.ts + int(self.ts/2)
        self.start_pos = (self.first_col * self.ts + int(self.ts / 2), y_center - 40)
        self.hole_pos = (self.first_col * self.ts + int(self.ts / 2), y_center + self.ts * 3.5)
        #list holding all spinning blocks [center position, current angle, degrees turned]
        self.turn_blocks = []
        #add spinning blocks
        self.add_turn_block(4,1.5,-3)
        self.add_turn_block(11,1.5,-4)
        self.add_turn_block(7,5.5,5)
        #rectangle to make thangs work :)
        self.start_rect = self.start_img.get_rect(center = self.start_pos)
        self.hole_rect = self.hole_img.get_rect(center = self.hole_pos)
        self.smbl_rect1 = pygame.Rect(11 * self.ts, y_center + 40, 64, 64)
        self.smbl_rect2 = pygame.Rect(12 * self.ts + 18, y_center + 128, 64, 64)
        self.smbl_rect4 = pygame.Rect(11 * self.ts - 32, y_center + 296, 64, 64)
        self.nrw_rect1 = pygame.Rect(9 * self.ts + 18, y_center + 198, 128, 32)
        self.nrw_rect2 = pygame.Rect(7 * self.ts + 18, y_center - 80, 128, 32)
        self.smbl_rect5 = pygame.Rect(8 * self.ts, y_center - 30, 64, 64)
        self.smbl_rect6 = pygame.Rect(4 * self.ts, y_center + 200, 64, 64)
        self.smbl_rect7 = pygame.Rect(4 * self.ts, y_center + 300, 64, 64)
        #area ball can roll on
        self.fairway = pygame.Rect(self.first_col*self.ts, self.top2_row*self.ts,(self.last_col - self.first_col + 1) * self.ts, (self.bot2_row - self.top2_row +1) * self.ts)
        self.fairway2 = pygame.Rect(self.col2*self.ts, self.row2*self.ts, (self.col3 - self.col2 + 1) * self.ts, (self.row3 - self.row2 + 1) * self.ts)
        self.fairway3 = pygame.Rect(self.first_col*self.ts, self.bot_row1*self.ts,(self.last_col - self.first_col + 1) * self.ts, (self.bot_row2 - self.bot_row1 +1) * self.ts)
        #create walls
        self.ground_tiles = []
        for r in range(self.top2_row, self.top_row + 1):
            for c in range(self.first_col, self.last_col + 1):
                self.ground_tiles.append((c,r))
        for c in range(self.col2, self.col3 + 1):
            for r in range(self.row2, self.row3 + 1):
                self.ground_tiles.append((c,r))
        for r in range(self.bot_row1, self.bot_row2 + 1):
            for c in range(self.first_col, self.last_col + 1):
                self.ground_tiles.append((c,r))
        #make all tiles that isnt a screen a wall
        self.walls = []
        for r in range(8):
            for c in range(15):
                if (c,r) not in self.ground_tiles:
                    self.walls.append(pygame.Rect(c * self.ts, r * self.ts, self.ts, self.ts))
        self.walls.append(self.smbl_rect1)
        self.walls.append(self.smbl_rect2)
        self.walls.append(self.smbl_rect4)
        self.walls.append(self.nrw_rect1)
        self.walls.append(self.nrw_rect2)
        self.walls.append(self.smbl_rect5)
        self.walls.append(self.smbl_rect6)
        self.walls.append(self.smbl_rect7)
        #calculates number of hits for each player
        self.hits = [0,0]
        #distance balll must b to fall in hole
        self.sink_dist = 18
        self.sink_speed = 8
        
    def add_hit(self,player):
        self.hits[player] = self.hits[player] + 1
        
    def get_hits(self,player):
        return self.hits[player]
    
    def bounce_off_turn_block(self,b, pos, deg):
        #turn angle into radians
        angle = math.radians(deg)
        cos = math.cos(angle)
        sin = math.sin(angle)
        #half the width and height of the block for both sides
        half_w = self.turn_block.get_width() / 2
        half_h = self.turn_block.get_height() / 2
        #location of the ball compared to biddle of the block
        dx = b.x - pos[0]
        dy = b.y - pos[1]
        #spin
        local_x = dx * cos - dy * sin
        local_y = dx * sin + dy * cos
        #find nearest location ball hits the block
        near_x = max(-half_w, min(half_w, local_x))
        near_y = max(-half_h, min(half_h, local_y))
        #how far the ball is from that closest point
        gap_x = local_x - near_x
        gap_y = local_y - near_y
        dist = (gap_x**2 + gap_y**2) ** 0.5
        #if ball doesnt touch block do nothing
        if dist >= b.radius or dist == 0:
            return
        #ball bouncing off of block
        push_x = gap_x / dist
        push_y = gap_y / dist
        nx = push_x * cos + push_y * sin
        ny = -push_x * sin + push_y * cos
        into = b.vx * nx + b.vy * ny
        if into < 0:
            b.vx = b.vx - (1 + b.bounce) * into * nx
            b.vy = b.vy - (1 + b.bounce) * into * ny
        #push ball so it doesnt get stuck inside block
        overlap = b.radius - dist
        #rememebr where ball was if it dies
        old_x = b.x                                                                
        old_y = b.y
        b.x = b.x + nx * overlap
        b.y = b.y + ny * overlap
        b.rect.center = (int(b.x), int(b.y))
        #if the push put the ball inside a wall, undo it                           
        for w in self.walls:                                                      
            if b.rect.colliderect(w):                                              
                b.x = old_x                                                        
                b.y = old_y                                                        
                b.rect.center = (int(b.x), int(b.y))                               
                break   
        b.rect.center = (int(b.x), int(b.y))
    
    def check_hole(self,b):
        if b.in_hole:
            return
        #bounce ball off of spinning block
        for block in self.turn_blocks:
            self.bounce_off_turn_block(b, block[0], block[1])
        #find distance ball is from hole
        dx = b.x - self.hole_pos[0]
        dy = b.y - self.hole_pos[1]
        dist = (dx ** 2 + dy ** 2) ** 0.5
        if dist < self.sink_dist and b.get_speed() < self.sink_speed:
            b.sink(self.hole_pos)
            
    def add_turn_block(self, col, row, speed, x_offset = 0, y_offset = 0):
        #find center tile block is at
        pos = (col * self.ts + int(self.ts / 2) + x_offset, row * self.ts + int(self.ts / 2) + y_offset)
        #add to list [positon, currnet angle, how much it is turning]
        self.turn_blocks.append([pos, 0, speed])
        
    def draw(self,screen):
        #draw ground tiles
        for tile in self.ground_tiles:
            screen.blit(self.ground, (tile[0] * self.ts, tile[1] * self.ts))
        #draw starting poiint and hole
        screen.blit(self.start_img, self.start_rect)
        screen.blit(self.hole_img, self.hole_rect)
        screen.blit(self.sheet, self.smbl_rect1.topleft, self.small_block)
        screen.blit(self.sheet, self.smbl_rect2.topleft, self.small_block)
        screen.blit(self.sheet, self.smbl_rect4.topleft, self.small_block)
        screen.blit(self.narrow_block, self.nrw_rect1.topleft)
        screen.blit(self.narrow_block, self.nrw_rect2.topleft)
        screen.blit(self.sheet, self.smbl_rect5.topleft, self.small_block)
        screen.blit(self.sheet, self.smbl_rect6.topleft, self.small_block)
        screen.blit(self.sheet, self.smbl_rect7.topleft, self.small_block)
        #draw turning blocks
        for block in self.turn_blocks:
            #turn block
            block[1] = block[1] + block[2]
            #rotate img
            rotated = pygame.transform.rotate(self.turn_block, block[1])
            #keep center of block in same spot
            rotated_rect = rotated.get_rect(center = block[0])
            screen.blit(rotated, rotated_rect)
