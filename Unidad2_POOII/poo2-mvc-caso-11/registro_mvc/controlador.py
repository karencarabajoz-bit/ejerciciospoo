from modelo import Estudiante


class ControladorRegistro:
    """Conecta los botones de la vista con el modelo. Aquí no hay diseño ni reglas."""

    def __init__(self, vista, registro):
        self.vista = vista
        self.registro = registro

     
        self.vista.btn_guardar.clicked.connect(self.guardar)
        self.vista.btn_limpiar.clicked.connect(self.vista.limpiar)
        self.vista.btn_eliminar.clicked.connect(self.eliminar)

        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(f"Listo · Total: {len(self.registro.estudiantes)} registros")

    def guardar(self):
        
        estudiante = Estudiante(**self.vista.datos_formulario())

        errores = estudiante.validar()
        self.vista.marcar_errores([campo for campo, _ in errores])
        if errores:
            self.vista.mostrar_estado(errores[0][1], es_error=True)
            return

        try:
            self.registro.agregar(estudiante)
        except ValueError as error:
            self.vista.mostrar_aviso("Cédula repetida", str(error))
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
        if not self.vista.confirmar(f"¿Eliminar a {e.nombre_completo}?"):
            return  

        self.registro.eliminar(indice)  
        self.vista.mostrar_estudiantes(self.registro.estudiantes)
        self.vista.mostrar_estado(
            f"Eliminado: {e.nombre_completo} · Total: {len(self.registro.estudiantes)} registros"
        )