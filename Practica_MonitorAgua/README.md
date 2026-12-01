# Monitoreo de calidad del agua

Práctica de programación orientada a objetos. El menú registra un cuerpo de agua por sesión y permite capturar pH, temperatura, oxígeno disuelto y turbidez. La evaluación usa la última medición registrada y los rangos didácticos del enunciado. Los registros se conservan en memoria hasta salir.

## Ejecución

Desde la raíz del repositorio, en Windows (cmd):

```bat
cd Practica_MonitorAgua
python -m venv venv
venv\Scripts\activate
python --version
python main.py
```

En Linux o macOS:

```sh
cd Practica_MonitorAgua
python3 -m venv venv
source venv/bin/activate
python --version
python main.py
```

## Módulos

| Archivo | Responsabilidad |
|---|---|
| main.py | Menú, captura de datos y consulta de resultados. |
| medicion.py | MedicionAgua valida cada registro y controla los cambios del pH y del oxígeno con getters y setters. |
| cuerpo_agua.py | CuerpoAgua conserva las mediciones. Laguna reutiliza el constructor con super(), hereda el registro y sobrescribe la presentación y la evaluación. |
| evaluadores.py | EvaluadorFisico analiza temperatura y turbidez. EvaluadorQuimico analiza pH y oxígeno. SistemaEvaluacion hereda ambos y reúne los resultados. |
| excepciones.py | Define errores de medición, de rango y de registro. |
| manejador_errores.py | Identifica la excepción y muestra un mensaje en consola. |
| pruebas.py | Reproduce los seis casos obligatorios con datos y comprobaciones automáticas. |

El prefijo simple de `_ubicacion` indica uso interno y permite que Laguna consulte el atributo heredado. Python transforma el nombre de `__tipo` al definir la clase, mientras su método público permite consultar la información.

La opción 6 muestra el orden SistemaEvaluacion → EvaluadorFisico → EvaluadorQuimico → object. Ambos padres definen origen(). Al ejecutar super().origen() desde la hija, Python encuentra primero la implementación de EvaluadorFisico.

## Pruebas

Con el entorno activo, ejecuta `python pruebas.py` o un caso individual, por ejemplo `python pruebas.py 2`. Los casos comprueban el registro de Laguna Azul, el rechazo de cuatro valores inválidos, la modificación de atributos privados, la herencia simple, el MRO y la continuidad del menú tras una consulta vacía. La aplicación y las pruebas usan únicamente la biblioteca estándar.
