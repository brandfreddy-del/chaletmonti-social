# RUNBOOK v2 Chalet Monti (neu aufgesetzt 19.12.)
Repo: /home/claude/chaletmonti-social (GitHub brandfreddy-del/chaletmonti-social). Tooling-Backup im Repo unter tooling/ (render/, canvas/).
Falls /home/claude/cm-social fehlt: `mkdir -p /home/claude/cm-social && cp -r tooling/render tooling/canvas tooling/assets /home/claude/cm-social/`.

## Regeln
- Instagram, Windsor connector instagram, Account 17841448667437735. Bilder: https://raw.githubusercontent.com/brandfreddy-del/chaletmonti-social/<sha>/posts/v2/<datei>
- AI-Bilder/Visualisierungen: is_ai_generated true, nichts über AI in der Caption. Echte Fotos: nein.
- Kein Mittelpunkt-Zeichen. Keine Eröffnungspreise. Gruppen offen ("Apartments kombinierbar"), nie ganzes Haus.
- 17:00 nur Info (keine Rückfrage), 18:00 posten. Stories ohne Link-Sticker automatisch.
- Cloud-Browser nur mit Freddy (Freigaben). Fehlt ein fertiges Bild zur Posting-Zeit: Freddy sofort melden.
- Captions: plan/captions.md. Fehlt eine: nach den Regeln schreiben, in captions.md ergänzen, in der 17:00-Info zeigen.

## Rendern (neu)
1. Canvas-Instanz (Claude-Design-Artefakt 21dface8-fd70-4f9a-a8a6-c1d832be9b9c, project/v2-...dc.html) liegt als canvas/<key>.dc.html (p13-1, p14-2, story-261220-a, story-book-3 ...). Bilder (/_blob/<id>) nach assets/blob/<id>.jpg (read_asset).
2. `python3 render/dcrender.py <key> /tmp/rt/<key>.html`
3. `python3 render/hybrid.py plan /tmp/rt/*.html` -> lokale @2x-PNGs + Trajan-Kacheln
4. HTMLs nach render-v2/next/ committen, pushen; Cloud-Browser 1080x992, raw.githack.com/.../<sha>/render-v2/next/<key>.html#y=<top>, Titel "READY trajan"; Kacheln per browser_take_screenshot region scale 2 (Viewport-y = Kachel-y minus top)
5. `python3 render/automatch.py /tmp/rt/<key>.html /tmp/fin/<key>.jpg '<regions-json>' <tiles...>` (ordnet Kacheln automatisch zu)
6. Nach posts/v2/<YYMMDD>-<Wd>-Post-NN-<i>.jpg bzw. story-<...>.jpg, commit, push.

## Status Bilder (posts/v2)
- ALLE fertig (19.12.): Posts 13-23, Post 24 (=261218-Fr-Post-11-1.jpg), Stories 261220-a bis 261231-a (inkl. 261224-b), book-1/2/3.
- AI-Label: Post 14, 16, 17, 19, 20, 22, 24, book-2 = ja (Visualisierungen/KI-Bilder). Post 13, 15, 18 (Slide 3 echtes Foto, aber Slide 2 Visualisierung -> ja), 21 = Post 21 echtes Foto (nein), 23 (Text, nein). Post 18 = ja.
- Karussell-Anzahl: 14=4, 16=5, 18=4, 20=3, 22=3.

## Posten
Karussell create_carousel_post (image_urls), Einzelpost create_image_post, Story create_story. Danach media_id kurz an Freddy.

## 19.12.
- 10:52 Story 7 gepostet (18511409803097672). Post 12 entfällt. 16:30-Wake: um 17:00 Reel-Info (Video /mnt/user-data/outputs/Reel-Eroeffnung-in-7-Tagen-v2.mp4 per SendUserFile + Caption aus captions.md). 18:00-Wake: NICHT posten, nur Erinnerung.
## 22.12.: Post 24 per send_later (16:30 / 18:00).
