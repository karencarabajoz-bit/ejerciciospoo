import csv
from dataclasses import dataclass
from pathlib import Path

ESTADOS_CIVILES = [
    "Soltero/a",
    "Casado/a",
    "Divorciado/a",
    "Viudo/a",
    "Unión libre",
]


@dataclass
class Estudiante:
    nombres: str
    apellidos: str
    cedula: str
    celular: str
    direccion: str
    estado_civil: str
    genero: str
    acepta_terminos: bool = False

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombres.strip()} {self.apellidos.strip()}".strip()

    def validar(self) -> list[tuple[str, str]]:
        errores: list[tuple[str, str]] = []

        if not self.nombres.strip():
            errores.append(("nombre", "Ingrese los nombres del estudiante."))
        if not self.apellidos.strip():
            errores.append(("apellido", "Ingrese los apellidos del estudiante."))

        cedula_limpia = self.cedula.strip()
        if not cedula_limpia.isdigit() or len(cedula_limpia) != 10:
            errores.append(("cedula", "La cédula debe tener 10 dígitos numéricos."))

        celular_limpio = self.celular.strip()
        if not celular_limpio.isdigit() or len(celular_limpio) < 7:
            errores.append(("celular", "Ingrese un número de celular válido."))

        if not self.direccion.strip():
            errores.append(("direccion", "Ingrese la dirección del estudiante."))

        if not self.estado_civil.strip() or self.estado_civil.strip().startswith("Seleccione"):
            errores.append(("estado_civil", "Seleccione un estado civil."))

        if not self.genero.strip():
            errores.append(("genero", "Seleccione el género del estudiante."))

        if not self.acepta_terminos:
            errores.append(("terminos", "Debe aceptar los términos y condiciones."))

        return errores

    def a_fila_csv(self) -> list[str]:
        return [
            self.nombres.strip(),
            self.apellidos.strip(),
            self.cedula.strip(),
            self.celular.strip(),
            self.direccion.strip(),
            self.estado_civil.strip(),
            self.genero.strip(),
        ]

    def como_lista(self) -> list[str]:
        return self.a_fila_csv()

    @classmethod
    def desde_fila_csv(cls, fila: list[str]) -> "Estudiante":
        return cls(
            nombres=fila[0] if len(fila) > 0 else "",
            apellidos=fila[1] if len(fila) > 1 else "",
            cedula=fila[2] if len(fila) > 2 else "",
            celular=fila[3] if len(fila) > 3 else "",
            direccion=fila[4] if len(fila) > 4 else "",
            estado_civil=fila[5] if len(fila) > 5 else "",
            genero=fila[6] if len(fila) > 6 else "",
            acepta_terminos=True,
        )


class RegistroEstudiantes:
    CABECERAS = [
        "Nombres",
        "Apellidos",
        "Cedula",
        "Celular",
        "Direccion",
        "Estado Civil",
        "Genero",
    ]

    def __init__(self, archivo_datos: Path):
        self.archivo_datos = Path(archivo_datos)
        self.estudiantes: list[Estudiante] = []
        self.cargar()

    def cargar(self) -> None:
        self.estudiantes.clear()
        if not self.archivo_datos.exists():
            return

        with self.archivo_datos.open("r", newline="", encoding="utf-8") as archivo:
            lector = csv.reader(archivo)
            filas = list(lector)
            if not filas:
                return

            inicio = 1 if filas[0] == self.CABECERAS else 0
            for fila in filas[inicio:]:
                if any(campo.strip() for campo in fila):
                    self.estudiantes.append(Estudiante.desde_fila_csv(fila))

    def guardar_en_disco(self) -> None:
        self.archivo_datos.parent.mkdir(parents=True, exist_ok=True)
        with self.archivo_datos.open("w", newline="", encoding="utf-8") as archivo:
            escritor = csv.writer(archivo)
            escritor.writerow(self.CABECERAS)
            for est in self.estudiantes:
                escritor.writerow(est.a_fila_csv())

    def agregar(self, estudiante: Estudiante) -> None:
        cedula_nueva = estudiante.cedula.strip()
        for existente in self.estudiantes:
            if existente.cedula.strip() == cedula_nueva:
                raise ValueError(f"Ya existe un estudiante con la cédula {cedula_nueva}.")

        self.estudiantes.append(estudiante)
        self.guardar_en_disco()

    def eliminar(self, indice: int) -> Estudiante:
        eliminado = self.estudiantes.pop(indice)
        self.guardar_en_disco()
        return eliminado