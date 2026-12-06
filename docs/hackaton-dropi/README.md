# Hackatón Dropi (Hackathon MCP) — Ruta Ganadora

Entrega de GRUPO IMPOR para la Hackathon MCP de Dropi (cierre: 2026-12-14 12:00 m. hora Colombia).

| Archivo | Qué es |
|---|---|
| `ruta-ganadora.html` | La solución: Artifact que lee pedidos con el MCP de Dropi (solo lectura), arma el tablero zona × transportadora y recomienda la ruta ganadora. Publicado: https://claude.ai/artifact/RdFnz42KCSNQAEmmWvQkeR |
| `entrega.md` | Todos los textos del formulario (título, descripción, 5 preguntas, solución, guion del video). |
| `validar.py` | Valida los límites de caracteres: `python3 validar.py entrega.md`. |
| `prompt-claude.md` | Prompt para Claude + conector `dropi-mcp` (camino sin la página). |
| `plan.tpl.html`, `build_plan.py`, `plan.html` | Plan de ataque (reglas, cronograma, rúbrica, textos con copiar). Regenerar con `python3 build_plan.py`. Publicado: https://claude.ai/artifact/3ittMJDzTZ8yskJUgr4qh8 |

Reglas clave (T&C del 2026-12-04): sin categorías, 2 premios (USD 2.700 / 1.400), una sola inscripción por persona,
cesión total de derechos del caso (num. 13), prohibido perfilar compradores o crear bases paralelas (num. 14 h),
prohibido crear órdenes de prueba (num. 14 f).

Línea base: IMPORSHOP proveedor Ecuador, pedidos creados 2026-09-01..2026-11-30, cifras agregadas sin datos de compradores.
