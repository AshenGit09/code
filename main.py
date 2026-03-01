import pygame, sys
from pygame.locals import QUIT 
from dinos import dino

# pygamesetup
pygame.init()

#resolution setup
WIDTH = 800
HEIGHT = 600
resolution = (WIDTH, HEIGHT)

screen = pygame.display.set_mode(resolution)
pygame.display.set_caption("SpaceSaurus")

screen.fill((255,255,255))

#clock and fps set up
clock = pygame.time.Clock()
FPS = 30
#circle position values

#Circle
d1 = dino(150, 490, 5, screen, 350)

background_img = pygame.image.load("TestMap2.png")

background_img = pygame.transform.scale_by(background_img, 6)

background_x = 0
background_y = 0

#Game Loop
while True: 
   # fps update
    clock.tick(FPS)
   # clear screen
    screen.blit(background_img, (background_x, background_y))

# event handler
    for event in pygame.event.get():
           #quit game
            if event.type == QUIT:
                pygame.quit()

    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
         d1.move("l", WIDTH)

    if keys[pygame.K_RIGHT]:
         d1.move("r", WIDTH)
   

    

    d1.draw()
    

    pygame.display.update()
    