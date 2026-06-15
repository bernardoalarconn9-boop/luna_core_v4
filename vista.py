from typing import List, Dict, Optional

def ver_texto(texto: str, eventos: Optional[List] = None) -> Optional[Dict]:
    """
    FASE 1 - V4: Vista Semántica + Raíz #0
    F1-A1: Sin eventos físicos = sin percepción visual
    F1-A4: Todo porque[] debe ser trazable a evento.id real
    Raíz #0: Toda percepción debe incluir confianza y fuente
    
    Vista solo lee texto literal. No interpreta emociones.
    """
    if eventos is None:
        eventos = []

    if not eventos:
        return None # Humildad: sin evento físico no ve

    texto_normalizado = texto.strip()
    
    # Buscar evento con texto exacto
    for evt in eventos:
        if evt.get("texto", "").strip() == texto_normalizado:
            return {
                "observacion": texto_normalizado,
                "porque": [evt["id"]],
                "confianza": 1.0, # ← Raíz #0: Match literal = certeza total
                "fuente": "vista" # ← Raíz #0: Trazabilidad obligatoria
            }
    
    # Raíz #0: Si no ve el texto exacto, no inventa. Retorna None
    return None

def detectar_keywords(texto: str, keywords: List[str]) -> Dict:
    """
    Vista detecta presencia de palabras clave sin interpretar.
    Raíz #0: Toda detección debe incluir confianza
    """
    texto_lower = texto.lower()
    encontradas = [kw for kw in keywords if kw.lower() in texto_lower]
    
    return {
        "keywords_encontradas": encontradas,
        "total": len(encontradas),
        "confianza": 1.0 if encontradas else 0.9, # 0.9 = certeza de que no están
        "fuente": "vista",
        "accion": "keywords_detectadas" if encontradas else "sin_keywords"
    }