"""Genera examen.html (sin respuestas), examen_resuelto.html (con respuestas marcadas) y respuestas.html desde preguntas.md.
Uso: python3 imprimible/generar.py
"""
import html
import re
from pathlib import Path

DIR = Path(__file__).parent      # salida
ROOT = DIR.parent                 # preguntas.md e img/

CSS = """
@page { size: A4; margin: 1.5cm; }
body { font-family: Arial, Helvetica, sans-serif; font-size: 15pt; line-height: 1.35; color: #000; }
h1 { font-size: 20pt; margin: 0 0 .3em; }
.sub { margin: 0 0 1em; }
.q { break-inside: avoid; page-break-inside: avoid; margin: 0 0 .9em; padding-bottom: .5em; border-bottom: 1px solid #ccc; }
.q p { margin: 0 0 .3em; font-weight: bold; }
.q img { display: block; height: 3cm; margin: .2em 0 .4em 1.5em; }
.q ul { list-style: none; margin: 0; padding-left: 1.5em; }
.q li { margin: .2em 0; }
.q li.ok { font-weight: bold; }
table { border-collapse: collapse; width: 100%; }
td, th { border: 1px solid #999; padding: .25em .5em; vertical-align: top; text-align: left; }
tr { break-inside: avoid; page-break-inside: avoid; }
td.n, td.l { white-space: nowrap; font-weight: bold; text-align: center; }
"""


def parse(text):
    qs = []
    for line in text.splitlines():
        if m := re.match(r"## (\d+)\. (.+)", line):
            qs.append({"n": int(m[1]), "q": m[2], "img": None, "opts": []})
        elif m := re.match(r"!\[(.*)\]\((.+)\)", line):
            qs[-1]["img"] = (m[1], m[2])
        elif m := re.match(r"- (?:\[(x|-)\] )?([a-z])\) (.+)", line):
            qs[-1]["opts"].append({"mark": m[1], "letra": m[2], "texto": m[3]})
    return qs


def page(title, body):
    return (f"<!doctype html><html lang='es'><head><meta charset='utf-8'>"
            f"<title>{title}</title><style>{CSS}</style></head><body>{body}</body></html>")


def opcion(o, marcado):
    t = f"{o['letra']}) {html.escape(o['texto'])}"
    if marcado and o["mark"] == "x":
        return f"<li class='ok'>☒ {t}</li>"
    return f"<li>☐ {t}</li>"


def examen(qs, marcado=False):
    e = html.escape
    out = ["<h1>Examen de manejo – " + ("Resuelto" if marcado else "Práctica") + "</h1>",
           "<p class='sub'>" + ("Las respuestas correctas están marcadas en negrita."
                                if marcado else "Marcá con una cruz la opción correcta.") + "</p>"]
    for q in qs:
        out.append(f"<div class='q'><p>{q['n']}. {e(q['q'])}</p>")
        if q["img"]:
            out.append(f"<img src='../{e(q['img'][1])}' alt='{e(q['img'][0])}'>")
        out.append("<ul>" + "".join(opcion(o, marcado) for o in q["opts"]) + "</ul></div>")
    return page("Examen de manejo" + (" – Resuelto" if marcado else ""), "".join(out))


def respuestas(qs):
    e = html.escape
    rows = []
    for q in qs:
        ok = [o for o in q["opts"] if o["mark"] == "x"]
        if ok:
            letra, texto = ok[0]["letra"], e(ok[0]["texto"])
        else:
            no = ", ".join(o["letra"] for o in q["opts"] if o["mark"] == "-")
            letra, texto = "?", f"No es: {no}" if no else "Sin confirmar"
        rows.append(f"<tr><td class='n'>{q['n']}</td><td class='l'>{letra}</td><td>{texto}</td></tr>")
    body = ("<h1>Examen de manejo – Respuestas</h1>"
            "<table><tr><th>Nº</th><th>Rta</th><th>Opción correcta</th></tr>"
            + "".join(rows) + "</table>")
    return page("Respuestas", body)


if __name__ == "__main__":
    src = (ROOT / "preguntas.md").read_text(encoding="utf-8")
    qs = parse(src)
    # chequeo: no se pierde ninguna pregunta ni opción
    assert len(qs) == src.count("\n## "), "preguntas sin parsear"
    for q in qs:
        assert len(q["opts"]) >= 2, f"pregunta {q['n']} sin opciones"
        assert not q["img"] or (ROOT / q["img"][1]).exists(), f"falta imagen {q['img'][1]}"
    (DIR / "examen.html").write_text(examen(qs), encoding="utf-8")
    (DIR / "examen_resuelto.html").write_text(examen(qs, marcado=True), encoding="utf-8")
    (DIR / "respuestas.html").write_text(respuestas(qs), encoding="utf-8")
    print(f"{len(qs)} preguntas, {sum(1 for q in qs if q['img'])} con imagen")
