# Project Continuity Guardian

Versión: **1.0.0** · Estado: propuesta para revisión.

## Para qué sirve

Preserva continuidad sin confundir memoria con fuente de verdad. No reinicies un proyecto, renumeres hitos ni declares finalizado algo sin evidencia. Nunca cambies un estado persistente o compartido sin autorización.

## Uso

1. Copia esta carpeta a la ubicación de skills de tu agente compatible con Agent Skills o indica el archivo `SKILL.md` explícitamente en tu conversación. No se ejecuta ni instala nada por sí solo.
2. Invoca: «Aplica Project Continuity Guardian v1.0.0 a [contexto/artefacto autorizado], en fase [fase], para [propósito]. Devuelve el dictamen, evidencias y próximos pasos».
3. Para una nueva evaluación, aporta versión anterior, nuevos insumos y hallazgos por ID.

## Contenido

- [SKILL.md](SKILL.md): activación, procedimiento, rúbrica y puertas.
- [Referencias](references/README.md): fuentes de inspiración y usos.
- [Casos de prueba](tests/cases.json): siete situaciones ficticias, expectativas semánticas y fixtures numéricos.
- La validación automatizada del paquete revisa estructura, ponderación, referencias locales y lógica de gates. No certifica comportamiento de un agente.

## Criterios mínimos de aceptación

- Ningún estado completado o aprobación carece de localizador y criterio de aceptación.
- Evidencias de simulación, ejecución técnica, despliegue y aceptación se distinguen.
- Se conserva numeración, historial y decisiones sustituidas; conflictos visibles y sin resolución ficticia.
- El siguiente paso respeta dependencias y no se actualiza registro persistente sin autorización/versión.

No publiques documentos de usuario, auditorías reales ni resultados sensibles al reportar incidencias. La decisión final corresponde al usuario o autoridad designada.
