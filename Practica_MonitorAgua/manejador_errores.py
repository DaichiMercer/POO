from excepciones import ErrorMedicion, ErrorRegistro, ValorFueraDeRango


def mostrar_error(error):
    if isinstance(error, ValorFueraDeRango):
        etiqueta = "Fuera de rango"
    elif isinstance(error, ErrorRegistro):
        etiqueta = "Error de registro"
    elif isinstance(error, ErrorMedicion):
        etiqueta = "Error de medición"
    else:
        etiqueta = "Entrada inválida"
    print(f"{etiqueta}: {error}")
