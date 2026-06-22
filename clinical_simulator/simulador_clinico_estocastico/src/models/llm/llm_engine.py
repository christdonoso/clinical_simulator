import os
import json
from google import genai
from .prompts import PromptFactory

class ClinicaEngine:
    def __init__(self, api_key):
        # Prioridad a la llave pasada por parámetro, sino busca en el sistema
        self.api_key = api_key or os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key=self.api_key)
        self.model_name = "models/gemma-4-26b-a4b-it"
        self.historial = []

    def _call_llm(self, prompt):
        """Método privado para centralizar llamadas a la API."""
        response = self.client.models.generate_content(
            model=self.model_name,
            contents=prompt
        )
        return response.text.strip()

    def procesar_turno(self, paciente, mensaje_usuario):
        """
        Flujo de trabajo: 
        1. Clasifica la intención.
        2. Genera respuesta basada en esa clasificación.
        """
        # 1. Clasificación
        raw_classification = self._call_llm(PromptFactory.get_classification_prompt(mensaje_usuario))
        try:
            # Limpiamos el texto por si el LLM devuelve markdown ```json ... ```
            clean_json = raw_classification.replace("```json", "").replace("```", "").strip()
            datos_intencion = json.loads(clean_json)
        except Exception:
            datos_intencion = {"intencion": "ANAMNESIS", "confianza": 0.5}

        # 2. Generación de respuesta (pasando la intención detectada)
        historial_str = self._format_historial()
        prompt_interaccion = PromptFactory.get_interaction_prompt(
            paciente, mensaje_usuario, datos_intencion['intencion'], historial_str
        )
        
        respuesta_paciente = self._call_llm(prompt_interaccion)

        # 3. Actualizar memoria interna
        self.historial.append({"rol": "Profesional", "content": mensaje_usuario})
        self.historial.append({"rol": "Paciente", "content": respuesta_paciente})

        return {
            "respuesta": respuesta_paciente,
            "intencion": datos_intencion
        }

    def _format_historial(self):
        return "\n".join([f"{m['rol']}: {m['content']}" for m in self.historial[-6:]]) # Últimos 3 turnos