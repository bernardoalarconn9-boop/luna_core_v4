from typing import List, Dict, Optional

def escuchar_mensaje(texto: str, eventos: Optional[List] = None) -> Optional[Dict]:
    """
    FASE 1 - V4: Oído Semántico + Raíz #0
    F1-A1: Sin eventos físicos = sin percepción auditiva
    F1-A4: Todo porque[] debe ser trazable a evento.id real
    Raíz #0: Toda percepción debe incluir confianza y fuente
    
    Oído solo registra que escuchó. No interpreta intención.
    """
    if eventos is None:
        eventos = []

    if not eventos:
        return None # Humildad: sin evento físico no escucha

    texto_normalizado = texto.strip()
    
    # Buscar evento con texto exacto que fue "escuchado"
    for evt in eventos:
        if evt.get("texto", "").strip() == texto_normalizado:
            return {
                "mensaje_escuchado": texto_normalizado,
                "porque": [evt["id"]],
                "confianza": 1.0, # ← Raíz #0: Match literal = certeza total
                "fuente": "oido" # ← Raíz #0: Trazabilidad obligatoria
            }
    
    # Raíz #0: Si no escuchó ese texto exacto, no inventa. Retorna None
    return None

def medir_intensidad(texto: str) -> Dict:
    """
    Oído mide intensidad por signos:!!!,???, MAYÚSCULAS
    Sin interpretar emoción. Solo métrica física.
    Raíz #0: Toda medición debe incluir confianza
    """
    exclamaciones = texto.count("!")
    preguntas = texto.count("?")
    mayusculas = sum(1 for c in texto if c.isupper())
    
    intensidad = min(1.0, (exclamaciones * 0.3 + preguntas * 0.1 + mayusculas * 0.05))
    
    return {
        "intensidad": round(intensidad, 2),
        "metricas": {
            "exclamaciones": exclamaciones,
            "preguntas": preguntas, 
            "mayusculas": mayusculas
        },
        "confianza": 1.0, # ← Métrica determinista = certeza total
        "fuente": "oido",
        "accion": "intensidad_medida"
    }