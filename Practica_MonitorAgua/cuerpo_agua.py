from math import isfinite
from evaluadores import SistemaEvaluacion
from excepciones import ErrorRegistro


class CuerpoAgua:
    def __init__(self, nombre, ubicacion, tipo):
        if not all(campo.strip() for campo in (nombre, ubicacion, tipo)):
            raise ErrorRegistro("Complete nombre, ubicación y tipo.")
        self.nombre = nombre
        self._ubicacion = ubicacion
        self.__tipo = tipo
        self._mediciones = []

    def mostrar_informacion(self):
        return f"{self.nombre} | {self._ubicacion} | {self.__tipo}"

    def agregar_medicion(self, medicion):
        medicion.validar()
        self._mediciones.append(medicion)

    def consultar_mediciones(self):
        if not self._mediciones:
            raise ErrorRegistro("Todavía no hay mediciones registradas.")
        return tuple(self._mediciones)

    def evaluar_estado(self):
        ultima = self.consultar_mediciones()[-1]
        resultados = SistemaEvaluacion().evaluar_calidad(ultima)
        return f"Última medición ({ultima.fecha}): " + ", ".join(
            f"{nombre}: {'cumple' if cumple else 'fuera de rango'}"
            for nombre, cumple in resultados.items()
        )


class Laguna(CuerpoAgua):
    def __init__(self, nombre, ubicacion, profundidad, numero_puntos_muestreo):
        super().__init__(nombre, ubicacion, "Laguna")
        if not isfinite(profundidad) or profundidad <= 0 or numero_puntos_muestreo < 1:
            raise ErrorRegistro("La profundidad y los puntos deben ser positivos.")
        self.profundidad = profundidad
        self.numero_puntos_muestreo = numero_puntos_muestreo

    def mostrar_informacion(self):
        return (f"{super().mostrar_informacion()} | Profundidad {self.profundidad:g} m | "
                f"Puntos de muestreo: {self.numero_puntos_muestreo}")

    def evaluar_estado(self):
        return f"Laguna {self.nombre} en {self._ubicacion}. {super().evaluar_estado()}"
