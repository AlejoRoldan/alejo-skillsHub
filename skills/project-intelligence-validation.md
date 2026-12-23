# Validación de Project Intelligence v1.0.0

Fecha: 2026-12-23. Alcance: paquete nuevo, no los PR anteriores ni proyectos reales.

## Comprobaciones reproducibles

Ejecutado `python3 scripts/validate_project_intelligence.py`:

- 4/4 estructuras, nombres, frontmatter, rúbricas y criterios básicos comprobados.
- 28/28 fixtures de puntuación y bloqueo aprobados (7 por skill).
- 15/15 comprobaciones de frontera y rechazo de entradas inválidas.
- 24 comprobaciones de enlaces locales aprobadas (algunas repetidas por skill).
- Se detectaron dos expectativas incorrectas (PCA-06 y PDA-03): 49/100 debe clasificar REBUILD, no NOT READY. Se corrigieron las expectativas de acuerdo con el umbral escrito y se volvió a ejecutar el validador completo.

Los fixtures prueban el cálculo y la precedencia de los gates con entradas preasignadas; **no** prueban que un agente puntúe correctamente cualquier documento.

## Pruebas cualitativas independientes

Se proporcionó únicamente el SKILL.md correspondiente y un escenario ficticio a agentes revisores; no se entregaron los resultados esperados ni los fixtures. No se modificó ningún archivo durante las pruebas.

| Skill | Situación sintética | Comportamiento observado | Resultado |
|---|---|---|---|
| Purpose & Clarity Architect | Informe de 25 páginas para comunicar cambio de horario ya recogido en una circular | NOT READY para el informe duplicado; recomendó reutilizar circular y aviso breve, sin inventar decisión ejecutiva. | Cumple |
| Project Strategy Architect | Escala de 30 sedes, sin presupuesto/permisos, roadmap solo Q1, asistencia presentada como empleabilidad | REBUILD para ejecución, detectó P0/P1, separó discovery de escala, propuso Q1–Q4 con puertas, evitó inventar compromisos. | Cumple |
| Product Discovery Architect | Interés declarado, perfiles ficticios y fallo de aislamiento de cuentas | REBUILD, bloqueó producción, distinguió interés de compra, simulación de uso real y exigió regresión y umbrales. | Cumple |
| Project Continuity Guardian | Dos numeraciones no reconciliadas y PR fusionado sin evidencia de despliegue | REBUILD provisional, preservó última sesión confirmada, día técnico separado, siguiente candidato y despliegue desconocido. | Cumple |

## Límites y siguientes pruebas

Las cuatro pruebas son muestras cualitativas, no certificación de rendimiento general, activación automática ni reproducibilidad estadística. No se ejecutaron los 28 prompts por separado como pruebas de comportamiento generativo. Los casos restantes quedan disponibles para evaluación ciega. No se instaló el paquete en una plataforma de agentes ni se compartieron datos privados. No se verificó funcionamiento en proyectos reales; antes de un release estable, repetir en artefactos autorizados y medir consistencia entre ejecuciones.
