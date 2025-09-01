import pygame
import os


class Init:
    def __init__(self):
        pygame.init() 
        pygame.mixer.music.load("%s/music/back_music.mp3" % os.path.dirname(__file__))
        pygame.mixer.music.set_volume(0.5)
        self.explosion_sound = pygame.mixer.Sound("%s/music/expl.mp3" % os.path.dirname(__file__))
        self.bonus_sound = pygame.mixer.Sound("%s/music/bonus.mp3" % os.path.dirname(__file__))
        self.shoot_sound = pygame.mixer.Sound("%s/music/shoot.mp3" % os.path.dirname(__file__))
        self.win_sound = pygame.mixer.Sound("%s/music/win.mp3" % os.path.dirname(__file__))
        self.lose_sound = pygame.mixer.Sound("%s/music/lose.mp3" % os.path.dirname(__file__))

music = Init()