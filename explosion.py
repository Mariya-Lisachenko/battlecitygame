import pygame
import pyganim
import os
import init_all


explosion_anim = [("%s/assets/expl_small1.png" % os.path.dirname(__file__)),
            ("%s/assets/expl_small2.png" % os.path.dirname(__file__)),
            ("%s/assets/expl_small3.png" % os.path.dirname(__file__))]


class Explosion(pygame.sprite.Sprite):
    def __init__(self, centerx, centery):
        pygame.sprite.Sprite.__init__(self)
        self.image = pygame.Surface((15, 15))
        self.rect = pygame.Rect(centerx-7.5, centery-7.5, 5, 5) 
        self.image.set_colorkey(pygame.Color("#888888")) 
        self.last_update = pygame.time.get_ticks()
        boltAnim = []
        for anim in explosion_anim:
            boltAnim.append((anim, 1))
        self.boltAnim = pyganim.PygAnimation(boltAnim)
        self.boltAnim.play()
        self.frame = 0
        init_all.music.explosion_sound.play()


    def update(self):
        if self.frame <= 40:
            self.boltAnim.blit(self.image, (0, 0))
            self.frame += 1
        else:
            self.self_kill()

    def self_kill(self):
        self.boltAnim.stop()
        self.image.fill(pygame.Color("#888888"))
        self.kill()
    
    