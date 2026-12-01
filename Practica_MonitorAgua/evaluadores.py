from math import isfinite


class EvaluadorFisico:
    def origen(self):
        return "EvaluadorFisico"

    def evaluar_temperatura(self, valor):
        return 0 <= valor <= 35

    def evaluar_turbidez(self, valor):
        return 0 <= valor <= 10


class EvaluadorQuimico:
    def origen(self):
        return "EvaluadorQuimico"

    def evaluar_ph(self, valor):
        return 6.5 <= valor <= 8.5

    def evaluar_oxigeno(self, valor):
        return isfinite(valor) and valor >= 5


class SistemaEvaluacion(EvaluadorFisico, EvaluadorQuimico):
    def origen(self):
        return super().origen()

    def evaluar_calidad(self, medicion):
        return {
            "pH (6.5 a 8.5)": self.evaluar_ph(medicion.get_ph()),
            "Temperatura (0 a 35 °C)": self.evaluar_temperatura(medicion.temperatura),
            "Oxígeno (mínimo 5 mg/L)": self.evaluar_oxigeno(medicion.get_oxigeno()),
            "Turbidez (0 a 10 NTU)": self.evaluar_turbidez(medicion.turbidez),
        }
