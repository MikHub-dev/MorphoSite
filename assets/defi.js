/* defi.js — le « Défi » de chaque projet MorphoSite : l'élève rend un texte + des liens, Claude le corrige (note sur 20, pistes).
   Serveur : Worker « routinesite-suivi », routes /defi/envoyer et /defi/etat (voir RoutineSite/worker/src/defis.js).
   L'élève s'identifie avec son code 👤 (sessionStorage « famzak:eleve », posé par famzak-progres.js).
   Tout texte venu du serveur est inséré avec textContent : jamais de HTML. */
(function () {
  "use strict";
  var racine = document.getElementById("defi");
  if (!racine) return;
  var N = Number(racine.dataset.n), TITRE = racine.dataset.titre || "";
  var URL_SUIVI = "https://routinesite-suivi.mikhub-dev.workers.dev";
  var MAX_LIENS = 5, MIN_TEXTE = 20, MAX_TEXTE = 8000;
  var CLE_BROUILLON = "morphodefi:brouillon:" + N;   // hors du préfixe « famzak:morpho: » : le brouillon reste sur l'appareil
  var zoneForm = racine.querySelector(".defi-form"), zoneEtat = racine.querySelector(".defi-etat");
  var texte = racine.querySelector("textarea"), liensBox = racine.querySelector(".defi-liens"), bouton = racine.querySelector(".defi-envoyer");
  var msg = racine.querySelector(".defi-msg"), compteur = racine.querySelector(".defi-compte"), ajout = racine.querySelector(".defi-ajout");
  var minuterie = null, enVol = false;

  function session() {
    try { var s = JSON.parse(sessionStorage.getItem("famzak:eleve")); if (s && s.code && s.classe) return s; } catch (e) {}
    try { var r = JSON.parse(sessionStorage.getItem("routinesite:code")); if (r && r.code && r.classe) return { classe: r.classe, code: String(r.code).toUpperCase().replace(/[^A-Z0-9]/g, "") }; } catch (e) {}
    return null;
  }
  function appeler(chemin, corps) {
    return fetch(URL_SUIVI + chemin, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(corps) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (d) { if (!r.ok) throw new Error(d.erreur || "Erreur " + r.status); return d; }); });
  }
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) e.className = cls; if (txt !== undefined && txt !== null) e.textContent = txt; return e; }
  function dire(t, ton) { msg.textContent = t || ""; msg.className = "defi-msg" + (ton ? " " + ton : ""); }

  /* ---------- Formulaire ---------- */
  function champLien(valeur) {
    if (liensBox.querySelectorAll("input").length >= MAX_LIENS) return liensBox.lastElementChild;
    var i = el("input"); i.type = "url"; i.placeholder = "https://… (tableur, captures, dessin, document en ligne)"; i.autocomplete = "off"; i.maxLength = 500; i.value = valeur || "";
    i.addEventListener("input", sauver); liensBox.appendChild(i); return i;
  }
  function liens() { return Array.prototype.map.call(liensBox.querySelectorAll("input"), function (i) { return i.value.trim(); }).filter(Boolean); }
  function majAjout() { ajout.hidden = liensBox.querySelectorAll("input").length >= MAX_LIENS; }
  function sauver() {
    try { sessionStorage.setItem(CLE_BROUILLON, JSON.stringify({ t: texte.value, l: Array.prototype.map.call(liensBox.querySelectorAll("input"), function (i) { return i.value; }) })); } catch (e) {}
    compteur.textContent = texte.value.length + " / " + MAX_TEXTE;
  }
  var brouillon = null; try { brouillon = JSON.parse(sessionStorage.getItem(CLE_BROUILLON)); } catch (e) {}
  texte.value = (brouillon && brouillon.t) || "";
  ((brouillon && brouillon.l && brouillon.l.length) ? brouillon.l : ["", ""]).slice(0, MAX_LIENS).forEach(champLien);
  majAjout(); sauver();
  texte.addEventListener("input", sauver);
  ajout.addEventListener("click", function () { champLien("").focus(); majAjout(); });

  bouton.addEventListener("click", function () {
    if (enVol) return;
    var s = session();
    if (!s) { dire("Entre d'abord ton code avec le bouton 👤 en bas à droite de la page, puis reviens ici.", "err"); return; }
    var t = texte.value.trim(), l = liens();
    if (t.length < MIN_TEXTE) { dire("Décris ton travail en quelques phrases avant de le rendre.", "err"); return; }
    for (var k = 0; k < l.length; k++) if (!/^https?:\/\/[^\s/]+\.[^\s/]+/i.test(l[k])) { dire("Le lien « " + l[k].slice(0, 60) + " » n'est pas une adresse web valide (elle commence par https://).", "err"); return; }
    if (!l.length && !confirm("Tu n'as mis aucun lien. Si ton travail contient un tableur, des captures ou un dessin, Claude ne pourra pas les voir. Rendre quand même ?")) return;
    enVol = true; bouton.disabled = true; dire("Envoi en cours…");
    appeler("/defi/envoyer", { classe: s.classe, code: s.code, defi: N, titre: TITRE, reponse: t, liens: l, envoi: String(Date.now()) })
      .then(function () {
        try { sessionStorage.removeItem(CLE_BROUILLON); } catch (e) {}
        dire("Défi rendu. Claude le lit : la correction apparaît ci-dessous dans 1 à 5 minutes.", "ok");
        rafraichir(true);
      })
      .catch(function (e) { dire(e.message || "Envoi impossible pour le moment. Réessaie dans un instant.", "err"); })
      .then(function () { enVol = false; bouton.disabled = false; });
  });

  /* ---------- Rendu de l'état et de la correction ---------- */
  function ajouterListe(parent, titre, items) {
    if (!items || !items.length) return;
    parent.appendChild(el("h4", "", titre));
    var ul = el("ul"); items.forEach(function (x) { ul.appendChild(el("li", "", x)); }); parent.appendChild(ul);
  }
  function carte(e) {
    var c = el("div", "defi-carte");
    var tete = el("div", "defi-tete");
    tete.appendChild(el("span", "defi-date", "Essai " + (e.essai || 1) + " · " + new Date(e.date).toLocaleString("fr-FR", { dateStyle: "short", timeStyle: "short" })));
    c.appendChild(tete);
    if (e.statut === "corrige" && e.correction) {
      var co = e.correction, note = el("div", "defi-note");
      note.appendChild(el("b", "", String(co.note).replace(".", ",")));
      note.appendChild(el("span", "", " / 20"));
      c.appendChild(note);
      c.appendChild(el("p", "defi-texte", co.texte));
      if (co.criteres && co.criteres.length) {
        var t = el("table", "defi-criteres");
        co.criteres.forEach(function (q) {
          var tr = el("tr", "v-" + q.verdict);
          tr.appendChild(el("td", "", q.critere));
          tr.appendChild(el("td", "pts", String(q.points).replace(".", ",") + " / " + q.sur));
          tr.appendChild(el("td", "", q.commentaire));
          t.appendChild(tr);
        });
        c.appendChild(t);
      }
      ajouterListe(c, "Ce qui est réussi", co.pointsForts);
      ajouterListe(c, "Pistes pour améliorer ton défi", co.pistes);
      ajouterListe(c, "Tes liens, tels que Claude les a vus", co.liensLus);
    } else if (e.statut === "en_cours") {
      c.appendChild(el("p", "defi-attente", "⏳ Claude lit ton travail et tes liens. Cette page se met à jour toute seule."));
    } else if (e.statut === "en_retard") {
      c.appendChild(el("p", "defi-attente", "La correction prend plus de temps que prévu. Reviens dans un moment : ton travail est bien enregistré."));
    } else if (e.statut === "non_configure") {
      c.appendChild(el("p", "defi-attente", "Ton défi est enregistré, mais la correction automatique n'est pas encore branchée. Ton professeur la lancera."));
    } else {
      c.appendChild(el("p", "defi-attente", "La correction n'a pas pu se faire cette fois. Ton défi est enregistré : demande à ton professeur de la relancer."));
    }
    var det = el("details"); det.appendChild(el("summary", "", "Ce que j'ai rendu"));
    det.appendChild(el("p", "defi-rendu", e.reponse));
    if (e.liens && e.liens.length) { var ul = el("ul"); e.liens.forEach(function (u) { ul.appendChild(el("li", "", u)); }); det.appendChild(ul); }
    c.appendChild(det);
    return c;
  }
  function afficher(liste) {
    zoneEtat.textContent = "";
    var mes = liste.filter(function (d) { return d.defi === N; }).sort(function (a, b) { return String(b.date).localeCompare(String(a.date)); });
    if (mes.length) zoneEtat.appendChild(el("h3", "", mes.length > 1 ? "Mes essais" : "Ma correction"));
    mes.forEach(function (e) { zoneEtat.appendChild(carte(e)); });
    return mes.some(function (e) { return e.statut === "en_cours"; });
  }
  function rafraichir(rapide) {
    clearTimeout(minuterie);
    var s = session();
    if (!s) return;
    appeler("/defi/etat", { classe: s.classe, code: s.code })
      .then(function (d) { if (afficher(d.defis || [])) minuterie = setTimeout(rafraichir, rapide ? 6000 : 10000); })
      .catch(function () { minuterie = setTimeout(rafraichir, 20000); });
  }
  rafraichir();
  window.addEventListener("focus", function () { if (session()) rafraichir(); });
})();
