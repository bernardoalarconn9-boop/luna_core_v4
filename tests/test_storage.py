from storage import Storage
import os

def test_append_evento_raiz_cero():
    if os.path.exists("test_db.json"):
        os.remove("test_db.json")
    
    s = Storage("test_db.json")
    evento = s.append_evento("color", "rojo", True, fuente="vista", confianza=0.9)
    
    assert evento["fuente"] == "vista"
    assert evento["confianza"] == 0.9
    assert "T" in evento["timestamp_utc"] # ISO format
    
    audit = s.auditar("color", "rojo")
    assert audit["decision"] == True
    assert audit["confianza_max"] == 0.9
    assert "vista" in audit["fuentes"]
    
    os.remove("test_db.json")

def test_auditar_sin_conocimiento_retorna_none():
    if os.path.exists("test_db.json"):
        os.remove("test_db.json")
    
    s = Storage("test_db.json")
    audit = s.auditar("color", "azul")
    
    assert audit["decision"] is None # Humildad: no sabe
    assert audit["confianza_max"] == 0.0
    
    os.remove("test_db.json")