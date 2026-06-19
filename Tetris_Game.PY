import pygame
import random
import sys

pygame.init()
WIDTH = 800
HEIGHT = 800
BLACK = (0,0,0)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH,HEIGHT))




class blocks:
    def __init__(self):
        self.images = [
             pygame.transform.scale(pygame.image.load("Tetris_block1.png"),(150,150)),
             pygame.transform.scale(pygame.image.load("Tetris_block2.png"),(200,200)),
             pygame.transform.scale(pygame.image.load("Tetris_block3.png"),(250,250)),
             pygame.transform.scale(pygame.image.load("Tetris_block4.png"),(200,200)),
             pygame.transform.scale(pygame.image.load("Tetris_block5.png"),(200,200))
            ]
        
        self.image = random.choice(self.images)
        self.rect = self.image.get_rect()

        
        self.font = pygame.font.Font(None,100)
        self.score = 0
        self.rect.x = random.randint(100,700)
        self.rect.y = 100
        self.speed = 5
        self.text = self.font.render(str(self.score),True,(255,255,255))
        self.text_t = False

    

    def move_down(self):
        self.rect.y += self.speed

    def move_left(self):
        self.rect.x -= self.speed
    
    def move_right(self):
        self.rect.x += self.speed

    def draw(self , screen):
        screen.blit(self.image,self.rect)

    def draw1(self):
        screen.blit(self.text,(400,400))


    
            

Blocks = []
current_block = blocks()
Blocks.append(current_block)

    


while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        
    keys = pygame.key.get_pressed()


    if keys[pygame.K_a]:
        current_block.move_left()
    if keys[pygame.K_d]:
        current_block.move_right()

    

    current_block.move_down()
    screen.fill(BLACK)
    current_block.draw(screen)
    current_block.draw1()
    
    if current_block.rect.y >= 650:
        current_block = blocks()
        Blocks.append(current_block)
        

    
    
    
    
            

    for b in Blocks:
        b.draw(screen)
        

    pygame.display.flip()
    clock.tick(60)
