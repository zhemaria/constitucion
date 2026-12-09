# La Constitución en tres libros · generador del sitio
# José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0
# Uso: python3 tools/construir.py   (desde la raíz del repositorio)
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import base
from base import T, p, ul, caja, tabla, json_seguro

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AUTOR = "José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago"
LIC = "https://creativecommons.org/licenses/by-nc-sa/4.0/"
ESCUDO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><rect x="3" y="3" width="34" height="34" rx="8" fill="#1d4e89"/>'
          '<path d="M11 13h18M11 20h18M11 27h12" stroke="#fff" stroke-width="3" stroke-linecap="round"/>'
          '<circle cx="29" cy="27" r="4" fill="#b8860b"/></svg>')


def nombre(lang, clave):
    """Nombres de archivo de cada idioma."""
    es = {"portada": "index.html", "cap": "capitulo-{}.html", "examen": "examen-final.html", "glosario": "glosario.html", "fuentes": "fuentes.html"}
    en = {"portada": "index.html", "cap": "chapter-{}.html", "examen": "final-test.html", "glosario": "glossary.html", "fuentes": "sources.html"}
    return (es if lang == "es" else en)[clave]


CLASE = ["libro-illinois"]


def pagina(lang, titulo, cuerpo, libro, otra_url, migas, clase=None, nivel="../../"):
    clase = CLASE[0] if clase is None else clase
    otro = "en" if lang == "es" else "es"
    return f"""<!DOCTYPE html>
<!-- {AUTOR} · Licencia CC BY-NC-SA 4.0 · {LIC} -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo} · {libro}</title>
<meta name="author" content="José M. Fernández">
<meta name="license" content="CC BY-NC-SA 4.0">
<link rel="license" href="{LIC}">
<link rel="alternate" hreflang="{otro}" href="{otra_url}">
<link rel="stylesheet" href="{nivel}comun/libro.css">
</head>
<body class="{clase}">
<a class="saltar" href="#contenido">{T("Skip to content", "Saltar al contenido")}</a>
<header class="barra"><div class="wrap">
<a class="marca" href="{nivel}{'es/' if lang == 'es' else ''}index.html">{ESCUDO}<span>{T("The Constitution in Three Books", "La Constitución en tres libros")}</span></a>
<button type="button" id="btn-grande" aria-pressed="false">A+ <span class="sr-only">{T("Larger text", "Letra más grande")}</span></button>
<button type="button" id="btn-contraste" aria-pressed="false">{T("High contrast", "Alto contraste")}</button>
<a class="boton" href="{otra_url}" lang="{otro}" data-idioma="{otro}">{'English' if lang == 'es' else 'Español'}</a>
</div></header>
<main id="contenido" class="wrap">
{migas}
{cuerpo}
</main>
<footer><div class="wrap">
<p>{libro} · {AUTOR}.</p>
<p>{T("Free educational material. Text by the author; photographs from the original 2022 book and Wikimedia Commons.", "Material educativo gratuito. Texto del autor; fotografías del libro original de 2022 y de Wikimedia Commons.")} <a href="{LIC}" rel="license">CC BY-NC-SA 4.0</a></p>
<p>{T("GED® is a registered trademark of the American Council on Education. This material is not affiliated with GED Testing Service or with the State of Illinois.", "GED® es una marca registrada del American Council on Education. Este material no está afiliado a GED Testing Service ni al estado de Illinois.")}</p>
</div></footer>
<script src="{nivel}comun/libro.js"></script>
</body>
</html>
"""


def escribir(ruta, texto):
    ruta = os.path.join(RAIZ, ruta)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(texto)


def mezcla_fija(preguntas, semilla):
    """Coloca la respuesta correcta en posiciones variadas, siempre igual para la misma pregunta."""
    return preguntas  # las posiciones ya están repartidas a mano en el contenido


# ---------------------------------------------------------------- Libro de Illinois
def libro(lang, config):
    base.LANG = lang
    cfg = config()
    CLASE[0] = cfg["clase"]
    caps = cfg["caps"]()
    LIBRO = cfg["titulo"]
    carpeta = f"{cfg['carpeta']}/{lang}/"
    otro = "en" if lang == "es" else "es"

    def url_otro(clave, n=None):
        base.LANG = otro
        u = "../" + otro + "/" + (nombre(otro, clave).format(n) if n else nombre(otro, clave))
        base.LANG = lang
        return u

    def migas(*items):
        partes = [f'<a href="../../{"es/" if lang == "es" else ""}index.html">{T("Library", "Biblioteca")}</a>']
        for txt, href in items:
            partes.append(f'<a href="{href}">{txt}</a>' if href else f'<span aria-current="page">{txt}</span>')
        return '<nav class="migas" aria-label="' + T("Breadcrumb", "Ruta") + '">' + " › ".join(partes) + "</nav>"

    # ---- Portada del libro
    items = "".join(f'<li><a href="{nombre(lang, "cap").format(c["n"])}"><span class="n">{c["n"]}</span><span><span class="t">{c["titulo"]}</span><span class="d">{c["desc"]}</span></span></a></li>' for c in caps)
    extras = (f'<li><a href="{nombre(lang, "examen")}"><span class="n">✓</span><span><span class="t">{T("Final test", "Examen final")}</span><span class="d">{T("25 questions from all the chapters, new every time, with your result by chapter.", "25 preguntas de todos los capítulos, nuevas cada vez, con su resultado por capítulo.")}</span></span></a></li>'
              f'<li><a href="{nombre(lang, "glosario")}"><span class="n">A–Z</span><span><span class="t">{T("Glossary", "Glosario")}</span><span class="d">{T("The key words of the book, explained.", "Las palabras clave del libro, explicadas.")}</span></span></a></li>'
              f'<li><a href="{nombre(lang, "fuentes")}"><span class="n">§</span><span><span class="t">{T("Sources and credits", "Fuentes y créditos")}</span><span class="d">{T("Where to read the official text and the data used in the book.", "Dónde leer el texto oficial y los datos que usa el libro.")}</span></span></a></li>')
    portada = f"""
<section class="cabecera" aria-labelledby="t-libro">
  <div class="num" aria-hidden="true">{cfg["sigla"]}</div>
  <div><p class="tipo">{cfg["tipo"]}</p><h1 id="t-libro">{LIBRO}</h1>
  <p>{cfg["intro"]}</p></div>
</section>
{cfg["figura"]}
{caja("", T("How to use this book", "Cómo usar este libro"), ul([
    T("Read the chapters in order. Each one ends with a short summary and a check.", "Lea los capítulos en orden. Cada uno termina con un resumen breve y una comprobación."),
    T("In the checks, if you make a mistake you get a hint and another try; if you miss again, you see the explanation.", "En las comprobaciones, si se equivoca recibe una pista y otra oportunidad; si vuelve a fallar, ve la explicación."),
    T("Use the <strong>Listen</strong> button to hear any section read aloud, and <strong>A+</strong> for larger text.", "Use el botón <strong>Escuchar</strong> para oír cualquier sección en voz alta, y <strong>A+</strong> para agrandar la letra."),
    cfg["ultimo_consejo"]]))}
<h2>{T("Contents", "Contenido")}</h2>
<ol class="indice-libro">{items}{extras}</ol>
"""
    escribir(carpeta + nombre(lang, "portada"), pagina(lang, T("Contents", "Contenido"), portada, LIBRO, url_otro("portada"), migas((LIBRO, None))))

    # ---- Capítulos
    banco, mapa_caps = [], {}
    for i, c in enumerate(caps):
        n = c["n"]
        idx = "".join(f'<li><a href="#{sid}">{st}</a></li>' for sid, st, _ in c["secciones"])
        idx += f'<li><a href="#recuerde">{T("Remember", "Para recordar")}</a></li><li><a href="#compruebe">{T("Check what you learned", "Compruebe lo aprendido")}</a></li>'
        secs = ""
        for k, (sid, st, html) in enumerate(c["secciones"], 1):
            secs += (f'<section class="seccion" id="{sid}" aria-labelledby="h-{sid}"><h2 id="h-{sid}"><span class="n">{k}</span>{st}'
                     f'<button type="button" class="escuchar" data-leer="{sid}" aria-pressed="false">🔊 {T("Listen", "Escuchar")}</button></h2>'
                     f'{html}<p class="volver"><a href="#indice">↑ {T("Back to the contents of this page", "Volver al índice de esta página")}</a></p></section>')
        recuerda = f'<section class="recuerda" id="recuerde" aria-labelledby="h-rec"><h2 id="h-rec">📌 {T("Remember", "Para recordar")}</h2>{ul(c["recuerda"])}</section>'
        comp = (f'<section class="compruebe" id="compruebe" data-tipo="practica" aria-labelledby="h-comp"><h2 id="h-comp">{T("Check what you learned", "Compruebe lo aprendido")}</h2>'
                f'<p>{T("Choose an answer. If it is not right, you get a hint and one more try.", "Elija una respuesta. Si no es la correcta, recibe una pista y otra oportunidad.")}</p>'
                f'<div class="preguntas"></div><p class="marcador" aria-live="polite"></p>'
                f'<script type="application/json">{json_seguro(c["preguntas"])}</script></section>')
        ant = caps[i - 1] if i > 0 else None
        sig = caps[i + 1] if i + 1 < len(caps) else None
        nav = '<nav class="navcap" aria-label="' + T("Chapters", "Capítulos") + '">'
        nav += (f'<a href="{nombre(lang, "cap").format(ant["n"])}"><span>← {T("Previous chapter", "Capítulo anterior")}</span>{ant["n"]}. {ant["titulo"]}</a>' if ant
                else f'<a href="{nombre(lang, "portada")}"><span>← {T("Back to", "Volver a")}</span>{T("Contents", "Contenido")}</a>')
        nav += (f'<a class="sig" href="{nombre(lang, "cap").format(sig["n"])}"><span>{T("Next chapter", "Capítulo siguiente")} →</span>{sig["n"]}. {sig["titulo"]}</a>' if sig
                else f'<a class="sig" href="{nombre(lang, "examen")}"><span>{T("Next", "Siguiente")} →</span>{T("Final test", "Examen final")}</a>')
        nav += "</nav>"
        cuerpo = f"""
<section class="cabecera" aria-labelledby="t-cap"><div class="num" aria-hidden="true">{n}</div>
<div><p class="tipo">{LIBRO} · {T("Chapter", "Capítulo")} {n}</p><h1 id="t-cap">{c["titulo"]}</h1><p>{c["desc"]}</p></div></section>
<nav class="en-pagina" id="indice" aria-labelledby="h-ind"><h2 id="h-ind">{T("On this page", "En esta página")}</h2><ol>{idx}</ol></nav>
{secs}{recuerda}{comp}{nav}"""
        escribir(carpeta + nombre(lang, "cap").format(n),
                 pagina(lang, f'{n}. {c["titulo"]}', cuerpo, LIBRO, url_otro("cap", n),
                        migas((LIBRO, nombre(lang, "portada")), (f'{T("Chapter", "Capítulo")} {n}', None))))
        mapa_caps[n] = {"t": c["titulo"], "url": nombre(lang, "cap").format(n) + "#indice"}
        for q in c["preguntas"]:
            banco.append(dict(q, cap=n))

    # ---- Examen final
    examen = f"""
<section class="cabecera" aria-labelledby="t-ex"><div class="num" aria-hidden="true">✓</div>
<div><p class="tipo">{LIBRO}</p><h1 id="t-ex">{T("Final test", "Examen final")}</h1>
<p>{T(f"25 questions chosen at random from the {len(caps)} chapters, at least two from each one. Answer them all, then press “Check my test.” You will see your result by chapter and a link to review what you missed.", f"25 preguntas elegidas al azar de los {len(caps)} capítulos, al menos dos de cada uno. Respóndalas todas y pulse «Corregir el examen». Verá su resultado por capítulo y un enlace para repasar lo que falló.")}</p></div></section>
<section class="compruebe" id="examen" data-n="25" aria-labelledby="h-ex2"><h2 id="h-ex2">{T("Questions", "Preguntas")}</h2>
<p id="cuenta" class="marcador" aria-live="polite"></p>
<div class="preguntas"></div>
<div class="botones"><button type="button" class="btn" id="corregir">{T("Check my test", "Corregir el examen")}</button></div>
<p id="msg-examen" class="marcador" aria-live="assertive"></p>
</section>
<section class="seccion" id="resultado" hidden aria-live="polite"></section>
<script type="application/json" id="banco">{json_seguro(banco)}</script>
<script type="application/json" id="capitulos">{json_seguro(mapa_caps)}</script>
<nav class="navcap"><a href="{nombre(lang, "cap").format(len(caps))}"><span>← {T("Previous", "Anterior")}</span>{len(caps)}. {caps[-1]["titulo"]}</a><a class="sig" href="{nombre(lang, "glosario")}"><span>{T("Next", "Siguiente")} →</span>{T("Glossary", "Glosario")}</a></nav>"""
    escribir(carpeta + nombre(lang, "examen"), pagina(lang, T("Final test", "Examen final"), examen, LIBRO, url_otro("examen"),
                                                     migas((LIBRO, nombre(lang, "portada")), (T("Final test", "Examen final"), None))))

    # ---- Glosario
    terminos = sorted(cfg["glosario"](), key=lambda x: x[0].lower().replace("á", "a").replace("é", "e").replace("í", "i").replace("ó", "o").replace("ú", "u"))
    filas = "".join(f'<dt id="g-{i}">{t}</dt><dd>{d}</dd>' for i, (t, d) in enumerate(terminos))
    glos = f"""
<section class="cabecera" aria-labelledby="t-gl"><div class="num" aria-hidden="true">A–Z</div>
<div><p class="tipo">{LIBRO}</p><h1 id="t-gl">{T("Glossary", "Glosario")}</h1><p>{T("The key words of the book, in alphabetical order.", "Las palabras clave del libro, en orden alfabético.")}</p></div></section>
<section class="seccion glosario" id="lista" aria-labelledby="h-gl"><h2 id="h-gl">{T("Terms", "Términos")}<button type="button" class="escuchar" data-leer="lista" aria-pressed="false">🔊 {T("Listen", "Escuchar")}</button></h2><dl>{filas}</dl></section>"""
    escribir(carpeta + nombre(lang, "glosario"), pagina(lang, T("Glossary", "Glosario"), glos, LIBRO, url_otro("glosario"),
                                                       migas((LIBRO, nombre(lang, "portada")), (T("Glossary", "Glosario"), None))))

    # ---- Fuentes
    fuentes = cfg["fuentes"]()
    escribir(carpeta + nombre(lang, "fuentes"), pagina(lang, T("Sources and credits", "Fuentes y créditos"), fuentes, LIBRO, url_otro("fuentes"),
                                                      migas((LIBRO, nombre(lang, "portada")), (T("Sources", "Fuentes"), None))))
    return len(banco)


# ---------------------------------------------------------------- Configuración de cada libro
def fuentes_illinois():
    LIBRO = T("The Illinois Constitution", "La Constitución de Illinois")
    return f"""
<section class="cabecera" aria-labelledby="t-fu"><div class="num" aria-hidden="true">§</div>
<div><p class="tipo">{LIBRO}</p><h1 id="t-fu">{T("Sources and credits", "Fuentes y créditos")}</h1></div></section>
<section class="seccion" id="texto" aria-labelledby="h-fu1"><h2 id="h-fu1">{T("The official text", "El texto oficial")}</h2>
{ul([T("<a href='https://www.ilga.gov/commission/lrb/conmain.htm' target='_blank' rel='noopener noreferrer'>Constitution of the State of Illinois</a>, Illinois General Assembly, Legislative Reference Bureau (complete official text, in English).", "<a href='https://www.ilga.gov/commission/lrb/conmain.htm' target='_blank' rel='noopener noreferrer'>Constitution of the State of Illinois</a>, Asamblea General de Illinois, Oficina de Referencia Legislativa (texto oficial completo, en inglés)."),
     T("<a href='https://www.ilga.gov/commission/lrb/conampro.htm' target='_blank' rel='noopener noreferrer'>Amendments and conventions proposed</a>, Illinois General Assembly (the list of every amendment since 1970 and its result).", "<a href='https://www.ilga.gov/commission/lrb/conampro.htm' target='_blank' rel='noopener noreferrer'>Amendments and conventions proposed</a>, Asamblea General de Illinois (la lista de todas las enmiendas desde 1970 y su resultado)."),
     T("<a href='https://www.illinoiscourts.gov/' target='_blank' rel='noopener noreferrer'>Illinois Courts</a> (courts, judicial districts, and circuits).", "<a href='https://www.illinoiscourts.gov/' target='_blank' rel='noopener noreferrer'>Tribunales de Illinois</a> (tribunales, distritos judiciales y circuitos)."),
     T("<a href='https://ilconstitution.org/' target='_blank' rel='noopener noreferrer'>ilconstitution.org</a>, the official portal of the Constitution requirement.", "<a href='https://ilconstitution.org/' target='_blank' rel='noopener noreferrer'>ilconstitution.org</a>, el portal oficial del requisito de la Constitución.")])}
<p>{T("The quotations of the Illinois Constitution are from the official text. The Spanish translations are the author’s.", "Las citas de la Constitución de Illinois proceden del texto oficial. Las traducciones al español son del autor.")}</p></section>
<section class="seccion" id="datos" aria-labelledby="h-fu2"><h2 id="h-fu2">{T("Data", "Datos")}</h2>
{ul([T("Population: U.S. Census Bureau, 2020 Census (12,812,508 people).", "Población: Oficina del Censo de los EE. UU., Censo de 2020 (12,812,508 habitantes)."),
     T("Judicial districts: Judicial Districts Act of 2021 (705 ILCS 23); 25 judicial circuits, according to the Illinois Courts.", "Distritos judiciales: Ley de Distritos Judiciales de 2021 (705 ILCS 23); 25 circuitos judiciales, según los Tribunales de Illinois."),
     T("Capitals: Illinois Department of Natural Resources, Vandalia State House State Historic Site.", "Capitales: Departamento de Recursos Naturales de Illinois, sitio histórico Vandalia State House."),
     T("The 1970 Constitution: Samuel W. Witwer, <em>Introduction to the 1970 Illinois Constitution</em>, Illinois General Assembly.", "La Constitución de 1970: Samuel W. Witwer, <em>Introduction to the 1970 Illinois Constitution</em>, Asamblea General de Illinois."),
     T("Data checked in December 2026.", "Datos comprobados en diciembre de 2026.")])}</section>
<section class="seccion" id="creditos" aria-labelledby="h-fu3"><h2 id="h-fu3">{T("About this book", "Sobre este libro")}</h2>
{p(T("This book updates and expands the Illinois unit of the author’s interactive book <em>Constitución de EE. UU.: breve visión histórica</em> (2022). It is the second of three books: the U.S. Constitution, the Illinois Constitution, and the flag.", "Este libro actualiza y amplía la unidad de Illinois del libro interactivo del autor <em>Constitución de EE. UU.: breve visión histórica</em> (2022). Es el segundo de tres libros: la Constitución de los EE. UU., la Constitución de Illinois y la bandera."),
   T("Author: " + AUTOR + ". The author used Claude, the AI from Anthropic, as a work tool to draft, program, and check the materials, and he reviews every page.", "Autor: " + AUTOR + ". El autor usó Claude, la inteligencia artificial de Anthropic, como herramienta de trabajo para redactar, programar y verificar los materiales, y revisa cada página."),
   T("Photographs: the original 2022 book and Wikimedia Commons (public domain or free licenses).", "Fotografías: libro original de 2022 y Wikimedia Commons (dominio público o licencias libres)."))}</section>"""


def cfg_illinois():
    import importlib, illinois_a, illinois_b, glosario_il
    for m in (illinois_a, illinois_b, glosario_il):
        importlib.reload(m)
    return dict(
        clase="libro-illinois", carpeta="illinois", sigla="IL",
        titulo=T("The Illinois Constitution", "La Constitución de Illinois"),
        tipo=T("Book 2 of 3", "Libro 2 de 3"),
        intro=T("How the state of Illinois governs itself: its history, its four constitutions, the rights it protects, and the three branches of its government.", "Cómo se gobierna el estado de Illinois: su historia, sus cuatro constituciones, los derechos que protege y los tres poderes de su gobierno."),
        figura=fig_portada(),
        ultimo_consejo=T("Finish with the final test. If you are getting your high school diploma in Illinois, read Chapter 10: it explains the Constitution requirement.", "Termine con el examen final. Si está sacando su diploma de secundaria en Illinois, lea el capítulo 10: explica el requisito de la Constitución."),
        caps=lambda: [illinois_a.cap1(), illinois_a.cap2(), illinois_a.cap3(), illinois_a.cap4(), illinois_a.cap5(),
                      illinois_b.cap6(), illinois_b.cap7(), illinois_b.cap8(), illinois_b.cap9(), illinois_b.cap10()],
        glosario=glosario_il.terminos, fuentes=fuentes_illinois)


def cfg_eeuu():
    import importlib, eeuu_a, eeuu_b, eeuu_c, glosario_us
    for m in (eeuu_a, eeuu_b, eeuu_c, glosario_us):
        importlib.reload(m)
    return dict(
        clase="libro-eeuu", carpeta="eeuu", sigla="US",
        titulo=T("The U.S. Constitution", "La Constitución de los EE. UU."),
        tipo=T("Book 1 of 3", "Libro 1 de 3"),
        intro=T("How the United States came to be and how it governs itself: from the world of the 15th century to the colonies, independence, the Constitution of 1787, and its 27 amendments.", "Cómo nacieron los Estados Unidos y cómo se gobiernan: del mundo del siglo XV a las colonias, la independencia, la Constitución de 1787 y sus 27 enmiendas."),
        figura=eeuu_a.fig_portada(),
        ultimo_consejo=T("Finish with the final test. Chapters 8 to 11 are the core of the GED® Social Studies civics questions.", "Termine con el examen final. Los capítulos 8 a 11 son el centro de las preguntas de educación cívica del examen de Estudios Sociales del GED®."),
        caps=lambda: [eeuu_a.cap1(), eeuu_a.cap2(), eeuu_a.cap3(), eeuu_a.cap4(), eeuu_b.cap5(), eeuu_b.cap6(), eeuu_b.cap7(),
                      eeuu_c.cap8(), eeuu_c.cap9(), eeuu_c.cap10(), eeuu_c.cap11()],
        glosario=glosario_us.terminos, fuentes=eeuu_c.fuentes)


def cfg_bandera():
    import importlib, bandera_svg, bandera_a, bandera_b, glosario_ba
    for m in (bandera_svg, bandera_a, bandera_b, glosario_ba):
        importlib.reload(m)
    return dict(
        clase="libro-bandera", carpeta="bandera", sigla="🇺🇸",
        titulo=T("The Flag", "La bandera"),
        tipo=T("Book 3 of 3", "Libro 3 de 3"),
        intro=T("The story of the flag, its symbols, the national anthem, the Pledge of Allegiance, the rules of the Flag Code, and the great question of Texas v. Johnson: when is burning a flag a protest protected by the First Amendment, and when can it be punished?", "La historia de la bandera, sus símbolos, el himno nacional, el Juramento de Lealtad, las reglas del Código de la Bandera y la gran pregunta de Texas contra Johnson: ¿cuándo quemar una bandera es una protesta protegida por la Primera Enmienda y cuándo se puede castigar?"),
        figura=bandera_a.fig_portada(),
        ultimo_consejo=T("Finish with the final test. Chapters 6 and 7 explain, step by step, the difference between protest and crime.", "Termine con el examen final. Los capítulos 6 y 7 explican, paso a paso, la diferencia entre protesta y delito."),
        caps=lambda: [bandera_a.cap1(), bandera_a.cap2(), bandera_a.cap3(), bandera_a.cap4(), bandera_b.cap5(), bandera_b.cap6(), bandera_b.cap7()],
        glosario=glosario_ba.terminos, fuentes=bandera_b.fuentes)


def fig_portada():
    return base.fig("capitolio-springfield.webp", T("The Illinois State Capitol in Springfield under a blue sky.", "El Capitolio del estado de Illinois en Springfield bajo un cielo azul."),
                    T("The State Capitol, Springfield.", "El Capitolio del estado, Springfield."))


# ---------------------------------------------------------------- Biblioteca (portada general)
def biblioteca(lang):
    base.LANG = lang
    pre = "" if lang == "en" else "../"
    libros = [
        ("eeuu", "🏛️", "#1f3a5f", T("The U.S. Constitution", "La Constitución de los EE. UU."),
         T("From the world of the 15th century to the 27 amendments: the colonies, independence, the Constitution, and the Bill of Rights.", "Del mundo del siglo XV a las 27 enmiendas: las colonias, la independencia, la Constitución y la Carta de Derechos."), f"{pre}eeuu/{lang}/index.html"),
        ("illinois", "⭐", "#1d4e89", T("The Illinois Constitution", "La Constitución de Illinois"),
         T("The history of the state, its four constitutions, the rights it protects, and its three branches of government.", "La historia del estado, sus cuatro constituciones, los derechos que protege y sus tres poderes."), f"{pre}illinois/{lang}/index.html"),
        ("bandera", "🇺🇸", "#9e2a2f", T("The Flag", "La bandera"),
         T("History, symbols, the rules of the Flag Code, the Pledge, and Texas v. Johnson.", "Historia, simbología, las reglas del Código de la Bandera, el Juramento y el caso Texas contra Johnson."), f"{pre}bandera/{lang}/index.html")]
    tarjetas = ""
    for k, ico, col, tit, d, url in libros:
        estado = (f'<span class="estado" style="background:#e6f4ec;color:#1c6b3f">{T("Available", "Disponible")}</span>' if url
                  else f'<span class="estado" style="background:#eef1f6;color:#4a5563">{T("Coming soon", "Próximamente")}</span>')
        interior = f'<div class="tapa" style="background:{col}" aria-hidden="true">{ico}</div><div class="cuerpo"><h2>{tit}</h2><p>{d}</p>{estado}</div>'
        tarjetas += f'<a class="libro activo" href="{url}">{interior}</a>' if url else f'<div class="libro pronto">{interior}</div>'
    cuerpo = f"""
<section class="cabecera" aria-labelledby="t-bib"><div class="num" aria-hidden="true">3</div>
<div><p class="tipo">{T("Free library · English and Spanish", "Biblioteca gratuita · Inglés y español")}</p>
<h1 id="t-bib">{T("The Constitution in Three Books", "La Constitución en tres libros")}</h1>
<p>{T("To understand how the United States and Illinois govern themselves, and to prepare for the GED® Social Studies test and the Illinois Constitution requirement.", "Para entender cómo se gobiernan los Estados Unidos e Illinois, y para prepararse para el examen de Estudios Sociales del GED® y el requisito de la Constitución de Illinois.")}</p></div></section>
<div class="libros">{tarjetas}</div>
{caja("dato", T("Who these books are for", "Para quién son estos libros"), p(T("For adults who are studying for the GED® or the HiSET®, for students who must meet the Illinois Constitution requirement, and for anyone who wants to know their rights. Free, with no sign-up, on any device.", "Para adultos que estudian para el GED® o el HiSET®, para estudiantes que deben cumplir el requisito de la Constitución de Illinois y para cualquier persona que quiera conocer sus derechos. Gratis, sin registro y en cualquier dispositivo.")))}
"""
    migas = ""
    html = pagina(lang, T("Library", "Biblioteca"), cuerpo, T("The Constitution in Three Books", "La Constitución en tres libros"),
                  ("es/index.html" if lang == "en" else "../index.html"), migas, clase="", nivel=pre)
    if lang == "en":
        # idioma del navegador: si es español y no hay preferencia guardada, abre la versión en español
        html = html.replace("</head>", "<script>(function(){var g=null;try{g=localStorage.getItem('constitucion-idioma');}catch(e){}if(g==='en')return;var l=(navigator.languages&&navigator.languages[0])||navigator.language||'';if(g==='es'||/^es\\b/i.test(l))location.replace('es/');})();</script>\n</head>")
    escribir(("index.html" if lang == "en" else "es/index.html"), html)


if __name__ == "__main__":
    for L in ("es", "en"):
        n1 = libro(L, cfg_eeuu)
        n = libro(L, cfg_illinois)
        n3 = libro(L, cfg_bandera)
        biblioteca(L)
        print(L, "preguntas en el banco: EE. UU.", n1, "· Illinois", n, "· Bandera", n3)
