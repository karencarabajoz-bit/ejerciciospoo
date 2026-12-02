# Ejemplo 03 · Contenedor + QVBoxLayout   (diapositiva 7)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel, QVBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QVBoxLayout")

# ================= ESCRIBA AQUÍ ==================
# 1. Cree el contenedor: QWidget()
# 2. Cree la columna: QVBoxLayout()
# 3. Agregue 3 QLabel con addWidget
# 4. contenedor.setLayout(columna)
# 5. ventana.setCentralWidget(contenedor)





# ================================================

ventana.show()
sys.exit(app.exec())
