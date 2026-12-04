from modelo import Estudiante


class ControladorRegistro:

    def __init__(self, vista, registro):
        self.vista = vista
        self.registro = registro

        self.vista.btn_guardar.clicked.connect(self.guardar)
        self.vista.btn_limpiar.clicked.connect(self.vista.limpiar)
        self.vista.btn_eliminar.clicked.connect(self.eliminar)

        self.refrescar("Listo")

    def refrescar(self, mensaje, es_error=False):
        """Vuelve a dibujar la tabla y actualiza la barra de estado con el total."""
        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(
            f"{mensaje} · Total: {len(self.registro.estudiantes)} registros", es_error
        )

    def guardar(self):
        datos = self.vista.datos_formulario()
        estudiante = Estudiante(**datos)

        # validar() devuelve una lista de (campo, mensaje); vacía = todo correcto
        errores = estudiante.validar()
        self.vista.marcar_errores([campo for campo, _ in errores])
        if errores:
            mensaje = errores[0][1]  # mostramos el primer error
            self.refrescar(mensaje, es_error=True)
            self.vista.mostrar_aviso("Revisa los campos", mensaje)
            return

        # agregar() lanza ValueError si la cédula ya existe, y ya guarda el CSV
        try:
            self.registro.agregar(estudiante)
        except ValueError as error:
            self.refrescar(str(error), es_error=True)
            self.vista.mostrar_aviso("Cédula repetida", str(error))
            return

        self.vista.limpiar()
        self.refrescar(f"Guardado: {estudiante.nombre_completo}")

    def eliminar(self):
        indice = self.vista.fila_seleccionada()
        if indice < 0:
            self.vista.mostrar_aviso("Eliminar", "Seleccione un estudiante de la tabla.")
            return

        estudiante = self.registro.estudiantes[indice]
        if not self.vista.confirmar(f"¿Eliminar a {estudiante.nombre_completo}?"):
            return  # el usuario dijo No

        self.registro.eliminar(indice)  # el modelo borra y guarda el CSV
        self.refrescar(f"Eliminado: {estudiante.nombre_completo}")
