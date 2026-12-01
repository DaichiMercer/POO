from cuerpo_agua import CuerpoAgua, Laguna
from evaluadores import SistemaEvaluacion
from excepciones import ErrorRegistro, ErrorMedicion
from manejador_errores import mostrar_error
from medicion import MedicionAgua

MENU = """SISTEMA DE MONITOREO DE CALIDAD DEL AGUA
1. Registrar un cuerpo de agua.
2. Registrar una medición.
3. Consultar información del cuerpo de agua.
4. Consultar todas las mediciones registradas.
5. Evaluar la calidad del agua.
6. Mostrar el orden MRO del sistema de evaluación.
7. Salir."""


def registrar_cuerpo():
    nombre = input("Nombre: ").strip()
    ubicacion = input("Ubicación: ").strip()
    tipo = input("Tipo: ").strip()
    if tipo.casefold() == "laguna":
        profundidad = float(input("Profundidad (m): "))
        puntos = int(input("Número de puntos de muestreo: "))
        return Laguna(nombre, ubicacion, profundidad, puntos)
    return CuerpoAgua(nombre, ubicacion, tipo)


def main():
    cuerpo = None
    while True:
        print(MENU)
        try:
            opcion = input("Opción: ").strip()
            if opcion == "7":
                break
            if opcion == "1":
                if cuerpo is not None:
                    raise ErrorRegistro("Ya existe un cuerpo registrado en esta sesión.")
                cuerpo = registrar_cuerpo()
                print(cuerpo.mostrar_informacion())
            elif opcion == "6":
                print(" → ".join(clase.__name__ for clase in SistemaEvaluacion.mro()))
                print("super().origen() encuentra primero:", SistemaEvaluacion().origen())
            elif opcion not in ("2", "3", "4", "5"):
                raise ErrorRegistro("Elija una opción del 1 al 7.")
            elif cuerpo is None:
                raise ErrorRegistro("Primero registre un cuerpo de agua.")
            elif opcion == "2":
                medicion = MedicionAgua(input("Fecha (dd/mm/aaaa): "), input("pH: "),
                                        input("Temperatura (°C): "), input("Oxígeno (mg/L): "),
                                        input("Turbidez (NTU): "))
                cuerpo.agregar_medicion(medicion)
                print("Medición registrada.", medicion.mostrar_informacion())
            elif opcion == "3":
                print(cuerpo.mostrar_informacion())
            elif opcion == "4":
                for medicion in cuerpo.consultar_mediciones():
                    print(medicion.mostrar_informacion())
            else:
                print(cuerpo.evaluar_estado())
        except (ErrorMedicion, ErrorRegistro, ValueError) as error:
            mostrar_error(error)
        except EOFError:
            break


if __name__ == "__main__":
    main()
