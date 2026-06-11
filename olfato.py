SINONIMOS = {
    "triste": ["triste", "estoy triste"]  # F1-A2: Mapeo 1:1 explícito
}

def inferir_estado(texto, eventos=None):
    """
    FASE 1 - V4: Integridad Semántica
    F1-A1: Sin eventos físicos = sin inferencia
    F1-A2: Sinónimos requieren mapeo 1:1 explícito
    F1-A4: Todo porque[] debe ser trazable a evento.id real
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
                        "porque": [evt["id"]]
                    }
    
    return None

def evaluar_intencion(entrada: str) -> dict:
    """
    F1-A3: DECISION.DEAD
    Retorna DEAD si T, P, C están vacíos o son ruido.
    Regla: Sin vectores semánticos, sin acceso a memoria.
    """
    entrada_limpia = entrada.strip().lower()
    
    # Lista de ruidos/ausencia de intención
    ruidos = {'', '...', '??', '???', 'hola', 'ok', 'ajá', 'mmm'}
    
    if not entrada_limpia or entrada_limpia in ruidos or len(entrada_limpia) < 3:
        return {
            "decision": "DEAD",
            "regla": "Sin vectores, sin memoria",
            "motivo": "T=[] P=[] C=[]",
            "accion": "No procesar. No guardar. No responder desde memoria."
        }
    
    # Si hay intención mínima, retorna LIVE para que otros módulos procesen
    return {"decision": "LIVE", "entrada": entrada_limpia}
