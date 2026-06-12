import pygame
import random
import sys

pygame.init()
WIDTH = 800
HEIGHT = 800
BLACK = (0,0,0)
clock = pygame.time.Clock()
screen = pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill(BLACK)



class blocks:
    def __init__(self):
        self.block1_img = pygame.transform.scale(pygame.image.load("Tetris_block1.png"),(100,100))
        self.block2_img = pygame.transform.scale(pygame.image.load("Tetris_block2.png"),(100,100))
        self.block3_img = pygame.transform.scale(pygame.image.load("Tetris_block3.png"),(100,100))
        self.block4_img = pygame.transform.scale(pygame.image.load("Tetris_block4.png"),(100,100))
        self.block5_img = pygame.transform.scale(pygame.image.load("Tetris_block5.png"),(100,100))
        self.block1 = self.block1_img.get_rect()
        self.block2 = self.block2_img.get_rect()
        self.block3 = self.block3_img.get_rect()
        self.block4 = self.block4_img.get_rect()
        self.block5 = self.block5_img.get_rect()
        self.block1.x = random.randint(100,700)
        self.block1.y = 100
        self.block2.x = random.randint(100,700)
        self.block2.y = 100
        self.block3.x = random.randint(100,700)
        self.block3.y = 100
        self.block4.x = random.randint(100,700)
        self.block4.y = 100
        self.block5.x = random.randint(100,700)
        self.block5.y = 100
        self.speed = 5
        self.choice = random.choice((1,2))

        
    def draw1(self):
        screen.blit(self.block1_img,(self.block1.x,self.block1.y))
    
    def draw2(self):
        screen.blit(self.block2_img,(self.block2.x,self.block2.y))
    
    def draw3(self):
        screen.blit(self.block3_img,(self.block3.x,self.block3.y))
    
    def draw4(self):
        screen.blit(self.block4_img,(self.block4.x,self.block4.y))
    
    def draw5(self):
        screen.blit(self.block5_img,(self.block5.x,self.block5.y))

    def move1(self):
        if self.choice == 1:
            self.block1.y += self.speed
        if self.choice == 2:
            self.block2.y += self.speed
        if self.choice == 3:
            self.block3.y += self.speed
        if self.choice == 4:
            self.block4.y += self.speed
        if self.choice == 5:
            self.block5.y += self.speed

    def right_move(self):
        if self.choice == 1:
            self.block1.x += self.speed
        if self.choice == 2:
            self.block2.x += self.speed
        if self.choice == 3:
            self.block3.x += self.speed
        if self.choice == 4:
            self.block4.x += self.speed
        if self.choice == 5:
            self.block5.x += self.speed

    def left_move(self):
        if self.choice == 1:
            self.block1.x -= self.speed
        if self.choice == 2:
            self.block2.x -= self.speed
        if self.choice == 3:
            self.block3.x -= self.speed
        if self.choice == 4:
            self.block4.x -= self.speed
        if self.choice == 5:
            self.block5.x -= self.speed
        


    

    


class game:
    def __init__(self):
        self.The_blocks = blocks()

    def draw(self):
        if self.The_blocks.choice == 1:
            self.The_blocks.draw1()

        self.The_blocks.move1()

        pygame.display.flip()
    
Game = game()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
        
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            Game.The_blocks.left_move()
        if keys[pygame.K_d]:
            Game.The_blocks.right_move()

        Game.draw()

        clock.tick(60)