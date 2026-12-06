# Hackatón Dropi (Hackathon MCP) — Fuga de Entregas

Entrega de GRUPO IMPOR para la Hackathon MCP de Dropi (cierre: 2026-12-14 12:00 m. hora Colombia).
Caso de dropshipper: tienda «Compra por» en Ecuador (Shopify + Dropi).

| Archivo | Qué es |
|---|---|
| `fuga-de-entregas.html` | La solución: Artifact que lee pedidos con el MCP de Dropi (solo lectura) y encuentra por dónde se caen las entregas (producto, ciudad o transportadora) y qué cambiar. Publicado: https://claude.ai/artifact/RdFnz42KCSNQAEmmWvQkeR |
| `entrega.md` | Todos los textos del formulario (título, descripción, 5 preguntas, solución, guion del video). |
| `validar.py` | Valida los límites de caracteres: `python3 validar.py entrega.md`. |
| `prompt-claude.md` | Prompt para Claude + conector `dropi-mcp` (camino sin la página). |
| `plan.tpl.html`, `build_plan.py`, `plan.html` | Plan de ataque (reglas, cronograma, rúbrica, textos con copiar). Regenerar con `python3 build_plan.py`. Publicado: https://claude.ai/artifact/3ittMJDzTZ8yskJUgr4qh8 |

Reglas clave (T&C del 2026-12-04): sin categorías, 2 premios (USD 2.700 / 1.400), una sola inscripción por persona,
cesión total de derechos del caso (num. 13), prohibido perfilar compradores o crear bases paralelas (num. 14 h),
prohibido crear órdenes de prueba (num. 14 f).

Línea base: tienda dropshipper «Compra por», pedidos creados 2026-09-01..2026-11-30 (sync de Dropi en Imporchat),
cifras agregadas sin datos de compradores. Por ciudad: conteo por ciudad de destino de las 12 ciudades con más pedidos.
La versión anterior (Ruta Ganadora, cuenta proveedora IMPORSHOP) quedó en el historial de git.
