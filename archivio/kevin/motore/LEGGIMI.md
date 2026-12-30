# Motore di Kevin
Serve: python con edge-tts, numpy, scipy; node con three, esbuild, playwright, @fontsource/lilita-one; ffmpeg.
1. `testi.py`: battute e cartellini. 2. `tts.py`: voci e tempi delle parole (usa il certificato del proxy della sessione cloud).
3. `shots.js`: una scena per ogni id di testi.py (`lib.js` = personaggi e ambienti, `main.js` = camera, cartellino, parole).
4. `npx esbuild main.js --bundle --outfile=bundle.js`
5. `bash prev.sh ep1`: provini. 6. `python mus.py ep1`: musica, effetti, mix. 7. `bash rend.sh`: fotogrammi (circa 3 minuti a video), poi `bash mux.sh`.

Versione 2 (episodi rifatti e nuovi): `testi2.py`, `tts2.py`, `shots2.js` (si appoggia a `shots.js`), `rend2.sh` (render e montaggio insieme).
