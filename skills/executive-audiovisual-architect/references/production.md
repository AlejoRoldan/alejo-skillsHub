# Producción portable y entrega
No asumas el acceso a un modelo, licencia o cuota. Comprueba herramientas y condiciones. Elige un proveedor solo con autorización, y no subas documentos privados a servicios no autorizados.
| Capacidad | Estrategia | Alternativa degradada |
|---|---|---|
| Imágenes originales | imagen generativa o fotografía propia/autorizada | diagramas y fotos autorizadas |
| Video generativo | clips cortos coherentes, combinar en edición | animatic de imágenes y movimiento editorial, etiquetado |
| Voz, música, efectos | herramienta de audio autorizada, pistas separadas | texto/subtítulos y silencio declarado |
| Edición | editor no lineal o FFmpeg para montar/convertir pistas existentes | storyboard temporizado |
| QA | reproductor real, ffprobe si disponible, inspección de todas las escenas y audio | reportar control no realizado |
| Presentación | insertar MP4/nativo cuando se admita | enlace autorizado + póster accesible + transcripción |
El video generativo puede requerir aprobación de consumo o derechos. Respeta ese proceso. No reutilices automáticamente una aprobación previa.
## Handoff
- Entrega archivo MP4 en 16:9 como default de presentación, ideal 1080p, 24/25/30 fps según fuente; H.264 / yuv420p y AAC si hay audio. No fuerces escalado ni metas audio inexistente.
- Entrega guion/shot list, subtítulos SRT o VTT cuando corresponda, transcripción descriptiva, póster, créditos internos y manifest con tiempos/estatus/derechos. Usa identificador de artefacto y versión.
- Examina con ffprobe: pistas, duración y resolución; prueba reproducción completa y puntos de transición. Revisa texto, subtítulos, encuadre y representación de personas. Verifica pronunciación, inteligibilidad y picos; si no puedes escuchar, dilo. Una prueba de decodificación no sustituye visión y escucha humanas.
- En deck identifica posición, reproducción a clic, slide de retorno, acceso offline, y fallback. Conserva original y no despliegues sin permiso. Si solo existe link, no lo llames vídeo embebido; prueba que el destinatario tenga acceso.
- Usa solo material sintético en repos públicos. Originales, material privado, auditorías y registros de derechos privados en espacio autorizado.
