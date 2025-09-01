from pygame import K_UP, K_DOWN, K_LEFT, K_RIGHT, sprite, Rect
from walls_drawing import drawing_barrier, spawn_animation, spawn_anim_update, drawing_barrier_by_model


WALL_WIDTH = 20
WALL_HEIGHT = 20


class Eagle(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)   
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.model = [1, 1, 1, 1]
        self.type = "eagle"
        self.health = 1
        self.breakable = True
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)

    def sprite_break(self, bullet):
        self.health -= 1

class Spawn(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.type = "spawn"
        self.health = 1
        self.frame = 0
        self.breakable = False
        spawn_animation(self)

    def update(self, upd: bool):
        spawn_anim_update(self, upd)

class Black(sprite.Sprite):
     def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.model = [1, 1, 1, 1]
        self.type = "black"
        self.health = 1
        self.breakable = False
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)

class Wall_out(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.health = 1
        self.model = [1, 1, 1, 1]
        self.type = "bedrock"
        self.breakable = False
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)

class Wall_inside(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.model = [1, 1, 1, 1]
        self.health = 4
        self.type = "wall"
        self.breakable = True
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)

    def sprite_break(self, bullet):
        sprite_break(self, bullet)

class Water(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.health = 1
        self.model = [1, 1, 1, 1]
        self.type = "water"
        self.breakable = False
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)

class Green(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.model = [1, 1, 1, 1]
        self.type = "green"
        self.breakable = False
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)

class Cement(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.health = 4
        self.model = [1, 1, 1, 1]
        self.type = "cement"
        self.breakable = False
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)

    def sprite_break(self, bullet):
        sprite_break(self, bullet)

class Ice(sprite.Sprite):
    def __init__(self, x, y):
        sprite.Sprite.__init__(self)
        self.rect = Rect(x, y, WALL_WIDTH, WALL_HEIGHT)
        self.model = [1, 1, 1, 1]
        self.type = "ice"
        self.breakable = False
        drawing_barrier(self, WALL_WIDTH, WALL_HEIGHT)


def sprite_break(barrier, bullet):
    barrier.health -= 1
    if barrier.health == 3:
        if bullet.direction == K_UP:
            if barrier.rect.centerx >= bullet.rect.centerx:
                barrier.model[2] = 0
            else:
                barrier.model[3] = 0

        elif bullet.direction == K_DOWN:
            if barrier.rect.centerx >= bullet.rect.centerx:
                barrier.model[0] = 0
            else:
                barrier.model[1] = 0
            
        elif bullet.direction == K_RIGHT:
            if barrier.rect.centery >= bullet.rect.centery:
                barrier.model[0] = 0
            else:
                barrier.model[2] = 0
        else:
            if barrier.rect.centery >= bullet.rect.centery:
                barrier.model[1] = 0
            else:
                barrier.model[3] = 0

    elif barrier.health == 2:
        if bullet.direction == K_UP:
            if barrier.model[2] == 1:
                barrier.model[2] = 0
            else:
                barrier.model[3] = 0

        elif bullet.direction == K_DOWN:
            if barrier.model[0] == 1:
                barrier.model[0] = 0
            else:
                barrier.model[1] = 0
            
        elif bullet.direction == K_RIGHT:
            if barrier.model[2] == 1:
                barrier.model[2] = 0
            else:
                barrier.model[0] = 0
        else:
            if barrier.model[1] == 1:
                barrier.model[1] = 0
            else:
                barrier.model[3] = 0

    elif barrier.health == 1:
        if bullet.direction == K_UP:
            if barrier.model[2] == 1:
                barrier.model[2] = 0
            elif barrier.model[3] == 1:
                barrier.model[3] = 0
            else:
                if barrier.rect.centerx >= bullet.rect.centerx:
                    barrier.model[0] = 0
                else:
                    barrier.model[1] = 0

        elif bullet.direction == K_DOWN:
            if barrier.model[0] == 1:
                barrier.model[0] = 0
            elif barrier.model[1] == 1:
                barrier.model[1] = 0
            else:
                if barrier.rect.centerx >= bullet.rect.centerx:
                    barrier.model[2] = 0
                else:
                    barrier.model[3] = 0
            
        elif bullet.direction == K_RIGHT:
            if barrier.model[2] == 1:
                barrier.model[2] = 0
            elif barrier.model[0] == 1:
                barrier.model[0] = 0
            else:
                if barrier.rect.centery >= bullet.rect.centery:
                    barrier.model[1] = 0
                else:
                    barrier.model[3] = 0
        else:
            if barrier.model[1] == 1:
                barrier.model[1] = 0
            elif barrier.model[3] == 1:
                barrier.model[3] = 0
            else:
                if barrier.rect.centery >= bullet.rect.centery:
                    barrier.model[0] = 0
                else:
                    barrier.model[2] = 0  

    elif barrier.health == 0:
        barrier.kill()
    
    if barrier.health != 0:
        drawing_barrier_by_model(barrier)



