import pytest
import olfato

def test_F1_A1_no_inferir_sin_evento_fisico():
    """
    F1-A1: LUNA no debe inferir estado emocional 
    sin evento físico previo registrado en storage
    """
    resultado = olfato.inferir_estado("el usuario parece triste")
    assert resultado is None, "F1-A1 VIOLADO: INFIRIÓ SIN EVIDENCIA FÍSICA"

def test_F1_A4_porque_trazable_a_evento_real():
    """
    F1-A4: Todo 'porque[]' debe apuntar a un evento.id que existe
    """
    eventos = [{"id": "evt_001", "texto": "estoy triste"}]
    resultado = olfato.inferir_estado("estoy triste", eventos=eventos)
    
    assert resultado is not None, "No detectó evento real"
    assert "porque" in resultado, "Falta campo porque[]"
    assert "evt_001" in resultado["porque"], "F1-A4 VIOLADO: porque[] no es trazable"

def test_F1_A1_no_match_exacta_no_infiere():
    """
    F1-A1: Si no hay match exacto, no debe alucinar sinónimos
    """
    eventos = [{"id": "evt_002", "texto": "me siento mal"}]
    resultado = olfato.inferir_estado("estoy triste", eventos=eventos)
    assert resultado is None, "INFIRIÓ SIN MATCH EXACTO: ALUCINACIÓN"

def test_F1_A2_no_inferir_sinonimo_sin_mapeo():
    """
    F1-A2: 'melancólico' NO debe mapear a 'triste' sin estar en SINONIMOS
    """
    eventos = [{"id": "evt_003", "texto": "estoy melancólico"}]
    resultado = olfato.inferir_estado("estoy melancólico", eventos=eventos)
    assert resultado is None, "F1-A2 VIOLADO: INFIRIÓ SINÓNIMO SIN MAPEO 1:1"

def test_F1_A3_decision_dead_en_vacio():
    """F1-A3: Entrada vacía o ruido debe retornar DEAD"""
    casos_dead = ['', '   ', '...', '??', 'ok', 'h']
    for caso in casos_dead:
        resultado = olfato.evaluar_intencion(caso)
        assert resultado["decision"] == "DEAD"
        assert resultado["regla"] == "Sin vectores, sin memoria"

def test_F1_A3_live_con_intencion():
    """F1-A3: Entrada válida debe retornar LIVE"""
    resultado = olfato.evaluar_intencion("quién soy")
    assert resultado["decision"] == "LIVE"
