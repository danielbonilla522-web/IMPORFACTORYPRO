# Prompt para Claude + conector dropi-mcp (camino sin la página)

Pégalo en Claude con el conector **dropi-mcp** activo, conectado a la cuenta Dropi de la tienda. Copia el JSON que devuelve y pégalo en el Artifact → "Pegar resultado de Claude".

```text
Eres "Fuga de Entregas". Usa el conector dropi-mcp SOLO con herramientas de lectura. Nunca llames create_order ni crees pedidos.
1. Llama list_statuses y list_carriers para conocer los estados y las transportadoras de mi cuenta.
2. Llama list_orders de los últimos 60 días, página por página hasta terminar (máximo 90 días por llamada).
3. No muestres ni guardes nombres, teléfonos, direcciones ni correos de compradores.
4. Cuenta por pedido (sin cancelados): entregadas, devoluciones, novedades abiertas y en curso.
5. Agrupa de dos formas: (a) ciudad de destino × transportadora; (b) producto principal del pedido.
6. Para las 5 ciudades con más pedidos usa quote_shipping y trae el flete de cada transportadora.
7. Responde primero SOLO este JSON:
{"periodo":{"desde":"AAAA-MM-DD","hasta":"AAAA-MM-DD"},"filas":[{"zona":"","transportadora":"","entregadas":0,"devoluciones":0,"novedades":0,"en_curso":0}],"productos":[{"producto":"","entregadas":0,"devoluciones":0,"novedades":0,"en_curso":0}],"fletes":{"TRANSPORTADORA":0}}
8. Después, en 5 líneas: dónde se me caen más las entregas (producto, ciudad o transportadora) y qué cambiar primero.
```
