import pygame

class Ball():
    def __init__(self,color,pos):
        self.color = color
        # make golf ball!!!
        self.filename = 'putt.png'
        self.sheet = pygame.image.load(self.filename)
        if self.color == "red":
            self.img = self.sheet.subsurface(pygame.Rect(373, 0, 32, 32))
            self.player = 0
        else:
            self.img = self.sheet.subsurface(pygame.Rect(358, 216, 32, 32))
            self.player = 1
        #put the ball at its starting spot
        self.rect = self.img.get_rect(center = pos)
        #ball movement stuff
        self.x = pos[0]
        self.y = pos[1]
        self.vx = 0
        self.vy = 0
        self.radius = 16
        self.friction = 0.98
        self.bounce = 0.8
        # ball status
        self.moving = False
        self.in_hole = False
        self.holding = False
        self.hold_start = 0
        #load sounds
        pygame.mixer.init()
        self.small_hit = pygame.mixer.Sound('small_hit.mp3')
        self.big_hit = pygame.mixer.Sound('big_hit.mp3')
        
    def click(self,pos):
        #returns true if mouse is on the ball
        return self.rect.collidepoint(pos)
    
    def start_hold(self):
        #records the time that you click down onto the ball
        self.holding = True
        self.hold_start = pygame.time.get_ticks()
        
    def get_power(self):
        #uses start_hold function to calculate the power of ball
        held = pygame.time.get_ticks() - self.hold_start
        if held > 1500:
            held = 1500
        power = held / 1500
        return power
    
    def get_speed(self):
        speed = (self.vx ** 2 + self.vy ** 2) ** 0.5
        return speed
    
    def shoot(self, target):
        #gets the direction of the ball to the mouse
        dx = target[0] - self.x
        dy = target[1] - self.y
        dist = (dx ** 2 + dy ** 2) **.5
        if dist == 0:
            dx = 1
            dy = 0
            dist = 1
        #get power of hit for sound
        power = self.get_power()
        if power < 0.5:
            self.small_hit.play()
        else:
            self.big_hit.play()
        #More POWA = SPEEEED
        speed = 3 + power * 15
        self.vx = dx / dist * speed
        self.vy = dy / dist * speed
        self.moving = True
        self.holding = False
        
    def update(self,walls):
        #ball not moving do nothing
        if not self.moving:
            return
        #move ball left and right
        self.x = self.x + self.vx
        self.rect.centerx = int(self.x)
        # check if hit wall
        hit = False
        for w in walls:
            if self.rect.colliderect(w):
                hit = True
                #bounce the ball opposite direction
                if self.vx > 0:
                    self.rect.right = w.left
                elif self.vx < 0:
                    self.rect.left = w.right
        if hit:
            self.x = self.rect.centerx
            self.vx = -self.vx * self.bounce
        #move ball up and down
        self.y = self.y + self.vy
        self.rect.centery = int(self.y)
        #see if hit wall
        hit = False
        for w in walls:
            if self.rect.colliderect(w):
                hit = True
                #put the ball back on the side of the wall it came from
                if self.vy > 0:
                    self.rect.bottom = w.top
                elif self.vy < 0:
                    self.rect.top = w.bottom
        #bounce off the wall
        if hit:
            self.y = self.rect.centery
            self.vy = -self.vy * self.bounce
        #slow ball down over time
        self.vx = self.vx * self.friction
        self.vy = self.vy * self.friction
        #stopp ball when barely moving
        if self.get_speed() < 0.15:
            self.vx = 0
            self.vy = 0
            self.moving = False
        #move rect to match the balls location at all times!!!
        self.rect.center = (int(self.x), int(self.y))
            
    def sink(self,pos):
        self.in_hole = True
        self.moving = False
        self.vx = 0
        self.vy = 0
        self.x = pos[0]
        self.y = pos[1]
        self.rect.center = pos
    
 
    def draw(self,screen):
        #dont draw ball if in hole
        if self.in_hole:
            return
        screen.blit(self.img, self.rect)
        #draw aiming line
        if self.holding:
            mouse = pygame.mouse.get_pos()
            dx = mouse[0] - self.x
            dy = mouse[1] - self.y
            dist = (dx ** 2 + dy ** 2) ** 0.5
            if dist > 0:
                length = 20 + self.get_power() * 100
                end_x = self.x + dx / dist * length
                end_y = self.y + dy / dist * length
                pygame.draw.line(screen, (255,255,255), (self.x, self.y), (end_x, end_y), 3)
