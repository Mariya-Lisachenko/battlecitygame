import pygame
import pygame
import walls


class FieldMaker:
    def __init__(self, level, hero):
        self.entities = pygame.sprite.Group() 
        self.ice_spawn_water = pygame.sprite.Group() 
        self.platforms = [] 
        self.spawn = []
        self.blacks = []
        self.eagle = walls.Eagle(0,0)

        self.entities.add(hero)
        x=y=0
        for row in level: 
            for col in row:
                self.make_field(col, x, y) 
                x += 20 
            y += 20   
            x = 0 
            
    def make_field(self, col, x, y):
        if col == "inside_wall":
            pf = walls.Wall_inside(x,y)
            self.entities.add(pf)
            self.platforms.append(pf)
        elif col == "out_wall":
            pf = walls.Wall_out(x,y)
            self.entities.add(pf)
            self.platforms.append(pf)
        elif col == "ice":
            pf = walls.Ice(x,y)
            self.ice_spawn_water.add(pf)
            self.platforms.append(pf)
        elif col == "water":
            pf = walls.Water(x,y)
            self.ice_spawn_water.add(pf)
            self.platforms.append(pf)
        elif col == "green":
            pf = walls.Green(x,y)
            self.entities.add(pf)
        elif col == "cement":
            pf = walls.Cement(x,y)
            self.entities.add(pf)
            self.platforms.append(pf)
        elif col == "eagle": 
            self.eagle = walls.Eagle(x,y)
            self.entities.add(self.eagle)
            self.platforms.append(self.eagle)
        elif col == "spawn":
            pf = walls.Spawn(x,y)
            self.ice_spawn_water.add(pf)
            self.spawn.append(pf)
        else:
            self.blacks.append(walls.Black(x, y))               

    def update(self):
        tmp = []
        for p in self.platforms:
            if p.breakable and p.health != 0:
                tmp.append(p)
            elif not p.breakable:
                tmp.append(p)
            elif p.breakable and p.health == 0:
                self.blacks.append(walls.Black(p.rect.x, p.rect.y))
        self.platforms = tmp



    

    
        
