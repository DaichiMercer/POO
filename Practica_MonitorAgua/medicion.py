from datetime import datetime

from evaluadores import SistemaEvaluacion
from excepciones import ErrorMedicion, ValorFueraDeRango


class MedicionAgua:
    def __init__(self, fecha, ph, temperatura, oxigeno, turbidez):
        try:
            datetime.strptime(fecha, "%d/%m/%Y")
            self.__ph = float(ph)
            self._temperatura = float(temperatura)
            self.__oxigeno = float(oxigeno)
            self.turbidez = float(turbidez)
        except (ValueError, TypeError) as error:
            raise ErrorMedicion("Use fecha día/mes/año y valores numéricos.") from error
        self.fecha = fecha
        self.validar()

    @property
    def temperatura(self):
        return self._temperatura

    def get_ph(self):
        return self.__ph

    def get_oxigeno(self):
        return self.__oxigeno

    def set_ph(self, valor):
        valor = numero(valor)
        if not SistemaEvaluacion().evaluar_ph(valor):
            raise ValorFueraDeRango("pH permitido: 6.5 a 8.5.")
        self.__ph = valor

    def set_oxigeno(self, valor):
        valor = numero(valor)
        if not SistemaEvaluacion().evaluar_oxigeno(valor):
            raise ValorFueraDeRango("Oxígeno mínimo: 5 mg/L.")
        self.__oxigeno = valor

    def validar(self):
        resultados = SistemaEvaluacion().evaluar_calidad(self)
        errores = [nombre for nombre, cumple in resultados.items() if not cumple]
        if errores:
            raise ValorFueraDeRango(", ".join(errores))
        return True

    def mostrar_informacion(self):
        return (f"{self.fecha} | pH {self.__ph:g} | {self.temperatura:g} °C | "
                f"Oxígeno {self.__oxigeno:g} mg/L | Turbidez {self.turbidez:g} NTU")


def numero(valor):
    try:
        return float(valor)
    except (TypeError, ValueError) as error:
        raise ErrorMedicion("Se esperaba un número.") from error
