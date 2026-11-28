class ErrorSistemaFJ(Exception):
    """Excepción base para todos los errores de Software FJ."""
    pass

class DatosInvalidosError(ErrorSistemaFJ):
    """Se lanza cuando los datos ingresados no cumplen las validaciones."""
    pass

class ServicioNoDisponibleError(ErrorSistemaFJ):
    """Se lanza cuando se intenta reservar un servicio inactivo o sin cupo."""
    pass

class ReservaInvalidaError(ErrorSistemaFJ):
    """Se lanza cuando ocurre un problema al crear, confirmar o cancelar una reserva."""
    pass

class CalculoInconsistenteError(ErrorSistemaFJ):
    """Se lanza si el cálculo de costos produce un valor ilógico o negativo."""
    pass