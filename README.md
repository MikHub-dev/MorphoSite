# MorphoSite
Les Mathématiques des transformations

Complément du livre *Les Mathématiques des Transformations* : 32 projets concrets (un par chapitre), chacun présenté comme un parcours de questions, avec des réponses simples puis les mathématiques derrière.

- `index.html` : page d'accueil (recherche et filtres par partie ; la recherche liste aussi les questions des parcours où le mot apparaît, avec un lien direct vers la question)
- `projets/` : une page par projet. Chaque question est d'abord cachée (« Devine d'abord », désactivable dans la marge) : l'élève réfléchit, découvre la réponse et dit s'il avait trouvé. Les étapes atteintes, ces réponses et la fin du parcours sont gardées sur l'appareil (`localStorage`, clé `famzak:morpho:<page>`). L'accueil en tire « Mes projets terminés » (grille des 32 projets, badges 1, 8, 16, 32)
- `assets/style.css` : feuille de style commune
- `videos/chapitre-NN.mp4` (et `.jpg`, l'image avant lecture) : la vidéo narrée de chaque chapitre, affichée sur la page du projet juste avant le parcours (`render_video` dans `_source/build.py`)
- `livre/` : le livre en PDF, version 11.6 (lien « Le livre (PDF) » du menu ; son nom est la constante `LIVRE` de `_source/build.py`)
- `_source/` : générateur (`python3 build.py`, lancé depuis `_source/`) et contenu des projets (`projets/p1.py` à `p7.py`). Le générateur lit le PDF de `livre/` pour retrouver les numéros de page.
- Section « Au programme » de chaque projet : les tableaux « Station 2 — Ouverture » du livre (où l'on retrouve ces maths au lycée, en licence et en master, avec la ligne Morphisme). La même section reprend les « Exercices de niveau Licence et Master » de l'annexe C (énoncé + corrigé replié) sur les projets de leur chapitre. Le tout est tiré du PDF par `_source/extraire_programme.py` (pdfplumber) dans `_source/programme.json`.

### Nouvelle version du livre
1. Remplacer le PDF de `livre/` et changer `LIVRE` dans `_source/build.py`.
2. Mettre à jour `CHAPTERS` (page de début et page du cas concret de chaque chapitre, d'après la table des matières) et les renvois à page fixe (`"p": …`) de `_source/projets/`.
3. `python3 extraire_programme.py` puis `python3 build.py` (depuis `_source/`).

Progression liée au code élève : `famzak-progres.js` (même fichier sur les sites FamZakSites) envoie les progrès des jeux au serveur de suivi de RoutineSite (routes `/progres/…`, Worker 1.6) sous le code de l'élève, saisi une fois (bouton 👤 en bas à droite). Sans code, tout reste sur l'appareil.

## Les anciens montages ESP32 (un par projet)

Remplacés dans les pages par les constructions par question (section suivante). Les fichiers restent là ; seul le montage 1, le vrai thermomètre, est encore relié, depuis la question 2 du projet 1.

Chaque parcours se terminait, avant le bilan, par un montage électronique autour d'une carte ESP32 : assemblage animé (boutons Retour, Pause, Avance, barre à faire glisser), composants en images, branchements, programme et formules de chaque étape. Une étiquette dit si le montage est réel, réduit, ou s'il s'agit d'une maquette ou d'un simulateur.

- `montages/NN-….svg` : l'animation, autonome, affichée dans un cadre ; `montages/programmes/` : les programmes Arduino ; `assets/composants/` : les images ; `assets/montage.js` : commandes de la page.
- `_source/montages.json` : composants, branchements et formules, lus par `build.py` (`render_montage`).
- `_source/montages/` : générateur des montages 2 à 32 (une fiche par projet dans `proj/pNN.py`). Les écrans de l'animation viennent du vrai programme, exécuté sur l'ordinateur grâce aux remplaçants de `sim/`. Il faut `g++` et les bibliothèques Arduino Adafruit GFX et TinyGPSPlus (variable `ARDUINO_LIBS`), puis, une fois : `sh sim/compiler.sh`. Ensuite `python3 build.py`, `python3 export.py ../..` et, depuis `_source/`, `python3 build.py`.
- Le montage 1 (thermomètre) a été dessiné à part : son SVG et son programme se modifient directement dans `montages/`.
- Images : Espressif et Adafruit (CC BY-SA), Raspberry Pi Foundation (CC BY-SA 4.0), recadrées et parfois recolorées. `sim/qrgen.*` : Project Nayuki (MIT).

## Les défis (projets personnels corrigés par Claude)

Chaque page de projet se termine par un **défi** : le « Projet personnel » du chapitre correspondant de l'annexe C du livre. L'élève écrit son travail et colle jusqu'à 5 liens (tableur, captures, dessin…), puis clique sur « Rendre mon défi et demander la correction ». Claude lit le texte et les liens, commente, propose des pistes et note sur 20.

- Énoncés : `defis.json` (32 entrées, `n` = numéro du chapitre). Page : `_source/build.py` (`render_defi`), script : `assets/defi.js`.
- Circuit (le même que « Préparations aux autres matières » de MathSite) : page → Worker `routinesite-suivi` (routes `/defi/envoyer`, `/defi/etat`, code `RoutineSite/worker/src/defis.js`) → dépôt privé `RoutineSite-audio` (`defis-morphosite/reponses/…`) → Action « Corriger les défis MorphoSite » → `defis-morphosite/corrections/…` → affichage sur la page.
- Il faut le code élève (bouton 👤). Le brouillon reste dans l'onglet (clé `morphodefi:brouillon:<n>`).

## Une construction par question

Chaque question a sa propre petite construction animée, à la place du montage unique en fin de parcours.
Les 32 projets sont faits : 260 constructions. Un projet présent dans `_source/constructions.json` n'affiche plus l'ancien montage unique.


- `_source/montages/constructions/kit.py` : moteur des scènes (onglets, pause, retour, avance, version téléphone) et objets dessinés.
- `_source/montages/constructions/pNN.py` : une fonction par question, dans l'ordre, réunies dans `CONSTRUCTIONS`.
- `python3 exporter.py NN` puis `python3 build.py` : écrit `constructions/NN-qK.svg`, la fiche JSON et la page.
