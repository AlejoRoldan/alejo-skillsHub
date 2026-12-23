# Project Intelligence · flujo de trabajo v1.0.0

Este paquete complementa la auditoría y entrega profesional. No es una instalación, ni un requisito de ejecutar ocho skills para cada tarea.

| Momento | Skill | Salida y puerta |
|---|---|---|
| Antes de redactar | Purpose & Clarity Architect | Contrato de entregable; decidir crear, reducir, actualizar o no producir. |
| Antes de comprometer recursos | Project Strategy Architect | Estrategia por fases, indicadores, riesgos, gobernanza y puertas. |
| Antes de construir | Product Discovery Architect | Hipótesis, experimentos, evidencia y decisión de aprendizaje. |
| Al retomar o cerrar un hito | Project Continuity Guardian | Checkpoint con evidencias, conflictos, delta y siguiente candidato. |
| Antes de recomendar | Evidence & Data Auditor (si disponible) | Afirmaciones y cifras trazadas. |
| Antes de comunicar una decisión | Executive Decision Auditor (si disponible) | Auditoría independiente de argumento y preparación. |
| Al preparar el formato final | Executive Communication Designer (si disponible) | Mensaje ejecutivo y diseño fiel a fuentes. |
| Antes de compartir/desplegar | Professional Delivery Gate (si disponible) | Comprobación del artefacto real; no autoriza publicación automática. |

Consulta [el índice del paquete](../skills/project-intelligence-index.json) para localizar las cuatro skills. Las otras cuatro son complementarias; el flujo funciona incluso si sus PR aún no se han incorporado. Si faltan, no simules ejecución.

## Contrato de handoff

Transfiere solo información autorizada: identificador del proyecto, propósito, versión exacta, fase, decisión solicitada, estado y puntuación de la evaluación, evidencias localizadas, IDs de hallazgos P0–P3, supuestos, condiciones de cierre, dueño y siguiente paso. Diferencia fuentes reales, sintéticas e inaccesibles. Reevalúa tras cambios y no apruebes una fase posterior por la puntuación de una anterior.

Si existe P0, detén el avance afectado; P1 impide READY. Si hay conflicto de fuentes o material esencial no accesible, declara limitación, evita compromisos irreversibles y define la prueba o aclaración necesaria. No hay promedio entre skills que permita borrar un bloqueo.

## Cómo probar

Desde la raíz del repositorio, ejecuta:

```sh
python3 scripts/validate_project_intelligence.py
```

Se revisan frontmatter, carpetas, enlaces locales, ponderaciones, criterios/formato de casos, cálculo exacto y gates de 28 fixtures. Los fixtures contienen puntuaciones preasignadas para aislar la lógica; no son calificaciones extraídas de los prompts. Para comprobar comportamiento, entrega solo el prompt sintético y SKILL.md a un agente en una conversación nueva; después compara con expected_behavior. No le muestres las expectativas ni los fixtures antes de obtener respuesta. Reporta salida, discrepancia y resultado por ID.

No guardar documentos privados, transcripciones de usuario ni auditorías de proyectos reales en este repositorio público.
