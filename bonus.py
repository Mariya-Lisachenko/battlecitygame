import pygame
import os

class Bonus(pygame.sprite.Sprite):
    def __init__(self, x, y, type, parameter):
        pygame.sprite.Sprite.__init__(self)
        self.type = type
        self.parameter = parameter
        self.action = BONUS_DICT[self.type]
        self.rect = pygame.Rect(x, y, 15, 15)
        self.dead = False
        self.bonus_drawing()

    def bonus_drawing(self):
        self.image = pygame.Surface((15, 15))
        self.image = pygame.image.load("%s/assets/" % os.path.dirname(__file__) + "{}.png".format(self.type) )
    
    def collide(self, hero):
        if pygame.sprite.collide_rect(self, hero) and not self.dead:
            hero.bonuses.append(self.type)
            self.action(self)
            self.dead = True
            self.kill()
   
def plus_health(bonus: Bonus):
    bonus.parameter.health += 1

def make_shield(bonus: Bonus):
    bonus.parameter.breakable = False

def star(bonus: Bonus):
    star_count = bonus.parameter.bonuses.count("bonus_star")
    if star_count == 1:
        bonus.parameter.bullets_speed += 1
    elif star_count == 2:
       bonus.parameter.plus_speed += 2
    elif star_count >= 3:
        bonus.parameter.cement_breakable = True

def time_stop(bonus: Bonus):
    print(bonus.parameter.visible_tanks)
    bonus.parameter.stop(500)

def kill_all(bonus: Bonus):
    bonus.parameter.kill_all()


BONUS_DICT={
    "bonus_shield": make_shield,
    "bonus_time": time_stop,
    "bonus_kill_all": kill_all,
    "bonus_life": plus_health,
    "bonus_star": star
}
        

