# Configuración: ruta_anatomica -> { tipo_sintoma: (rango_min, rango_max) }
config_esguince = {
    "pierna_der.art_distal": {
        "dolor": (7.0, 9.0),
        "inflamacion": (6.5, 8.5),
        "limitacion_movimiento": (8.0, 10.0)
    },
    "pierna_der.seg_distal": {
        "dolor": (3.0, 5.0)  
    }
}

# 1. Lumbalgia Mecánica (Afecta tronco/abdomen - zona posterior, y puede irradiar)
config_lumbalgia = {
    "tronco.abdomen": {  # Asumiendo que el abdomen incluye zona lumbar en tu modelo
        "dolor": (6.0, 8.5),
        "rigidez": (7.0, 9.0)
    },
    "pierna_izq.seg_proximal": {
        "parestesia": (2.0, 4.0) # Dolor referido/irradiado
    }
}

# 2. Túnel Carpiano (Afecta articulación distal del brazo)
config_tunel_carpiano = {
    "brazo_der.art_distal": {
        "dolor": (5.0, 7.5),
        "hormigueo": (6.0, 9.0),
        "limitacion_movimiento": (4.0, 6.0)
    }
}

# 3. Tendinopatía de Manguito Rotador (Articulación proximal del brazo)
config_manguito_rotador = {
    "brazo_izq.art_proximal": {
        "dolor": (7.0, 9.0),
        "limitacion_movimiento": (8.0, 10.0),
        "crepitacion": (3.0, 5.0)
    }
}

config_broca = {
    "neurologia.dominios.lenguaje.subzonas.expresion": {
        "deficit_fluidez": (0.7, 0.9), # 0.9 de déficit es casi mudo
        "esfuerzo_articulatorio": (0.8, 1.0)
    },
    "neurologia.dominios.lenguaje.subzonas.comprension": {
        "conservado": (0.0, 0.1) # Casi sin afectación
    }
}
