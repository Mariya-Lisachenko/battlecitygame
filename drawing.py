import pygame

WIN_WIDTH = 640 
WIN_HEIGHT = 560 
DISPLAY = (WIN_WIDTH, WIN_HEIGHT) 
BACKGROUND_COLOR = "#000000"

def make_display():
        screen = pygame.display.set_mode(DISPLAY) 
        pygame.display.set_caption("Battlecity") 
        bg = pygame.Surface((WIN_WIDTH,WIN_HEIGHT)) 
        bg.fill(pygame.Color(BACKGROUND_COLOR))
        return screen, bg

font_name = pygame.font.match_font('arial')
WHITE = (255, 255, 255)

def draw_text(surf, text, size, x, y):
    font = pygame.font.Font(font_name, size)
    text_surface = font.render(text, True, WHITE)
    text_rect = text_surface.get_rect()
    text_rect.midtop = (x, y)
    surf.blit(text_surface, text_rect)
    
