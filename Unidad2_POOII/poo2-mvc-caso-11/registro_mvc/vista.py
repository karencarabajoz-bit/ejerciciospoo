from pathlib import Path

from PyQt6.uic import loadUi
from PyQt6.QtGui import QRegularExpressionValidator, QPixmap
from PyQt6.QtCore import QRegularExpression
from PyQt6.QtWidgets import QMainWindow, QTableWidgetItem, QMessageBox, QHeaderView

from modelo import ESTADOS_CIVILES

CARPETA = Path(__file__).resolve().parent


class VentanaRegistro(QMainWindow):
    

    def __init__(self):
        super().__init__()
        
        loadUi(str(CARPETA / "ventana_registro.ui"), self)

        
        if hasattr(self, "logo"):
            self.logo.setPixmap(QPixmap(str(CARPETA / "logo.png")))
        elif hasattr(self, "label_5"):
            self.label_5.setPixmap(QPixmap(str(CARPETA / "logo.png")))

       
        solo_digitos = QRegularExpressionValidator(QRegularExpression(r"\d{0,10}"), self)
        self.txt_cedula.setValidator(solo_digitos)
        self.txt_celular.setValidator(solo_digitos)

    
        self.cmb_estado_civil.addItem("Seleccione...")
        self.cmb_estado_civil.addItems(ESTADOS_CIVILES)

        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.btn_eliminar.setEnabled(False)
        self.tabla.itemSelectionChanged.connect(self._actualizar_boton_eliminar)

        
        self.cajas = {
            "nombre": [self.txt_nombre],
            "apellido": [self.txt_apellido],
            "cedula": [self.txt_cedula],
            "celular": [self.txt_celular],
            "direccion": [self.txt_direccion],
            "estado_civil": [self.cmb_estado_civil],
            "genero": [self.rb_masculino, self.rb_femenino],
            "terminos": [self.chk_terminos],
        }

    def _leer_texto(self, widget):
        return widget.toPlainText() if hasattr(widget, "toPlainText") else widget.text()

    def _limpiar_texto(self, widget):
        widget.clear()

    def _actualizar_boton_eliminar(self):
        self.btn_eliminar.setEnabled(self.fila_seleccionada() >= 0)

    def datos_formulario(self):
        genero = ""
        if self.rb_masculino.isChecked():
            genero = "Masculino"
        elif self.rb_femenino.isChecked():
            genero = "Femenino"

        estado = self.cmb_estado_civil.currentText()
        if estado == "Seleccione...":
            estado = ""

        
        return {
            "nombre": self.txt_nombre.text(),
            "apellido": self.txt_apellido.text(),
            "cedula": self.txt_cedula.text(),
            "celular": self.txt_celular.text(),
            "direccion": self._leer_texto(self.txt_direccion),
            "estado_civil": estado,
            "genero": genero,
            "acepta_terminos": self.chk_terminos.isChecked(),
        }

    def mostrar_estudiantes(self, estudiantes):
        self.tabla.setRowCount(0)  
        for e in estudiantes:
            fila = self.tabla.rowCount()
            self.tabla.insertRow(fila)
            for col, valor in enumerate(e.como_lista()):
                self.tabla.setItem(fila, col, QTableWidgetItem(valor))
        self.btn_eliminar.setEnabled(False)

    def marcar_errores(self, campos):
       
        for nombre, widgets in self.cajas.items():
            for caja in widgets:
                caja.setProperty("error", nombre in campos)
                caja.style().unpolish(caja)  
                caja.style().polish(caja)

    def limpiar(self):
        self._limpiar_texto(self.txt_nombre)
        self._limpiar_texto(self.txt_apellido)
        self._limpiar_texto(self.txt_cedula)
        self._limpiar_texto(self.txt_celular)
        self._limpiar_texto(self.txt_direccion)
        self.cmb_estado_civil.setCurrentIndex(0)

       
        self.rb_masculino.setAutoExclusive(False)
        self.rb_femenino.setAutoExclusive(False)
        self.rb_masculino.setChecked(False)
        self.rb_femenino.setChecked(False)
        self.rb_masculino.setAutoExclusive(True)
        self.rb_femenino.setAutoExclusive(True)

        self.chk_terminos.setChecked(False)
        self.marcar_errores([])

    def fila_seleccionada(self):
        return self.tabla.currentRow()  

    def mostrar_estado(self, texto, es_error=False):
        barra = self.statusBar()
        barra.setProperty("error", es_error)  
        barra.style().unpolish(barra)
        barra.style().polish(barra)
        barra.showMessage(texto)

    def mostrar_aviso(self, titulo, mensaje):
        QMessageBox.warning(self, titulo, mensaje)

    def confirmar(self, texto):
        
        respuesta = QMessageBox.question(
            self, "Confirmar eliminación", texto,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,  
        )
        return respuesta == QMessageBox.StandardButton.Yes