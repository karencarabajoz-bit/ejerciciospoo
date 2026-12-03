from pathlib import Path

try:
    from PyQt6.uic import loadUi
    from PyQt6.QtWidgets import (
        QMainWindow,
        QTableWidgetItem,
        QMessageBox,
        QTableWidget,
        QHeaderView,
    )
    USA_PYQT6 = True
except ImportError:
    from PySide6.QtUiTools import QUiLoader
    from PySide6.QtCore import QFile
    from PySide6.QtWidgets import (
        QMainWindow,
        QTableWidgetItem,
        QMessageBox,
        QTableWidget,
        QHeaderView,
    )
    USA_PYQT6 = False

CARPETA = Path(__file__).resolve().parent


class VistaBancoAlimentos(QMainWindow):
    def __init__(self):
        super().__init__()
        ui_path = str(CARPETA / "ventana_alimentos.ui")
        self._ui = None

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

        self._vincular()
        self._preparar_controles()

    def _get(self, nombre):
        if hasattr(self, nombre):
            return getattr(self, nombre)
        if self._ui is not None and hasattr(self._ui, nombre):
            return getattr(self._ui, nombre)
        return None

    def _vincular(self):
        self.txt_codigo = self._get("txt_codigo")
        self.txt_beneficiario = self._get("txt_beneficiario")
        self.txt_nombre = self._get("txt_nombre")
        self.txt_cant_entrega = self._get("txt_cant_entrega")
        self.cmb_categoria = self._get("cmb_categoria")
        self.txt_cantidad = self._get("txt_cantidad")
        self.txt_vencimiento = self._get("txt_vencimiento")

        self.btn_limpiar = self._get("btn_limpiar")
        self.btn_guardar = self._get("btn_guardar")
        self.btn_entregar = self._get("btn_entregar")

        if self._ui is not None:
            self.tabla = self._ui.findChild(QTableWidget, "tabla")
        else:
            self.tabla = None

        if self.tabla is None:
            self.tabla = self.findChild(QTableWidget, "tabla")
        if self.tabla is None:
            self.tabla = self._get("tabla") or self._get("tabla_alimentos")

    def _configurar_tabla(self):
        if self.tabla is None:
            return
        self.tabla.setColumnCount(4)
        self.tabla.setHorizontalHeaderLabels(["Código", "Alimento", "Peso (kg)", "Stock"])
        self.tabla.horizontalScrollBar().setValue(0)
        self.tabla.setColumnWidth(0, 75)
        self.tabla.setColumnWidth(1, 180)
        self.tabla.setColumnWidth(2, 100)
        header = self.tabla.horizontalHeader()
        header.setMinimumSectionSize(65)
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Interactive)
        header.setStretchLastSection(True)

    def _preparar_controles(self):
        if self.cmb_categoria is not None and self.cmb_categoria.count() == 0:
            self.cmb_categoria.addItems(["Granos", "Enlatados", "Aceites", "Frutas/Verduras", "Otros"])

        self._configurar_tabla()

    def pedir_datos_alimento(self):
        nombre = self.txt_nombre.text().strip() if self.txt_nombre else ""
        stock = self.txt_cantidad.text().strip() if self.txt_cantidad else ""
        peso = "1.0"
        return nombre, peso, stock

    def pedir_datos_entrega(self):
        codigo = self.txt_codigo.text().strip() if self.txt_codigo else ""
        cantidad = self.txt_cant_entrega.text().strip() if self.txt_cant_entrega else ""
        familia = self.txt_beneficiario.text().strip() if self.txt_beneficiario else ""
        fecha = self.txt_vencimiento.text().strip() if self.txt_vencimiento else ""
        return codigo, cantidad, familia, fecha

    def limpiar(self):
        for caja in (
            self.txt_codigo,
            self.txt_beneficiario,
            self.txt_nombre,
            self.txt_cant_entrega,
            self.txt_cantidad,
            self.txt_vencimiento,
        ):
            if caja is not None:
                caja.clear()

    def mostrar_alimentos(self, alimentos):
        if self.tabla is None:
            return
        self._configurar_tabla()
        self.tabla.setRowCount(len(alimentos))
        for fila, a in enumerate(alimentos):
            self.tabla.setItem(fila, 0, QTableWidgetItem(str(a.codigo)))
            self.tabla.setItem(fila, 1, QTableWidgetItem(str(a.nombre)))
            self.tabla.setItem(fila, 2, QTableWidgetItem(f"{float(a.peso_unidad):.2f}"))
            self.tabla.setItem(fila, 3, QTableWidgetItem(str(a.stock)))
        self.tabla.horizontalScrollBar().setValue(0)

    def mostrar_mensaje(self, mensaje):
        QMessageBox.information(self, "Banco de Alimentos", str(mensaje))

    def mostrar_error(self, mensaje):
        QMessageBox.warning(self, "Error", str(mensaje))