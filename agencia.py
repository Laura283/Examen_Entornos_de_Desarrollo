class Agencia:
    def __init__(self, nombre, correo):
        self.nombre = nombre
        self.correo = correo
        self.alojamientos = []

    def agregar_alojamiento(self, alojamiento):
        self.alojamientos.append(alojamiento)

    def quitar_alojamiento(self, codigo):
        self.alojamientos.remove(codigo)    

    def mostrar_info(self):
        print(f"{self.nombre}:\n"
            f"  Correo: {self.correo}\n"
            f"Alojamientos gestionados:\n")
        for i in self.alojamientos:
            texto += str(i) + "\n"
        print (texto)

    def contar_alojamientos(self):
        print (len(self.alojamientos))




