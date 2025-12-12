from alojamiento import Alojamiento

class Apartamento(Alojamiento):
    def __init__(self, codigo, direccion, ciudad, precio_por_noche, numero_planta: int, ascensor: bool):
        super().__init__(codigo, direccion, ciudad, precio_por_noche)
        self.numero_planta = numero_planta
        self.ascensor = ascensor

    def mostrar_info(self):
        if self.ascensor == True:
            ascensor = "Hay ascensor"
        else:
            ascensor = "No hay ascensor"
        base = super().mostrar_info()
        print (
            base + "\n"
            f"  Número de planta: {self.numero_planta}\n"
            f"  Ascensor: {ascensor}"
        )