from pygame import K_UP, K_DOWN, K_LEFT, K_RIGHT, image, Surface
import os

DIR_Img = {
        K_UP : ["/assets/", "_up.png"],
        K_DOWN : ["/assets/", "_down.png"],
        K_RIGHT : ["/assets/", "_right.png"],
        K_LEFT : ["/assets/", "_left.png"]
    }

def make_path(tank, direct):
    return ("%s/" % os.path.dirname(__file__)) + DIR_Img[direct][0] + tank.type + DIR_Img[direct][1]

def make_tank_img(tank, first_pos):
        tank.image = Surface((tank.width, tank.height))
        tank.image = image.load(make_path(tank, first_pos))

def update_img(tank):
        tank.image = image.load(make_path(tank, tank.past_direction))
