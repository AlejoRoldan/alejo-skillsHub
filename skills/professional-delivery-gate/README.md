# Professional Delivery Gate v1.0.0

Control final de calidad de documentos, presentaciones, datos, código y prototipos antes de compartir o desplegar.

## Uso
Copia este directorio a una ubicación de skills compatible con tu cliente (por ejemplo .agents/skills en Codex, según versión) o adjunta SKILL.md manualmente. Invoca `$professional-delivery-gate` con el artefacto y objetivo. No requiere instalar herramientas externas.

## Validación
- Requisitos obligatorios trazados a comprobaciones reales.
- P0 prevalece sobre puntuación y P1 impide READY.
- No se reporta ejecución sin evidencia.
- El informe distingue limitaciones y correcciones pendientes.

Ejecuta los seis casos de tests/cases.json con un agente y compara su respuesta con expected. Registra modelo, fecha, versión, resultado y evidencia. Los casos son sintéticos; no representan resultados reales. No se han ejecutado pruebas conductuales.
