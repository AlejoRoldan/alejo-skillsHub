# Purpose & Clarity Architect

Versión: **1.0.0** · Estado: propuesta para revisión.

## Para qué sirve

Evita documentos que no cambian una decisión, comprensión o acción. Diseña el contrato del entregable, no su apariencia. Un informe informativo legítimo puede no solicitar una decisión. No confundas claridad con simplificación que borre matices.

## Uso

1. Copia esta carpeta a la ubicación de skills de tu agente compatible con Agent Skills o indica el archivo `SKILL.md` explícitamente en tu conversación. No se ejecuta ni instala nada por sí solo.
2. Invoca: «Aplica Purpose & Clarity Architect v1.0.0 a [contexto/artefacto autorizado], en fase [fase], para [propósito]. Devuelve el dictamen, evidencias y próximos pasos».
3. Para una nueva evaluación, aporta versión anterior, nuevos insumos y hallazgos por ID.

## Contenido

- [SKILL.md](SKILL.md): activación, procedimiento, rúbrica y puertas.
- [Referencias](references/README.md): fuentes de inspiración y usos.
- [Casos de prueba](tests/cases.json): siete situaciones ficticias, expectativas semánticas y fixtures numéricos.
- La validación automatizada del paquete revisa estructura, ponderación, referencias locales y lógica de gates. No certifica comportamiento de un agente.

## Criterios mínimos de aceptación

- El propósito cabe en una frase y distingue evidencia de suposición.
- Cada sección tiene una pregunta de audiencia y una razón de inclusión o eliminación.
- Se comparan al menos dos opciones de artefacto cuando existe incertidumbre; si hay formato obligatorio, se respeta.
- El dictamen no inventa decisión, audiencia, fechas o consentimiento; deja pendientes visibles.

No publiques documentos de usuario, auditorías reales ni resultados sensibles al reportar incidencias. La decisión final corresponde al usuario o autoridad designada.
