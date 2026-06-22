from simulador_clinico_estocastico.src.models.patient import Paciente, Enfermedad
from simulador_clinico_estocastico.data.enfermedades import config_esguince, config_lumbalgia, config_manguito_rotador, config_tunel_carpiano, config_broca
from simulador_clinico_estocastico.src.models.llm.llm_engine import ClinicaEngine


# 1. CONFIGURACIÓN INICIAL DEL ENTORNO
# Reemplaza con tu llave real o asegúrate de que esté en las variables de entorno
#API_KEY = os.getenv("GEMINI_API_KEY", "TU_API_KEY_AQUI")

# 2. INSTANCIACIÓN DEL MOTOR DE IA
engine = ClinicaEngine()

# 3. CREACIÓN DEL PACIENTE Y CONFIGURACIÓN DEL CASO
# Creamos a Juan y definimos un Esguince de Tobillo de forma lineal
paciente = Paciente("Juan Pérez", 75)


# --- TEST ---
config_acv = {
    "brazo_der.seg_distal": {"paralisis": (0.8, 1.0)},
    "pierna_der.seg_distal": {"debilidad": (0.5, 0.7)},
    "cognitivo": {
        'lenguaje': {
            "comprension": (0.3, 0.5),
            "expresion": (0.1, 0.3)
        }
    }
}

p = Paciente("Juan Doe", 68)
e = Enfermedad('ACV Isquémico', config_acv)
paciente.enfermar(e)

# 4. INICIO DE LA INTERFAZ DE CHAT POR CONSOLA
print("="*70)
print(f"SISTEMA DE SIMULACIÓN CLÍNICA ACTIVO")
print(f"Paciente: {paciente.nombre} | Edad: {paciente.edad}")
print(f"Rasgos: Ansiedad({paciente.personalidad['ansiedad']}) "
      f"Expresividad({paciente.personalidad['expresividad']})")
print("="*70)
print("Escribe tu mensaje para interactuar con el paciente.")
print("Comandos especiales: 'reporte' para ver anatomía, 'salir' para finalizar.")
print("-"*70)

# 5. BUCLE INFINITO DE INTERACCIÓN
while True:
    # Captura de entrada del usuario
    entrada_profesional = input("\nProfesional: ").strip()

    # Salida del sistema
    if entrada_profesional.lower() in ["salir", "exit", "quit"]:
        print("\nCerrando simulación. ¡Buen trabajo, clínico!")
        break

    # Visualización del estado interno (Debug/Aprendizaje)
    if entrada_profesional.lower() == "reporte":
        print("\n" + "="*20 + " ESTADO ANATÓMICO " + "="*20)
        print(paciente.generar_reporte())
        print("="*59)
        continue

    if not entrada_profesional:
        continue

    # PROCESAMIENTO
    print("... El paciente está pensando ...")
    
    # Ejecutamos la lógica de dos pasos (Clasificación + Interacción)
    resultado = engine.procesar_turno(paciente, entrada_profesional)
    
    # Extracción de datos del resultado
    texto_paciente = resultado['respuesta']
    intencion = resultado['intencion']['intencion']
    confianza = resultado['intencion']['confianza']

    # 6. SALIDA DE LA RESPUESTA
    print(f"\n[INFO SISTEMA] Intención detectada: {intencion} ({confianza*100:.1f}%)")
    print(f"\n{texto_paciente}")
    print("-" * 50)