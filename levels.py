import enemy_maker
import random
import tank

#есть 26*28 квадратов, пронумерованных от 0 до 623, координата у = номер div 26 + 1, x = номер mod 26 + 1;
class Level:
    def __init__(self, barriers_rows: dict, barriers_cols: dict, tanks_params):
        self.barriers_rows = barriers_rows.copy()
        self.barriers_cols = barriers_cols.copy()
        self.spawn = spawn_parse(self.barriers_cols)
        self.tanks = []
        self.make_tanks(tanks_params)
        for key in self.barriers_rows.keys():
            self.barriers_rows[key] = coordinates_parse(self.barriers_rows[key])
        for key in self.barriers_cols.keys():
            self.barriers_cols[key] = coordinates_parse(self.barriers_cols[key])
        self.enemies = enemy_maker.EnemyMaker(self.tanks)
        self.level = [ ['0'] * 26 for i in range(28)]

    def make_tanks(self, tanks_params):
        for p in tanks_params:
            sp = random.choice(self.spawn)
            self.tanks.append(tank.Tank(sp[0], sp[1], p[0], p[1], p[2]))
  
    def make_level(self):
        for k in self.barriers_rows.keys():
            for n in self.barriers_rows[k]:
                self.level[n // 26][n % 26]  = k
        for k in self.barriers_cols.keys():
            for n in self.barriers_cols[k]:
                self.level[n % 28][n // 28]  = k


def spawn_parse(barrier_cols):
    sp = barrier_cols["spawn"]
    coords = []
    sp = coordinates_parse(sp)
    for s in sp:
        y = 20 * (s % 28)
        x = 20 * (s // 28)
        coords.append((x, y))
    return coords


def coordinates_parse(coord: str):
    result = []
    coord = coord.split(" ")
    for c in coord:
        if "-" in c:
            c_tmp = c.split("-")
            for i in range (int(c_tmp[0]), int(c_tmp[1]) + 1):
                result.append(i)
        else:
            result.append(int(c))
    return result
