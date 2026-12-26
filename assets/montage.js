/* Montages et petites constructions animés d'une page projet. Le SVG a ses propres boutons ; ici, ceux de la page (utiles sur téléphone),
   le plein écran, la copie du programme, et la pause automatique quand le montage n'est pas à l'écran. */
(function () {
  "use strict";
  document.querySelectorAll(".montage").forEach(function (sec) {
  var cadre = sec.querySelector(".mt-cadre"), f = cadre.querySelector("iframe");
  function svg() {
    try { var e = f.contentDocument && f.contentDocument.documentElement; return e && e.setCurrentTime ? e : null; } catch (_) { return null; }
  }
  sec.querySelectorAll("[data-nav]").forEach(function (b) {
    b.addEventListener("click", function () {
      var s = svg(), g = s && s.querySelector("#" + b.dataset.nav);
      if (g) g.dispatchEvent(new MouseEvent("click", { bubbles: true }));
    });
  });
  sec.querySelector(".mt-plein").addEventListener("click", function () {
    if (f.requestFullscreen) f.requestFullscreen().catch(function () { window.open(f.src, "_blank"); });
    else window.open(f.src, "_blank");
  });
  /* L'animation commence quand on arrive dessus, et se met en pause quand on s'en va. */
  var visible = false, demarre = false, jouait = true;
  function regler() {
    var s = svg();
    if (!s) return;
    if (visible) {
      if (!demarre) { demarre = true; s.setCurrentTime(0); }
      if (jouait) s.unpauseAnimations();
    } else {
      jouait = demarre ? !s.animationsPaused() : !matchMedia("(prefers-reduced-motion: reduce)").matches;
      s.pauseAnimations();
    }
  }
  f.addEventListener("load", regler);
  if ("IntersectionObserver" in window)
    new IntersectionObserver(function (e) {
      var v = e[e.length - 1].isIntersecting;
      if (v !== visible) { visible = v; regler(); }
    }, { threshold: 0.15 }).observe(cadre);
  var copier = sec.querySelector(".mt-copier"), code = sec.querySelector(".mt-code");
  if (copier) copier.addEventListener("click", function () {
    function dire(t) { copier.textContent = t; setTimeout(function () { copier.textContent = "Copier le programme"; }, 2500); }
    navigator.clipboard.writeText(code.textContent).then(function () { dire("Programme copié ✓"); }, function () {
      getSelection().selectAllChildren(code); dire("Sélectionné : Ctrl + C");
    });
  });
  });
})();
