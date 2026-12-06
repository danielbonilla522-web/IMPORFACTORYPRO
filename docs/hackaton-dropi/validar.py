"""Valida los límites de caracteres de la entrega del Hackatón Dropi (T&C 8.2)."""
import re, sys, pathlib
LIM = {"TÍTULO": 80, "DESCRIPCIÓN": 2500, "P1": 800, "P2": 800, "P3": 800, "P4": 800, "P5": 800, "SOLUCIÓN": 2000}
txt = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "entrega.md").read_text(encoding="utf-8")
secs = re.split(r"^## ", txt, flags=re.M)[1:]
ok = True
for s in secs:
    head, _, body = s.partition("\n")
    key = next((k for k in LIM if head.startswith(k)), None)
    if not key:
        continue
    body = body.strip()
    if key == "SOLUCIÓN":
        body = body  # el enlace también cuenta
    body = body.replace(" ⟳", "")
    n = len(body)
    flag = "OK " if n <= LIM[key] else "PASA"
    ok &= n <= LIM[key]
    print(f"{flag} {key:12s} {n:5d} / {LIM[key]}")
if "VIDEO" in txt:
    voz = re.findall(r'\| "(.+?)" \|', txt)
    w = sum(len(v.split()) for v in voz)
    print(f"Video: {w} palabras habladas (≈ {w/2.5:.0f} s a 150 palabras/min)")
sys.exit(0 if ok else 1)
