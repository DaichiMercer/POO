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
<img width="921" height="724" alt="image" src="https://github.com/user-attachments/assets/7505437c-f187-4956-a210-a1f27fa47fdb" />
<img width="921" height="828" alt="image" src="https://github.com/user-attachments/assets/2f7aa72b-a6fb-41bd-91e2-5ebecf0cc44e" />
<img width="921" height="402" alt="image" src="https://github.com/user-attachments/assets/fc8ec6b1-f217-4a28-9b54-fd226d5bb25f" />
Prueba 2
<img width="921" height="129" alt="image" src="https://github.com/user-attachments/assets/fd02fff6-c7d0-4f3a-a2cd-4c2a437ea8e8" />
Prueba 3
<img width="921" height="126" alt="image" src="https://github.com/user-attachments/assets/e1587a79-aaf9-4f97-bfb9-4ec1e4c2c149" />

Prueba 4
<img width="921" height="188" alt="image" src="https://github.com/user-attachments/assets/4df930e7-ca84-46c9-a5b5-d41bf8baf5b1" />
 
Prueba 5
<img width="921" height="182" alt="image" src="https://github.com/user-attachments/assets/489a7fc6-2963-4000-872b-9bd0df28c6b4" />
 
Pruba 6
<img width="921" height="491" alt="image" src="https://github.com/user-attachments/assets/567df53e-f50e-4c18-bc01-543ecdbf642e" />






