/* La Constitución en tres libros · José M. Fernández, ABE/ASE Math Master Teacher, Harry S. Truman College — City Colleges of Chicago · CC BY-NC-SA 4.0
   Preferencias (letra grande, alto contraste), lectura en voz alta, comprobaciones de dos intentos y examen final. */
(function () {
  "use strict";
  var ES = (document.documentElement.lang || "es").slice(0, 2) === "es";
  function T(en, es) { return ES ? es : en; }
  var LETRAS = "abcdefgh";

  /* ---------- Preferencias ---------- */
  function guarda(k, v) { try { localStorage.setItem("constitucion-" + k, v); } catch (e) {} }
  function lee(k) { try { return localStorage.getItem("constitucion-" + k); } catch (e) { return null; } }
  function preferencia(clase, boton) {
    var on = lee(clase) === "1";
    document.body.classList.toggle(clase, on);
    if (boton) {
      boton.setAttribute("aria-pressed", on ? "true" : "false");
      boton.addEventListener("click", function () {
        on = !on; document.body.classList.toggle(clase, on);
        boton.setAttribute("aria-pressed", on ? "true" : "false"); guarda(clase, on ? "1" : "0");
      });
    }
  }
  preferencia("grande", document.getElementById("btn-grande"));
  preferencia("hc", document.getElementById("btn-contraste"));
  var lang = document.querySelectorAll("[data-idioma]");
  for (var i = 0; i < lang.length; i++) lang[i].addEventListener("click", function () { guarda("idioma", this.getAttribute("data-idioma")); });

  /* ---------- Lectura en voz alta ---------- */
  var voz = window.speechSynthesis, activo = null;
  function vozIdioma() {
    if (!voz) return null;
    var vs = voz.getVoices(), pref = ES ? "es" : "en", mejor = null;
    for (var i = 0; i < vs.length; i++) {
      if (vs[i].lang && vs[i].lang.toLowerCase().indexOf(pref) === 0) {
        if (!mejor) mejor = vs[i];
        if (/US/i.test(vs[i].lang)) { mejor = vs[i]; break; }
      }
    }
    return mejor;
  }
  function parar() {
    if (voz) voz.cancel();
    if (activo) { activo.setAttribute("aria-pressed", "false"); activo.textContent = activo.getAttribute("data-txt"); activo = null; }
  }
  var botones = document.querySelectorAll(".escuchar");
  for (var b = 0; b < botones.length; b++) {
    if (!voz) { botones[b].hidden = true; continue; }
    botones[b].setAttribute("data-txt", botones[b].textContent);
    botones[b].addEventListener("click", function () {
      var yo = this;
      if (activo === yo) { parar(); return; }
      parar();
      var sec = document.getElementById(yo.getAttribute("data-leer"));
      if (!sec) return;
      var copia = sec.cloneNode(true);
      var fuera = copia.querySelectorAll("button,.volver,figcaption,.sr-only,details");
      for (var k = 0; k < fuera.length; k++) fuera[k].remove();
      var texto = copia.textContent.replace(/\s+/g, " ").trim();
      var u = new SpeechSynthesisUtterance(texto);
      u.lang = ES ? "es-US" : "en-US"; u.rate = 0.95;
      var v = vozIdioma(); if (v) u.voice = v;
      u.onend = parar;
      activo = yo; yo.setAttribute("aria-pressed", "true"); yo.textContent = T("■ Stop", "■ Detener");
      voz.speak(u);
    });
  }
  window.addEventListener("beforeunload", function () { if (voz) voz.cancel(); });

  /* ---------- Utilidades ---------- */
  function el(tag, cls, html) { var e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; }
  function mezcla(a) { a = a.slice(); for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; }

  /* ---------- Comprobaciones: pista al primer error, solución al segundo ---------- */
  function comprobacion(caja) {
    var datos = JSON.parse(caja.querySelector("script[type='application/json']").textContent);
    var lista = caja.querySelector(".preguntas"), aciertos = 0, hechas = 0;
    var marcador = caja.querySelector(".marcador");
    function pinta() {
      marcador.textContent = T("Answered: " + hechas + " of " + datos.length + " · Correct on the first or second try: " + aciertos,
                               "Respondidas: " + hechas + " de " + datos.length + " · Acertadas al primer o segundo intento: " + aciertos);
    }
    datos.forEach(function (p, n) {
      var bloque = el("div", "pregunta");
      bloque.appendChild(el("p", "enunciado", LETRAS[n].toUpperCase() + ". " + p.q));
      var ops = el("div", "opciones"); ops.setAttribute("role", "group"); ops.setAttribute("aria-label", T("Answer choices", "Opciones de respuesta"));
      var aviso = el("p", "aviso"); aviso.setAttribute("aria-live", "polite");
      var intentos = 0, cerrada = false, dos = p.op.length === 2;
      p.op.forEach(function (texto, k) {
        var o = el("button", "opcion", "<span class='letra'>" + LETRAS[k] + ")</span><span>" + texto + "</span>");
        o.type = "button";
        o.addEventListener("click", function () {
          if (cerrada || o.disabled) return;
          intentos++;
          if (k === p.ok) {
            o.classList.add("correcta"); cerrada = true; aciertos++; hechas++;
            aviso.className = "aviso bien ver"; aviso.innerHTML = "<strong>" + T("Correct.", "Correcto.") + "</strong> " + p.exp;
          } else if (intentos === 1 && !dos) {
            o.classList.add("incorrecta"); o.disabled = true;
            aviso.className = "aviso pista ver"; aviso.innerHTML = "<strong>" + T("Not yet. Hint:", "Todavía no. Pista:") + "</strong> " + p.pista + " " + T("Try again.", "Inténtelo otra vez.");
          } else {
            o.classList.add("incorrecta"); cerrada = true; hechas++;
            ops.children[p.ok].classList.add("correcta");
            aviso.className = "aviso sol ver"; aviso.innerHTML = "<strong>" + T("The answer is " + LETRAS[p.ok] + ").", "La respuesta es la " + LETRAS[p.ok] + ").") + "</strong> " + p.exp;
          }
          if (cerrada) { var bs = ops.querySelectorAll("button"); for (var z = 0; z < bs.length; z++) bs[z].disabled = true; pinta(); }
        });
        ops.appendChild(o);
      });
      bloque.appendChild(ops); bloque.appendChild(aviso); lista.appendChild(bloque);
    });
    pinta();
  }
  var cajas = document.querySelectorAll(".compruebe[data-tipo='practica']");
  for (var c = 0; c < cajas.length; c++) comprobacion(cajas[c]);

  /* ---------- Examen final ---------- */
  var examen = document.getElementById("examen");
  if (examen) {
    var banco = JSON.parse(document.getElementById("banco").textContent);
    var caps = JSON.parse(document.getElementById("capitulos").textContent);
    var N = parseInt(examen.getAttribute("data-n"), 10) || 25;
    var zona = examen.querySelector(".preguntas"), resultado = document.getElementById("resultado");
    var actuales = [];
    function nuevo() {
      resultado.innerHTML = ""; resultado.hidden = true; zona.innerHTML = "";
      /* al menos dos preguntas de cada capítulo, el resto al azar */
      var porCap = {}, elegidas = [], resto = [];
      mezcla(banco).forEach(function (p) {
        porCap[p.cap] = porCap[p.cap] || 0;
        if (porCap[p.cap] < 2) { porCap[p.cap]++; elegidas.push(p); } else resto.push(p);
      });
      actuales = mezcla(elegidas.concat(resto.slice(0, Math.max(0, N - elegidas.length)))).slice(0, N);
      actuales.forEach(function (p, n) {
        var orden = mezcla(p.op.map(function (_, i) { return i; }));
        p._orden = orden; p._elegida = null;
        var bloque = el("div", "pregunta");
        bloque.appendChild(el("p", "enunciado", (n + 1) + ". " + p.q));
        var ops = el("div", "opciones"); ops.setAttribute("role", "radiogroup");
        orden.forEach(function (k, pos) {
          var o = el("button", "opcion", "<span class='letra'>" + LETRAS[pos] + ")</span><span>" + p.op[k] + "</span>");
          o.type = "button"; o.setAttribute("role", "radio"); o.setAttribute("aria-checked", "false");
          o.addEventListener("click", function () {
            if (examen.classList.contains("corregido")) return;
            var bs = ops.querySelectorAll("button");
            for (var z = 0; z < bs.length; z++) { bs[z].classList.remove("elegida"); bs[z].setAttribute("aria-checked", "false"); }
            o.classList.add("elegida"); o.setAttribute("aria-checked", "true"); p._elegida = k; cuenta();
          });
          ops.appendChild(o);
        });
        var aviso = el("p", "aviso");
        bloque.appendChild(ops); bloque.appendChild(aviso); zona.appendChild(bloque);
        p._bloque = bloque;
      });
      examen.classList.remove("corregido"); cuenta();
    }
    function cuenta() {
      var r = actuales.filter(function (p) { return p._elegida !== null; }).length;
      document.getElementById("cuenta").textContent = T("Answered: " + r + " of " + actuales.length, "Respondidas: " + r + " de " + actuales.length);
    }
    function corrige() {
      var faltan = actuales.filter(function (p) { return p._elegida === null; }).length;
      var msg = document.getElementById("msg-examen");
      if (faltan && !msg.getAttribute("data-avisado")) {
        msg.textContent = T("You have " + faltan + " unanswered question(s). Press “Check my test” again to check anyway.",
                            "Le faltan " + faltan + " pregunta(s) por responder. Pulse otra vez «Corregir el examen» para corregirlo de todos modos.");
        msg.setAttribute("data-avisado", "1"); return;
      }
      msg.textContent = ""; msg.removeAttribute("data-avisado");
      examen.classList.add("corregido");
      var bien = 0, tabla = {};
      actuales.forEach(function (p) {
        var ok = p._elegida === p.ok; if (ok) bien++;
        tabla[p.cap] = tabla[p.cap] || { b: 0, t: 0 }; tabla[p.cap].t++; if (ok) tabla[p.cap].b++;
        var bs = p._bloque.querySelectorAll(".opcion");
        p._orden.forEach(function (k, pos) {
          bs[pos].disabled = true;
          if (k === p.ok) bs[pos].classList.add("correcta");
          else if (k === p._elegida) bs[pos].classList.add("incorrecta");
        });
        var a = p._bloque.querySelector(".aviso");
        a.className = "aviso ver " + (ok ? "bien" : "sol");
        a.innerHTML = "<strong>" + (ok ? T("Correct.", "Correcto.") : T("Review:", "Repase:")) + "</strong> " + p.exp;
      });
      var pct = Math.round(100 * bien / actuales.length);
      var html = "<h2>" + T("Your result", "Su resultado") + ": " + bien + " / " + actuales.length + " (" + pct + " %)</h2>";
      html += "<p>" + (pct >= 70 ? T("Very good. You are ready for the official Constitution requirement module.", "Muy bien. Está preparado para el módulo oficial del requisito de la Constitución.")
                                 : T("Review the chapters where you missed the most, then take a new test: the questions change every time.", "Repase los capítulos donde más falló y haga un examen nuevo: las preguntas cambian cada vez.")) + "</p>";
      html += "<div class='tabla'><table><caption>" + T("Results by chapter", "Resultado por capítulo") + "</caption><thead><tr><th scope='col'>" + T("Chapter", "Capítulo") + "</th><th scope='col'>" + T("Correct", "Aciertos") + "</th><th scope='col'>" + T("What to do", "Qué hacer") + "</th></tr></thead><tbody>";
      Object.keys(tabla).sort(function (a, b) { return a - b; }).forEach(function (k) {
        var x = tabla[k], cap = caps[k];
        var accion = x.b === x.t ? T("Mastered", "Dominado") : "<a href='" + cap.url + "'>" + T("Review the chapter", "Repasar el capítulo") + "</a>";
        html += "<tr><td>" + k + ". " + cap.t + "</td><td>" + x.b + " / " + x.t + "</td><td>" + accion + "</td></tr>";
      });
      html += "</tbody></table></div><div class='botones'><button type='button' class='btn' id='otro'>" + T("Take a new test", "Hacer un examen nuevo") + "</button><button type='button' class='btn sec' onclick='window.print()'>" + T("Print my result", "Imprimir mi resultado") + "</button></div>";
      resultado.innerHTML = html; resultado.hidden = false;
      document.getElementById("otro").addEventListener("click", function () { nuevo(); examen.scrollIntoView(); });
      resultado.scrollIntoView();
    }
    document.getElementById("corregir").addEventListener("click", corrige);
    nuevo();
  }
})();

/* ---------- Videos: fachada de YouTube (el reproductor solo se carga al pulsar) ---------- */
(function () {
  "use strict";
  var botones = document.querySelectorAll(".video-play[data-yt]");
  for (var i = 0; i < botones.length; i++) {
    botones[i].addEventListener("click", function () {
      var id = this.getAttribute("data-yt");
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + encodeURIComponent(id) + "?autoplay=1&rel=0";
      f.title = this.getAttribute("data-titulo") || "YouTube";
      f.allow = "autoplay; encrypted-media; picture-in-picture; fullscreen";
      f.allowFullscreen = true;
      f.setAttribute("referrerpolicy", "strict-origin-when-cross-origin");
      this.parentNode.replaceChild(f, this);
      f.focus();
    });
  }
})();
