from pathlib import Path

try:
    from PyQt6.uic import loadUi
    from PyQt6.QtGui import QRegularExpressionValidator, QPixmap
    from PyQt6.QtCore import QRegularExpression
    from PyQt6.QtWidgets import (
        QMainWindow,
        QTableWidgetItem,
        QMessageBox,
        QAbstractItemView,
        QHeaderView,
    )
    USA_PYQT6 = True
except ImportError:
    from PySide6.QtUiTools import QUiLoader
    from PySide6.QtGui import QRegularExpressionValidator, QPixmap
    from PySide6.QtCore import QRegularExpression, QFile
    from PySide6.QtWidgets import (
        QMainWindow,
        QTableWidgetItem,
        QMessageBox,
        QAbstractItemView,
        QHeaderView,
    )
    USA_PYQT6 = False

from modelo import ESTADOS_CIVILES

CARPETA = Path(__file__).resolve().parent


class VentanaRegistro(QMainWindow):
    def __init__(self):
        super().__init__()
        ui_path = str(CARPETA / "ventana_registro.ui")
        if USA_PYQT6:
            loadUi(ui_path, self)
        else:
            loader = QUiLoader()
            archivo = QFile(ui_path)
            archivo.open(QFile.OpenModeFlag.ReadOnly)
            self._ui = loader.load(archivo)
            archivo.close()
            self.setWindowTitle(self._ui.windowTitle())
            self.resize(self._ui.size())
            self.setCentralWidget(self._ui.centralWidget())
            if self._ui.statusBar() is not None:
                self.setStatusBar(self._ui.statusBar())
            for attr in [
                "label_5", "label", "label_9", "lbl_subtitulo", "lbl_titulo",
                "txt_nombre", "txt_apellido", "txt_cedula", "txt_celular",
                "txt_direccion", "cmb_estado_civil",
                "rb_masculino", "rb_femenino", "chk_terminos",
                "btn_limpiar", "btn_guardar", "tabla", "btn_eliminar"
            ]:
                if hasattr(self._ui, attr):
                    setattr(self, attr, getattr(self._ui, attr))

        logo_path = CARPETA / "logo.png"
        if logo_path.exists() and hasattr(self, "label_5") and self.label_5 is not None:
            self.label_5.setPixmap(QPixmap(str(logo_path)))

        for rb in (self.rb_masculino, self.rb_femenino):
            rb.setEnabled(True)
            rb.setVisible(True)
            rb.setCheckable(True)
            rb.raise_()
            rb.setStyleSheet("""
                QRadioButton {
                    spacing: 6px;
                }
                QRadioButton::indicator {
                    width: 16px;
                    height: 16px;
                    border-radius: 8px;
                    border: 2px solid #6a1b9a;
                    background-color: #ffffff;
                }
                QRadioButton::indicator:checked {
                    background-color: #6a1b9a;
                    border: 2px solid #4a148c;
                }
            """)

        self.txt_nombre.setPlaceholderText("Ej.: María José")
        self.txt_apellido.setPlaceholderText("Ej.: Pérez Ordóñez")
        self.txt_cedula.setPlaceholderText("10 dígitos")
        self.txt_celular.setPlaceholderText("Ej.: 0991234567")
        self.txt_direccion.setPlaceholderText("Ej.: Av. Huayna Cápac y Calle Larga, Cuenca")

        validador_10 = QRegularExpressionValidator(QRegularExpression(r"\d{0,10}"), self)
        self.txt_cedula.setValidator(validador_10)
        self.txt_celular.setValidator(validador_10)

        self.cmb_estado_civil.clear()
        self.cmb_estado_civil.addItem("Seleccione...")
        self.cmb_estado_civil.addItems(ESTADOS_CIVILES)

        self.btn_eliminar.setEnabled(False)
        self.tabla.verticalHeader().setVisible(False)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.itemSelectionChanged.connect(self._actualizar_boton_eliminar)

        self.cajas = {
            "nombre": self.txt_nombre,
            "apellido": self.txt_apellido,
            "cedula": self.txt_cedula,
            "celular": self.txt_celular,
            "direccion": self.txt_direccion,
            "estado_civil": self.cmb_estado_civil,
            "genero": self.rb_masculino,
            "terminos": self.chk_terminos,
        }

    def _actualizar_boton_eliminar(self):
        self.btn_eliminar.setEnabled(self.fila_seleccionada() >= 0)

    def _leer_direccion(self) -> str:
        if hasattr(self.txt_direccion, "toPlainText"):
            return self.txt_direccion.toPlainText()
        return self.txt_direccion.text()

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
            "nombres": self.txt_nombre.text(),
            "apellidos": self.txt_apellido.text(),
            "cedula": self.txt_cedula.text(),
            "celular": self.txt_celular.text(),
            "direccion": self._leer_direccion(),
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
                self.tabla.setItem(fila, col, QTableWidgetItem(str(valor)))
        self.btn_eliminar.setEnabled(False)

    def marcar_errores(self, campos):
        for nombre, caja in self.cajas.items():
            if caja is None:
                continue
            caja.setProperty("error", nombre in campos)
            caja.style().unpolish(caja)
            caja.style().polish(caja)

    def limpiar(self):
        self.txt_nombre.clear()
        self.txt_apellido.clear()
        self.txt_cedula.clear()
        self.txt_celular.clear()
        self.txt_direccion.clear()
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
        if self.statusBar() is not None:
            self.statusBar().showMessage(texto)

    def mostrar_aviso(self, titulo, mensaje):
        QMessageBox.warning(self, titulo, mensaje)

    def confirmar(self, texto):
        respuesta = QMessageBox.question(
            self,
            "Confirmar eliminación",
            texto,
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        return respuesta == QMessageBox.StandardButton.Yes