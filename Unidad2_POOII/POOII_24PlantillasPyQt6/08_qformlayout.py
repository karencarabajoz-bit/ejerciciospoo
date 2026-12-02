# Ejemplo 08 · QFormLayout: formulario   (diapositiva 12)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLineEdit,
                             QFormLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QFormLayout")
contenedor = QWidget()
formulario = QFormLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree txt_cedula y txt_nombre (QLineEdit)
# 2. Agregue cada uno con formulario.addRow("Cédula:", txt_cedula) ...





# ================================================

contenedor.setLayout(formulario)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
