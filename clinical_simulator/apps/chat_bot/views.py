from django.shortcuts import render
import json
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_protect
from simulador_clinico_estocastico.sim_manager import SimulationManager
# Create your views here.
import traceback

# Instancia global única del manager
sim_manager = SimulationManager()

def chat_view(request):
    """
    Vista principal que carga la interfaz del simulador por primera vez.
    """
    # Si quieres enviar datos iniciales del paciente al renderizar el HTML:
    paciente_inicial = sim_manager.inicializar_caso_estatico()
    
    context = {
        "active_case": {
            "patient_name": paciente_inicial.nombre,
            "title": "Caso de Urgencia Neurológica",
            "complaint": "Paciente traído por familiares tras presentar asimetría facial, debilidad en hemicuerpo derecho y dificultad severa para articular palabras de inicio súbito.",
            "history": f"Edad: {paciente_inicial.edad} años. Antecedentes de hipertensión arterial y sedentarismo.",
            "vitals": {
                "heart_rate": "88",
                "blood_pressure": "140/90",
                "spo2": "95"
            }
        }
    }
    return render(request, 'chat_view.html', context)


@csrf_protect
def send_message(request):
    if request.method == 'POST' and request.headers.get('x-requested-with') == 'XMLHttpRequest':
        try:
            data = json.loads(request.body)
            history = data.get('history', [])
            
            # --- DEBUG: Imprime en consola para ver qué está llegando del JS ---
            print("DEBUG HISTORY RECEIVED:", history)
            
            if not history:
                return JsonResponse({'error': 'Historial vacío'}, status=400)
            
            ultimo_mensaje = history[-1]
            entrada_profesional = ultimo_mensaje.get('text', '').strip()
            
            # Ejecución del manager global
            resultado_simulacion = sim_manager.procesar_turno_stateless(
                chat_history=history,
                entrada_profesional=entrada_profesional
            )
            
            return JsonResponse({
                'status': 'success',
                'reply': resultado_simulacion['reply'],
                'intencion': resultado_simulacion['intencion'],
                'vitals': resultado_simulacion['vitals']
            })
            
        except Exception as e:
            # Esto imprimirá el rastro exacto del error (la línea exacta de Python que falló)
            print("="*50)
            print("ERROR INTERNO EN SEND_MESSAGE:")
            traceback.print_exc()
            print("="*50)
            return JsonResponse({'error': str(e)}, status=500)
            
    return JsonResponse({'error': 'Petición no permitida'}, status=400)