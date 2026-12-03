# POO II - Caso 11: Sistema de Registro (MVC)

Aplicación de escritorio en Python (PyQt6 / PySide6) con arquitectura Modelo-Vista-Controlador (MVC) para registrar, validar y gestionar estudiantes con persistencia en `estudiantes.csv`.

## Estructura del proyecto
- `registro_mvc/modelo.py`: clase `Estudiante` (validación y serialización) y `RegistroEstudiantes` (lectura/escritura CSV).
- `registro_mvc/vista.py`: carga de `ventana_registro.ui`, validadores, tabla y alertas.
- `registro_mvc/controlador.py`: conexión de eventos (`Guardar`, `Limpiar`, `Eliminar`) y coordinación entre modelo y vista.
- `registro_mvc/main.py`: punto de entrada, carga de estilos (`estilos.qss`) y ejecución de la aplicación.

## Ejecución
```bash
python registro_mvc/main.py