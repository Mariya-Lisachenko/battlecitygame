import levels
import tank
import field_maker
import walls
import bullets
import unittest
import pygame
import explosions_maker
import enemy_maker

class TestLevel(unittest.TestCase):
    def setUp(self):
        self.barriers_rows = {    
        "out_wall": "0-25 702-727",
        "eagle": "610",
        "cement": "583-585 635-637 609 611"}
        self.barriers_cols = {    
        "out_wall": "0-27 700-727", 
        "spawn": "113 589"}
        self.tanks = [("standart", pygame.K_DOWN, False)]
        self.level = levels.Level(self.barriers_rows, self.barriers_cols, self.tanks)

    def test_rows_count(self):
        self.assertEqual(len(self.level.barriers_rows), len(self.barriers_rows))

    def test_cols_count(self):
        self.assertEqual(len(self.level.barriers_cols), len(self.barriers_cols))
    
    def test_spawn_count(self):
        self.assertEqual(len(self.level.spawn), 2)
            
    def test_spawn(self):
        self.assertEqual(self.level.spawn[0], (20 * (113 // 28), 20 * (113 % 28)))

    def test_make_tanks(self):
        tanks = [("standart", pygame.K_DOWN, False)]*2
        self.level.make_tanks(tanks)
        self.assertEqual(self.level.tanks[0].type, "standart")

    def test_spawn_parse(self):
        self.assertEqual(levels.spawn_parse(self.barriers_cols), [(20 * (113 // 28), 20 * (113 % 28)), (20 * (589 // 28), 20 * (589 % 28))])
    
    def test_coordinates_parse(self):
        self.assertEqual(levels.coordinates_parse("583-585 635-637 609 611"), [583, 584, 585, 635, 636, 637, 609, 611])
    
    def test_make_level_count(self):
        self.level.make_level()
        self.assertEqual(len(self.level.level), 28)

    def test_make_level_inside(self):
        self.level.make_level()
        self.assertEqual(self.level.level[708 // 26][708 % 26], "out_wall" )

    def test_level_isolate(self):
        self.assertEqual(self.barriers_rows["out_wall"], "0-25 702-727" )
    
class TestField(unittest.TestCase):
    def setUp(self):
        self.rows = {
    "out_wall": "0",
    "inside_wall": "2",
    "green": "263",
    "ice": "276",
    "cement": "58-60",
    "eagle": "610"}

        self.cols = {
    "out_wall": "727",
    "inside_wall": "108",
    "ice": "42 693",
    "cement": "657",
    "water": "263",
    "spawn": "113"}
    
        self.tanks = [("standart", pygame.K_DOWN, False)]
        self.hero = tank.Tank(280, 440, 'hero', pygame.K_UP, True)
        self.level = levels.Level(self.rows, self.cols, self.tanks)
        self.level.make_level()
        self.field_maker = field_maker.FieldMaker(self.level.level, self.hero)
    
    def test_entities_count(self):
        self.assertEqual(len(self.field_maker.entities), 11)

    def test_platforms_count(self):
        self.assertEqual(len(self.field_maker.platforms), 13)

    def test_spawns_count(self):
        self.assertEqual(len(self.field_maker.spawn), 1)
    
    def test_blacks_count(self):
        self.assertEqual(len(self.field_maker.blacks), 26*28 - 15)
    
    def test_eagle(self):
        self.assertEqual(self.field_maker.eagle.rect.topleft, (20 * (610 % 26), 20 * (610 // 26)))
    
    def test_nonbreakable_update(self):
        self.field_maker.platforms = [walls.Wall_out(0,0)]
        self.field_maker.update()
        self.assertEqual(len(self.field_maker.platforms), 1)

    def test_breakable_live_update(self):
        self.field_maker.platforms = [walls.Wall_inside(0,0)]
        self.field_maker.update()
        self.assertEqual(len(self.field_maker.platforms), 1)

    def test_breakable_dead_update(self):
        self.field_maker.platforms = [walls.Wall_inside(0,0)]
        self.field_maker.platforms[0].health = 0        
        self.field_maker.update()
        self.assertEqual(len(self.field_maker.platforms), 0)

    
class TestTank(unittest.TestCase):
    def setUp(self):
        self.standart = tank.Tank(280, 440, 'standart', pygame.K_UP, False)
        self.heavy = tank.Tank(260, 440, 'heavy', pygame.K_UP, False)
        self.fast = tank.Tank(240, 440, 'fast', pygame.K_UP, False)
        self.fast_shoot = tank.Tank(220, 440, 'fast_shoot', pygame.K_UP, False)
        self.magic = tank.Tank(200, 440, 'magic', pygame.K_UP, False)
        self.hero = tank.Tank(180, 440, 'hero', pygame.K_UP, True)

    def test_standart_init(self):
        tank = self.standart
        self.assertEqual(tank.startX, 280)
        self.assertEqual(tank.startY, 440)
        self.assertFalse(tank.is_hero)
        self.assertEqual(tank.type, "standart")
        self.assertEqual(tank.width, 20)
        self.assertEqual(tank.height, 20)
        self.assertEqual(tank.rect, pygame.Rect(280, 440, 20, 20))
        self.assertEqual(tank.speed, 0)
        self.assertEqual(tank.plus_speed, 2)
        self.assertEqual(tank.health, 1)
        self.assertEqual(tank.bullets_speed, 2)
        self.assertFalse(tank.cement_breakable)
        self.assertIsNone(tank.direction)
        self.assertEqual(tank.past_direction, pygame.K_UP)
        self.assertEqual(tank.bullets, [])
        self.assertEqual(tank.bonuses, [])
        self.assertEqual(tank.frame, 0)        
        self.assertEqual(tank.stop, [False, 0]) 
        self.assertFalse(tank.is_hero_collide)
    
    def test_types_differences(self):
        self.assertEqual(self.fast.plus_speed, 4)
        self.assertEqual(self.heavy.health, 4)
        self.assertEqual(self.fast_shoot.bullets_speed, 4)
    
    def test_big_rect(self):
        tank = self.hero
        b_r = tank.big_rect
        self.assertEqual(b_r.x, 180-5)
        self.assertEqual(b_r.y, 440-5)
        self.assertEqual(b_r.width, 30)
        self.assertEqual(b_r.height, 30)
        self.assertEqual(b_r.rect, pygame.Rect(175, 435, 30, 30))
    
    def test_right_only_stop_collide(self):
        self.standart.direction = pygame.K_RIGHT
        platforms = [[walls.Wall_out(265, 445)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.right, platforms[0][0].rect.left)
        self.assertEqual(self.standart.bullets, [])
    
    def test_right_stop_and_shoot_collide(self):
        self.standart.direction = pygame.K_RIGHT
        platforms = [[walls.Wall_inside(265, 445)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.right, platforms[0][0].rect.left)
        self.assertEqual(len(self.standart.bullets), 1)
    
    def test_left_only_stop_collide(self):
        self.standart.direction = pygame.K_LEFT
        platforms = [[walls.Wall_out(295, 445)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.left, platforms[0][0].rect.right)
        self.assertEqual(self.standart.bullets, [])
    
    def test_left_stop_and_shoot_collide(self):
        self.standart.direction = pygame.K_LEFT
        platforms = [[walls.Wall_inside(295, 445)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.left, platforms[0][0].rect.right)
        self.assertEqual(len(self.standart.bullets), 1)
    
    def test_up_only_stop_collide(self):
        self.standart.direction = pygame.K_UP
        platforms = [[walls.Wall_out(275, 425)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.top, platforms[0][0].rect.bottom)
        self.assertEqual(self.standart.bullets, [])
    
    def test_up_stop_and_shoot_collide(self):
        self.standart.direction = pygame.K_UP
        platforms = [[walls.Wall_inside(275, 425)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.top, platforms[0][0].rect.bottom)
        self.assertEqual(len(self.standart.bullets), 1)
    
    def test_up_only_stop_collide(self):
        self.standart.direction = pygame.K_DOWN
        platforms = [[walls.Wall_out(275, 455)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.bottom, platforms[0][0].rect.top)
        self.assertEqual(self.standart.bullets, [])
    
    def test_up_stop_and_shoot_collide(self):
        self.standart.direction = pygame.K_DOWN
        platforms = [[walls.Wall_inside(275, 455)]]
        self.standart.collide(platforms)
        self.assertEqual(self.standart.rect.bottom, platforms[0][0].rect.top)
        self.assertEqual(len(self.standart.bullets), 1)
    
    def test_ice_collide(self):
        self.standart.direction = pygame.K_DOWN
        self.standart.speed = 2
        platforms = [[walls.Ice(275, 455)]]
        self.standart.ice_collide(platforms)
        self.assertEqual(self.standart.speed, 1)
    
    def test_hero_collide(self):
        st = self.standart
        hero = tank.Tank(275, 455, 'hero', pygame.K_UP, True)
        st.targets = [hero, hero]
        st.speed = 20
        st.hero_collide()
        self.assertEqual(st.speed, 0)
        self.assertEqual(len(st.bullets), 1)

    def test_shoot_standart(self):
        st = self.standart
        b = st.shoot()
        self.assertIsInstance(b, bullets.Bullet)
        self.assertEqual(b.speed, 2)

    def test_sprite_break(self):
        st = self.standart
        bullet = bullets.Bullet(self.hero)
        sp_group = pygame.sprite.Group()
        sp_group.add(st)
        st.sprite_break(bullet)
        self.assertEqual(st.health, 0)
        self.assertEqual(len(sp_group), 0)

    def test_find_sprite(self):
        platforms = [walls.Wall_inside(275, 455)]
        result = tank.find_sprite(platforms, 275, 455)
        self.assertIsNotNone(result)
    
    def test_not_find_sprite(self):
        platforms = [walls.Wall_inside(276, 455)]
        result = tank.find_sprite(platforms, 275, 455)
        self.assertIsNone(result)

    def test_find_direct_with_cement(self):
        platforms = [walls.Cement(0, 20)]
        y = 40
        stx = 0
        sty = 0
        direct = pygame.K_DOWN
        result = tank.find_direct(1, 1, platforms, [y, sty], stx, sty, direct)
        self.assertIsNone(result)
    
    def test_find_direct_without_cement_vertical(self):
        platforms = []
        y = 40
        stx = 0
        sty = 0
        direct = pygame.K_DOWN
        result = tank.find_direct(1, 1, platforms, [y, sty], stx, sty, direct)
        self.assertEqual(result, pygame.K_DOWN)

    def test_find_direct_without_cement_horizontal(self):
        platforms = []
        x = 40
        stx = 0
        sty = 0
        direct = pygame.K_RIGHT
        result = tank.find_direct(-1, 1, platforms, [x, stx], stx, sty, direct)
        self.assertEqual(result, pygame.K_RIGHT)  

    def test_find_combining_down(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(20, 40, 'standart', pygame.K_UP, False)
        result = self_tank.find_combining(target)
        self.assertEqual(result, (20, 40, pygame.K_DOWN))

    def test_find_combining_up(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(20, 0, 'standart', pygame.K_UP, False)
        result = self_tank.find_combining(target)
        self.assertEqual(result, (20, 0, pygame.K_UP))

    def test_find_combining_right(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(40, 20, 'standart', pygame.K_UP, False)
        result = self_tank.find_combining(target)
        self.assertEqual(result, (40, 20, pygame.K_RIGHT))

    def test_find_combining_left(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(0, 20, 'standart', pygame.K_UP, False)
        result = self_tank.find_combining(target)
        self.assertEqual(result, (0, 20, pygame.K_LEFT))
    
    def test_not_find_combining(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(0, 0, 'standart', pygame.K_UP, False)
        result = self_tank.find_combining(target)
        self.assertEqual(result, (0, 0, None))
    
    def test_find_direct_target_shoot_down(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(20, 40, 'standart', pygame.K_UP, False)
        self_tank.targets = [target]
        result = self_tank.find_direct_target_shoot([])
        self.assertEqual(result, pygame.K_DOWN)

    def test_find_direct_target_shoot_up(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(20, 0, 'standart', pygame.K_UP, False)
        self_tank.targets = [target]
        result = self_tank.find_direct_target_shoot([])
        self.assertEqual(result, pygame.K_UP)

    def test_find_direct_target_shoot_right(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(40, 20, 'standart', pygame.K_UP, False)
        self_tank.targets = [target]
        result = self_tank.find_direct_target_shoot([])
        self.assertEqual(result, pygame.K_RIGHT)

    def test_find_direct_target_shoot_left(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(0, 20, 'standart', pygame.K_UP, False)
        self_tank.targets = [target]
        result = self_tank.find_direct_target_shoot([])
        self.assertEqual(result, pygame.K_LEFT)

    def test_find_direct_target_shoot_left(self):
        self_tank = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        target = tank.Tank(0, 0, 'standart', pygame.K_UP, False)
        self_tank.targets = [target]
        result = self_tank.find_direct_target_shoot([])
        self.assertIsNone(result)
    
    def test_update_stop_without_collides_up(self):
        t = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        t.speed = 30
        hero = tank.Tank(275, 455, 'hero', pygame.K_UP, True)
        t.targets = [hero, hero]
        t.stop = [True, 2]
        platforms = [walls.Ice(0, 0)]
        t.update(pygame.K_UP, platforms)
        self.assertEqual(t.speed, 0)
        self.assertEqual(t.stop, [True, 1])

    def test_update_stop_without_collides_right(self):
        t = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        t.speed = 30
        hero = tank.Tank(275, 455, 'hero', pygame.K_UP, True)
        t.targets = [hero, hero]
        t.stop = [True, 2]
        platforms = [walls.Ice(0, 0)]
        t.update(pygame.K_RIGHT, platforms)
        self.assertEqual(t.speed, 0)
        self.assertEqual(t.stop, [True, 1])
    
    def test_update_stop_without_collides_up(self):
        t = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        t.speed = 30
        hero = tank.Tank(275, 455, 'hero', pygame.K_UP, True)
        t.targets = [hero, hero]
        t.stop = [True, 2]
        platforms = [walls.Ice(0, 0)]
        t.update(pygame.K_DOWN, platforms)
        self.assertEqual(t.speed, 0)
        self.assertEqual(t.stop, [True, 1])

    def test_update_stop_without_collides_right(self):
        t = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        t.speed = 30
        hero = tank.Tank(275, 455, 'hero', pygame.K_UP, True)
        t.targets = [hero, hero]
        t.stop = [True, 2]
        platforms = [walls.Ice(0, 0)]
        t.update(pygame.K_LEFT, platforms)
        self.assertEqual(t.speed, 0)
        self.assertEqual(t.stop, [True, 1])
    
    def test_update_stop_without_collides_right(self):
        t = tank.Tank(20, 20, 'standart', pygame.K_UP, False)
        hero = tank.Tank(275, 455, 'hero', pygame.K_UP, True)
        t.targets = [hero, hero]
        platforms = [walls.Ice(0, 0)]
        t.update(pygame.K_RIGHT, platforms)
        self.assertEqual(t.speed, 2)
        self.assertEqual(t.frame, 1)
        self.assertEqual(t.direction, pygame.K_RIGHT)
        self.assertEqual(t.rect.x, 22)
    
class TestWalls(unittest.TestCase):
    def setUp(self):
        self.wall = walls.Wall_inside(20,20)
        self.cement = walls.Cement(20,20)
        self.wall_out = walls.Wall_out(20,20)
        self.ice = walls.Ice(20,20)
        self.green = walls.Green(20,20)
        self.water = walls.Water(20,20)
        self.eagle = walls.Eagle(20,20)
        self.spawn = walls.Spawn(20, 20)
        self.black = walls.Black(20, 20)

        
        self.t_ul = tank.Tank(12, 0, 'standart', pygame.K_DOWN, False)
        self.t_ur = tank.Tank(28, 0, 'standart', pygame.K_DOWN, False)
        self.t_lu = tank.Tank(0, 12, 'standart', pygame.K_RIGHT, False)
        self.t_ld = tank.Tank(0, 28, 'standart', pygame.K_RIGHT, False)
        self.t_dl = tank.Tank(12, 40, 'standart', pygame.K_UP, False)
        self.t_dr = tank.Tank(28, 40, 'standart', pygame.K_UP, False)
        self.t_ru = tank.Tank(40, 12, 'standart', pygame.K_LEFT, False)
        self.t_rd = tank.Tank(40, 28, 'standart', pygame.K_LEFT, False)


    def test_wall_inside_init(self):
        self.assertEqual(self.wall.health, 4)
        self.assertEqual(self.wall.model, [1,1,1,1])
        self.assertTrue(self.wall.breakable)
        self.assertEqual(self.wall.type, "wall")
    
    def test_wall_out_init(self):
        self.assertEqual(self.wall_out.health, 1)
        self.assertEqual(self.wall_out.model, [1,1,1,1])
        self.assertFalse(self.wall_out.breakable)
        self.assertEqual(self.wall_out.type, "bedrock")

    def test_black_init(self):
        self.assertEqual(self.black.health, 1)
        self.assertEqual(self.black.model, [1,1,1,1])
        self.assertFalse(self.black.breakable)
        self.assertEqual(self.black.type, "black")   

    def test_spawn_init(self):
        self.assertEqual(self.spawn.health, 1)
        self.assertEqual(self.spawn.frame, 0)
        self.assertFalse(self.spawn.breakable)
        self.assertEqual(self.spawn.type, "spawn")  
        
    def test_eagle_init(self):
        self.assertEqual(self.eagle.health, 1)
        self.assertEqual(self.eagle.model, [1,1,1,1])
        self.assertTrue(self.eagle.breakable)
        self.assertEqual(self.eagle.type, "eagle")

    def test_water_init(self):
        self.assertEqual(self.water.health, 1)
        self.assertEqual(self.water.model, [1,1,1,1])
        self.assertFalse(self.water.breakable)
        self.assertEqual(self.water.type, "water")     

    def test_green_init(self):
        self.assertEqual(self.green.model, [1,1,1,1])
        self.assertFalse(self.green.breakable)
        self.assertEqual(self.green.type, "green")  

    def test_cement_init(self):
        self.assertEqual(self.cement.health, 4)
        self.assertEqual(self.cement.model, [1,1,1,1])
        self.assertFalse(self.cement.breakable)
        self.assertEqual(self.cement.type, "cement")   

    def test_all_UL(self):
        b = bullets.Bullet(self.t_ul)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [0, 1, 1, 1])

    def test_all_UR(self):
        b = bullets.Bullet(self.t_ur)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [1, 0, 1, 1])

    def test_all_LU(self):
        b = bullets.Bullet(self.t_lu)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [0, 1, 1, 1])

    def test_all_LD(self):
        b = bullets.Bullet(self.t_ld)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [1, 1, 0, 1])

    def test_all_DL(self):
        b = bullets.Bullet(self.t_dl)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [1, 1, 0, 1])

    def test_all_DR(self):
        b = bullets.Bullet(self.t_dr)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [1, 1, 1, 0])

    def test_all_RU(self):
        b = bullets.Bullet(self.t_ru)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [1, 0, 1, 1])

    def test_all_RD(self):
        b = bullets.Bullet(self.t_rd)
        w = self.wall
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 3)
        self.assertEqual(w.model, [1, 1, 1, 0])
    
    def test_2h_up_if(self):
        b = bullets.Bullet(self.t_dr)
        w1 = walls.Wall_inside(20,20)
        w1.health = 3
        w1.model = [0, 1, 1, 1]
        walls.sprite_break(w1, b)
        self.assertEqual(w1.health, 2)
        self.assertEqual(w1.model, [0, 1, 0, 1])

    def test_2h_up_else(self):
        b = bullets.Bullet(self.t_dr)
        w2 = walls.Wall_inside(20,20)
        w2.health = 3
        w2.model = [1, 1, 0, 1]
        walls.sprite_break(w2, b)
        self.assertEqual(w2.health, 2)
        self.assertEqual(w2.model, [1, 1, 0, 0])   

    def test_2h_down_if(self):
        b = bullets.Bullet(self.t_ur)
        w1 = walls.Wall_inside(20,20)
        w1.health = 3
        w1.model = [0, 1, 1, 1]
        walls.sprite_break(w1, b)
        self.assertEqual(w1.health, 2)
        self.assertEqual(w1.model, [0, 0, 1, 1])

    def test_2h_down_else(self):
        b = bullets.Bullet(self.t_ur)
        w2 = walls.Wall_inside(20,20)
        w2.health = 3
        w2.model = [1, 1, 0, 1]
        walls.sprite_break(w2, b)
        self.assertEqual(w2.health, 2)
        self.assertEqual(w2.model, [0, 1, 0, 1])

    def test_2h_right_if(self):
        b = bullets.Bullet(self.t_ld)
        w1 = walls.Wall_inside(20,20)
        w1.health = 3
        w1.model = [1, 1, 0, 1]
        walls.sprite_break(w1, b)
        self.assertEqual(w1.health, 2)
        self.assertEqual(w1.model, [0, 1, 0, 1])

    def test_2h_right_else(self):
        b = bullets.Bullet(self.t_ld)
        w2 = walls.Wall_inside(20,20)
        w2.health = 3
        w2.model = [1, 0, 1, 1]
        walls.sprite_break(w2, b)
        self.assertEqual(w2.health, 2)
        self.assertEqual(w2.model, [1, 0, 0, 1])

    def test_2h_left_if(self):
        b = bullets.Bullet(self.t_rd)
        w1 = walls.Wall_inside(20,20)
        w1.health = 3
        w1.model = [1, 1, 1, 0]
        walls.sprite_break(w1, b)
        self.assertEqual(w1.health, 2)
        self.assertEqual(w1.model, [1, 0, 1, 0])
    
    def test_2h_left_if(self):
        b = bullets.Bullet(self.t_rd)
        w2 = walls.Wall_inside(20,20)
        w2.health = 3
        w2.model = [1, 0, 1, 1]
        walls.sprite_break(w2, b)
        self.assertEqual(w2.health, 2)
        self.assertEqual(w2.model, [1, 0, 1, 0])
    
    def test_1h_up2(self):
        b = bullets.Bullet(self.t_dr)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [0, 1, 1, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 1, 0, 0])
    
    def test_1h_up3(self):
        b = bullets.Bullet(self.t_dr)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 0, 0, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [1, 0, 0, 0])
    
    def test_1h_up0(self):
        b = bullets.Bullet(self.t_dl)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 1, 0, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 1, 0, 0])

    def test_1h_up1(self):
        b = bullets.Bullet(self.t_dr)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 1, 0, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [1, 0, 0, 0])

    def test_1h_down0(self):
        b = bullets.Bullet(self.t_ur)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 0, 1, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 1, 0])
    
    def test_1h_down1(self):
        b = bullets.Bullet(self.t_ur)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [0, 1, 0, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 0, 1])
    
    def test_1h_down2(self):
        b = bullets.Bullet(self.t_ul)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [0, 0, 1, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 0, 1])

    def test_1h_down3(self):
        b = bullets.Bullet(self.t_ur)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [0, 0, 1, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 1, 0])



    def test_1h_right2(self):
        b = bullets.Bullet(self.t_lu)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 0, 1, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [1, 0, 0, 0])
    
    def test_1h_right0(self):
        b = bullets.Bullet(self.t_lu)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 0, 0, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 0, 1])
    
    def test_1h_right1(self):
        b = bullets.Bullet(self.t_lu)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [0, 1, 0, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 0, 1])

    def test_1h_right3(self):
        b = bullets.Bullet(self.t_ld)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [0, 1, 0, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 1, 0, 0])



    def test_1h_left1(self):
        b = bullets.Bullet(self.t_ru)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [0, 1, 1, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 1, 0])
    
    def test_1h_left3(self):
        b = bullets.Bullet(self.t_ru)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 0, 0, 1]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [1, 0, 0, 0])
    
    def test_1h_left0(self):
        b = bullets.Bullet(self.t_ru)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 0, 1, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [0, 0, 1, 0])

    def test_1h_left2(self):
        b = bullets.Bullet(self.t_rd)
        w = walls.Wall_inside(20,20)
        w.health = 2
        w.model = [1, 0, 1, 0]
        walls.sprite_break(w, b)
        self.assertEqual(w.health, 1)
        self.assertEqual(w.model, [1, 0, 0, 0])

class TestBullet(unittest.TestCase):
    def setUp(self):
        self.t_up = tank.Tank(280, 460, 'standart', pygame.K_UP, False)
        self.t_down = tank.Tank(280, 420, 'standart', pygame.K_DOWN, False)
        self.t_right = tank.Tank(260, 440, 'standart', pygame.K_RIGHT, False)
        self.t_left = tank.Tank(300, 440, 'standart', pygame.K_LEFT, False)
        self.wall = walls.Wall_inside(280,440)
    
    def test_up_collide(self):
        b = bullets.Bullet(self.t_up)
        w = self.wall
        group = pygame.sprite.Group()
        group.add(b)
        ex_m = explosions_maker.Explosion_maker()
        b.collide([[w]], ex_m)
        self.assertEqual(b.rect.top, self.wall.rect.bottom)
        self.assertEqual(len(group), 0)

    def test_down_collide(self):
        b = bullets.Bullet(self.t_down)
        w = self.wall
        group = pygame.sprite.Group()
        group.add(b)
        ex_m = explosions_maker.Explosion_maker()
        b.collide([[w]], ex_m)
        self.assertEqual(b.rect.bottom, self.wall.rect.top)
        self.assertEqual(len(group), 0)

    def test_right_collide(self):
        b = bullets.Bullet(self.t_right)
        w = self.wall
        group = pygame.sprite.Group()
        group.add(b)
        ex_m = explosions_maker.Explosion_maker()
        b.collide([[w]], ex_m)
        self.assertEqual(b.rect.right, self.wall.rect.left)
        self.assertEqual(len(group), 0)

    def test_left_collide(self):
        b = bullets.Bullet(self.t_left)
        w = self.wall
        group = pygame.sprite.Group()
        group.add(b)
        ex_m = explosions_maker.Explosion_maker()
        b.collide([[w]], ex_m)
        self.assertEqual(b.rect.left, self.wall.rect.right)
        self.assertEqual(len(group), 0)
    
    def test_bullet_update_vertical(self):
        b = bullets.Bullet(self.t_up)
        new_rect = b.rect.y
        b.update(explosions_maker.Explosion_maker(), [])
        b.speed = bullets.UPDATE_DICT[b.direction]
        self.assertEqual(b.rect.y, new_rect + b.speed)            

    def test_bullet_update_horizontal(self):
        b = bullets.Bullet(self.t_left)
        new_rect = b.rect.x
        b.update(explosions_maker.Explosion_maker(), [])
        b.speed = bullets.UPDATE_DICT[b.direction]
        self.assertEqual(b.rect.x, new_rect+ b.speed)  

class TestEnemyMaker(unittest.TestCase):
    def setUp(self):
        self.t_up_left = tank.Tank(280, 460, 'standart', pygame.K_UP, False)
        self.t_down_right = tank.Tank(0, 0, 'standart', pygame.K_UP, False)
        self.hero = tank.Tank(0, 0, 'standart', pygame.K_UP, True)
        self.eagle = walls.Eagle(100, 100)
        self.wall = walls.Wall_inside(280,440)
        self.en_maker = enemy_maker.EnemyMaker([self.t_up_left, self.t_down_right])

    def test_init(self):
        self.assertEqual(len(self.en_maker.tanks), 2)
        self.assertEqual(self.en_maker.directs, [pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT])
        self.assertEqual(self.en_maker.visible_tanks, [])
        self.assertEqual(len(self.en_maker.enemies), 0)
        self.assertEqual(self.en_maker.bullets, [])
        self.assertEqual(self.en_maker.add_directs_h, [])
        self.assertEqual(self.en_maker.add_directs_w, [])
        self.assertEqual(self.en_maker.new_bonus_count, 0)

    def test_add_hero(self):
        self.en_maker.add_hero(self.hero, self.eagle)
        self.assertEqual(len(self.t_down_right.targets), 2)
    
    def test_update_up_left(self):
        p = []
        t = tank.Tank(0, 0, 'standart', pygame.K_UP, False)
        e = enemy_maker.EnemyMaker([t])
        e.add_hero(self.hero, self.eagle)
        e.visible_tanks.append(t)
        e.update(p)
        self.assertEqual(len(e.visible_tanks), 1)
        self.assertEqual(e.add_directs_h, [pygame.K_DOWN] * 4)
        self.assertEqual(e.add_directs_w, [pygame.K_RIGHT] * 4)

    def test_update_down_right(self):
        p = []
        t = tank.Tank(280, 460, 'standart', pygame.K_UP, False)
        e = enemy_maker.EnemyMaker([t])
        e.add_hero(self.hero, self.eagle)
        e.visible_tanks.append(t)
        e.update(p)
        self.assertEqual(len(e.visible_tanks), 1)
        self.assertEqual(e.add_directs_h, [pygame.K_UP] * 4)
        self.assertEqual(e.add_directs_w, [pygame.K_LEFT] * 4)
    
    def test_delete_dead(self):
        t = tank.Tank(280, 460, 'standart', pygame.K_UP, False)
        t.health = 0
        e = enemy_maker.EnemyMaker([t])
        e.visible_tanks = [t]
        e.delete_dead_tanks()
        self.assertEqual(len(e.visible_tanks), 0)

    def test_delete_dead_magic(self):
        t = tank.Tank(280, 460, 'magic', pygame.K_UP, False)
        t.health = 0
        e = enemy_maker.EnemyMaker([t])
        e.visible_tanks = [t]
        e.delete_dead_tanks()
        self.assertEqual(e.new_bonus_count, 1)

    def test_delete_dead_behind_barrier(self):
        t = tank.Tank(-20, -10, 'magic', pygame.K_UP, False)
        t.health = 0
        e = enemy_maker.EnemyMaker([t])
        e.visible_tanks = [t]
        e.delete_dead_tanks()
        self.assertEqual(len(e.visible_tanks), 0)



    
    



if __name__ == "__main__":
  unittest.main()