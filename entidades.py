from abc import ABC, abstractmethod
from excepciones import DatosInvalidosError

class Entidad(ABC):
    """Clase abstracta que representa cualquier entidad general del sistema."""
    def __init__(self, id_entidad: str):
        if not id_entidad or not isinstance(id_entidad, str):
            raise DatosInvalidosError("El ID de la entidad debe ser un texto válido.")
        self.__id = id_entidad

    @property
    def id(self):
        return self.__id

    @abstractmethod
    def describir(self) -> str:
        """Método abstracto que cada entidad debe implementar."""
        pass


class Cliente(Entidad):
    """Representa un cliente con validación estricta y datos encapsulados."""
    def __init__(self, id_cliente: str, nombre: str, correo: str, telefono: str):
        super().__init__(id_cliente)
        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not valor or len(valor.strip()) < 3:
            raise DatosInvalidosError("El nombre del cliente debe tener al menos 3 caracteres.")
        self.__nombre = valor.strip()

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor: str):
        if "@" not in valor or "." not in valor:
            raise DatosInvalidosError(f"El correo '{valor}' no tiene un formato válido.")
        self.__correo = valor.strip()

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, valor: str):
        if not valor.isdigit() or len(valor) < 7:
            raise DatosInvalidosError("El teléfono debe contener solo números y mínimo 7 dígitos.")
        self.__telefono = valor

    def describir(self) -> str:
        return f"Cliente [{self.id}]: {self.nombre} | Correo: {self.correo}"