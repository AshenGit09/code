import pygame, sys, asyncio
from pygame.locals import QUIT 
from dinos import dino
from Pod import pod

async def main():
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
    d1 = dino(150, 399, 5, screen, 390, WIDTH)
    p1 = pod(120, 369, 5, screen, 290)

    background_img = pygame.image.load("backgroundV4.png")

    background_img = pygame.transform.scale_by(background_img, 1)

    scroll_speed = 7
    background_width = 3307

    Main_menu_img = pygame.image.load("Main_menu.png")

    Main_menu_img = pygame.transform.scale_by(Main_menu_img, 9.8)

    background_x = 0
    background_y = 0

    Main_menu = True
    while Main_menu:
        clock.tick(FPS)
        screen.blit(Main_menu_img, (background_x, background_y))
        pygame.display.update()
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            Main_menu = False
        for event in pygame.event.get():
            #quit game
                if event.type == QUIT:
                    pygame.quit()

        await asyncio.sleep(0)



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
            if d1.rect.x <= d1.left_x_barrier and background_x <= 0:
                background_x += scroll_speed
            d1.move("l")
            d1.start_animating()


        if keys[pygame.K_RIGHT]:
            if d1.rect.right >= d1.right_x_barrier and background_x >= -background_width + WIDTH:
                background_x -= scroll_speed
            d1.move("r")
            d1.start_animating()
        
        if not (keys[pygame.K_LEFT] or keys[pygame.K_RIGHT]):
            d1.stop_animating()
    

        

        d1.update()
        #p1.draw()
        

        pygame.display.update()
        await asyncio.sleep(0)
        
asyncio.run(main())