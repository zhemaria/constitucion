# La Constitución en tres libros · herramientas comunes del generador
# José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0
import json, html as H

LANG = "es"


def T(en, es):
    """Devuelve el texto en el idioma que se está construyendo."""
    return es if LANG == "es" else en


def esc(s):
    return H.escape(s, quote=True)


def caja(tipo, titulo, cuerpo):
    return f'<div class="caja {tipo}"><strong>{titulo}</strong>{cuerpo}</div>'


def p(*parrafos):
    return "".join(f"<p>{x}</p>" for x in parrafos)


def ul(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ul{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


def ol(items, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f"<ol{c}>" + "".join(f"<li>{i}</li>" for i in items) + "</ol>"


def linea(items):
    return '<ol class="linea">' + "".join(f"<li><b>{a}</b> · {b}</li>" for a, b in items) + "</ol>"


def tabla(titulo, cabeza, filas):
    h = "".join(f'<th scope="col">{c}</th>' for c in cabeza)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
    return f'<div class="tabla"><table><caption>{titulo}</caption><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


def fig(img, alt, pie):
    return (f'<figure><img src="../../comun/img/{img}" alt="{esc(alt)}" loading="lazy" decoding="async">'
            f'<figcaption>{pie}</figcaption></figure>')


def cita(original, traduccion, fuente):
    """Cita de un documento. En inglés se muestra el original; en español, la traducción con el original plegado."""
    if LANG == "en":
        return f'<blockquote class="cita">{original}<span class="fuente">{fuente}</span></blockquote>'
    return (f'<blockquote class="cita">{traduccion}<span class="fuente">{fuente} · Traducción del libro.</span>'
            f'<details><summary>Ver el texto original en inglés</summary><p lang="en">{original}</p></details></blockquote>')


def tres(a, b, c):
    return '<div class="tres">' + "".join(f"<div><h4>{t}</h4><p>{d}</p></div>" for t, d in (a, b, c)) + "</div>"


def cifras(items):
    return '<div class="cifras">' + "".join(f'<div class="cifra"><b>{n}</b><span>{d}</span></div>' for n, d in items) + "</div>"


def Q(q, op, ok, pista, exp):
    """Pregunta de opción múltiple: op es la lista de opciones, ok el índice de la correcta."""
    return {"q": q, "op": op, "ok": ok, "pista": pista, "exp": exp}


def json_seguro(obj):
    return json.dumps(obj, ensure_ascii=False).replace("</", "<\\/")
