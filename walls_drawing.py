from pygame import image, Surface
import os
import pyganim

spawn_anim = [("%s/assets/spawn1.png" % os.path.dirname(__file__)),
            ("%s/assets/spawn2.png" % os.path.dirname(__file__)),
            ("%s/assets/spawn3.png" % os.path.dirname(__file__)),
            ("%s/assets/spawn4.png" % os.path.dirname(__file__))]

def drawing_barrier(barrier, width, height):
    barrier.image = Surface((width, height))
    drawing_barrier_by_model(barrier)

def drawing_barrier_by_model(barrier):
        key = "".join(map(str, barrier.model))
        barrier.image = image.load("%s/assets/"% os.path.dirname(__file__) + "{}_{}.png".format(barrier.type, key))

def spawn_animation(spawn):
    spawn.image = image.load(spawn_anim[0])
    boltAnim = []
    for anim in spawn_anim:
        boltAnim.append((anim, 4))
    spawn.boltAnim = pyganim.PygAnimation(boltAnim)
    spawn.boltAnim.play()

def spawn_anim_update(spawn, upd):
    if upd or spawn.frame < 16:
        spawn.boltAnim.blit(spawn.image, (0, 0))
        spawn.frame += 1
    else:
        spawn.image = image.load(spawn_anim[0])

