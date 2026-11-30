# Sottoprogetto: modding del Nintendo 3DS e dump delle cartucce possedute

Porta un Old 3DS XL su custom firmware e ne dumpa le cartucce possedute, per conservarle, usarle da backup e disporre della console che nel progetto fa da ponte verso HOME: sul 3DS girano Checkpoint, per ripristinare le copie nei salvataggi di Rubino Omega e Ultraluna, e Pokémon Bank con Transporter. È un runbook su hardware fisico, non software, e le sue regole sono quelle di [[metodo]]: solo esemplari di proprietà, e nessun materiale di chiave console-unica in chat o in git.

## Dove siamo

Al 2026-11-30 la scheda [[contesto/sub-3ds-modding]] dà il track come attivo; l'[[memoria/index|indice di stato]] non ne porta novità. Il custom firmware (boot9strap e Luma3DS v13.4 con MSET9, dal firmware 11.17.0-50E) è installato e verificato. Il dump con GodMode9 è a metà: tre titoli 3DS dumpati (Omega Ruby, Y, Moon), restano cinque cartucce DS da dumpare, cioè Diamante, Perla, Platino, Nera 2 e SoulSilver. Per Diamante il 2026-11-17 si è letto soltanto il salvataggio con Checkpoint (ADR-129).

## Che cosa conta

MSET9 è l'unico exploit software noto su un Old 3DS con firmware fra 11.8.0 e 11.17.0, dove BannerBomb3 è patchato (ADR-007). I tre titoli 3DS hanno la seed encryption introdotta dopo il 2014, risolta generando `seeddb.bin` con SEEDconv; le cartucce DS non sono cifrate e si dumpano direttamente. Le procedure di dump e il perché di MSET9 sono state travasate nella scheda il 2026-11-23, quando gli handoff sono finiti in archivio (ADR-137).

Il ruolo del 3DS nel progetto è cresciuto oltre il modding: dal 2026-11-17 Bank e Transporter sono assistiti come qualunque altro passo (ADR-132, l'errore incontrato era 006-0112), e il salvataggio di Diamante estratto con Checkpoint ha prodotto il giro 14. Una copia della scheda SD della console, del 2026-09-03, è tenuta su un disco secondario e contiene il salvataggio di Y fatto con Checkpoint il 2026-08-23; la cartella dipendente dalla chiave della console non si copia altrove.

L'emulazione con Azahar è rimandata per scelta: l'orientamento è portare i file fisicamente via SD. L'uso di PKHeX su salvataggi di terze parti resta escluso senza una ragione precisa.

## Decisioni

ADR-007 sceglie MSET9. ADR-024 e ADR-029 regolano i salvataggi di terzi e l'iniezione di stato. ADR-129 fissa le estrazioni di Verde Foglia e Diamante con gli strumenti già provati. ADR-132 toglie il limite su Bank e Transporter. ADR-137 archivia gli handoff dopo il travaso. Il testo sta in [[decisioni]].

## Il sottoprogetto in breve

Installare il custom firmware su un Nintendo 3DS e dumpare le cartucce DS e 3DS di proprietà, per conservarle e per poterle usare in emulazione locale. È un runbook operativo su hardware fisico, non un progetto software.

## Che cosa c'è in questa cartella

Dal 2026-11-23 il documento di riferimento è la scheda `.claude/context/sub-3ds-modding.md`, che porta lo stato, il perché di MSET9 e le procedure di dump DS e 3DS travasate dall'handoff (ADR-137). L'handoff `HANDOFF_progetto_3DS.md` e i due file di passo sono conservati identici in `archivio/handoff/3ds-related/`, come storia della console.

Il resoconto dell'installazione del custom firmware (`step02_cfw_mset9.md`) e il registro del dump (`step03_dump_cartucce.md`) servono ancora per il troubleshooting di questa console e si aprono dall'archivio quando servono.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| la procedura di dump da eseguire adesso, e il troubleshooting del seed e della SD | `.claude/context/sub-3ds-modding.md`, sezione «Procedure», e `.claude/context/dev-testing.md` |
| l'handoff originale: perimetro, hardware, dump cartuccia per cartuccia, homebrew | `archivio/handoff/3ds-related/HANDOFF_progetto_3DS.md` |
| come è stato installato il custom firmware, passo per passo | `archivio/handoff/3ds-related/step02_cfw_mset9.md` |
| le guide canoniche e gli strumenti di terze parti | `SOURCES.md` alla radice, colonna 3DS |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-3ds-modding.md` |
| gli appunti operativi scritti prima del sistema: dove sta il salvataggio reale rispetto a Checkpoint, i dati sulla SD, l'installazione dei dump da GodMode9, il recap del dump, l'elenco dei giochi dumpati con i title ID, il collegamento all'emulatore Azahar | `appunti/` |

Lo stato canonico del track vive nella scheda, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`. Questo file dice cos'è il sottoprogetto; quelli dicono a che punto è.

Il formato dei salvataggi Pokemon non riguarda questo track, che dumpa file senza interpretarli: se un giorno servisse aprirli, la referenza è `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md` per le generazioni da 1 a 3, e per le successive PKHeX, che `SOURCES.md` elenca.

## Le due avvertenze di perimetro

Il dump si applica soltanto a esemplari di proprietà, e i salvataggi scaricati da internet non si importano su questa console. L'assistenza tecnica non copre Pokemon Bank e Pokemon Transporter su questa console, né file `.cia` di provenienza non chiarita: è un limite dichiarato che vale per tutte le sessioni e non si riapre implicitamente. Limite tolto dal proprietario il 2026-11-17, ADR-132.

Il materiale di chiave console-unica, cioè `movable.sed`, `boot9.bin`, `boot11.bin`, `otp.bin`, i dump della NAND e i seed, è segreto nel senso pieno del termine e non è rigenerabile. Non entra nel version control, non si incolla in una chat e non si carica su servizi di terze parti. Anche l'identificatore della scheda SD, che ne è derivato, va trattato con la stessa riservatezza.

## Collegamenti

Oggetti: [[hardware]], [[cartucce-e-giochi]], [[servizi-nintendo]], [[riserve-dei-salvataggi]]. Concetti: [[metodo]], [[catena-verso-home]]. Track: [[pokedex-home-completo]], che dipende dal 3DS per ogni giro, e [[switch-modding]], il parallelo su console moderna. Dettaglio in [[3ds-related]] e nella scheda sopra.
