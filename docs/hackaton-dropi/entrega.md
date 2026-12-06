# Entrega Hackatón Dropi — Ruta Ganadora

> Borrador v1 (2026-12-06). Cifras de la cuenta proveedora IMPORSHOP Ecuador, pedidos creados del 2026-09-01 al 2026-11-30 (sync de Dropi en Imporchat).
> Antes de enviar: correr el Artifact en vivo con dropi-mcp y, si las cifras por provincia cambian, actualizar las marcadas con ⟳.
> Cada bloque está validado contra su límite con `validar.py`.

## TÍTULO (máx. 80)
Ruta Ganadora: la IA elige la transportadora que sí entrega en cada ciudad

## DESCRIPCIÓN (máx. 2.500)
Soy proveedor de Dropi en Ecuador. Del 1 de septiembre al 30 de noviembre de 2026 pasaron por mi cuenta 54.696 pedidos. Al cruzarlos por transportadora vi algo que nadie miraba: con una, 1 de cada 30 pedidos cae en novedad; con otra, 1 de cada 6. Mismos productos, mismo país, mismos 90 días.

El problema: la transportadora se elige por costumbre o por precio, nunca por cuánto entrega en la ciudad de destino. Y una novedad abierta es una devolución que todavía no ocurre.

Ruta Ganadora es un Artifact de Claude conectado al MCP de Dropi. Lee mis pedidos (list_statuses y list_orders), arma un tablero zona × transportadora con la efectividad real (entregadas ÷ entregadas + devoluciones + novedades abiertas) y marca con una estrella la ruta ganadora de cada zona: la de mayor valor esperado por pedido, que combina probabilidad de entrega, flete y costo de devolución. Después dice qué cambiar: en qué zonas pasar pedidos de una transportadora a otra, cuántas entregas extra gano al mes y qué pedidos por despachar conviene mover hoy.

Para no engañarse con zonas de pocos pedidos, mezcla cada zona con el promedio nacional de la transportadora y solo recomienda donde la ruta ganadora tiene un mínimo de pedidos. Solo recomienda cambios que suben entregas y utilidad a la vez.

Línea base real (mi cuenta, 90 días): efectividad real 79,2%. Servientrega 86,4% con 3,3% de novedades; Gintracom 72,2% con 15,8%; Laar 74,7%; Veloces 81,0%; Urbano 60,3%.

Escenario prudente (solo la mitad de los pedidos se puede mover y solo la mitad de la diferencia se atribuye a la transportadora): 79,2% → 81,0%, +186 pedidos entregados y 172 novedades menos por mes. ⟳

Funciona hoy: la lectura en vivo con el MCP, el tablero, la recomendación y el cálculo, más un prompt para Claude que entrega el mismo análisis en JSON. Es solo lectura: no crea ni modifica pedidos, no perfila compradores (decide por zona y transportadora, nunca por persona) y no guarda datos. El cambio de transportadora lo aprueba y lo hace una persona.

## P1 · ¿Cuánto mejora tus órdenes entregadas? (máx. 800)
Partida (mi cuenta, pedidos del 1-sep al 30-nov-2026): 30.831 resueltos = 24.416 entregados + 3.321 devoluciones + 3.094 novedades abiertas. Efectividad real 79,2% (≈8.139 entregas/mes).
Esperado: 81,0% (+186 entregas/mes) en escenario prudente; 82,8% (+373/mes) si toda la diferencia es de la transportadora. ⟳
Cálculo, por zona: entregas extra = pedidos de la transportadora actual × 50% movible × 50% atribuible × (efectividad de la ruta ganadora − efectividad actual), dividido para 3 meses.
Supuestos: el desempeño pasado se mantiene; la ruta ganadora cubre esa zona; la mitad de la diferencia puede ser de la zona y no de la transportadora.
Con ticket promedio de US$33, son ≈US$6.100 más al mes en ventas entregadas.

## P2 · ¿Qué problema de tu operación resuelve? (máx. 800)
Despacho miles de pedidos al mes y la transportadora se escoge por costumbre o por precio, no por cuánto entrega en la ciudad de destino. En mis datos reales del último trimestre, con Servientrega 1 de cada 30 pedidos cayó en novedad; con Gintracom o Laar, 1 de cada 6. Cada novedad es una llamada, un reintento y muchas veces una devolución: flete de ida y vuelta, producto que regresa a bodega y un cliente que no recibió. Cruzar más de 50.000 pedidos por zona y transportadora cada semana no lo hacía nadie. Ruta Ganadora lo hace en minutos y dice exactamente qué mover.

## P3 · ¿Qué tiene de nuevo? (máx. 800)
No es otro radar de novedades que avisa cuando el daño ya pasó: actúa antes de despachar. Cambia la pregunta de "¿qué transportadora es más barata?" a "¿con cuál se entrega más en esta ciudad?".
1) Efectividad real: cuenta las novedades abiertas como devoluciones en camino.
2) Suavizado: una zona con pocos pedidos se mezcla con el promedio nacional, para no decidir por casualidad.
3) Valor esperado: probabilidad de entrega × utilidad − flete − costo de devolución; solo recomienda si suben entregas y utilidad a la vez.
4) Decide por zona y transportadora, nunca por comprador.

## P4 · ¿Cómo usa la IA y el MCP? (máx. 800)
El MCP de Dropi pone los datos: list_statuses para entender los estados de mi cuenta y list_orders, página por página, para leer los pedidos del periodo. En el camino con el prompt, Claude además usa list_carriers y quote_shipping para traer el flete de cada transportadora por zona.
La IA hace lo que yo no podía hacer cada semana: interpreta estados distintos (entregado, novedad, devolución, en curso, por despachar), agrupa por destino y transportadora, calcula la probabilidad suavizada y el valor esperado, y explica qué cambiar en lenguaje simple para el equipo.
El Artifact lo construí con Claude y llama al MCP con mi propia sesión: sin llaves ni tokens a la vista.

## P5 · ¿Qué funciona hoy de verdad? (máx. 800)
Funciona hoy:
1) El Artifact en claude.ai que lee mis pedidos en vivo con el MCP de Dropi (list_statuses y list_orders), arma el tablero zona × transportadora, marca la ruta ganadora y calcula el impacto.
2) El prompt para Claude con el MCP que devuelve el mismo análisis en JSON para pegarlo en el Artifact.
3) La línea base: cifras reales agregadas de mi cuenta.
Simulado: la vista "Ejemplo por ciudad" usa números inventados para mostrar cómo se ve el tablero.
No automatizado a propósito: el cambio de transportadora lo hace una persona en Dropi. La herramienta no crea ni modifica pedidos.

## SOLUCIÓN (máx. 2.000) — tipo: Artifact o página · herramienta: Claude
Enlace: https://claude.ai/artifact/RdFnz42KCSNQAEmmWvQkeR
Cómo funciona:
1) Abres el Artifact en claude.ai con el conector dropi-mcp y pulsas "Conectar mi Dropi en vivo" → "Leer mis pedidos" (30, 60 o 90 días).
2) La página llama list_statuses y list_orders, solo lectura, con tu sesión.
3) Clasifica cada pedido: entregado, devolución, novedad, en curso o por despachar. No muestra ni guarda datos del comprador.
4) Arma el tablero zona × transportadora con la efectividad real y marca con ★ la ruta ganadora de cada zona.
5) Muestra qué cambiar, cuántas entregas extra da y qué pedidos por despachar conviene mover.
6) Los supuestos (utilidad, costo de devolución, flete, % movible, % atribuible) se editan y el impacto se recalcula al instante.
Sin la página: pegas en Claude el prompt incluido (usa también list_carriers y quote_shipping) y pegas el JSON que devuelve en el Artifact.

Ejemplo de solicitud:
"Lee mis pedidos de los últimos 60 días, agrúpalos por provincia y transportadora y dime qué cambiar para entregar más."

Resultado esperado:
Efectividad real 79,2% → 81,0%. +186 entregas y −172 novedades al mes.
Cambio principal: pasar a Servientrega pedidos que hoy van con Gintracom, Laar, Veloces y Urbano donde Servientrega tiene datos suficientes.
Tabla por provincia con la ★ en la ruta ganadora y lista de pedidos por despachar con su mejor ruta, sin datos de compradores. ⟳

## VIDEO (60 s, español, grabación de pantalla + voz)
| Tiempo | En pantalla | Voz |
|---|---|---|
| 0–8 s | Número grande: 54.696 pedidos · 1 de cada 30 vs 1 de cada 6 | "En 90 días pasaron 54.696 pedidos por mi cuenta de Dropi. Con una transportadora, 1 de cada 30 cae en novedad. Con otra, 1 de cada 6." |
| 8–18 s | Tabla por transportadora (Artifact, "Mi operación") | "La transportadora se elige por costumbre o por precio. Nadie mira cuánto entrega en cada ciudad. Y cada novedad es una devolución que todavía no ocurre." |
| 18–40 s | Clic en "Conectar mi Dropi en vivo" → "Leer mis pedidos" → aparece el tablero con ★ | "Esto es Ruta Ganadora: un Artifact de Claude conectado al MCP de Dropi. Lee mis pedidos en vivo y en segundos arma el tablero: cada provincia, cada transportadora, y la estrella marca la ruta que sí entrega. Abajo me dice qué mover y qué pedidos de hoy conviene cambiar." |
| 40–52 s | KPI: 79,2% → 81,0% · +186 · −172 | "En un escenario prudente paso de 79,2% a 81% de efectividad: 186 entregas más y 172 novedades menos cada mes." |
| 52–60 s | Pie de página "Solo lectura" | "Solo lectura, no crea pedidos y no perfila compradores. Funciona hoy. Ruta Ganadora: la transportadora que sí entrega." |

Notas de grabación: 1080p máx., MP4, sin música con derechos, sin nombres ni teléfonos de compradores en pantalla (el Artifact no los muestra; ojo con otras pestañas y notificaciones).
