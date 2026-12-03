import sys
from pathlib import Path

try:
    from PyQt6.QtWidgets import QApplication
except ImportError:
    from PySide6.QtWidgets import QApplication

from modelo import RegistroEstudiantes
from vista import VentanaRegistro
from controlador import ControladorRegistro

CARPETA = Path(__file__).resolve().parent
ARCHIVO_QSS = CARPETA / "estilos.qss"
ARCHIVO_DATOS = CARPETA / "estudiantes.csv"


def main():
    app = QApplication(sys.argv)

    if ARCHIVO_QSS.exists():
        app.setStyleSheet(ARCHIVO_QSS.read_text(encoding="utf-8"))

    registro = RegistroEstudiantes(ARCHIVO_DATOS)
    vista = VentanaRegistro()
    controlador = ControladorRegistro(vista, registro)
    vista._controlador = controlador

    vista.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()