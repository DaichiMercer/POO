class ErrorMedicion(Exception):
    """Dato de medición ilegible o incompleto."""


class ValorFueraDeRango(ErrorMedicion):
    """Uno o más parámetros incumplen los criterios didácticos."""


class ErrorRegistro(Exception):
    """La operación requiere otro estado del registro."""
