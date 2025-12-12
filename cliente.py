class Cliente:
    def __init__(self, nombre, dni, telefono):
        self.nombre = nombre
        self.dni = dni
        self.telefono = telefono
        self.alojamiento_actual = None

    def mostrar_info(self): 
        print (f"{self.nombre}:\n"
        f"  dni: {self.dni}\n"
        f"  telefono: {self.telefono}\n")

    def reservar(self, alojamiento):
        self.alojamiento_actual = alojamiento


    def cancelar_reserva(self):
        self.alojamiento_actual = None

    def mostrar_reserva(self):
        print(f"La reserva actual es en: {self.alojamiento_actual}")

