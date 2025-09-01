import bonus
import pygame
import random

types = [
    "bonus_star",
    "bonus_life",
    "bonus_shield",
    "bonus_time",
    "bonus_kill_all"
]

class BonusMaker:
    def __init__(self, enemy_maker, blacks, hero, initial):
        self.bonuses = []
        self.bonuses_img = pygame.sprite.Group()
        self.enemy_maker = enemy_maker
        self.blacks = blacks
        self.hero = hero
        self.initial = initial
    
    def update(self, enemy_maker, blacks, hero, add):
        self.enemy_maker = enemy_maker
        self.blacks = blacks
        self.hero = hero
        if add > 0:
            for i in range (add):
                self.add_bonus()
        tmp = []
        for b in self.bonuses:
            b.collide(self.hero)
            if not b.dead:
                tmp.append(b)
        self.bonuses = tmp

    
    def add_bonus(self):
        bonus_type = random.choice(types)
        black = random.choice(self.blacks)
        x = black.rect.x
        y = black.rect.y
        if (bonus_type == "bonus_time" or bonus_type == "bonus_kill_all"):
            b = bonus.Bonus(x, y, bonus_type, self.enemy_maker)
        else:
            b = bonus.Bonus(x, y, bonus_type, self.hero)
        self.initial.bonus_sound.play()
        self.bonuses.append(b)
        self.bonuses_img.add(b)


