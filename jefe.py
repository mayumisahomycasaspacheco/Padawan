from enemigo import Enemigo

class Jefe(Enemigo):
    def __init__(self):
        super().__init__("Señor Sith", 150, 25)