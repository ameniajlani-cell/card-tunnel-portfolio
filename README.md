# Musée 2046 — La Nuit de l'Info 2026

A digital museum of humanity's achievements from 2006 to 2046, built for **Sujet 1 of La Nuit de l'Info 2026** (the 20th edition).

**The story.** A student types something random into an odd AI prompt and lands in 2046. There they see the inventions and discoveries that shaped the future. Then they snap back to 2026, a few minutes before the Nuit de l'Info starts. This site is the museum they build to share what they saw and to inspire today's "Nuitudiants".

The design and code come from [MahumSamar/card-tunnel-portfolio](https://github.com/MahumSamar/card-tunnel-portfolio) (the "ring tunnel" version). **Only the content was changed.** Layout, colours, fonts, animations, scroll effects, sound and interactions are the same as the original.

---

## 1. What the visitor sees

1. **Welcome screen.** "La Nuit de l'Info 2026 présente — Musée 2046". Two buttons: *Entrer avec le son* (enter with sound) or *Entrer en silence* (enter without sound).
2. **The tunnel.** Scrolling takes you down a well lined with cards. Each card is one museum room. Three captions tell the story on the way:
   - 01 — *Chaque carte est une salle du musée.* (Every card is a room of the museum.)
   - 02 — *Descendez, le temps défile.* (Go down, time passes.) The pages inside the cards scroll too.
   - 03 — *Rapportez un souvenir.* (Bring back a souvenir.) At the bottom, one room comes off the wall.
3. **The floor.** A figure stands on a lit floor while a card lifts out and comes forward.
4. **The room view.** A list of the 9 rooms (right). The selected room's name, a dated tagline and a short quote. *Salles* (Rooms) in the header jumps straight to this view.

Labels used everywhere:
- **Fait réel**: really happened (2006–2026), historically checked.
- **Futur imaginé**: fiction (2027–2046), a souvenir from the trip, never presented as fact.

## 2. The nine rooms

| # | Room | Period | Type | Exhibits |
|---|------|--------|------|----------|
| 01 | Connexion | 2007–2021 | Real | Touchscreen smartphone, M-Pesa in Kenya, app stores, 63 % of humanity online |
| 02 | Génome | 2012–2023 | Real | CRISPR-Cas9 (Nobel 2020), mRNA vaccines, complete human genome, first CRISPR therapy |
| 03 | Cosmos | 2012–2022 | Real | Higgs boson, gravitational waves, first black hole image, James Webb |
| 04 | Synapse | 2012–2024 | Real | Deep learning, AlphaGo, AlphaFold (Nobel 2024), conversational AI |
| 05 | Soleil | 2015–2024 | Real | Paris Agreement, fusion ignition at NIF, ozone layer recovering, 30 % renewable electricity |
| 06 | Guérison | 2029–2034 | Imagined | Blood-drop cancer screening, personalised cancer vaccines, malaria defeated, soft exoskeletons |
| 07 | Abysses | 2035–2038 | Imagined | End of single-use plastic, reseeded reefs, tidal turbines, 30 % of oceans protected |
| 08 | Mars | 2021–2041 | Mixed | Ingenuity (real, 2021), lunar base, first steps on Mars in 2039, Martian greenhouse |
| 09 | Étoile | 2006–2046 | Mixed | ITER agreement (real, 2006), record plasma, carbon capture, first fusion power plant in 2046 |

Rooms 08 and 09 tie each imagined future to a real starting point. Every exhibit carries its own label.

## 3. How it works (technical)

```text
/  ──(redirect)──►  /musee/index.html   (static page, three.js + Lenis)
                          │
                          ├─ public/musee/sheets/sheet0-4.webp  card textures (sprite sheets)
                          └─ public/musee/assets/fonts/          Bodoni Moda + Jost
```

- **App shell:** a TanStack Start project. `src/routes/index.tsx` only redirects `/` to the museum page.
- **The museum page:** `public/musee/index.html` is one self-contained HTML file.
  - **three.js** (from a CDN) draws the tunnel. Rings of 14 curved cards follow a bending path. A camera moves along the path as you scroll, then tilts toward the floor and lifts a card toward the viewer.
  - **Lenis** gives smooth scrolling. Scroll position (0 → 1) drives each stage: gate → descent → dive → tilt → lift → room.
  - A custom shader scrolls each card's texture inside its frame, which makes the "pages scroll too" effect.
  - The figure on the floor and the ambient sound come from the original project.
- **Card images (sprite sheets).** Every card is a crop of one of 5 large images (2688×1520), defined in the `DATA` block (sheet, x, y, width, height):
  - Sheets 0–2: 9 tall "room pages" (hero, intro, 4 exhibits, quote, footer). They scroll inside the cards.
  - Sheets 3–4: small "hero" cards that show a room or one of its exhibits.
- **Room text** (name, accent colour, tagline, quote) lives in the `PROJECTS` array in `index.html`. Page text (welcome screen, captions, buttons) is plain HTML at the top of the `<body>`.

## 4. Editing the content

**Change the room view text:** edit `PROJECTS` in `public/musee/index.html`.

**Change what is drawn on the cards:**
1. Edit `tools/content.py`. Each room has a name, accent, real/imagined flag, years, title, intro, 4 exhibits `(year, title, text, is_real)` and a quote.
2. Run the generator (needs Python, Playwright with Chromium, and Pillow):
   ```bash
   cd tools && python3 render.py
   ```
   It renders each sheet as HTML at the exact card positions from `DATA` and saves `public/musee/sheets/sheet*.webp`.
3. Keep names, accents and quotes in `PROJECTS` in step with `content.py`.

Do not change the `DATA` coordinates or the sheet size. The 3D cards depend on them.

## 5. Running locally

```bash
bun install
bun run dev        # then open http://localhost:8080
```

## 6. Credits

- Original design and 3D code: Atelier Nord "The Turnwell" by MahumSamar.
- Fonts: Bodoni Moda and Jost (SIL Open Font License).
- Libraries: three.js 0.160, Lenis 1.1.
- Challenge: La Nuit de l'Info 2026, Sujet 1 "Le musée des réussites de l'Humanité".
