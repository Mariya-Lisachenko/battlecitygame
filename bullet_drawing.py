import pygame
import os


horisontal_past_directions = [pygame.K_RIGHT, pygame.K_LEFT]
vertical_past_directions = [pygame.K_UP, pygame.K_DOWN]
BULLET_SPEED = 1

def make_bullet(bullet):
    hero = bullet.shoot_hero
    if hero.past_direction in horisontal_past_directions:
        bullet.image = pygame.Surface((10, 5))
        bullet.rect = bullet.image.get_rect()
        bullet.rect.centery = hero.rect.centery
    else:
        bullet.image = pygame.Surface((5,10))
        bullet.rect = bullet.image.get_rect()
        bullet.rect.centerx = hero.rect.centerx
        
    bullet.image.fill(pygame.Color("#fde910"))


    if hero.past_direction == pygame.K_UP:
        bullet.rect.bottom = hero.rect.top - 1
        bullet.image = pygame.image.load("%s/assets/bullet_up.png" % os.path.dirname(__file__))
    elif hero.past_direction == pygame.K_DOWN:
        bullet.rect.top = hero.rect.bottom + 1
        bullet.image = pygame.image.load("%s/assets/bullet_down.png" % os.path.dirname(__file__))
    elif hero.past_direction == pygame.K_RIGHT:
        bullet.rect.left = hero.rect.right + 1
        bullet.image = pygame.image.load("%s/assets/bullet_right.png" % os.path.dirname(__file__))
    elif hero.past_direction == pygame.K_LEFT:
        bullet.rect.right = hero.rect.left - 1
        bullet.image = pygame.image.load("%s/assets/bullet_left.png" % os.path.dirname(__file__))    

