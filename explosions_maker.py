class Explosion_maker:
    def __init__(self):
        self.explosions = []
    
    def update(self, field):
        for expl in self.explosions:
            expl.update()
            field.entities.add(expl)
            
    def kill_all(self):
        for expl in self.explosions:
            expl.self_kill()
