---
generated-from-commit: 318c8f0
generated-from-branch: main
generated-date: 2026-11-17
covers-paths:
  - switch-modding/
last-verified-commit: da91472
stato: attivo, il proprietario cerca una Switch del primo modello usata e non l'ha ancora comprata (registro, voce 21); Violetto comprato il 2026-12-20 e giocato sulla Switch 2; lista degli Alfa di Z-A pronta il 2026-12-07; studio 02 sull'iniezione senza portare in rete la console modificata chiuso il 2026-12-22, iniezione approvata per dopo Bank (ADR-166)
---

# Sottoprogetto: una Switch modificata per la fase Switch

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`.

Obiettivo: una Switch su cui gestire salvataggi propri e produrre gli esemplari dei giochi per Switch, con la memoria interna pulita per HOME; i lotti che ne vengono si sommano alla collezione (ADR-133).

## Dove siamo

Studio scritto il 2026-11-17 in `switch-modding/switch-modding.md`, su fonti lette (NH Switch Guide, ismyswitchpatched): senza saldare si modificano solo le Switch del primo modello con numero di serie anteriore alla correzione; V2, Lite e OLED chiedono un modchip saldato. Nessun acquisto fatto, verificato al 2026-12-07 sul registro delle pendenze (gruppo G, voce 21). Dal 2026-11-30 la pagina del track è `switch-modding/switch-modding.md` (nota di cartella, ADR-153). Guida di riferimento, scelta dal proprietario il 2026-11-17: NH Switch Guide, https://switch.hacks.guide/user_guide/getting_started, letta e salvata in `_notes/fonti/raccolte/switch-modding-2026-11-17/`.

## Che cosa entra in questa fase, oltre ai lotti

Segnato il 2026-12-03 su richiesta del proprietario (ADR-162, ADR-163). Le taglie sono tutte di questa fase: Alfa XL, XXL, XXS, marchi Jumbo e Mini. Un esemplare che passa da Bank non ha un dato di taglia, perché il campo esiste solo da Let's Go in poi, e HOME gliene assegna una a caso all'arrivo; quindi nessun lotto da Bank può portare una taglia scelta. Il proprietario ha Leggende Pokémon Z-A con il DLC e vi ha già preso molti Alfa giocando: la lista è pronta dal 2026-12-07 in `pokedex-home-completo/ALFA-ZA.md`, generata dalla libreria con `tools/pkhex-alfa-za` e `tools/alfa-za-documento.py`: 996 incontri Alfa, 379 specie e forme, 174 solo nell'Iperspazio del DLC, tutti con la taglia XL (scala 255). Resta al proprietario spuntare quelli già presi giocando. I giochi per Switch il proprietario li compra originali anche sulla console modificata, perché interessano i dati e i salvataggi.

## Prossimo passo concreto

Aggiornamento del 2026-12-21: il proprietario ha comprato Violetto e lo gioca sulla Switch 2. Lo schema per lavorare dalla console modificata senza portarla in rete sta nello «Studio 02» della pagina del track: il salvataggio non si sposta, la console modificata lavora su un secondo salvataggio nella copia del sistema e passa i Pokémon con lo scambio in locale. Il proprietario ha approvato lo schema il 2026-12-21 per dopo Bank (ADR-166, registro, voce 24d) e cerca una cartuccia di Scarlatto per il salvataggio d'iniezione. Il 2026-12-22 la pagina di Nintendo sul gioco con le console vicine, letta dalle schermate del proprietario, conferma che un gioco Switch va in locale fra Switch 2 e qualunque Switch; il 2026-12-22 lo studio 02 è chiuso: la 4.0.0 si scarica sulla console ancora originale, senza microSD, prima di creare la copia del sistema, che la eredita. Dal 2026-12-23 i passi del giorno in cui la console arriva, con le due riserve della memoria interna e le prove da fare con la console in mano, stanno in `switch-modding/RUNBOOK-GIORNO-SWITCH.md`; il protocollo di verifica che li governa è in `dev-testing.md`, sezione «Protocollo per la Switch modificata».

Aggiornamento della sera del 2026-12-21, con pagine di assistenza di Nintendo: l'iniezione su Switch serve; il salvataggio sta nella console e non nella cartuccia, quindi gli esemplari entrano nel Violetto della Switch 2 con lo Scambio link in locale e restano nei box del gioco finché HOME ha posto. Proposta: una cartuccia di Scarlatto per la console modificata. Da provare con la console in mano: scambio locale senza rete, abbonamento, versione 4.0.0.

Il proprietario cerca gli annunci con le parole, i link e il messaggio della sezione «Come si cercano gli annunci» dello studio, e manda all'agente il numero di serie del candidato, che l'agente confronta con la tabella prima dell'acquisto; nei file tracciati si scrive solo l'esito del confronto e mai il numero, che se serve va in `_notes/lavoro/riservato/`, come prescrive la sezione «Segreti non ruotabili» di `design-and-security.md`. Il proprietario non ha una Switch del primo modello (2026-11-17, ancora vero al 2026-12-07).

## Decisioni aperte

Se la console nuova avrà un account Nintendo diverso o lo stesso, con la regola della console principale; quali giochi per Switch servono alle 19 voci di `ELENCO-PRODUZIONE.md` che si completano su Switch. Le sfide di HOME che non dipendono da Bank si faranno da questa console (ADR-159); quelle di scambio restano nel GTS (ADR-158).

## Evidenze e materiale locale

Prezzi indicativi nel livello privato, `_notes/lavoro/switch-prezzi-20261117.md`.
