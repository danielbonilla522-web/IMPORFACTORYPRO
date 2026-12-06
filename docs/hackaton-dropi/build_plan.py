"""Genera plan.html (plan de ataque del Hackatón Dropi) a partir de entrega.md."""
import html, pathlib, re

AQUI = pathlib.Path(__file__).parent
md = (AQUI / "entrega.md").read_text(encoding="utf-8")
LIM = {"TÍTULO": 80, "DESCRIPCIÓN": 2500, "P1": 800, "P2": 800, "P3": 800, "P4": 800, "P5": 800, "SOLUCIÓN": 2000}

bloques = []
for s in re.split(r"^## ", md, flags=re.M)[1:]:
    head, _, body = s.partition("\n")
    key = next((k for k in LIM if head.startswith(k)), None)
    if not key:
        continue
    body = body.strip().replace(" ⟳", "")
    nombre = head.split("(máx")[0].strip().rstrip("—").strip()
    bloques.append((key, nombre, body, LIM[key]))

tarjetas = "\n".join(
    f'<div class="tx"><div class="txh"><h3>{html.escape(n)}</h3><span class="cnt">{len(b)} / {lim}</span>'
    f'<button data-t="t{i}">Copiar</button></div><pre id="t{i}">{html.escape(b)}</pre></div>'
    for i, (k, n, b, lim) in enumerate(bloques)
)

video = re.search(r"## VIDEO.*?\n(\|.*?)\n\n", md, re.S).group(1)
filas = [l for l in video.splitlines()[2:] if l.startswith("|")]
video_html = "".join(
    "<tr>" + "".join(f"<td>{html.escape(c.strip().strip(chr(34)))}</td>" for c in l.strip("|").split("|")) + "</tr>"
    for l in filas
)

tpl = (AQUI / "plan.tpl.html").read_text(encoding="utf-8")
out = tpl.replace("{{TEXTOS}}", tarjetas).replace("{{VIDEO}}", video_html)
(AQUI / "plan.html").write_text(out, encoding="utf-8")
print("plan.html", len(out), "bytes,", len(bloques), "bloques")
