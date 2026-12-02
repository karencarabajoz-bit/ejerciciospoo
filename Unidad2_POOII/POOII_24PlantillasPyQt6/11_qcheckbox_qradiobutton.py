# Ejemplo 11 · QCheckBox y QRadioButton   (diapositiva 15)
# POO II · Unidad 2 · 2.4 Componentes y layouts de PyQt6 · TEC Azuay
# Escriba SOLO en el espacio marcado. Lo demás ya está listo.

import sys
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QCheckBox,
                             QRadioButton, QPushButton, QLabel,
                             QVBoxLayout, QHBoxLayout)

app = QApplication(sys.argv)
ventana = QMainWindow()
ventana.setWindowTitle("QCheckBox y QRadioButton")
contenedor = QWidget()
columna = QVBoxLayout()

# ================= ESCRIBA AQUÍ ==================
# 1. Cree rb_masculino y rb_femenino (QRadioButton) y póngalos en fila_genero (QHBoxLayout)
# 2. Cree chk_terminos (QCheckBox), btn ("Revisar") y lbl
# 3. Función revisar(): use isChecked() en los radios y en la casilla
# 4. Conecte el botón; columna.addLayout(fila_genero) y agregue chk_terminos, btn y lbl





# ================================================

contenedor.setLayout(columna)
ventana.setCentralWidget(contenedor)
ventana.show()
sys.exit(app.exec())
