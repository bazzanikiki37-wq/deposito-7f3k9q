# Fabbrica Abusiva: come riprendere il lavoro

**Repository: di norma PRIVATO.** Va reso pubblico solo mentre Metricool scarica i video, poi di nuovo privato.
Impostazioni: https://github.com/bazzanikiki37-wq/deposito-7f3k9q/settings (in fondo, Change visibility).

## Formato che funziona per noi
- Piu' meme per video (5-7), 6,5-7,5 s l'uno, conto alla rovescia, gag della fabbrica, 1080x1920 a 30 fps.
- Didascalie iper-specifiche (orari, prezzi, nomi: Kevin, zia Patrizia, zio Franco). Parolacce si', 1-2 per video.
- Non ripetere lo stesso tormentone: "croccanti", "madrefottitore" e "mfs" al massimo una volta.
- Copertina a tutto schermo con gancio enorme nei primi 0,2 s; videoCoverMilliseconds=100.
- Audio: base originale + effetti. Mai canzoni protette nel file. Claude non puo' ascoltare l'audio.

## Procedura settimanale
1. Leggere i numeri con Metricool e aggiornare registro.json.
2. Scrivere i testi in script/plan.py e le copertine in script/cover.py. Creare le cartelle mk, clip, wk, up, pub.
3. `python3 week.py CHIAVE`, `python3 cover.py x 2.5`, `bash pre.sh CHIAVE`. I percorsi di uscita (/home/user/settimana_1) sono scritti nei file.
4. Guardare i fotogrammi, controllare durata e volume (circa -15 LUFS).
5. Caricare i file con nomi in codice, mandare all'utente il link per rendere pubblico il repository.
6. createScheduledPost su TikTok (blogId 9420671): uno solo per prova, poi gli altri. Metricool ne salva una copia.
7. Confrontare le copie, far tornare privato il repository.

## Clip
- Mixkit: https://assets.mixkit.co/videos/ID/ID-720.mp4. Usare SOLO quelle con licenza "videoFree": in mkdb.json il secondo valore deve essere true. Cercare piano: dopo molte richieste blocca.
- Usate nella settimana 1: 1210 1479 1494 1535 1539 1541 1546 1547 1548 1552 1557 1991 33872 40957 40969 4102 4103 41748 41758 41759 41764 41769 41785 41786 41806 41807 51605 51609 52084 52091 52299 52317.
- Clip d'epoca di pubblico dominio (nomi "c:") e lancio NASA: gli originali non sono qui. 40957 e 40969 mostrano uno striscione di palestra.

## Limiti
- Metricool gratis: 20 post al mese (dato raccolto a dicembre 2026, da riverificare). Per 3-4 video al giorno serve un piano a pagamento oppure pubblicazione a mano.
- YouTube non ancora collegato.
