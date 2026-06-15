from oido import escuchar_mensaje, medir_intensidad

def test_escuchar_mensaje_con_evento_retorna_confianza():
    eventos = [{"id": "evt2", "texto": "AYUDA"}]
    resultado = escuchar_mensaje("AYUDA", eventos)
    
    assert resultado["mensaje_escuchado"] == "AYUDA"
    assert resultado["confianza"] == 1.0
    assert resultado["fuente"] == "oido"
    assert resultado["porque"] == ["evt2"]

def test_medir_intensidad_con_confianza():
    resultado = medir_intensidad("NO!!!")
    assert resultado["intensidad"] > 0
    assert resultado["confianza"] == 1.0
    assert resultado["fuente"] == "oido"
    assert resultado["metricas"]["exclamaciones"] == 3