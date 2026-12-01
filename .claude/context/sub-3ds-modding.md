---
generated-from-commit: 8cc1798
generated-from-branch: main
generated-date: 2026-08-24
covers-paths:
  - 3ds-related/
last-verified-commit: 90adea9
stato: attivo
---

# Sottoprogetto: modding 3DS e dump delle cartucce

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`. La sezione "Prossimi passi" dell'handoff resta come testimonianza del punto in cui la sessione precedente si era fermata, ma quando le due divergono vale questa scheda.

Obiettivo: portare un Old 3DS XL su custom firmware e dumpare le cartucce possedute, per giocarle dai backup e valutare un eventuale ponte verso Pokemon Home.

## Dove siamo

Lo step 02, installazione del custom firmware boot9strap più Luma3DS v13.4 tramite MSET9 partendo dal firmware 11.17.0-50E, è completato e verificato. Lo step 03, il dump delle cartucce con GodMode9, è a metà: tre titoli 3DS sono stati dumpati con successo, Omega Ruby, Y e Moon, tutti e tre soggetti alla seed encryption introdotta dopo il 2014 e quindi risolti generando `seeddb.bin` con SEEDconv. Restano cinque cartucce Nintendo DS, che non hanno cifratura e si dumpano in modo diretto. Al 2026-11-30 di Diamante è estratto il salvataggio con Checkpoint, il 2026-11-17 (ADR-129, giro 14 in HOME); il dump della cartuccia in sé non risulta fatto, e lo stato di Perla, Platino, Nera 2 e SoulSilver si chiede al proprietario.

## Prossimo passo concreto

Nessuno per le cartucce DS. Il proprietario ha detto il 2026-11-30 che Perla, Platino, SoulSilver e le altre oltre a Diamante non contengono niente e vanno ignorate: non si estraggono e non si dumpano. Di Diamante il salvataggio è già estratto con Checkpoint (2026-11-17, ADR-129) e il giro 14 è in HOME. Resta valida, per quando servisse, la procedura del dump DS nella sezione «Procedure» qui sotto.

Registrato il 2026-09-29 da un fatto detto dal proprietario il 2026-09-28, che sta nella voce del Vivillon di `pending.md`: la copia della scheda SD della console del 2026-09-03 è in `J:\3DS - 03092026\`, ed è la seconda copia di ciò che il proprietario usa sul 3DS. Contiene il salvataggio di Pokemon Y fatto con Checkpoint il 2026-08-23, in `3ds\Checkpoint\saves\0x0055E Pokémon Y\20260823-backsicY\`, che serve alla produzione del Vivillon Motivo Poke Ball; se Y è stato giocato dopo quella data serve un backup nuovo. La cartella `Nintendo 3DS` di quella copia dipende da `movable.sed` e non si copia altrove, per la regola sul materiale di chiave console-unica.

## Decisioni aperte

La configurazione dell'emulatore Azahar sul PC è rimandata per scelta, non bloccata: l'orientamento attuale è portare i file fisicamente via SD invece di emulare. L'uso di PKHeX su salvataggi di terze parti resta escluso finché non c'è una ragione precisa, per il rischio documentato nella scheda `design-and-security.md`.

## Da verificare

La discrepanza sulla data di Rosso Fuoco e Verde Foglia su Switch è RISOLTA (verifica del 2026-11-23): il 27 febbraio 2026 è l'arrivo dei giochi su Switch, e ottobre 2026 è il collegamento con HOME (RPG Site del 2026-08-13 e notizia di HOME del 2026-10-07, `SOURCES.md`; `sub-gba-switch-trading.md`). Le due date non erano in conflitto: descrivevano due fatti diversi. Restano da confermare dal proprietario due cose che l'handoff lasciava aperte: se qualcuna delle cinque cartucce DS è stata dumpata, visto che per Diamante il 2026-11-17 si è letto soltanto il salvataggio con Checkpoint (ADR-129), e se il trasferimento dei file dalla SD al PC è completo.

## Procedure, travasate dall'handoff il 2026-11-23

Perché MSET9 (ADR-007). Su un Old 3DS con firmware fra 11.8.0 e 11.17.0, BannerBomb3 è patchato e MSET9 è l'unico exploit software noto. Sfrutta una cartella ID1 con nome malformato che le Impostazioni della console interpretano in Gestione dati, ottiene codice ARM9 e da lì installa boot9strap, che a ogni accensione carica Luma3DS. La procedura ha un ordine fisso. La SD si estrae a console accesa, dopo l'apertura di Extra Data. La rimozione finale, prima il trigger e poi l'exploit, non si salta, altrimenti le Impostazioni e FBI vanno in crash. Durante MSET9 i dati utente spariscono dalla Home e tornano solo con la rimozione. Su una SD formattata da zero lo script dà `Error 01: Couldn't find Nintendo 3DS folder!` finché la console non ha creato la cartella `Nintendo 3DS`: si inserisce la SD nel 3DS, si accende e si spegne una volta, poi si rilancia. Per il dettaglio vale la guida ufficiale letta al commit `d0d8a392` (`SOURCES.md`).

Dump 3DS: GodMode9, `[C:] GAMECART`, file `<TitleID>_<version>.trim.3ds`, «NCSD image options», «Decrypt file» verso `0:/gm9/out`; serve la versione decrittata. Dump DS: GodMode9, `[C:]`, file `<TitleID>.nds`, «Copy to» `0:/gm9/out`; i giochi DS non sono cifrati, quindi niente decrittazione. Con `Decryption failed` su un titolo del 2014 o successivo vale la procedura del seed in `dev-testing.md`.

GodMode9 installa i `.cia` senza FBI. Il dump sorgente va copiato sul PC prima di cancellarlo dalla SD, perché è l'unico modo di reinstallare senza ridumpare la cartuccia. L'errore «The SD Card couldn't be recognized» all'avvio online di X e Y o di Rubino Omega e Zaffiro Alpha è noto anche su console non modificate: si spegne, si puliscono i contatti, si reinserisce la SD a console spenta e si controlla in Gestione dati. Non va confuso con l'errore di Bank 006-0112 (ADR-132).

## Perimetro

L'handoff dichiara alla sezione 2 e ribadisce alla 5.8 che l'assistenza tecnica non copre installazione e uso di Pokemon Bank e Transporter su questa console. Il limite vale anche per le sessioni future e non va riaperto implicitamente; la motivazione sta in `_notes/lavoro/riservato/perimetro-bank-transporter.md`, fuori dal version control. Limite tolto dal proprietario il 2026-11-17, ADR-132.

## Evidenze e materiale locale

L'handoff principale e i due documenti di step sono conservati identici in `archivio/handoff/3ds-related/` dal 2026-11-23 (ADR-137); ciò che serve ancora è nella sezione «Procedure» di questa scheda. I dump prodotti non sono e non saranno versionati: vivono sulla SD della console e sul disco del PC, per la politica dichiarata in ADR-005. Le foto delle procedure svolte stanno sotto `_notes/media/3ds-related/`, insieme allo screenshot delle impostazioni di Checkpoint: presenti sul disco, mai tracciate.
