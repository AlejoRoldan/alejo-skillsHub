# Evidence & Data Auditor v1.0.0

Audita fuentes, afirmaciones, cifras y cálculos en documentos y datasets; úsala antes de aprobar informes o indicadores.

## Uso
Copia este directorio a una ubicación de skills compatible con tu cliente (por ejemplo .agents/skills en Codex, según versión) o adjunta SKILL.md manualmente. Invoca `$evidence-data-auditor` con el artefacto y objetivo. No requiere instalar herramientas externas.

## Validación
- Toda afirmación material tiene estado y localizador o ausencia explícita.
- Todos los cálculos críticos se reconcilian con fórmula, entradas y resultado.
- Una contradicción material o fuente indispensable ausente bloquea la certificación.
- No se inventan citas ni se confunden metas con resultados.

Ejecuta los seis casos de tests/cases.json con un agente y compara su respuesta con expected. Registra modelo, fecha, versión, resultado y evidencia. Los casos son sintéticos; no representan resultados reales. No se han ejecutado pruebas conductuales.
