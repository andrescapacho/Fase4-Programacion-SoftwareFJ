from entidades import Entidad, Cliente
from servicios import Servicio
from excepciones import ServicioNoDisponibleError, ReservaInvalidaError, ErrorSistemaFJ
from logger import logger

class Reserva(Entidad):
    def __init__(self, id_reserva: str, cliente: Cliente, servicio: Servicio, duracion_horas: float):
        super().__init__(id_reserva)
        if not isinstance(cliente, Cliente) or not isinstance(servicio, Servicio):
            raise ReservaInvalidaError("La reserva requiere un objeto Cliente y un objeto Servicio válidos.")
        if not servicio.disponible:
            raise ServicioNoDisponibleError(f"El servicio '{servicio.nombre}' no está disponible actualmente.")
        
        self.cliente = cliente
        self.servicio = servicio
        self.duracion_horas = duracion_horas
        self.estado = "PENDIENTE"
        self.costo_total = 0.0

    def procesar_reserva(self, impuesto: float = 0.19, descuento: float = 0.0):
        """Calcula costos y confirma la reserva usando try/except/else/finally y encadenamiento."""
        try:
            self.costo_total = self.servicio.calcular_costo(self.duracion_horas, impuesto, descuento)
        except ErrorSistemaFJ as e:
            logger.error(f"Fallo al procesar reserva {self.id}: {e}")
            # Encadenamiento de excepciones
            raise ReservaInvalidaError(f"No se pudo procesar la reserva {self.id}.") from e
        else:
            self.estado = "CONFIRMADA"
            logger.info(f"Reserva {self.id} CONFIRMADA para {self.cliente.nombre}. Total: ${self.costo_total}")
        finally:
            logger.info(f"Intento de procesamiento finalizado para reserva {self.id} (Estado actual: {self.estado}).")

    def cancelar(self):
        if self.estado == "CANCELADA":
            raise ReservaInvalidaError(f"La reserva {self.id} ya se encuentra cancelada.")
        self.estado = "CANCELADA"
        logger.info(f"Reserva {self.id} CANCELADA correctamente.")

    def describir(self) -> str:
        return (f"Reserva [{self.id}] | Cliente: {self.cliente.nombre} | "
                f"Servicio: {self.servicio.nombre} | Estado: {self.estado} | Total: ${self.costo_total}")