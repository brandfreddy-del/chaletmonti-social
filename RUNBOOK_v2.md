# RUNBOOK v2 Chalet Monti (rekonstruiert 19.12. nach Umgebungswechsel)

ACHTUNG: Die Arbeitsdateien in /home/claude/cm-social (build_plan_v2.py, render_v2.py, hybrid.py, assets) sind beim Umgebungswechsel am 19.12. verloren gegangen.
Fertige Bilder liegen im Repo /home/claude/chaletmonti-social (GitHub brandfreddy-del/chaletmonti-social), posts/v2/.
Pläne/Captions: Claude-Design-Canvas 21dface8-fd70-4f9a-a8a6-c1d832be9b9c (Seiten content2, stories2) und Projekt-Doc claude/content-plan-v2-eroeffnung.md.

## Regeln
- Instagram, Account 17841448667437735, Windsor connector instagram (create_image_post / create_carousel_post / create_story).
- Bild-URLs: https://raw.githubusercontent.com/brandfreddy-del/chaletmonti-social/<sha>/posts/v2/<datei>
- AI-Bilder: is_ai_generated true, nichts über AI in der Caption. Echte Fotos: kein AI-Label.
- Kein Mittelpunkt-Zeichen. Keine Eröffnungspreise. Gruppen offen formulieren ("Apartments kombinierbar"), nie ganzes Haus.
- 17:00 nur Info an Freddy, keine Rückfrage. 18:00 posten. Stories ohne Link-Sticker automatisch.
- Nichts im Cloud-Browser rendern, wenn Freddy nicht da ist. Fehlt ein Bild: Freddy sofort melden.

## Stories
- Datei posts/v2/story-<YYMMDD>-<slot>.jpg. SHA mit git log -1 --format=%H -- <datei>. Fehlt die Datei: nicht posten, Freddy melden.

## 19.12.
- 10:52 Story 261219-a (Countdown 7) gepostet, Media 18511409803097672.
- Post 12 entfällt. REEL postet Freddy selbst aus der App (Trending Audio).
- 17:00 Info mit Video /mnt/user-data/outputs/Reel-Eroeffnung-in-7-Tagen-v2.mp4 (per SendUserFile) + Caption:
  „Noch 7 Tage. Vom Rohbau zum Chalet: So sah es die letzten Wochen auf unserer Baustelle in Gaschurn aus. Ab 26. Dezember checkst du hier ein, die ersten Termine sind frei. Link in der Bio. Schick das an alle, mit denen du diesen Winter in die Berge willst.
  #chaletmonti #gaschurn #montafon #meinmontafon #silvrettamontafon“
- 18:00 NICHT posten, nur Erinnerung an Freddy.

## Später
- Di 22.12.: Post 24 Terrasse & Kamin = posts/v2/261218-Fr-Post-11-1.jpg (AI ja), Wake fehlt noch.
- Posts 13 bis 23 und Stories ab 20.12. (außer book-1) noch nicht gerendert, Tooling muss neu aufgesetzt werden.
