from pathlib import Path

CARPETA = Path(__file__).resolve().parent
ARCHIVO_ALIMENTOS = CARPETA / "alimentos.txt"
ARCHIVO_ENTREGAS = CARPETA / "entregas.txt"


class Alimento:
    def __init__(self, codigo, nombre, peso_unidad, stock):
        self.codigo = codigo
        self.nombre = nombre
        self.peso_unidad = peso_unidad
        self.stock = stock

    def como_lista(self):
        # Texto de cada columna de la tabla de alimentos
        return [str(self.codigo), self.nombre, f"{self.peso_unidad:.2f}", str(self.stock)]


class Entrega:
    def __init__(self, numero, codigo_alimento, familia, cantidad, kg_entregados, fecha="N/A", estado="ACTIVA"):
        self.numero = numero
        self.codigo_alimento = codigo_alimento
        self.familia = familia
        self.cantidad = cantidad
        self.kg_entregados = kg_entregados
        self.fecha = fecha
        self.estado = estado

    def como_lista(self):
        return [str(self.numero), str(self.codigo_alimento), self.familia,
                str(self.cantidad), f"{self.kg_entregados:.2f}", self.fecha, self.estado]


class BancoAlimentos:
    def __init__(self):
        self.alimentos = []
        self.entregas = []
        self.cargar()

    def cargar(self):
        self.alimentos = []
        try:
            with open(ARCHIVO_ALIMENTOS, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if linea != "":
                        c, n, p, s = linea.split(",")
                        self.alimentos.append(Alimento(int(c), n, float(p), int(s)))
        except FileNotFoundError:
            self.alimentos = [
                Alimento(1, "Arroz (funda)", 2.00, 50),
                Alimento(2, "Atún (lata)", 0.18, 80),
                Alimento(3, "Aceite (litro)", 0.92, 30),
            ]

        self.entregas = []
        try:
            with open(ARCHIVO_ENTREGAS, "r", encoding="utf-8") as f:
                for linea in f:
                    linea = linea.strip()
                    if linea != "":
                        num, cod, fam, cant, kg, fecha, est = linea.split(",")
                        self.entregas.append(
                            Entrega(int(num), int(cod), fam, int(cant), float(kg), fecha, est)
                        )
        except FileNotFoundError:
            pass

    def guardar(self):
        with open(ARCHIVO_ALIMENTOS, "w", encoding="utf-8") as f:
            for a in self.alimentos:
                f.write(f"{a.codigo},{a.nombre},{a.peso_unidad},{a.stock}\n")

        with open(ARCHIVO_ENTREGAS, "w", encoding="utf-8") as f:
            for e in self.entregas:
                f.write(
                    f"{e.numero},{e.codigo_alimento},{e.familia},"
                    f"{e.cantidad},{e.kg_entregados},{e.fecha},{e.estado}\n"
                )

    def buscar_por_codigo(self, codigo):
        for a in self.alimentos:
            if a.codigo == codigo:
                return a
        return None

    def buscar(self, texto):
        texto = texto.strip().lower()
        resultados = []
        for a in self.alimentos:
            if texto in a.nombre.lower():
                resultados.append(a)
        return resultados

    def registrar(self, nombre, peso_unidad, stock):
        nombre = nombre.strip()
        if nombre == "":
            return None, "el nombre es obligatorio"
        if "," in nombre:
            return None, "el nombre no puede tener comas"
        if peso_unidad <= 0:
            return None, "el peso por unidad debe ser mayor que 0"
        if stock <= 0:
            return None, "el stock debe ser mayor que 0"

        codigo = len(self.alimentos) + 1
        self.alimentos.append(Alimento(codigo, nombre, peso_unidad, stock))
        self.guardar()
        return codigo, None

    def entregar(self, codigo, cantidad, familia, fecha):
        alimento = self.buscar_por_codigo(codigo)
        if alimento is None:
            return None, None, "no existe ese código"

        familia = familia.strip()
        if familia == "":
            return None, None, "el apellido de la familia es obligatorio"
        if "," in familia:
            return None, None, "el apellido no puede tener comas"
        if cantidad <= 0:
            return None, None, "la cantidad debe ser mayor que 0"
        if cantidad > 5:
            return None, None, "máximo 5 unidades por entrega"
        if cantidad > alimento.stock:
            return None, None, f"solo hay {alimento.stock} unidades"

        fecha = fecha.strip()
        if fecha == "":
            fecha = "N/A"
        if "," in fecha:
            return None, None, "la fecha no puede tener comas"

        kg = round(cantidad * alimento.peso_unidad, 2)
        alimento.stock -= cantidad

        numero = len(self.entregas) + 1
        entrega = Entrega(numero, codigo, familia, cantidad, kg, fecha, "ACTIVA")
        self.entregas.append(entrega)
        self.guardar()
        return entrega, alimento.stock, None

    def anular(self, numero):
        entrega = None
        for e in self.entregas:
            if e.numero == numero:
                entrega = e

        if entrega is None:
            return None, "no existe esa entrega"
        if entrega.estado != "ACTIVA":
            return None, "la entrega ya está anulada"

        entrega.estado = "ANULADA"
        alimento = self.buscar_por_codigo(entrega.codigo_alimento)
        if alimento is not None:
            alimento.stock += entrega.cantidad
        self.guardar()
        return entrega, None

    def reporte(self):
        activas = 0
        anuladas = 0
        total_kg = 0
        for e in self.entregas:
            if e.estado == "ACTIVA":
                activas += 1
                total_kg += e.kg_entregados
            else:
                anuladas += 1

        unidades = 0
        bajos = []
        for a in self.alimentos:
            unidades += a.stock
            if a.stock < 5:
                bajos.append(a)

        return {
            "alimentos": len(self.alimentos),
            "unidades": unidades,
            "activas": activas,
            "anuladas": anuladas,
            "total_kg": round(total_kg, 2),
            "bajos": bajos,
        }
