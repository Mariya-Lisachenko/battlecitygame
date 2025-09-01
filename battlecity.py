import pygame
import levels_description
import drawing
import random
import tank
import field_maker
import bonus_maker
import random
import explosions_maker
import init_all
import sys


directions = [pygame.K_RIGHT, pygame.K_LEFT, pygame.K_UP, pygame.K_DOWN, pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d]
clock = pygame.time.Clock()
FPS = 60

music = init_all.music

def main(n, last_hero):
    pygame.mixer.music.play(-1)
    pause = False
    running = True 
    direct = None
    screen, bg = drawing.make_display()
    curr_level = levels_description.make_new_level(n)
    hero = last_hero
    hero.health = 3
    field = field_maker.FieldMaker(curr_level.level, hero)
    bullets = pygame.sprite.Group() 
    timer = pygame.time.Clock()
    now = pygame.time.get_ticks()
    explosions = explosions_maker.Explosion_maker()

    get_new_level_hero(hero, field.blacks)
    curr_level.enemies.add_hero(hero, field.eagle)
    
    bonuses = bonus_maker.BonusMaker(curr_level.enemies, field.blacks, hero, music)

    while running:
        screen.blit(bg, (0,0))  
        timer.tick(50)            
        for e in pygame.event.get(): 
            if e.type == pygame.QUIT:
                raise SystemExit
            elif e.type == pygame.KEYDOWN and e.key in directions:
                direct = e.key
            elif e.type == pygame.KEYUP:
                direct = None
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_SPACE:
                bullet = hero.shoot()
                bullets.add(bullet)
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_BACKSPACE:
                hero.health = 0
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE and pause == False:
                pause = True
                pygame.mixer.music.pause()
            elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE and pause == True:
                pause = False
                pygame.mixer.music.unpause()

        if not pause:

            diff = pygame.time.get_ticks()
            time_difference = diff - now 

            if time_difference >= 7000 and len(curr_level.enemies.tanks) > 0:
                now = diff
                for sp in field.spawn:
                    sp.update(True)
                enem = random.choice(curr_level.enemies.tanks)
                curr_level.enemies.visible_tanks.append(enem)
                curr_level.enemies.tanks.remove(enem)
                curr_level.enemies.enemies.add(enem)

            else:
                for sp in field.spawn:
                    sp.update(False)
        
            for b in curr_level.enemies.bullets:
                bullets.add(b)

            explosions.update(field)

            hero.update(direct, field.platforms, curr_level.enemies.visible_tanks)

            curr_level.enemies.update(field.platforms)

            bonuses.update(curr_level.enemies, field.blacks, hero, curr_level.enemies.new_bonus_count)

            for bullet in bullets:
                bullet.update(explosions, [field.eagle, hero], field.platforms, curr_level.enemies.visible_tanks )
            
            field.update()

            if field.eagle.health == 0 or hero.health == 0:
                explosions.kill_all()
                show_game_over_win_screen(screen, bg, False, n == len(levels_description.LEVELS), n, tank.Tank(hero.startX, hero.startY, 'hero', pygame.K_UP, True))
                break

            elif len(curr_level.enemies.tanks) == 0 and len(curr_level.enemies.visible_tanks) == 0 and field.eagle.health != 0 and hero.health != 0:
                explosions.kill_all()
                show_game_over_win_screen(screen, bg, True, n == len(levels_description.LEVELS), n, hero)
                break

            field.ice_spawn_water.draw(screen)
            bonuses.bonuses_img.draw(screen)
            bullets.draw(screen)
            curr_level.enemies.enemies.draw(screen)
            field.entities.draw(screen)
            pygame.display.update()     # обновление и вывод всех изменений на экран


def get_new_level_hero(hero, blacks):
    rectangle = random.choice(blacks)
    hero.rect.x = rectangle.rect.x
    hero.rect.y = rectangle.rect.y

WIN_WIDTH = 640 
WIN_HEIGHT = 560 

def show_game_over_win_screen( screen: pygame.Surface, bg: pygame.Surface, is_win, is_last, n, hero):
    screen.blit(bg, (0,0))
    number = n
    if is_win and not is_last:
        drawing.draw_text(screen, "You won this battle", 64,  WIN_WIDTH/ 2, WIN_HEIGHT / 4)
        drawing.draw_text(screen, "but not this war!", 64,  WIN_WIDTH/ 2, WIN_HEIGHT * 1 / 2)
        drawing.draw_text(screen, "Press enter to play next level, press escape to quit", 18, WIN_WIDTH / 2, WIN_HEIGHT * 3 / 4)
        number += 1
        music.win_sound.play()

    elif is_win and is_last:
        drawing.draw_text(screen, "CONGRATULATIONS!!!", 64,  WIN_WIDTH/ 2, WIN_HEIGHT / 4)
        drawing.draw_text(screen, "YOU WIN!!!!", 64,  WIN_WIDTH/ 2, WIN_HEIGHT * 1/ 2)
        drawing.draw_text(screen, "Press escape to quit", 18, WIN_WIDTH / 2, WIN_HEIGHT * 3 / 4)
        music.win_sound.play()
    else:  
        drawing.draw_text(screen, "GAME OVER", 64,  WIN_WIDTH/ 2, WIN_HEIGHT / 4)
        drawing.draw_text(screen, "Press enter to restart level, press escape to quit", 18, WIN_WIDTH / 2, WIN_HEIGHT * 3 / 4)
        music.lose_sound.play(  )
    pygame.display.flip()
    waiting = True
    while waiting:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                raise SystemExit
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                pygame.quit()
                raise SystemExit
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_RETURN:
                waiting = False
                main(number, hero)



if __name__ == "__main__":
    args = sys.argv
    if "-h" in args or "--h" in args or "help" in args:
        print('Battlecity - "те самые танчики". Чтобы запустить, введите python battlecity.py')
    n = 1
    hero = tank.Tank(280, 440, 'hero', pygame.K_UP, True)
    main(n, hero)