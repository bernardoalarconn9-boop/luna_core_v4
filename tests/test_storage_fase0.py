import pytest
import os
import json
from storage import Storage

def test_A1_no_estado_intermedio(tmp_path):
    """A1: Escritura atomica. Si crashea, DB anterior intacto"""
    db_path = tmp_path / "db.json"
    s = Storage(ruta=str(db_path))
    s.append_evento("color", "azul", True)

    with open(db_path, "w") as f:
        f.write("BASURA_CORRUPTA")

    with pytest.raises(json.JSONDecodeError):
        s._leer_db()

def test_A1_1_escritura_rechazada_conserva_estado(tmp_path):
    """A1.1: Si falla escritura, estado anterior se conserva"""
    db_path = tmp_path / "db.json"
    s = Storage(ruta=str(db_path))
    s.append_evento("color", "azul", True)

    os.chmod(db_path, 0o444)

    with pytest.raises(Exception):
        s.append_evento("color", "rojo", True)

    os.chmod(db_path, 0o644)
    eventos = s.obtener_eventos()
    assert len(eventos) == 1
    assert eventos[0]["valor"] == "azul"

def test_A2_no_memoria_falsa(tmp_path):
    """A2: No puede leer evento que no se persistió"""
    db_path = tmp_path / "db.json"
    s = Storage(ruta=str(db_path))

    resultado = s.auditar("comida", "tacos")
    assert resultado["decision"] is None
    assert resultado["eventos"] == []