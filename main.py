from agencia import Agencia
from apartamento import Apartamento
from casaRural import CasaRural
from cliente import Cliente
from espacio import Espacio

if __name__ == "__main__":
    ap1 = Apartamento("código", "dirección", "ciudad", 20, 3, True)
    ap1.add_espacio(Espacio("Salón", 22.5, True))

    cr1 = CasaRural("código", "dirección", "ciudad", 45, 32, False)
    cr1.add_espacio(Espacio("Estudio", 18, True)) 

    ag1 = Agencia("nombre", "correo")
    ag1.agregar_alojamiento(ap1)
    ag1.agregar_alojamiento(cr1)

    cli = Cliente("nombre", "dni", "telefono")
    cli.reservar(ap1)
    cli.mostrar_reserva()
    cli.cancelar_reserva()
    cli.reservar(cr1)

    ap1.cambiar_precio(345)
    cr1.aumentar_precio_porcentaje(45)

    ag1.mostrar_info()

    ag1.quitar_alojamiento(cr1)

    ag1.mostrar_info()