# Entrega Hackatón Dropi — Fuga de Entregas

> Borrador v2 (2026-12-06). Caso de dropshipper: mi tienda en Ecuador (Shopify + Dropi), pedidos creados del 2026-09-01 al 2026-11-30, cifras agregadas sin datos de compradores (sincronización de Dropi).
> Antes de enviar: correr el Artifact en vivo con dropi-mcp desde la cuenta Dropi de esta tienda y, si las cifras cambian, actualizar las marcadas con ⟳.
> Cada bloque está validado contra su límite con `validar.py`.

## TÍTULO (máx. 80)
Fuga de Entregas: la IA encuentra dónde se te caen los pedidos y qué cambiar

## DESCRIPCIÓN (máx. 2.500)
Soy dropshipper en Ecuador. Del 1 de septiembre al 30 de noviembre de 2026 mi tienda creó 3.588 pedidos en Dropi. De los 2.266 que ya terminaron su viaje, 797 volvieron como devolución: 35%. Solo en flete de vuelta pagué US$5.630.

Yo culpaba a la transportadora, como casi todos. Cambiaba de una a otra por intuición y nada mejoraba.

Fuga de Entregas es un Artifact de Claude conectado al MCP de Dropi. Lee mis pedidos (list_statuses y list_orders, solo lectura), calcula la efectividad real (entregadas ÷ entregadas + devoluciones + novedades abiertas) y separa la fuga en tres palancas: qué vendo (producto), a dónde lo envío (ciudad) y con quién lo envío (transportadora). Para cada una mide cuántas entregas recupero si la corrijo y dice qué cambiar primero.

Lo que encontró en mis datos reales me cambió la estrategia:
1) La transportadora casi no explica mi problema: Laar entrega 66,0%, Gintracom 64,5% y Servientrega 60,1%. Solo 6 puntos de distancia.
2) El producto sí: entre mi mejor y mi peor producto hay 36 puntos. Unas gafas bluetooth y un suplemento regresan 1 de cada 2 con cualquier transportadora; otro producto regresa 1 de cada 7. Con US$20 de utilidad por entrega, las gafas pierden plata en cada pedido despachado, antes de la publicidad. ⟳
3) Hay bolsillos por ciudad: en Esmeraldas, Servientrega entregó 3 de 14 y Gintracom 16 de 19. ⟳

Cómo decide: mezcla cada grupo con el promedio de la tienda para no engañarse con pocos pedidos, exige un mínimo de pedidos y calcula el valor por pedido despachado (probabilidad de entrega × utilidad − flete − devolución × flete de vuelta). Solo recomienda cambios que suben entregas y utilidad a la vez.

Escenario prudente (solo la mitad del volumen se puede mover): efectividad real de 63,9% a 66,2%, +18 pedidos entregados y 18 devoluciones menos cada mes, ≈US$470 más de utilidad mensual. En el escenario completo: 69,2% y +40 entregas al mes. ⟳

Funciona hoy: la lectura en vivo con el MCP, el diagnóstico, el semáforo de productos, el mapa ciudad × transportadora y el cálculo, más un prompt para Claude que entrega el mismo análisis en JSON. No crea ni modifica pedidos, no perfila compradores (decide por producto, ciudad y transportadora, nunca por persona) y no guarda datos. Los cambios los aprueba y los hace una persona.

## P1 · ¿Cuánto mejora tus órdenes entregadas? (máx. 800)
Partida (mi tienda, pedidos del 1-sep al 30-nov-2026): 2.266 resueltos = 1.447 entregados + 797 devoluciones + 22 novedades abiertas. Efectividad real 63,9% (≈483 entregas/mes).
Esperado: 66,2% (+18 entregas/mes, −18 devoluciones/mes) en escenario prudente; 69,2% (+40/mes) en el escenario completo. ⟳
Cálculo: por cada producto en rojo, entregas extra = sus pedidos resueltos × 50% movible × (efectividad de mis productos en verde, 68,3%, − la suya). Más el cambio de transportadora por ciudad: pedidos × 50% movible × 50% atribuible × diferencia. Todo dividido para 3 meses.
Supuestos: el desempeño pasado se mantiene y el presupuesto que saco de un producto en rojo vende productos en verde. Cada entrega recuperada evita ≈US$7 de flete de vuelta.

## P2 · ¿Qué problema de tu operación resuelve? (máx. 800)
En contra entrega, lo que no se entrega se paga dos veces: flete de ida y flete de vuelta. En mi tienda, 35% de lo despachado volvió como devolución y solo el flete de vuelta me costó US$5.630 en 90 días. Como casi todo dropshipper, yo culpaba a la transportadora y cambiaba por intuición. Nunca supe si el problema era la transportadora, la ciudad o el producto, porque cruzar miles de pedidos por esas tres cosas cada semana no lo hace nadie a mano. Fuga de Entregas lo hace en minutos, me dice dónde está la fuga y qué cerrar primero. En mi caso no era la transportadora: eran dos productos.

## P3 · ¿Qué tiene de nuevo? (máx. 800)
No es otro tablero de estados ni otro radar de novedades que avisa cuando el daño ya pasó. Responde la pregunta que nadie responde con datos: ¿por qué no entrego? ¿Es el producto, la ciudad o la transportadora?
1) Diagnóstico por palancas: mide cuántas entregas recupero corrigiendo cada una y las ordena.
2) Efectividad real: cuenta las novedades abiertas como devoluciones en camino.
3) Suavizado: un grupo con pocos pedidos se mezcla con el promedio de la tienda, para no decidir por casualidad.
4) Valor por pedido despachado: muestra qué productos pierden plata en cada envío, antes de la publicidad.
5) Decide por producto, ciudad y transportadora, nunca por comprador.

## P4 · ¿Cómo usa la IA y el MCP? (máx. 800)
El MCP de Dropi pone los datos: list_statuses para entender los estados de mi cuenta y list_orders, página por página, para leer los pedidos del periodo con su producto, ciudad y transportadora. En el camino con el prompt, Claude además usa list_carriers y quote_shipping para traer el flete de cada transportadora por ciudad.
La IA hace lo que yo no podía hacer cada semana: interpreta estados distintos (entregado, novedad, devolución, en curso, por despachar), cruza producto, ciudad y transportadora, calcula la probabilidad suavizada y el valor por pedido, y explica en lenguaje simple qué cambiar primero.
El Artifact lo construí con Claude y llama al MCP con mi propia sesión: sin llaves ni tokens a la vista.

## P5 · ¿Qué funciona hoy de verdad? (máx. 800)
Funciona hoy:
1) El Artifact en claude.ai que lee mis pedidos en vivo con el MCP de Dropi (list_statuses y list_orders), hace el diagnóstico por producto, ciudad y transportadora, muestra el semáforo de productos y el mapa ciudad × transportadora y calcula el impacto.
2) El prompt para Claude con el MCP que devuelve el mismo análisis en JSON para pegarlo en el Artifact.
3) La vista "Mi tienda": cifras reales agregadas de mis pedidos de 90 días, sin datos de compradores.
No automatizado a propósito: pausar un producto, mover pauta o cambiar de transportadora lo decide y lo hace una persona. La herramienta no crea ni modifica pedidos.

## SOLUCIÓN (máx. 2.000) — tipo: Artifact o página · herramienta: Claude
Enlace: https://claude.ai/artifact/RdFnz42KCSNQAEmmWvQkeR
Cómo funciona:
1) Abres el Artifact en claude.ai con el conector dropi-mcp y pulsas "Conectar mi Dropi en vivo" → "Leer mis pedidos" (30, 60 o 90 días).
2) La página llama list_statuses y list_orders, solo lectura, con tu sesión.
3) Clasifica cada pedido: entregado, devolución, novedad, en curso o por despachar. No muestra ni guarda datos del comprador.
4) Diagnóstico: tres barras dicen cuántas entregas recuperas al mes corrigiendo el producto, la ciudad o la transportadora, y cuál es tu fuga principal.
5) Semáforo de productos (escalar, vigilar, frenar) con el valor por pedido despachado, y mapa ciudad × transportadora con ★ en la ruta ganadora.
6) "Qué cambiar": lista ordenada por entregas recuperadas, con el antes y el después.
7) Los supuestos (utilidad, flete, flete de vuelta, % movible) se editan y todo se recalcula al instante. Un botón oculta los nombres de producto para presentar.
Sin la página: pegas en Claude el prompt incluido (usa también list_carriers y quote_shipping) y pegas el JSON que devuelve en el Artifact.

Ejemplo de solicitud:
"Lee mis pedidos de los últimos 90 días y dime por qué no estoy entregando: ¿producto, ciudad o transportadora? ¿Qué cambio primero?"

Resultado esperado:
Efectividad real 63,9% → 66,2%. +18 entregas y −18 devoluciones al mes.
Fuga principal: producto (36 puntos entre el mejor y el peor). Transportadora: solo 6 puntos.
Primero: frenar dos productos que regresan 1 de cada 2 y pasar su pauta a los productos en verde. Después, en Quito pasar pedidos a Gintracom y en Guayaquil a Laar. ⟳

## VIDEO (60 s, español, grabación de pantalla + voz)
| Tiempo | En pantalla | Voz |
|---|---|---|
| 0–8 s | Número grande: 797 devoluciones · US$5.630 en flete de vuelta | "En 90 días, 797 pedidos de mi tienda volvieron como devolución. Solo en flete de vuelta pagué 5.630 dólares." |
| 8–16 s | Barras por transportadora: 66% · 64,5% · 60% | "Yo culpaba a la transportadora y cambiaba por intuición. Pero entre las tres hay apenas 6 puntos." |
| 16–38 s | Clic en "Conectar mi Dropi en vivo" → "Leer mis pedidos" → aparece el diagnóstico | "Esto es Fuga de Entregas: un Artifact de Claude conectado al MCP de Dropi. Lee mis pedidos en vivo y separa la fuga en tres: producto, ciudad y transportadora. Mi fuga era el producto: dos productos regresan uno de cada dos con cualquier transportadora." |
| 38–52 s | KPI: 63,9% → 66,2% · +18 · −18, y la tabla "Qué cambiar" | "Frenando esos dos y ajustando la transportadora en dos ciudades, en un escenario prudente paso de 63,9 a 66,2%: 18 entregas más cada mes." |
| 52–60 s | Pie de página "Solo lectura" | "Solo lectura, no crea pedidos y no perfila compradores. Funciona hoy. Fuga de Entregas." |

Notas de grabación: 1080p máx., MP4, sin música con derechos, sin nombres ni teléfonos de compradores en pantalla (el Artifact no los muestra; ojo con otras pestañas y notificaciones). Si no quieres mostrar tus productos, activa "Ocultar nombres de producto" antes de grabar.
