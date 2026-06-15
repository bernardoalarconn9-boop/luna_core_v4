from olfato import inferir_estado, evaluar_intencion

def test_inferir_estado_con_evento_retorna_confianza():
    eventos = [{"id": "evt1", "texto": "triste"}]
    resultado = inferir_estado("triste", eventos)
    
    assert resultado["estado"] == "triste"
    assert resultado["confianza"] == 1.0
    assert resultado["fuente"] == "olfato"
    assert resultado["porque"] == ["evt1"]

def test_inferir_estado_sin_evento_retorna_none():
    resultado = inferir_estado("triste", [])
    assert resultado is None

def test_evaluar_intencion_dead_con_confianza():
    resultado = evaluar_intencion("")
    assert resultado["decision"] == "DEAD"
    assert resultado["confianza"] == 1.0
    assert resultado["fuente"] == "olfato"