import pygame
import random

class EnemyMaker:
    def __init__(self, tanks):
        self.tanks = tanks
        self.directs = [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT]
        self.visible_tanks = []
        self.enemies = pygame.sprite.Group()
        self.bullets = []
        self.add_directs_h = []
        self.add_directs_w = []
        self.new_bonus_count = 0
    
    def add_hero(self, hero, eagle):
        for t in self.tanks:
            t.targets = (eagle, hero)

    def update(self, platforms):
        self.delete_dead_tanks()
        self.bullets = []
        for i in range(len(self.visible_tanks)):
            t = self.visible_tanks[i]
            others = self.visible_tanks[:i] + self.visible_tanks[i+1:]
            if t.rect.right < t.targets[0].rect.right:
                self.add_directs_w = [pygame.K_RIGHT] * 4
            elif t.rect.left > t.targets[0].rect.left:
                self.add_directs_w = [pygame.K_LEFT] * 4

            if t.rect.top < t.targets[0].rect.top:
                self.add_directs_h = [pygame.K_DOWN] * 4
            elif t.rect.bottom > t.targets[0].rect.bottom:
                self.add_directs_h = [pygame.K_UP] * 4

            if t.frame % 20 == 0 and not t.stop[0]:
                t.update(random.choice(self.directs + self.add_directs_h + self.add_directs_w), platforms, others)
            else:
                t.update(t.past_direction, platforms, others)
            for b in t.bullets:
                self.bullets.append(b)

    def delete_dead_tanks(self):
        tmp = []
        c = 0
        for t in self.visible_tanks:
            if t.rect.x < 0 or t.rect.y < 0:
                t.kill()
                t.health = 0
            if t.health > 0:
                tmp.append(t)
            elif t.type == "magic":
                c += 1
        self.visible_tanks = tmp
        self.new_bonus_count = c
    
    def stop(self, frames):
        for t in self.visible_tanks:
            t.stop = [True, frames]
    
    def kill_all(self):
        for t in self.visible_tanks:
            t.health = 0
            t.kill()
        self.delete_dead_tanks()
    

