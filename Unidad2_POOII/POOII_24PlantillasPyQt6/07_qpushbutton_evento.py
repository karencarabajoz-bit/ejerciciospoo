# Ejemplo 07 · QPushButton y evento   (diapositiva 11)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QHBoxLayout, QMainWindow, QWidget, QLabel,
                             QLineEdit, QPushButton, QVBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("Botón y evento")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree txt_nombre (QLineEdit), btn_saludar (QPushButton "Saludar") y lbl_resultado (QLabel vacío)
# 2. Agréguelos a la columna
# 3. Escriba la función saludar(): lee txt_nombre y cambia lbl_resultado
# 4. Conecte: btn_saludar.clicked.connect(saludar)   <- ¡sin paréntesis!




# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
