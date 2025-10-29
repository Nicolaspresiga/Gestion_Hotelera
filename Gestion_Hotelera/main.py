from datetime import date

# =============================
# CLASES DE HABITACIONES
# =============================
class Habitacion:
    def __init__(self, numero: int, precio: float, foto: str, disponible: bool = True):
        self.numero = numero
        self.precio = precio
        self.foto = foto
        self.disponible = disponible

    def mostrar_foto(self):
        print(f"Mostrando foto de la habitación {self.numero}: {self.foto}")

    def __str__(self):
        return f"Habitación {self.numero} - Precio: ${self.precio:.2f} - {'Disponible' if self.disponible else 'Ocupada'}"


class Sencilla(Habitacion):
    def __init__(self, numero: int, precio: float, foto: str, exterior: bool):
        super().__init__(numero, precio, foto)
        self.exterior = exterior


class Doble(Habitacion):
    def __init__(self, numero: int, precio: float, foto: str, cama_matrimonio: bool):
        super().__init__(numero, precio, foto)
        self.cama_matrimonio = cama_matrimonio


class Suite(Habitacion):
    def __init__(self, numero: int, precio: float, foto: str, banera: bool, sauna: bool, mirador: bool):
        super().__init__(numero, precio, foto)
        self.banera = banera
        self.sauna = sauna
        self.mirador = mirador


# =============================
# CLASES DE CLIENTES
# =============================
class Cliente:
    def __init__(self, nombre: str, direccion: str, telefono: str):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono


class Habitual(Cliente):
    def __init__(self, nombre: str, direccion: str, telefono: str, descuento: float):
        super().__init__(nombre, direccion, telefono)
        self.descuento = descuento


class Esporadico(Cliente):
    def __init__(self, nombre: str, direccion: str, telefono: str, recibe_ofertas: bool = False):
        super().__init__(nombre, direccion, telefono)
        self.recibe_ofertas = recibe_ofertas


# =============================
# CLASE RESERVA
# =============================
class Reserva:
    def __init__(self, fecha_entrada: date, dias: int, habitacion: Habitacion, cliente: Cliente):
        self.fecha_entrada = fecha_entrada
        self.dias = dias
        self.habitacion = habitacion
        self.cliente = cliente

    def __str__(self):
        return (f"Reserva para {self.cliente.nombre} - Habitación {self.habitacion.numero} "
                f"desde {self.fecha_entrada} por {self.dias} días.")


# =============================
# CLASE HOTEL
# =============================
class Hotel:
    def __init__(self, nombre: str, estrellas: int):
        self.nombre = nombre
        self.estrellas = estrellas
        self.habitaciones = []
        self.clientes = []
        self.reservas = []

    def listar_habitaciones_disponibles(self, tipo: str = None):
        disponibles = [h for h in self.habitaciones if h.disponible]
        if tipo:
            disponibles = [h for h in disponibles if h.__class__.__name__.lower() == tipo.lower()]
        return disponibles

    def buscar_precio_por_tipo(self, tipo: str):
        habitaciones_tipo = [h for h in self.habitaciones if h.__class__.__name__.lower() == tipo.lower()]
        if habitaciones_tipo:
            return habitaciones_tipo[0].precio
        else:
            return None

    def obtener_descuento_habitual(self, cliente: Habitual):
        return cliente.descuento

    def reservar_habitacion(self, num_habitacion: int, cliente: Cliente, fecha_entrada: date, dias: int):
        for h in self.habitaciones:
            if h.numero == num_habitacion and h.disponible:
                h.disponible = False
                reserva = Reserva(fecha_entrada, dias, h, cliente)
                self.reservas.append(reserva)
                return reserva
        return None

    def cambiar_precio_por_tipo(self, tipo: str, nuevo_precio: float):
        for h in self.habitaciones:
            if h.__class__.__name__.lower() == tipo.lower():
                h.precio = nuevo_precio

    def agregar_habitacion(self, habitacion: Habitacion):
        self.habitaciones.append(habitacion)

    def agregar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)


# =============================
# PROGRAMA INTERACTIVO
# =============================
def menu():
    print("\n===== SISTEMA DE GESTIÓN HOTELERA =====")
    print("1. Ver habitaciones disponibles")
    print("2. Hacer una reserva")
    print("3. Cambiar precio por tipo de habitación")
    print("4. Salir")
    return input("Seleccione una opción: ")


if __name__ == "__main__":
    hotel = Hotel("Hotel Estelar", 5)

    # Habitaciones precargadas
    hotel.agregar_habitacion(Sencilla(101, 150.0, "foto1.jpg", exterior=True))
    hotel.agregar_habitacion(Doble(201, 250.0, "foto2.jpg", cama_matrimonio=True))
    hotel.agregar_habitacion(Suite(301, 500.0, "foto3.jpg", banera=True, sauna=True, mirador=True))

    while True:
        opcion = menu()

        if opcion == "1":
            tipo = input("¿Desea filtrar por tipo de habitación (sencilla, doble, suite)? (deje vacío para todas): ")
            disponibles = hotel.listar_habitaciones_disponibles(tipo if tipo else None)
            if disponibles:
                print("\nHabitaciones disponibles:")
                for h in disponibles:
                    print(h)
            else:
                print("No hay habitaciones disponibles de ese tipo.")

        elif opcion == "2":
            print("\n--- Datos del Cliente ---")
            nombre = input("Nombre del cliente: ")
            direccion = input("Dirección: ")
            telefono = input("Teléfono: ")
            tipo_cliente = input("¿Es cliente habitual? (s/n): ").lower()

            if tipo_cliente == "s":
                descuento = float(input("Ingrese el porcentaje de descuento (por ejemplo 0.15 para 15%): "))
                cliente = Habitual(nombre, direccion, telefono, descuento)
            else:
                recibe_ofertas = input("¿Desea recibir ofertas? (s/n): ").lower() == "s"
                cliente = Esporadico(nombre, direccion, telefono, recibe_ofertas)

            hotel.agregar_cliente(cliente)

            print("\n--- Habitaciones disponibles ---")
            for h in hotel.listar_habitaciones_disponibles():
                print(h)

            num_habitacion = int(input("\nIngrese el número de habitación que desea reservar: "))
            dias = int(input("¿Cuántos días se hospedará?: "))

            anio = int(input("Año de entrada (YYYY): "))
            mes = int(input("Mes (MM): "))
            dia = int(input("Día (DD): "))
            fecha_entrada = date(anio, mes, dia)

            reserva = hotel.reservar_habitacion(num_habitacion, cliente, fecha_entrada, dias)
            if reserva:
                print("\n✅ Reserva realizada con éxito:")
                print(reserva)
            else:
                print("❌ No se pudo realizar la reserva. Verifique el número de habitación.")

        elif opcion == "3":
            tipo = input("Ingrese el tipo de habitación a modificar (sencilla, doble, suite): ")
            nuevo_precio = float(input("Ingrese el nuevo precio: "))
            hotel.cambiar_precio_por_tipo(tipo, nuevo_precio)
            print(f"✅ Precio actualizado. Nuevo precio para '{tipo}': ${hotel.buscar_precio_por_tipo(tipo):.2f}")

        elif opcion == "4":
            print("👋 Gracias por usar el sistema. ¡Hasta luego!")
            break

        else:
            print("Opción no válida. Intente de nuevo.")
