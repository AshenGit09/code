import pygame
class dino(pygame.sprite.Sprite):
    def __init__(self, px, py, pspeed, pscreen, pwidth, swidth):
        self.speed = pspeed
        self.frames = [f"dino_walking/dino-{i}.png"for i in range(1,12)]
        print(self.frames)
        self.animation_speed = 5                                                                                                                                                                                                                                                                                                                                                     
        self.animating = False
        self.screen = pscreen
        self.currentdirection = "r"
        self.frame_index = 0
        self.frame_counter = 0
        self.current_image_path = self.frames[0]
        barrier_size = 18
        self.left_x_barrier = barrier_size
        self.right_x_barrier = swidth - barrier_size
        self.screen_width = swidth + 100
    
     #Image initionalization
        self.image = pygame.image.load('dinoV3.png')

     #size transformation
        self.width = pwidth
        original_width, origional_height = self.image.get_size()
        self.image = pygame.transform.smoothscale_by(self.image, (self.width/original_width))

    #setting position
        self.rect = self.image.get_rect()
        self.rect.centerx = px
        self.rect.centery = py

    # Set animating to true
    def start_animating(self):
        self.animating = True

    # Set animating to false
    def stop_animating(self):
        self.animating = False
    
    # Render image
    def render_image(self):
        #Image initionalization
        self.image = pygame.image.load(self.current_image_path)

        #size transformation
        original_width, origional_height = self.image.get_size()
        original_image = self.image
        self.image = pygame.transform.smoothscale_by(original_image, (self.width/original_width))
        self.rect = self.image.get_rect(center = self.rect.center)

        # Flip if necessary
        if self.currentdirection == "l":
            self.image = pygame.transform.flip(self.image, True, False)

    # Animate method
    def animate(self):
        if self.frame_counter % self.animation_speed == 0:  
            if self.frame_index < len(self.frames) -1:
                self.frame_index +=1 
                self.frame_counter = 0
            else:
                self.frame_index = 0   
            
            self.current_image_path = self.frames[self.frame_index]
            self.render_image()

    # Draw image to screen
    def draw(self):
        self.screen.blit(self.image, self.rect)
    
    # Move sprite 
    def move(self, direction):
        print(self.rect.right, self.screen_width)
        print(self.rect.left)
        if direction == "r":
            if self.rect.right <= self.screen_width: 
                self.rect.centerx += self.speed
            if self.currentdirection == "l":
                self.image = pygame.transform.flip(self.image, True, False)
            self.currentdirection = "r"
        elif direction == "l":
            if self.rect.x >= 0: 
                self.rect.centerx -= self.speed
            if self.currentdirection == "r":
                self.image = pygame.transform.flip(self.image, True, False)
            self.currentdirection = "l"

    # Update method called every frame
    def update(self):
        # Animate
        if self.animating:
            self.frame_counter += 1
            self.animate()

        self.draw()

    
            