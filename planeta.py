class Planeta:
    def __init__(self, nombre, descripcion, lugar1, texto1):
        self.nombre = nombre
        self.descripcion = descripcion
        self.lugar1 = lugar1
        self.texto1 = texto1
    
    def explorar(self):
        print("")
        print("---", self.nombre, "---")
        print(self.descripcion)
        
    opcion = ""
    while opcion != "4":
        print("")
        print("1.", self.lugar1)
        opcion = input(">>> ")
        opcion = opcion.strip()
        
        if opcion == "1":
            print(self.texto1)