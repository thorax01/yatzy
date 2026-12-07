# yatzy

Android/iPhone-app (PWA) med Yatzy och 3D-tärningar. Fungerar utan uppkoppling.

- Spela ensam (jaga ditt rekord) eller 2–4 spelare som turas om på samma telefon.
- Svenska regler: 15 rutor, bonus 50 poäng vid minst 63 i övre delen,
  liten stege 15, stor stege 20, kåk = summan av tärningarna, yatzy 50.
- Tre slag per tur. Tryck på en tärning för att spara den.
- Protokollet visar vad varje ruta skulle ge just nu (bästa valet i grönt,
  nollor i rött). Tryck i rutan för att sätta poängen.
- Konfetti vid yatzy, rekord, ljud som går att stänga av.
- Namn, rekord och ljudval sparas i telefonen (localStorage).

Installera på Android: öppna `https://thorax01.github.io/yatzy/` i Chrome,
tryck på menyn (⋮) och välj **Installera app** / **Lägg till på startskärmen**.

Filer:

- `index.html` – hela spelet; kategorierna och poängreglerna (`CATS`) står överst i skriptet
- `sw.js` – service worker (gör appen installerbar och spelbar utan uppkoppling)
- `scripts/ikoner.py` – ritar ikonerna (`python scripts/ikoner.py`)

På datorn går det också att spela med tangentbordet: mellanslag slår, 1–5 sparar tärning.
