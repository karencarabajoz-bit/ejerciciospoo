# Ejemplo 04 · QHBoxLayout: en fila   (diapositiva 8)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel, QHBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QHBoxLayout")
contenedor = QWidget()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree la fila: QHBoxLayout() (debe llamarse fila)
# 2. Agregue 3 QLabel: Izquierda, Centro, Derecha





# ================================================

contenedor.setLayout(fila)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
