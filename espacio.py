class Espacio():
    def __init__(self, nombre, metros_cuadrados: int, ventana: bool):
        self.nombre = nombre
        self.metros_cuadrados = metros_cuadrados
        self.ventana = ventana

    def mostrar_info(self):
        if self.ventana == True:
            ventana = "Hay ventana"
        else:
            ventana = "No hay ventana"
        print (f"{self.nombre}:\n"
            f"  Número de metros cuadrados: {self.metros_cuadrados}\n"
            f"  Ventana: {ventana}\n")


