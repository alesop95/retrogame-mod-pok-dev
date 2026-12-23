---
generated-from-commit: 26909c4
generated-from-branch: main
generated-date: 2026-08-24
covers-paths:
  - 3ds-related/
last-verified-commit: da91472
stato: attivo, console ponte verso HOME (Checkpoint, Bank, Transporter) fino alla chiusura della banca del 2027-02-26; dump DS chiuso per decisione del proprietario
---

# Sottoprogetto: modding 3DS e dump delle cartucce

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`. L'handoff, con la sua sezione «Prossimi passi», è in `archivio/handoff/3ds-related/` dal 2026-11-23 (ADR-137) e non è più una fonte di stato; la pagina della cartella è `3ds-related/3ds-related.md`.

Obiettivo: portare un Old 3DS XL su custom firmware e dumpare le cartucce possedute, per giocarle dai backup e valutare un eventuale ponte verso Pokemon Home.

## Dove siamo

Al 2026-12-07 il ruolo del 3DS è cresciuto oltre il modding e questo paragrafo prevale su ciò che segue dove lo contraddice. La console è il passaggio obbligato dei giri verso HOME: con Checkpoint si ripristina la copia prodotta dal progetto nel salvataggio di Pokémon Rubino Omega o Ultraluna, poi Pokémon Bank e Pokémon Transporter portano gli esemplari in HOME. Il limite di assistenza su Bank e Transporter è tolto dal 2026-11-17 (ADR-132, l'errore incontrato era 006-0112), e da allora i giri sono passati uno dopo l'altro: il giro 19 è in HOME dal 2026-12-02 e il giro 20 (copia `ultraluna-giro-20-v7`, 610 Pokémon, dal 2026-12-10) è il prossimo da passare, dopo la liberazione delle 996 voci e delle 279 copie doppie (corretto il 2026-12-22: la riga diceva ancora la copia del 2026-12-07 da 625). La banca chiude il 2027-02-26, ed è la scadenza che regola l'uso della console. Lo stato dei giri sta in `sub-pokedex-home-completo.md` e in `memory/index.md`, non qui. Il resto di questa sezione descrive il modding e i dump, e dove dice «restano cinque cartucce DS» è superato dalla decisione del 2026-11-30 sotto.

Lo step 02, installazione del custom firmware boot9strap più Luma3DS v13.4 tramite MSET9 partendo dal firmware 11.17.0-50E, è completato e verificato. Lo step 03, il dump delle cartucce con GodMode9, è a metà: tre titoli 3DS sono stati dumpati con successo, Omega Ruby, Y e Moon, tutti e tre soggetti alla seed encryption introdotta dopo il 2014 e quindi risolti generando `seeddb.bin` con SEEDconv. Restavano cinque cartucce Nintendo DS, che non hanno cifratura e si dumpano in modo diretto (SUPERATO il 2026-11-30: non si dumpano più). Al 2026-11-30 di Diamante è estratto il salvataggio con Checkpoint, il 2026-11-17 (ADR-129, giro 14 in HOME); il dump della cartuccia in sé non risulta fatto. Lo stato di Perla, Platino, Nera 2 e SoulSilver non si chiede più: la decisione del 2026-11-30 del paragrafo «Prossimo passo concreto» le fa ignorare (corretto il 2026-12-23).

## Prossimo passo concreto

Nessuno per le cartucce DS. Il proprietario ha detto il 2026-11-30 che Perla, Platino, SoulSilver e le altre oltre a Diamante non contengono niente e vanno ignorate: non si estraggono e non si dumpano. Di Diamante il salvataggio è già estratto con Checkpoint (2026-11-17, ADR-129) e il giro 14 è in HOME. Resta valida, per quando servisse, la procedura del dump DS nella sezione «Procedure» qui sotto.

Registrato il 2026-09-29 da un fatto detto dal proprietario il 2026-09-28, che sta nella voce del Vivillon di `pending.md`: la copia della scheda SD della console del 2026-09-03 è in `J:\3DS - 03092026\`, ed è la seconda copia di ciò che il proprietario usa sul 3DS. Contiene il salvataggio di Pokemon Y fatto con Checkpoint il 2026-08-23, in `3ds\Checkpoint\saves\0x0055E Pokémon Y\20260823-backsicY\`, che serve alla produzione del Vivillon Motivo Poke Ball; se Y è stato giocato dopo quella data serve un backup nuovo. La cartella `Nintendo 3DS` di quella copia dipende da `movable.sed` e non si copia altrove, per la regola sul materiale di chiave console-unica.

## Decisioni aperte

La configurazione dell'emulatore Azahar sul PC è rimandata per scelta, non bloccata: l'orientamento attuale è portare i file fisicamente via SD invece di emulare. L'uso di PKHeX su salvataggi di terze parti resta escluso finché non c'è una ragione precisa, per il rischio documentato nella scheda `design-and-security.md`.

## Da verificare

La discrepanza sulla data di Rosso Fuoco e Verde Foglia su Switch è RISOLTA (verifica del 2026-11-23): il 27 febbraio 2026 è l'arrivo dei giochi su Switch, e ottobre 2026 è il collegamento con HOME (RPG Site del 2026-08-13 e notizia di HOME del 2026-10-07, `SOURCES.md`; `sub-gba-switch-trading.md`). Le due date non erano in conflitto: descrivevano due fatti diversi. Delle due domande che l'handoff lasciava aperte, una è superata e una resta. Se qualcuna delle cinque cartucce DS sia stata dumpata non si chiede più, per la decisione del 2026-11-30 sopra: le cartucce DS non si dumpano. Resta da confermare dal proprietario se il trasferimento dei file dalla SD al PC è completo, domanda che ADR-137 aveva lasciato qui di proposito; dal 2026-12-23 la scheda la segnala perché entri nel registro delle pendenze, che è la sola fonte delle domande al proprietario (ADR-163), e finché non vi è scritta resta anche qui.

## Procedure, travasate dall'handoff il 2026-11-23

Perché MSET9 (ADR-007). Su un Old 3DS con firmware fra 11.8.0 e 11.17.0, BannerBomb3 è patchato e MSET9 è l'unico exploit software noto. Sfrutta una cartella ID1 con nome malformato che le Impostazioni della console interpretano in Gestione dati, ottiene codice ARM9 e da lì installa boot9strap, che a ogni accensione carica Luma3DS. La procedura ha un ordine fisso. La SD si estrae a console accesa, dopo l'apertura di Extra Data. La rimozione finale, prima il trigger e poi l'exploit, non si salta, altrimenti le Impostazioni e FBI vanno in crash. Durante MSET9 i dati utente spariscono dalla Home e tornano solo con la rimozione. Su una SD formattata da zero lo script dà `Error 01: Couldn't find Nintendo 3DS folder!` finché la console non ha creato la cartella `Nintendo 3DS`: si inserisce la SD nel 3DS, si accende e si spegne una volta, poi si rilancia. Per il dettaglio vale la guida ufficiale letta al commit `d0d8a392` (`SOURCES.md`).

Dump 3DS: GodMode9, `[C:] GAMECART`, file `<TitleID>_<version>.trim.3ds`, «NCSD image options», «Decrypt file» verso `0:/gm9/out`; serve la versione decrittata. Dump DS: GodMode9, `[C:]`, file `<TitleID>.nds`, «Copy to» `0:/gm9/out`; i giochi DS non sono cifrati, quindi niente decrittazione. Con `Decryption failed` su un titolo del 2014 o successivo vale la procedura del seed in `dev-testing.md`.

GodMode9 installa i `.cia` senza FBI. Il dump sorgente va copiato sul PC prima di cancellarlo dalla SD, perché è l'unico modo di reinstallare senza ridumpare la cartuccia. L'errore «The SD Card couldn't be recognized» all'avvio online di X e Y o di Rubino Omega e Zaffiro Alpha è noto anche su console non modificate: si spegne, si puliscono i contatti, si reinserisce la SD a console spenta e si controlla in Gestione dati. Non va confuso con l'errore di Bank 006-0112 (ADR-132).

## Perimetro

STORICO, SUPERATO DA ADR-132: l'handoff dichiarava alla sezione 2 e ribadiva alla 5.8 che l'assistenza tecnica non copriva installazione e uso di Pokemon Bank e Transporter su questa console. Il limite non vale più dal 2026-11-17 e oggi l'agente assiste su Bank e Transporter con le regole di `rules/hardware-and-perimeter.md`; resta valido il perimetro dell'hardware posseduto. La motivazione di allora sta in `_notes/lavoro/riservato/perimetro-bank-transporter.md`, fuori dal version control. Limite tolto dal proprietario il 2026-11-17, ADR-132, che prevale.

## Evidenze e materiale locale

L'handoff principale e i due documenti di step sono conservati identici in `archivio/handoff/3ds-related/` dal 2026-11-23 (ADR-137); ciò che serve ancora è nella sezione «Procedure» di questa scheda. I dump prodotti non sono e non saranno versionati: vivono sulla SD della console e sul disco del PC, per la politica dichiarata in ADR-005. Le foto delle procedure svolte stanno sotto `_notes/media/3ds-related/`, insieme allo screenshot delle impostazioni di Checkpoint: presenti sul disco, mai tracciate.
