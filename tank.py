from pygame import K_UP, K_DOWN, K_LEFT, K_RIGHT, Rect, sprite, K_a, K_w, K_d, K_s
from walls import Wall_inside, Ice, Cement
from tank_drawing import make_tank_img, update_img
from bullets import Bullet
from init_all import music

TYPE_WHS = {
    "standart": (20, 20, 2, 1, 2),
    "fast": (20, 20, 4, 1, 2),
    "fast_shoot": (20, 20, 2, 1, 4),
    "heavy": (20, 20, 2, 4, 2),
    "magic": (20, 20, 2, 1, 2),
    "hero": (20, 20, 2, 3, 2)
}

class hero_big_rect(sprite.Sprite):
    def __init__(self, hero):
        sprite.Sprite.__init__(self)
        self.const = 5
        self.hero = hero
        self.x = hero.startX - self.const 
        self.y = hero.startY - self.const 
        self.width = hero.width + 2 * self.const
        self.height = hero.height + 2 * self.const
        self.rect = Rect(self.x, self.y, self.width, self.height)

    def update(self):
        self.rect.x = self.hero.rect.x - self.const
        self.rect.y = self.hero.rect.y - self.const

class Tank(sprite.Sprite):
    def __init__(self, x, y, type, direct, is_hero):
        sprite.Sprite.__init__(self)
        self.startX = x 
        self.startY = y
        self.is_hero = is_hero
        self.type = type
        self.width = TYPE_WHS[self.type][0]
        self.height = TYPE_WHS[self.type][1]
        self.rect = Rect(x, y, self.width, self.height)
        self.speed = 0
        self.plus_speed = TYPE_WHS[self.type][2]
        self.health = TYPE_WHS[self.type][3]
        self.bullets_speed = TYPE_WHS[self.type][4]
        self.cement_breakable = False
        self.breakable = True
        self.direction = None
        self.past_direction = direct
        self.bullets = []
        self.bonuses = []
        self.frame = 0
        self.targets = None
        self.stop = [False, 0]
        self.is_hero_collide = False
        make_tank_img(self, direct)
        if self.is_hero:
            self.big_rect = hero_big_rect(self)

    def update(self, direction, *platforms):
        if self.stop[0]:
            self.stop[1] = max(self.stop[1] - 1, 0)
        self.frame += 1
        self.direction = direction
        self.bullets = []
        if self.is_hero:
            self.big_rect.update()

        if direction == K_LEFT or direction == K_a:
            self.past_direction = K_LEFT
            self.speed = -self.plus_speed 
            self.ice_collide(platforms)
            self.hero_collide()
            if self.stop[1] > 0:
                self.speed = 0
            self.rect.x += self.speed
            self.collide(platforms)            
            
        elif direction == K_RIGHT or direction == K_d:
            self.past_direction = K_RIGHT  
            self.speed = self.plus_speed
            self.ice_collide(platforms)
            self.hero_collide()
            if self.stop[1] > 0:
                self.speed = 0
            self.rect.x += self.speed
            self.collide(platforms)
                
        elif direction == K_DOWN or direction == K_s:
            self.past_direction = K_DOWN
            self.speed = self.plus_speed 
            self.ice_collide(platforms)
            self.hero_collide()
            if self.stop[1] > 0:
                self.speed = 0
            self.rect.y += self.speed
            self.collide(platforms)
                  
        elif direction == K_UP or direction == K_w:
            self.past_direction = K_UP
            self.speed = -self.plus_speed          
            self.ice_collide(platforms)           
            self.hero_collide()
            if self.stop[1] > 0:
                self.speed = 0
            self.rect.y += self.speed
            self.collide(platforms)

        if not self.is_hero and len(platforms) != 0:
            self.target_shoot(platforms[0])
        update_img(self)

    def collide(self, platforms):
        for pl in platforms:
            for p in pl:
                if sprite.collide_rect(self, p) and not isinstance(p, Ice)  and p.health != 0 : 
                    if self.direction == K_RIGHT:                      
                        self.rect.right = p.rect.left 
                    if self.direction == K_LEFT:                    
                        self.rect.left = p.rect.right 
                    if self.direction == K_DOWN:                      
                        self.rect.bottom = p.rect.top 
                    if self.direction == K_UP:                      
                        self.rect.top = p.rect.bottom
                    if not self.is_hero and isinstance(p, Wall_inside) and self.frame % 20 == 0:
                        self.bullets = [self.shoot()]


    def hero_collide(self):
        if (not self.is_hero):
            hero = self.targets[1]
            if sprite.collide_rect(self, hero.big_rect):
                self.speed = 0
                if self.frame % 30 == 0:
                    self.bullets = [self.shoot()]

    def target_shoot(self, platforms):
        if not sprite.collide_rect(self, self.targets[1].big_rect):
            direct = self.find_direct_target_shoot(platforms) 
            if direct is not None:
                self.past_direction = direct
                if self.frame % 40 == 0:
                    self.bullets = [self.shoot()]

    def find_direct_target_shoot(self, platforms):
        for target in [self.targets[0]]:
            x = target.rect.x
            y = target.rect.y
            stx, sty, direct = self.find_combining(target)
            if direct == K_DOWN:
                result = find_direct(1, 1, platforms, [y, sty], stx, sty,direct)
            elif direct == K_UP:
                result = find_direct(-1, -1, platforms, [y, sty], stx, sty, direct)
            elif direct == K_LEFT:
                result = find_direct(1, -1, platforms, [x, stx], stx, sty, direct)

            elif direct == K_RIGHT:
                result = find_direct(-1, 1, platforms, [x, stx], stx, sty, direct)
            else:
                result = None
        return result

    def find_combining(self, target):
        top = target.rect.top
        bottom = target.rect.bottom
        left = target.rect.left
        right = target.rect.right
        right_delta = self.rect.right - right
        left_delta = left - self.rect.left
        top_delta = self.rect.top - top
        bottom_delta = bottom - self.rect.bottom
        x = 0
        y = 0
        direct = None
        horizontal_const = self.rect.width / 2 + target.rect.width // 2 - 3
        vertical_const = self.rect.height / 2 + target.rect.height // 2 - 3
        if self.rect.centery < target.rect.centery and right_delta <= horizontal_const and left_delta <= horizontal_const:
            x = left
            y = (self.rect.bottom // 20) * 20
            direct = K_DOWN
        elif self.rect.centery > target.rect.centery and right_delta <= horizontal_const and left_delta <= horizontal_const:
            x = left
            y = (self.rect.top // 20 - 1) * 20
            direct = K_UP
        elif self.rect.centerx < target.rect.centerx and top_delta <= vertical_const and bottom_delta <= vertical_const:
            y = top
            x = (self.rect.right // 20) * 20
            direct = K_RIGHT
        elif self.rect.centerx > target.rect.centerx and top_delta <= vertical_const and bottom_delta <= vertical_const:
            y = top
            x = (self.rect.left // 20 - 1) * 20
            direct = K_LEFT
        return x, y, direct

    def ice_collide(self, platforms):
        for pl in platforms:
            for p in pl:
                if sprite.collide_rect(self, p) and isinstance(p, Ice):
                    self.speed = self.speed * 0.5
                    break

    def shoot(self):
        bullet = Bullet(self)
        music.shoot_sound.play()
        return bullet

    def sprite_break(self, bullet):
        self.health -= 1
        if self.health == 0:
            self.kill()    

def find_sprite(platforms, x, y):
    for p in platforms:
        if p.rect.x == x and p.rect.y == y:
            return p
    else:
        return None

def find_direct(up_coeff, down_coeff, platforms, compares, stx, sty, direct):
    left_comp = compares[0]
    right_comp = compares[1]
    while up_coeff * left_comp > up_coeff * right_comp:
        spr = find_sprite(platforms, stx, sty)
        if spr is not None and isinstance(spr, Cement):
            break
        else:
            right_comp += down_coeff * 20
            if abs(right_comp) - abs(sty) == 20:
                sty = right_comp
            elif abs(right_comp) - abs(stx) == 20:
                stx = right_comp             
    else: 
        return direct          
    return None