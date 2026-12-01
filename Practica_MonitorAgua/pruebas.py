"""Ejecutar con python pruebas.py [1..6]."""
from contextlib import redirect_stdout
from io import StringIO
import sys
from unittest.mock import patch

from cuerpo_agua import CuerpoAgua, Laguna
from evaluadores import SistemaEvaluacion, EvaluadorFisico, EvaluadorQuimico
from main import main


def consola(entradas):
    datos = iter(entradas)

    def responder(prompt):
        valor = next(datos)
        print(prompt + valor)
        return valor

    salida = StringIO()
    with patch("builtins.input", responder), redirect_stdout(salida):
        main()
    return salida.getvalue()


def prueba(n):
    from medicion import MedicionAgua
    cuerpo = ["1", "Laguna Azul", "Estado de México", "Laguna", "8", "3"]
    lectura = ["2", "20/11/2026", "7.2", "22", "7", "4"]
    if n == 1:
        salida = consola(cuerpo + lectura + ["3", "4", "5", "7"])
        assert "Profundidad 8 m" in salida and "pH 7.2" in salida
        assert salida.count("cumple") == 4
        print(salida)
    elif n == 2:
        salida = consola(cuerpo + ["2", "20/11/2026", "15", "-5", "3", "-2", "4", "7"])
        error = next(linea for linea in salida.splitlines() if linea.startswith("Fuera de rango"))
        assert all(p in error for p in ("pH", "Temperatura", "Oxígeno", "Turbidez"))
        assert "Todavía no hay mediciones" in salida
        print("Entradas: pH 15, temperatura -5 °C, oxígeno 3 mg/L, turbidez -2 NTU.")
        print(error)
    elif n == 3:
        sitio = Laguna("Laguna Azul", "Estado de México", 8, 3)
        sitio.agregar_medicion(MedicionAgua(*lectura[1:]))
        m = sitio.consultar_mediciones()[0]
        print("Antes:", m.mostrar_informacion())
        m.set_ph(8)
        m.set_oxigeno(6)
        assert (m.get_ph(), m.get_oxigeno()) == (8, 6)
        print("Después:", m.mostrar_informacion())
    elif n == 4:
        sitio = Laguna("Laguna Azul", "Estado de México", 8, 3)
        assert isinstance(sitio, CuerpoAgua)
        sitio.agregar_medicion(MedicionAgua(*lectura[1:]))
        print("Método heredado: agregar_medicion")
        print("Base:", CuerpoAgua.evaluar_estado(sitio))
        print("Laguna:", sitio.evaluar_estado())
        assert sitio.evaluar_estado().startswith("Laguna Laguna Azul")
    elif n == 5:
        orden = SistemaEvaluacion.mro()
        assert orden == [SistemaEvaluacion, EvaluadorFisico, EvaluadorQuimico, object]
        print(" → ".join(c.__name__ for c in orden))
        for clase in orden[:-1]:
            print(clase.__name__, "→ origen():", clase().origen())
        assert SistemaEvaluacion().origen() == "EvaluadorFisico"
    elif n == 6:
        salida = consola(cuerpo + ["4", "3", "7"])
        error = salida.index("Todavía no hay mediciones")
        assert "Laguna Azul" in salida[error:] and "Opción: 7" in salida[error:]
        print(salida[error:])
    print(f"Prueba {n} aprobada.")


if __name__ == "__main__":
    for caso in ([int(sys.argv[1])] if len(sys.argv) > 1 else range(1, 7)):
        prueba(caso)
