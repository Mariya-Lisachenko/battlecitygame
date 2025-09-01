import pygame
import walls
import bullet_drawing
import explosion
import explosions_maker


SPEED = 2
horisontal_past_directions = [pygame.K_RIGHT, pygame.K_LEFT]
vertical_past_directions = [pygame.K_UP, pygame.K_DOWN]
UPDATE_DICT = {
pygame.K_UP: -SPEED,
pygame.K_RIGHT: SPEED,
pygame.K_LEFT: -SPEED,
pygame.K_DOWN: SPEED
}

class Bullet(pygame.sprite.Sprite):
    def __init__(self, hero):
        pygame.sprite.Sprite.__init__(self)
        self.shoot_hero = hero
        self.speed = hero.bullets_speed
        self.direction = hero.past_direction
        bullet_drawing.make_bullet(self)
 
    def update(self, explosions_maker, *platforms, ):
        self.speed = UPDATE_DICT[self.direction]
        if self.direction in horisontal_past_directions:
            self.rect.x += self.speed
        else:
            self.rect.y += self.speed
        self.collide(platforms, explosions_maker)

    def collide(self, platforms, explosions_maker: explosions_maker.Explosion_maker):
        for pl in platforms:
            for p in pl:
                if (pygame.sprite.collide_rect(self, p)
                and not isinstance(p, walls.Water)
                and not isinstance(p, walls.Ice) 
                and not p is self.shoot_hero
                and p.health != 0): 

                    if self.direction == pygame.K_RIGHT:                   
                        self.rect.right = p.rect.left
                        expl = explosion.Explosion(self.rect.right, self.rect.centery)

                    elif self.direction == pygame.K_LEFT:                     
                        self.rect.left = p.rect.right 
                        expl = explosion.Explosion(self.rect.left, self.rect.centery)

                    elif self.direction == pygame.K_DOWN:                      
                        self.rect.bottom = p.rect.top
                        expl = explosion.Explosion(self.rect.centerx, self.rect.bottom)

                    elif self.direction == pygame.K_UP:                    
                        self.rect.top = p.rect.bottom 
                        expl = explosion.Explosion(self.rect.centerx, self.rect.top)

                    explosions_maker.explosions.append(expl)

                    if p.breakable or (isinstance(p, walls.Cement) and self.shoot_hero.cement_breakable):
                        p.sprite_break(self)
                    self.kill()
        