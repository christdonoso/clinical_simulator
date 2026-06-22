# En tu app de Django o directorio src, ej: src/managers/simulation_manager.py
import os
import random
from simulador_clinico_estocastico.src.models.patient import Paciente, Enfermedad
from simulador_clinico_estocastico.src.models.llm.llm_engine import ClinicaEngine

class SimulationManager:
    def __init__(self):
        # Instanciamos el motor una sola vez si se desea, o por petición
        self.engine = ClinicaEngine(os.getenv("GEMINI_API_KEY"))

    def inicializar_caso_estatico(self):
        """
        Crea la instancia inicial del paciente con su patología fija (ACV Isquémico)
        para cuando la vista necesita mostrar datos por primera vez.
        """
        config_tunel_carpiano = {
            "brazo_der.art_distal": {
                "dolor": (5.0, 7.5),
                "hormigueo": (6.0, 9.0),
                "limitacion_movimiento": (4.0, 6.0)
            }
        }
        paciente = Paciente("Juan Doe", 68)
        enfermedad = Enfermedad('ACV Isquémico', config_tunel_carpiano)
        paciente.enfermar(enfermedad)
        return paciente

    def procesar_turno_stateless(self, chat_history, entrada_profesional):
        """
        Recibe el historial del front y la última entrada del estudiante,
        reconstruye el contexto sobre la marcha, procesa con el LLM y calcula constantes vitales.
        """
        # 1. Reconstruimos al paciente de forma síncrona/lineal (stateless)
        paciente = self.inicializar_caso_estatico()
        
        # Opcional: Si el front te enviara rasgos específicos o semillas de aleatoriedad,
        # podrías sobreescribir paciente.personalidad aquí para mantener consistencia absoluta.

        # 2. Tu ClinicaEngine internamente puede requerir interactuar con el paciente.
        # Ejecutamos la lógica de dos pasos (Clasificación + Interacción)
        resultado = self.engine.procesar_turno(paciente, entrada_profesional)
        
        # 3. Simulamos cambios dinámicos en las constantes vitales según la interacción
        # Aquí puedes vincularlo a las intenciones clínicas o anatomía del paciente.
        vitals = self._calcular_constantes_vitales(paciente, chat_history, resultado)

        return {
            "reply": resultado.get('respuesta'),
            "intencion": resultado.get('intencion', {}).get('intencion', 'Desconocida'),
            "confianza": resultado.get('intencion', {}).get('confianza', 0.0),
            "vitals": vitals
        }

    def _calcular_constantes_vitales(self, paciente, history, resultado):
        """
        Lógica interna para simular o alterar los signos vitales 
        basados en el estado del paciente o la evolución del caso.
        """
        # Por ahora generamos valores clínicos realistas y reactivos a la conversación
        num_mensajes = len(history)
        
        # Si el chat avanza y el paciente tiene ansiedad alta, la frecuencia cardíaca sube un poco
        ansiedad_factor = int(paciente.personalidad.get('ansiedad', 5) * 2)
        base_hr = 80 + ansiedad_factor + (num_mensajes if num_mensajes < 15 else 15)
        
        # Fluctuación aleatoria sutil para dar realismo al latido del corazón en el front
        heart_rate = base_hr + random.randint(-2, 2)
        
        # Simulación de saturación (SpO2) y Presión Arterial para el ACV
        spo2 = max(90, 96 - (num_mensajes // 4)) 
        bp_systolic = 140 + random.randint(-5, 5)
        bp_diastolic = 90 + random.randint(-3, 3)

        return {
            "heart_rate": str(heart_rate),
            "blood_pressure": f"{bp_systolic}/{bp_diastolic}",
            "spo2": str(spo2)
        }