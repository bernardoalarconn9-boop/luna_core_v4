# LUNA-CORE V4.0.0

## FASE 0: Integridad Física [EN BLINDAJE]
Tag: v4.0.0-base

### Invariantes FASE 0
- A1: No estado intermedio → os.replace() atomico
- A1.1: Escritura rechazada conserva estado → PENDIENTE TEST
- A2: No memoria falsa → PENDIENTE TEST
- A3: Recuperación finita → DEAD → PENDIENTE TEST

Archivo crítico: storage.py rescatado de V1.7

## FASE 1: Integridad Semántica [SIGUIENTE]
Target: olfato.py
Invariantes: F1-A1, F1-A2, F1-A3, F1-A4

## Filosofía
Fail-Loud > Adivinar
Evidencia > Conclusiones
Trazabilidad > Inteligencia