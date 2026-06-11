def inferir_estado(texto, eventos=None):
    """
    FASE 1 - V4: Integridad Semántica
    REGLA F1-A1: Sin eventos físicos = sin inferencia
    REGLA F1-A4: Todo porque[] debe ser trazable a evento.id real
    """
    if eventos is None:
        eventos = []
    
    # F1-A1: Si no hay eventos físicos registrados, no inventes
    if not eventos:
        return None
    
    # F1-A4: Solo infiere si hay coincidencia exacta con evento real
    for evt in eventos:
        if evt.get("texto", "") == texto:
            return {
                "estado": "confirmado",
                "porque": [evt["id"]]
            }
    
    # Si no hay match exacto, no alucines
    return None