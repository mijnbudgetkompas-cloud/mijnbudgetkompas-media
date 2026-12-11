# Kompi-video's bouwen (Mijnbudgetkompas)

Getekend personage Kompi, 1080x1920, 20 fps, H.264 + AAC. Pillow + ffmpeg, Inter-fonts uit /usr/share/fonts/opentype/inter/.
Palet: donkerblauw verloop, groen #4fd1a1. Alles in het Nederlands.

Bestanden
- kompi_lib.py: hulpfuncties kompi(d,cx,cy,r,mood,shades,tint), panel, ct (gecentreerde tekst), f (font).
- build_template_zorg.py: voorbeeld (video 1, zorgverzekering). Kopieer naar build_<onderwerp>.py en pas de scenes (functie per scene-index) en SEG aan.
  Gebruik: `python3 build_<onderwerp>.py segments.json voice.mp3` -> kompi_<onderwerp>.mp4
- segments_zorg_voorbeeld.json: lijst [start, einde, ondertiteltekst] in seconden.

Werkwijze per video
1. Stem: ElevenLabs-connector, stem "Remko - Calm Dutch Narrator" (voice_id vjeU1L5RIGPyrwuboFwz), model eleven_v4, generations_count 1, EEN keer genereren (nooit herhalen als retry; kost tegoed). Eerst creative_create_flow, flow_id meegeven. Poll creative_get_flow_run_status tot all_completed.
2. De status bevat `words` met start/end per woord. Zet segmentgrenzen op het eerste woord van elke zin. De audio-URL staat in `media[0].url`; downloaden met curl (domein elevenlabsusercontent.com moet in de toegestane websites staan).
3. Cijfers in de voice-over als cijfers schrijven (600, niet zeshonderd). Naam Mijnbudgetkompas wel in beeld, niet uitspreken.
4. Bouwen, 4 tot 7 frames controleren (ffmpeg -ss, contactblad), totale duur 15-45 s. Als de audio korter is dan de video: -shortest knipt het einde; zet SEG-einde op audio-einde + 0,3 s.
5. Bestand naar wNN/video_kompi_<onderwerp>.mp4, commit + push, wacht op Pages-build "completed success".
6. Buffer: upload_asset met de publieke URL https://mijnbudgetkompas-cloud.github.io/mijnbudgetkompas-media/wNN/<bestand>, dan create_post.
