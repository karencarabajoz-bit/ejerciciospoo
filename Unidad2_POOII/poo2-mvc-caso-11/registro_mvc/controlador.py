from modelo import Estudiante


def _obtener_boton(vista, nombre):
    if hasattr(vista, nombre) and getattr(vista, nombre) is not None:
        return getattr(vista, nombre)
    if hasattr(vista, "_ui") and vista._ui is not None:
        encontrado = vista._ui.findChild(object, nombre)
        if encontrado is not None:
            return encontrado
    return vista.findChild(object, nombre)


class ControladorRegistro:
    def __init__(self, vista, registro):
        self.vista = vista
        self.registro = registro

        btn_guardar = _obtener_boton(self.vista, "btn_guardar")
        btn_limpiar = _obtener_boton(self.vista, "btn_limpiar")
        btn_eliminar = _obtener_boton(self.vista, "btn_eliminar")

        if btn_guardar is not None:
            try:
                btn_guardar.clicked.disconnect()
            except Exception:
                pass
            btn_guardar.clicked.connect(self.guardar)

        if btn_limpiar is not None:
            try:
                btn_limpiar.clicked.disconnect()
            except Exception:
                pass
            btn_limpiar.clicked.connect(self.vista.limpiar)

        if btn_eliminar is not None:
            try:
                btn_eliminar.clicked.disconnect()
            except Exception:
                pass
            btn_eliminar.clicked.connect(self.eliminar)

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(f"Listo · Total: {len(self.registro.estudiantes)} registros")

    def guardar(self):
        datos = self.vista.datos_formulario()
        estudiante = Estudiante(**datos)
        errores = estudiante.validar()

        self.vista.marcar_errores([c for c, _ in errores])
        if errores:
            mensaje = errores[0][1]
            self.vista.mostrar_estado(mensaje, es_error=True)
            self.vista.mostrar_aviso("Revisa los campos", mensaje)
            return

        try:
            self.registro.agregar(estudiante)
            self.registro.guardar_en_disco()
        except ValueError as error:
            self.vista.mostrar_aviso("Cédula repetida", str(error))
            return
        except Exception as error:
            self.vista.mostrar_aviso("Error al guardar", str(error))
            return

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.limpiar()
        self.vista.mostrar_estado(
            f"Guardado: {estudiante.nombre_completo} · Total: {len(self.registro.estudiantes)} registros"
        )

    def eliminar(self):
        indice = self.vista.fila_seleccionada()
        if indice < 0:
            return

        e = self.registro.estudiantes[indice]
        texto = f"¿Eliminar a {e.nombre_completo}?"
        if not self.vista.confirmar(texto):
            return

        self.registro.eliminar(indice)
        self.registro.guardar_en_disco()
        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(
            f"Eliminado: {e.nombre_completo} · Total: {len(self.registro.estudiantes)} registros"
        )