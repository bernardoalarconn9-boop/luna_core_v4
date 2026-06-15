from typing import List, Dict, Optional

SINONIMOS = { # ← Cambiar [ por {
    "triste": ["triste", "estoy triste"], # F1-A2: Mapeo 1:1 explícito
    "feliz": ["feliz", "estoy feliz", "contento"],
    "enojado": ["enojado", "molesto", "furioso"]
}

def inferir_estado(texto: str, eventos: Optional[List[Dict]] = None) -> Optional[Dict]:
    """
    FASE 1 - V4: Integridad Semántica + Raíz #0
    F1-A1: Sin eventos físicos = sin inferencia
    F1-A2: Sinónimos requieren mapeo 1:1 explícito
    F1-A4: Todo porque[] debe ser trazable a evento.id real
    Raíz #0: Toda percepción debe incluir confianza y fuente
    """
    if eventos is None:
        eventos = []

    if not eventos:
        return None

    texto_normalizado = texto.lower().strip()

    # F1-A2: Buscar en mapeo explícito de sinónimos
    for estado, sinonimos in SINONIMOS.items():
        if texto_normalizado in sinonimos:
            # Buscar evento con texto exacto que matchee el sinónimo
            for evt in eventos:
                if evt.get("texto", "").lower().strip() == texto_normalizado:
                    return {
                        "estado": estado,
                        "porque": [evt["id"]],
                        "confianza": 1.0, # ← Raíz #0: Match exacto = certeza total
                        "fuente": "olfato" # ← Raíz #0: Trazabilidad obligatoria
                    }
    
    # Raíz #0: Si no huele nada, no inventa. Retorna None
    return None

def evaluar_intencion(entrada: str) -> Dict:
    """
    F1-A1: DECISIÓN_DEAD
    Retorna DEAD si T, P, C están vacíos o son ruido.
    Regla: Sin vectores semánticos, sin acceso a memoria.
    Raíz #0: Toda decisión debe incluir confianza
    """
    entrada_limpia = entrada.strip().lower()
    
    if not entrada_limpia or entrada_limpia in ["", " ", "hola", "ok"]:
        return {
            "decision": "DEAD",
            "confianza": 1.0, # ← Certeza total de que es ruido
            "fuente": "olfato",
            "motivo": "entrada_vacia_o_ruido"
        }
    
    return {
        "decision": "ALIVE",
        "confianza": 0.8, # ← No es 1.0 porque no hay análisis semántico profundo aún
        "fuente": "olfato",
        "entrada": entrada_limpia
    }
