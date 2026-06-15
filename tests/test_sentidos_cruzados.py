from datetime import datetime, timezone, timedelta
from sentidos_cruzados import fusionar_senales

def test_todas_debiles_retorna_no_se():
    ahora = datetime.now(timezone.utc)  # ← Fix warning
    olfato = {"valor": "nada", "confianza": 0.2, "timestamp": ahora}
    vista = {"valor": "nada", "confianza": 0.1, "timestamp": ahora}
    oido = {"valor": "silencio", "confianza": 0.3, "timestamp": ahora}
    
    resultado = fusionar_senales(olfato, vista, oido)
    assert resultado['decision'] == 'no_se'
    assert resultado['senal_ganadora'] is None  # ← Corregido: si no sabe, no hay ganador

def test_empate_gana_vista():
    ahora = datetime.now(timezone.utc)  # ← Fix warning
    olfato = {"valor": "humo", "confianza": 0.8, "timestamp": ahora}
    vista = {"valor": "fuego", "confianza": 0.8, "timestamp": ahora}
    oido = {"valor": "alarma", "confianza": 0.8, "timestamp": ahora}
    
    resultado = fusionar_senales(olfato, vista, oido)
    assert resultado['senal_ganadora'] == 'vista'  # Vista rompe empates por diseño
