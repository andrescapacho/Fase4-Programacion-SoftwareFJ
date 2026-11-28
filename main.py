from entidades import Cliente
from servicios import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reservas import Reserva
from excepciones import ErrorSistemaFJ
from logger import logger

def ejecutar_simulacion():
    clientes = []
    servicios = []
    reservas = []

    print("=== INICIANDO SIMULACIÓN SOFTWARE FJ ===\n")

    # 1. Registro válido de cliente
    try:
        c1 = Cliente("C01", "Laura Gómez", "laura@correo.com", "3101234567")
        clientes.append(c1)
        logger.info(f"Cliente creado: {c1.describir()}")
        print("Op 1 [OK]:", c1.describir())
    except ErrorSistemaFJ as e:
        logger.error(f"Op 1 Error: {e}")

    # 2. Registro inválido de cliente (correo sin @)
    try:
        c_malo = Cliente("C02", "Pedro", "pedrocorreo.com", "3009876543")
        clientes.append(c_malo)
    except ErrorSistemaFJ as e:
        logger.error(f"Op 2 Error controlado: {e}")
        print(f"Op 2 [ERROR CONTROLADO]: {e}")

    # 3. Registro válido de segundo cliente
    try:
        c2 = Cliente("C03", "Carlos Ruiz", "carlos@empresa.co", "3205554433")
        clientes.append(c2)
        logger.info(f"Cliente creado: {c2.describir()}")
        print("Op 3 [OK]:", c2.describir())
    except ErrorSistemaFJ as e:
        logger.error(f"Op 3 Error: {e}")

    # 4. Creación válida de Sala
    try:
        s1 = ReservaSala("S01", "Sala Innovación", 50000, capacidad=10)
        servicios.append(s1)
        print("Op 4 [OK]:", s1.describir())
    except ErrorSistemaFJ as e:
        logger.error(f"Op 4 Error: {e}")

    # 5. Creación inválida de Equipo (tarifa negativa)
    try:
        s_malo = AlquilerEquipo("S02", "Portátil Pro", -20000, cantidad_unidades=2)
        servicios.append(s_malo)
    except ErrorSistemaFJ as e:
        logger.error(f"Op 5 Error controlado: {e}")
        print(f"Op 5 [ERROR CONTROLADO]: {e}")

    # 6. Creación válida de Equipo (no disponible) y Asesoría
    try:
        s2 = AlquilerEquipo("S03", "Proyector 4K", 30000, cantidad_unidades=1, disponible=False)
        s3 = AsesoriaEspecializada("S04", "Arquitectura Cloud", 120000, "DevOps")
        servicios.extend([s2, s3])
        print("Op 6 [OK]: Servicios creados ->", s2.nombre, "y", s3.nombre)
    except ErrorSistemaFJ as e:
        logger.error(f"Op 6 Error: {e}")

    # 7. Reserva exitosa con impuestos y descuento (sobrecarga)
    try:
        r1 = Reserva("R01", clientes[0], servicios[0], duracion_horas=3)
        r1.procesar_reserva(impuesto=0.19, descuento=0.10)
        reservas.append(r1)
        print("Op 7 [OK]:", r1.describir())
    except ErrorSistemaFJ as e:
        logger.error(f"Op 7 Error: {e}")

    # 8. Reserva fallida por servicio no disponible
    try:
        r2 = Reserva("R02", clientes[1], servicios[1], duracion_horas=2)
        r2.procesar_reserva()
    except ErrorSistemaFJ as e:
        logger.error(f"Op 8 Error controlado: {e}")
        print(f"Op 8 [ERROR CONTROLADO]: {e}")

    # 9. Reserva fallida por duración inválida (encadenamiento de excepciones)
    try:
        r3 = Reserva("R03", clientes[1], servicios[2], duracion_horas=0.2)
        r3.procesar_reserva()
    except ErrorSistemaFJ as e:
        print(f"Op 9 [ERROR CONTROLADO]: {e} | Causa original: {e.__cause__}")

    # 10. Cancelación exitosa y doble cancelación (error controlado)
    try:
        reservas[0].cancelar()
        print("Op 10a [OK]:", reservas[0].describir())
        reservas[0].cancelar() # Esto debe fallar de forma controlada
    except ErrorSistemaFJ as e:
        logger.error(f"Op 10b Error controlado: {e}")
        print(f"Op 10b [ERROR CONTROLADO]: {e}")

    print("\n=== SIMULACIÓN FINALIZADA SIN INTERRUPCIONES ===")
    print("Revisa el archivo 'sistema.log' para ver el historial completo de eventos y errores.")

if __name__ == "__main__":
    ejecutar_simulacion()