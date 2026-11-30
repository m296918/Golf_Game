#import stuff
import pygame

class Hole3():
    def __init__(self,ts):
        self.ts = ts
        #create file route for tiles
        self.filename = 'putt.png'
        self.sheet = pygame.image.load(self.filename)
        ground = self.sheet.subsurface(pygame.Rect(289, 256, 64, 64))
        self.ground = pygame.transform.scale(ground, (self.ts, self.ts))
        #create file route for block
        self.block = (257, 192, 64, 64)
        #start img
        self.start_img = self.sheet.subsurface(pygame.Rect(129,0,48,48))
        #hole img
        self.hole_img = self.sheet.subsurface(pygame.Rect(321,128,48,48))
        #create row of tiles
        self.top_row = 3
        self.row = 4
        self.bot_row = 5
        self.first_col = 2
        self.last_col = 12
        # position for the start and hole
        y_center = self.row * self.ts + int(self.ts/2)
        self.start_pos = (self.first_col * self.ts + int(self.ts / 2),y_center)
        self.hole_pos = (self.last_col * self.ts + int(self.ts / 2), y_center)
        #rectangle to make thangs work :)
        self.start_rect = self.start_img.get_rect(center = self.start_pos)
        self.hole_rect = self.hole_img.get_rect(center = self.hole_pos)
        self.block_rect1 = pygame.Rect(9 * self.ts, y_center - 64, 64, 64)
        self.block_rect2 = pygame.Rect(5 * self.ts, y_center + 32, 64, 64)
        #area ball can roll on
        self.fairway = pygame.Rect(self.first_col*self.ts, self.top_row*self.ts,(self.last_col - self.first_col + 1) * self.ts, (self.bot_row - self.top_row +1) * self.ts)
        #create walls
        self.ground_tiles = []
        for r in range(self.top_row, self.bot_row + 1):
            for c in range(self.first_col, self.last_col + 1):
                self.ground_tiles.append((c,r))
        #make all tiles that isnt a screen a wall
        self.walls = []
        for r in range(8):
            for c in range(15):
                if (c,r) not in self.ground_tiles:
                    self.walls.append(pygame.Rect(c * self.ts, r * self.ts, self.ts, self.ts))
        self.walls.append(self.block_rect1)
        self.walls.append(self.block_rect2)
        #calculates number of hits for each player
        self.hits = [0,0]
        #distance balll must b to fall in hole
        self.sink_dist = 18
        self.sink_speed = 8
        
    def add_hit(self,player):
        self.hits[player] = self.hits[player] + 1
        
    def get_hits(self,player):
        return self.hits[player]
    
    def check_hole(self,b):
        if b.in_hole:
            return
        #find distance ball is from hole
        dx = b.x - self.hole_pos[0]
        dy = b.y - self.hole_pos[1]
        dist = (dx ** 2 + dy ** 2) ** 0.5
        if dist < self.sink_dist and b.get_speed() < self.sink_speed:
            b.sink(self.hole_pos)
        
    def draw(self,screen):
        #draw ground tiles
        for col in range(self.first_col, self.last_col + 1):
            screen.blit(self.ground, (col * self.ts, self.row * self.ts))
        for col in range(self.first_col, self.last_col + 1):
            screen.blit(self.ground, (col * self.ts, self.top_row * self.ts))
        for col in range(self.first_col, self.last_col + 1):
            screen.blit(self.ground, (col * self.ts, self.bot_row * self.ts))
        #draw starting poiint and hole
        screen.blit(self.start_img, self.start_rect)
        screen.blit(self.hole_img, self.hole_rect)
        #draw block
        screen.blit(self.sheet, self.block_rect1.topleft, self.block)
        screen.blit(self.sheet, self.block_rect2.topleft, self.block)
        

