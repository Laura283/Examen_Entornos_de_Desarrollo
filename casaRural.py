from alojamiento import Alojamiento

class CasaRural(Alojamiento):
    def __init__(self, codigo, direccion, ciudad, precio_por_noche, metros_jardin: int, chimenea: bool):
        super().__init__(codigo, direccion, ciudad, precio_por_noche)
        self.metros_jardin = metros_jardin
        self.chimenea = chimenea

    def mostrar_info(self):
        if self.chimenea == True:
            chimenea = "Hay chimenea"
        else:
            chimenea = "No hay chimenea"
        base = super().mostrar_info()
        print (
            base + "\n"
            f"  Metros de jardín: {self.metros_jardin}\n"
            f"  Chimenea: {chimenea}"
        )
