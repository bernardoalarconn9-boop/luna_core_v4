import json
import os
import uuid
import tempfile
from datetime import datetime, timezone
from dataclasses import dataclass, asdict
from typing import Any, Dict, List, Optional

@dataclass
class Conocimiento:
    """Raíz #0: Todo conocimiento debe ser auditable"""
    eje: str
    valor: Any
    estado: bool
    fuente: str  # 'usuario', 'vista', 'oido', 'olfato', 'inferencia'
    confianza: float  # 0.0 a 1.0
    timestamp_utc: str
    id: str
    
    def _post__init__(self):
        if not 0.0 <= self.confianza <= 1.0:
            raise ValueError("confianza debe estar entre 0.0 y 1.0")
        if not self.fuente:
            raise ValueError("fuente no puede estar vacía - Raíz #0")

class Storage:
    def __init__(self, ruta="db.json"):
        self.ruta = ruta
        if not os.path.exists(ruta):
            self._inicializar_db()

    def _inicializar_db(self):
        data = {"version_schema": "1.1", "eventos": []} # Subimos a 1.1 por Raíz #0
        self._escribir_atomico(data)

    def _leer_db(self):
        with open(self.ruta, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _escribir_atomico(self, data): # ← Tu código intacto
        dir_name = os.path.dirname(os.path.abspath(self.ruta))
        with tempfile.NamedTemporaryFile('w', dir=dir_name, delete=False, encoding='utf-8') as tf:
            json.dump(data, tf, indent=2, ensure_ascii=False)
            temp_name = tf.name
        os.replace(temp_name, self.ruta)

    def append_evento(self, eje, valor, estado, fuente="usuario", tipo_evento="decision", confianza=1.0):
        """Raíz #0: No se puede guardar conocimiento sin fuente y confianza"""
        if not eje or not isinstance(eje, str):
            raise ValueError("eje debe ser string no vacío")
        if valor is None:
            raise ValueError("valor no puede ser None")
        if not isinstance(estado, bool):
            raise TypeError("estado debe ser bool")
        if not 0.0 <= confianza <= 1.0:
            raise ValueError("confianza debe estar entre 0.0 y 1.0")

        db = self._leer_db()
        
        nuevo_evento = Conocimiento(
            id=str(uuid.uuid4()),
            eje=eje,
            valor=valor,
            estado=estado,
            fuente=fuente,
            confianza=confianza,
            timestamp_utc=datetime.now(timezone.utc).isoformat() # ← Fix timezone
        )
        
        db["eventos"].append(asdict(nuevo_evento))
        self._escribir_atomico(db)
        return asdict(nuevo_evento)

    def _memoria_vigente_interna(self, eventos): # ← Tu lógica intacta
        vigente = {}
        for evento in eventos:
            clave_tupla = (evento["eje"], evento["valor"])
            vigente[clave_tupla] = evento["estado"]
        return vigente

    def memoria_vigente(self): # ← Tu lógica intacta
        db = self._leer_db()
        vigente_interno = self._memoria_vigente_interna(db["eventos"])
        return [{"eje": eje, "valor": valor} for (eje, valor), estado in vigente_interno.items() if estado]

    def auditar(self, eje, valor): # ← Mejorado con Raíz #0
        db = self._leer_db()
        eventos_relevantes = [
            e for e in db["eventos"]
            if e["eje"] == eje and e["valor"] == valor
        ]
        
        if not eventos_relevantes:
            return {
                "decision": None, # No "no_se", es None. Humildad pura
                "porque": [],
                "eventos": [],
                "confianza_max": 0.0,
                "fuentes": []
            }
        
        vigente_interno = self._memoria_vigente_interna(db["eventos"])
        decision = vigente_interno.get((eje, valor), None)
        
        # Raíz #0: Devolver confianza y fuentes para auditoría
        confianza_max = max(e.get("confianza", 0.0) for e in eventos_relevantes)
        fuentes = list(set(e.get("fuente", "desconocida") for e in eventos_relevantes))
        
        return {
            "decision": decision,
            "porque": [e["id"] for e in eventos_relevantes],
            "eventos": eventos_relevantes,
            "confianza_max": confianza_max,
            "fuentes": fuentes
        }

    def obtener_eventos(self): # ← Tu código intacto
        return self._leer_db()["eventos"]
