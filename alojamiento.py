class Alojamiento():
    def __init__(self, codigo: str, direccion: str, ciudad: str, precio_por_noche: int):
        self.codigo = codigo
        self. direccion = direccion
        self.ciudad = ciudad
        self. precio_por_noche = precio_por_noche
        self. espacio_principal = []
        self.cliente_actual = None        

    def add_espacio(self, alojamiento):
        self.espacio_principal.append(alojamiento)

    def asignar_cliente(self, cliente):
        self.cliente_actual = cliente
        cliente.vivienda_actual = self

    def liberar_cliente(self):
        if self.cliente_actual:
            self.cliente_actual.vivienda_actual = None
        self.cliente_actual = None

    def mostrar_info(self):
        print(f"{self.codigo}:\n"
            f"  Dirección: {self.direccion}\n"
            f"  Ciudad: {self.ciudad}\n"
            f"  Precio por noche: {self.precio_por_noche} €\n"
            f"  Contenido: {self.espacio_principal}\n")
        
    def cambiar_precio(self, nuevo_precio):
        self.precio_por_noche = nuevo_precio

    def aumentar_precio_porcentaje(self, porcentaje): 
        self.precio_por_noche = self.precio_por_noche + ((porcentaje*self.precio_por_noche)/100)

    def get_precio(self):
        print(f"El precio es de {self.precio_por_noche} € la noche")

