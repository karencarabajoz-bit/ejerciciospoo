# Ejemplo 09 · QTextEdit: varias líneas   (diapositiva 13)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QTextEdit,
                             QPushButton, QLabel, QVBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QTextEdit")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree txt_direccion = QTextEdit() con placeholder y setMaximumHeight(60)
# 2. Cree btn ("Contar caracteres") y lbl (QLabel vacío)
# 3. Función contar(): texto = txt_direccion.toPlainText()  <- no es text()
# 4. Conecte el botón y agregue los 3 a la columna





# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
