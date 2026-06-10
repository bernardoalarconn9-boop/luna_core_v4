import json
import os
import uuid
import tempfile
from datetime import datetime

class Storage:
    def __init__(self, ruta="db.json"):
        self.ruta = ruta
        if not os.path.exists(ruta):
            self._inicializar_db()
    
    def _inicializar_db(self):
        data = {"version_schema": "1.0", "eventos": []}
        self._escribir_atomico(data)
    
    def _leer_db(self):
        with open(self.ruta, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _escribir_atomico(self, data):
        dir_name = os.path.dirname(os.path.abspath(self.ruta))
        with tempfile.NamedTemporaryFile('w', dir=dir_name, delete=False, encoding='utf-8') as tf:
            json.dump(data, tf, indent=2, ensure_ascii=False)
            temp_name = tf.name
        os.replace(temp_name, self.ruta)
    
    def append_evento(self, eje, valor, estado, fuente="usuario", tipo_evento="usuario_dijo"):
        if not eje or not isinstance(eje, str):
            raise ValueError("eje debe ser string no vacío")
        if valor is None:
            raise ValueError("valor no puede ser None")
        if not isinstance(estado, bool):
            raise TypeError("estado debe ser bool")
        
        db = self._leer_db()
        
        nuevo_evento = {
            "id": str(uuid.uuid4()),
            "tipo_evento": tipo_evento,
            "eje": eje,
            "valor": valor,
            "estado": estado,
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "fuente": fuente
        }
        
        db["eventos"].append(nuevo_evento)
        self._escribir_atomico(db)
        return nuevo_evento
    
    def _memoria_vigente_interna(self, eventos):
        vigente = {}
        for evento in eventos:
            clave_tupla = (evento["eje"], evento["valor"])
            vigente[clave_tupla] = evento["estado"]
        return vigente
    
    def memoria_vigente(self):
        db = self._leer_db()
        vigente_interno = self._memoria_vigente_interna(db["eventos"])
        return {f"{eje}:{valor}": estado for (eje, valor), estado in vigente_interno.items()}
    
    def auditar(self, eje, valor):
        db = self._leer_db()
        eventos_relevantes = [
            e for e in db["eventos"] 
            if e["eje"] == eje and e["valor"] == valor
        ]
        
        vigente_interno = self._memoria_vigente_interna(db["eventos"])
        decision = vigente_interno.get((eje, valor), None)
        
        return {
            "decision": decision,
            "porque": [e["id"] for e in eventos_relevantes],
            "eventos": eventos_relevantes
        }
    
    def obtener_eventos(self):
        return self._leer_db()["eventos"]