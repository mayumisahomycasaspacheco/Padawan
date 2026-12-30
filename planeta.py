class Planeta:
    def __init__(self, nombre, descripcion):
        self.nombre = nombre
        self.descripcion = descripcion
    
    def describir(self):
        print("")
        print(self.descripcion)