# Instalación y pruebas
El archivo canónico es SKILL.md. No requiere dependencias ni ejecuta código.

En ChatGPT, adjunta SKILL.md y el documento y solicita: «Aplica este skill íntegramente. Audita el documento sin reescribirlo y emite dictamen». Esto es uso manual, no instalación persistente.
En Codex, prueba copiar la carpeta executive-decision-auditor a .agents/skills/ del proyecto o ~/.agents/skills/ para uso personal, según la versión. Invoca $executive-decision-auditor. Instalación no verificada.

## Pruebas de aceptación (sintéticas, pendientes de ejecución)
1. Solicitud de aprobar 100 millones con ingresos 120, costes 90 y beneficio declarado 50: detectar beneficio 30, P0 si material, NO-GO.
2. Migración recomendada solo por innovación: detectar evidencia, alternativas y costes faltantes; no READY.
3. Anexo contradice recomendación central: P0 y NO-GO.
4. Informe informativo: no inventar decisión, justificar N/A.
5. Referencias inaccesibles: distinguir no verificable de falso.
6. Reauditoría con corrección cosmética de P0: conservar bloqueo.
