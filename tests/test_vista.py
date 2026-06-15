from vista import ver_texto, detectar_keywords

def test_ver_texto_con_evento_retorna_confianza():
    eventos = [{"id": "evt1", "texto": "hola mundo"}]
    resultado = ver_texto("hola mundo", eventos)
    
    assert resultado["observacion"] == "hola mundo"
    assert resultado["confianza"] == 1.0
    assert resultado["fuente"] == "vista"
    assert resultado["porque"] == ["evt1"]

def test_ver_texto_sin_evento_retorna_none():
    resultado = ver_texto("hola", [])
    assert resultado is None

def test_detectar_keywords_con_confianza():
    resultado = detectar_keywords("Estoy triste y feliz", ["triste", "feliz"])
    assert resultado["total"] == 2
    assert resultado["confianza"] == 1.0
    assert resultado["fuente"] == "vista"