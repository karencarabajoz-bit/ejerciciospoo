# Ejemplo 06 · QLineEdit: caja de texto   (diapositiva 10)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QLineEdit, QVBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QLineEdit")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree txt_nombre = QLineEdit()
# 2. Texto de ayuda: setPlaceholderText("Ingrese el nombre")
# 3. Agregue a la columna un QLabel "Nombre:" y luego txt_nombre





# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
