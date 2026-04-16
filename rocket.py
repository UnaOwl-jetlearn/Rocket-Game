import pygame, os, time
from pygame.locals import * 
pygame.init()
screen = pygame.display.set_mode((500,500))
pygame.display.set_caption("Rocket Game")
rocket = pygame.image.load("Pro_Game_Dev/rocket/images/rocket.png")
rocket = pygame.transform.scale(rocket,(100,150))
background = pygame.image.load("Pro_Game_Dev/rocket/images/night_sky3.png")

objectx = 200
objecty = 200

run = True

while run:
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            run = False
        if i.type == pygame.KEYDOWN:
            if i.key == K_UP:
                objecty -= 10
            if i.key == K_DOWN:
                objecty += 10
            if i.key == K_LEFT:
                objectx -= 10
            if i.key ==  K_RIGHT:
                objectx += 10
    objecty += 1
    time.sleep(0.05)

    if objecty > 500:
        run = False
    
    screen.blit(background,(0,0))
    screen.blit(rocket,(objectx,objecty))

    pygame.display.update()