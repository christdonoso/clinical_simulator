import random

# --- CLASES ANATÓMICAS ---
class SeccionCuerpo:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.estado = {}

    def agregar_sintoma(self, tipo: str, valor: float):
        self.estado[tipo] = round(max(self.estado.get(tipo, 0), valor), 2)

    def _formatear_estado(self):
        if not self.estado:
            return "[Sano]"
        sintomas_str = ", ".join([f"{t}: {v:.2f}" for t, v in self.estado.items()])
        return f"[{sintomas_str}]"

    def serializar(self, nivel=0):
        indent = "  " * nivel
        prefijo = "- " if nivel > 0 else ""
        nombre_formateado = f"{indent}{prefijo}{self.nombre}"
        estado = self._formatear_estado()
        puntos = "." * max(2, (40 - len(nombre_formateado)))
        return f"{nombre_formateado}{puntos} {estado}"

class SeccionAxial(SeccionCuerpo):
    def __init__(self, nombre: str, subzonas: list):
        super().__init__(nombre)
        self.subzonas = {zona: SeccionCuerpo(zona.capitalize()) for zona in subzonas}
    
    def serializar(self, nivel=0):
        res = [super().serializar(nivel)]
        for sub in self.subzonas.values():
            res.append(sub.serializar(nivel + 1))
        return "\n".join(res)

class SeccionApendicular(SeccionCuerpo):
    def __init__(self, nombre: str):
        super().__init__(nombre)
        self.segmentos = {
            "art_proximal": SeccionCuerpo("Articulación Proximal"),
            "seg_proximal": SeccionCuerpo("Segmento Proximal"),
            "art_intermedia": SeccionCuerpo("Articulación Intermedia"),
            "seg_distal": SeccionCuerpo("Segmento Distal"),
            "art_distal": SeccionCuerpo("Articulación Distal"),
            "seg_final": SeccionCuerpo("Segmento Final")
        }
    
    def serializar(self, nivel=0):
        res = [f"{self.nombre}:"]
        for seg in self.segmentos.values():
            res.append(seg.serializar(nivel + 1))
        return "\n".join(res)

## MODULO COGNITIVO 
class ProcesadorCognitivo:
    def __init__(self):
        self.lenguaje = {
            'fluidez': 1.0,
            'repeticion': 1.0,
            "comprension": 1.0,
            "expresion": 1.0,
            "lecto_escritura": 1.0,
        }

    def afectar_funcion(self, funcion: str, valor_final: float):
        """Asigna directamente el valor de funcionalidad (0.0 a 1.0)"""
        if funcion in self.lenguaje:
            # Aquí valor_final es cuánto le queda de capacidad
            self.lenguaje[funcion] = round(valor_final, 2)

    def serializar(self, nivel=0):
        res = ["\n--- ESFERA COGNITIVA ---"]
        for k, v in self.lenguaje.items():
            barra = "█" * int(v * 10) + "░" * (10 - int(v * 10))
            res.append(f"{k.capitalize():.<20} {barra} [{v:.2f}]")
        return "\n".join(res)

# --- LÓGICA DEL PACIENTE ---
class Paciente:
    def __init__(self, nombre: str, edad: int):
        self.nombre = nombre
        self.edad = edad

        self.cognitivo = ProcesadorCognitivo()

        self.personalidad = {
            "expresividad": random.randint(0,10),
            "ansiedad": random.randint(0,10),
            "claridad": random.randint(0,10)
        }
        
        self.cabeza = SeccionCuerpo("Cabeza")
        self.tronco = SeccionAxial("Tronco", ["pecho", "abdomen"])
        self.brazo_der = SeccionApendicular("Extremidad Superior Derecha")
        self.brazo_izq = SeccionApendicular("Extremidad Superior Izquierda")
        self.pierna_der = SeccionApendicular("Extremidad Inferior Derecha")
        self.pierna_izq = SeccionApendicular("Extremidad Inferior Izquierda")

        self.enfermedades = []

    def enfermar(self, enfermedad_obj):
        for ruta, efectos in enfermedad_obj.mapa_sintomas.items():
            self._aplicar_efecto(ruta, efectos)

    def _aplicar_efecto(self, ruta, efectos):
        # Manejo de la esfera cognitiva
        if ruta == "cognitivo":
            for area, funciones in efectos.items():
                if area == "lenguaje":
                    for func, rango in funciones.items():
                        # Calculamos el nivel de salud restante (0.0 a 1.0)
                        nivel_salud = random.uniform(rango[0], rango[1])
                        self.cognitivo.afectar_funcion(func, nivel_salud)
            return

        # Manejo de secciones físicas
        partes = ruta.split('.')
        obj = self
        for p in partes:
            if hasattr(obj, p): 
                obj = getattr(obj, p)
            elif isinstance(obj, (SeccionAxial, SeccionApendicular)):
                dicc = getattr(obj, 'subzonas', getattr(obj, 'segmentos', {}))
                if p in dicc: obj = dicc[p]
        
        if isinstance(obj, SeccionCuerpo):
            for tipo, rango in efectos.items():
                valor = random.uniform(rango[0], rango[1])
                obj.agregar_sintoma(tipo, valor)

    def generar_reporte(self):
        lineas = [f"REPORTE CLÍNICO: {self.nombre} ({self.edad} años)", "="*45]
        # Serializar partes del cuerpo
        for k, v in self.__dict__.items():
            if isinstance(v, (SeccionCuerpo, SeccionAxial, SeccionApendicular)):
                lineas.append(v.serializar())
        # Serializar mente
        lineas.append(self.cognitivo.serializar())
        return "\n".join(lineas)


class Enfermedad:
    def __init__(self, nombre: str, config: dict):
        self.nombre = nombre
        # IMPORTANTE: Guardamos la config original (con los rangos/tuplas)
        self.mapa_sintomas = config

