import sys
from pathlib import Path

try:
    from PyQt6.QtWidgets import QApplication
except ImportError:
    from PySide6.QtWidgets import QApplication

from modelo import BancoAlimentos
from vista import VistaBancoAlimentos
from controlador import ControladorBancoAlimentos

CARPETA = Path(__file__).resolve().parent


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")

    for nombre_qss in ("estilos.qss", "estilo.qss"):
        ruta_qss = CARPETA / nombre_qss
        if ruta_qss.exists():
            contenido = ruta_qss.read_text(encoding="utf-8").strip()
            if contenido:
                app.setStyleSheet(contenido)
            break

    modelo = BancoAlimentos()
    vista = VistaBancoAlimentos()
    controlador = ControladorBancoAlimentos(modelo, vista)

    vista.show()
    sys.exit(app.exec())