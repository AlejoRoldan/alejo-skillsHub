# Rúbrica 100 puntos
Puntúa cada dimensión 0–5: 0 ausente/contradicha, 1 débil, 2 parcial con brechas, 3 suficiente, 4 sólido con brechas menores, 5 demostrado. Justifica con lámina o prueba. No N/A: las ocho dimensiones se aplican a cualquier presentación, acción se sustituye por síntesis en informativas. Si una dimensión no se pudo observar, usa null (no inventes nota), total provisional no calculable. Puntos = peso × nota / 5; clasificar sin redondeo.

| Clave | Peso | Evidencia para 5 |
|---|---:|---|
| strategic_clarity | 15 | tesis, propósito, alcance y decisión o comprensión explícitos |
| narrative | 15 | títulos articulados, progresión, transiciones y objeciones pertinentes |
| visual_design | 20 | dirección coherente, relaciones visualizadas, jerarquía, ritmo y calidad revisada |
| memorability_potential | 15 | frase memorable, señalización, momento y cierre coherentes; no implica retención medida |
| evidence | 15 | materiales fieles, afirmaciones localizadas, cifras y calificadores preservados |
| audience_fit | 10 | lenguaje, duración, medios y densidad adaptados |
| action_or_synthesis | 5 | siguiente paso, responsable/fecha y límites cuando corresponda; síntesis si informativa |
| technical_accessibility | 5 | archivo abierto y renderizado, lectura, contraste, requisitos y formatos probados |

95–100 READY (excelente); 90–<95 READY; 80–<90 CONDITIONAL; <80 REBUILD. P0 fuerza BLOCKED; P1 impide READY (si nota ≥90, CONDITIONAL). Si falta puntuación, material esencial o prueba requerida, estado PROVISIONAL excepto P0, que bloquea. No elevar REBUILD por P1. READY exige archivo final inspeccionado, render de todas las láminas, requisitos obligatorios verificados y gates pertinentes sin bloqueo. Un storyboard puede cumplir su alcance sin producir archivo: registra COMPLETO o INCOMPLETO como estado del entregable conceptual (brief, secuencia, fuentes, notas y calificaciones), independiente del dictamen PROVISIONAL para el deck. No asignes notas a calidad visual/técnica no observada. La falta de duración o branding se trata según impacto en el requisito: P2 si puede resolverse con un supuesto inocuo; material esencial pendiente si condiciona diseño o identidad obligatoria.

P0: fuga de material, datos inventados, gráfico materialmente engañoso, texto esencial cortado, requisito obligatorio incumplido; P1: defecto material de evidencia, legibilidad o decisión, sin invalidación total; P2: mejora de comprensión; P3: detalle menor. Conserva IDs, evidencia, acción y cierre. Bloqueos externos como P0/P1 se trasladan sin promediar.

## Validador
Usa JSON con scores (ocho claves numéricas 0–5 o null), findings (lista de objetos id,severity,open), checks (essential_material, opened_final, rendered_all, mandatory_requirements, applicable_gates_clear: booleanos verdaderos solo con prueba). Un false significa que la comprobación no está acreditada; una comprobación fallida material requiere además un hallazgo abierto con gravedad correspondiente (por ejemplo P0 para requisito obligatorio incumplido). El bool no es evidencia; conserva comprobaciones y localizadores por separado. Usa `python3 scripts/validate.py evaluación.json` desde esta skill; programa auxiliar, no certificación visual.
