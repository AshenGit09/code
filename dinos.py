import pygame
class dino(pygame.sprite.Sprite):
    def __init__(self, px, py, pspeed, pscreen, pwidth):
        self.speed = pspeed
        self.screen = pscreen
        self.currentdirection = "r"
     #Image initionalization
        self.image = pygame.image.load('dino.png')
     
     #size transformation
        self.width = pwidth
        origional_width, origional_height = self.image.get_size()
        aspect_ratio = origional_height / origional_width
        self.height = int(self.width / aspect_ratio)
        self.image = pygame.transform.smoothscale(self.image, (self.width, self.height))

    #setting position
        self.rect = self.image.get_rect()
        self.rect.centerx = px
        self.rect.centery = py

    def draw(self):
        self.screen.blit(self.image, self.rect)
    
    def move(self, direction, swidth):
        if direction == "r":
            if self.rect.right <= swidth -18: 
                self.rect.centerx += self.speed
            if self.currentdirection == "l":
                self.image = pygame.transform.flip(self.image, True, False)
            self.currentdirection = "r"
        elif direction == "l":
            if self.rect.x >= 18: 
                self.rect.centerx -= self.speed
            if self.currentdirection == "r":
                self.image = pygame.transform.flip(self.image, True, False)
            self.currentdirection = "l"
            