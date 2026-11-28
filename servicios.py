from abc import abstractmethod
from entidades import Entidad
from excepciones import DatosInvalidosError, CalculoInconsistenteError

class Servicio(Entidad):
    """Clase abstracta para los servicios ofrecidos por Software FJ."""
    def __init__(self, id_servicio: str, nombre: str, tarifa_hora: float, disponible: bool = True):
        super().__init__(id_servicio)
        if tarifa_hora <= 0:
            raise DatosInvalidosError("La tarifa por hora debe ser mayor a 0.")
        self.nombre = nombre
        self.tarifa_hora = tarifa_hora
        self.disponible = disponible

    @abstractmethod
    def validar_parametros(self, duracion_horas: float):
        pass

    def calcular_costo(self, duracion_horas: float, impuesto: float = 0.0, descuento: float = 0.0) -> float:
        """
        Método sobrecargado mediante parámetros opcionales.
        Permite calcular costo base, con impuestos, con descuentos o ambos.
        """
        self.validar_parametros(duracion_horas)
        subtotal = self.tarifa_hora * duracion_horas
        total = subtotal + (subtotal * impuesto) - (subtotal * descuento)
        if total < 0:
            raise CalculoInconsistenteError("El costo total calculado no puede ser negativo.")
        return round(total, 2)


class ReservaSala(Servicio):
    def __init__(self, id_servicio: str, nombre: str, tarifa_hora: float, capacidad: int, disponible: bool = True):
        super().__init__(id_servicio, nombre, tarifa_hora, disponible)
        if capacidad <= 0:
            raise DatosInvalidosError("La capacidad de la sala debe ser positiva.")
        self.capacidad = capacidad

    def validar_parametros(self, duracion_horas: float):
        if duracion_horas < 1 or duracion_horas > 12:
            raise DatosInvalidosError("Las salas solo pueden reservarse entre 1 y 12 horas.")

    def describir(self) -> str:
        return f"Sala '{self.nombre}' (Capacidad: {self.capacidad} personas) - ${self.tarifa_hora}/h"


class AlquilerEquipo(Servicio):
    def __init__(self, id_servicio: str, nombre: str, tarifa_hora: float, cantidad_unidades: int, disponible: bool = True):
        super().__init__(id_servicio, nombre, tarifa_hora, disponible)
        if cantidad_unidades <= 0:
            raise DatosInvalidosError("Debe haber al menos 1 unidad del equipo.")
        self.cantidad_unidades = cantidad_unidades

    def validar_parametros(self, duracion_horas: float):
        if duracion_horas <= 0:
            raise DatosInvalidosError("La duración del alquiler debe ser mayor a 0 horas.")

    def describir(self) -> str:
        return f"Equipo '{self.nombre}' ({self.cantidad_unidades} uds) - ${self.tarifa_hora}/h"


class AsesoriaEspecializada(Servicio):
    def __init__(self, id_servicio: str, nombre: str, tarifa_hora: float, especialidad: str, disponible: bool = True):
        super().__init__(id_servicio, nombre, tarifa_hora, disponible)
        if not especialidad:
            raise DatosInvalidosError("La asesoría debe especificar un área de especialidad.")
        self.especialidad = especialidad

    def validar_parametros(self, duracion_horas: float):
        if duracion_horas < 0.5:
            raise DatosInvalidosError("La asesoría mínima es de 0.5 horas (30 minutos).")

    def describir(self) -> str:
        return f"Asesoría en {self.especialidad} ('{self.nombre}') - ${self.tarifa_hora}/h"