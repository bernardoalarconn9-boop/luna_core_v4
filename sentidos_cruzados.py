from datetime import datetime, timezone # ← Agregar timezone
from typing import Dict

PRIORIDAD = ["vista", "oido", "olfato", "tacto", "gusto"]
UMBRAL_FUERTE = 0.7 # ← Definir constante

def fusionar_senales(olfato: Dict, vista: Dict, oido: Dict) -> Dict:
    senales = {
        "olfato": olfato,
        "vista": vista,
        "oido": oido
    }
    
    fuertes = {k: v for k, v in senales.items() if v["confianza"] >= UMBRAL_FUERTE} # ← >= no >
    
    if not fuertes:
        return {
            'senal_ganadora': None, # ← Cambiar 'empate' por None
            'decision': 'no_se',
            'timestamp': datetime.now(timezone.utc) # ← Agregar timezone
        }
    else:
        max_confianza = max(v["confianza"] for v in fuertes.values())
        ganadoras = [k for k, v in fuertes.items() if v["confianza"] == max_confianza]
        
        if len(ganadoras) == 1:
            resultado = ganadoras[0]
        else:
            # Desempate por PRIORIDAD: vista > oido > olfato
            for sentido in PRIORIDAD:
                if sentido in ganadoras:
                    resultado = sentido
                    break
        
        return {
            'senal_ganadora': resultado,
            'decision': resultado,
            'timestamp': datetime.now(timezone.utc) # ← Agregar timezone
        }
