# Sottoprogetto: ricreazione delle distribuzioni e degli eventi Pokemon

Ricrea su hardware originale e su cartucce possedute le distribuzioni di eventi, a cominciare dalla terza generazione, come gamba mancante dell'obiettivo dichiarato: avere in HOME ciò che nessuna partita può più dare, perché l'evento è finito. Aperto il 2026-08-28, è il track che ha portato il progetto dalla lettura dei formati alla loro scrittura, e oggi è la fabbrica da cui escono i lotti di esemplari che il track [[pokedex-home-completo]] porta in HOME.

## Dove siamo

Al 2026-11-30, secondo l'indice di stato, il track è attivo e produce i lotti dei giri verso HOME e quelli per le cartucce (per esempio il Celebi con la Baccamiracolo, ADR-152). L'ultima verifica della scheda [[contesto/sub-distributions-events]] è del 2026-09-29, quindi per i numeri recenti vale l'[[memoria/index|indice di stato]].

## Che cosa conta

Le fonti video lette il 2026-08-28 dicono che il canale di distribuzione della terza generazione è il multiboot, che la difesa della ROM di distribuzione è un checksum additivo aggiustabile, che i parametri dell'esemplare si impostano per indice e che la comunità ha già ricreato il corpus inglese, giapponese e da GameCube. Il 2026-08-29 la ricerca è salita di livello: la tabella degli eventi di PKHeX dichiara per ciascuna delle 177 distribuzioni il proprio metodo di generazione, quindi il metodo è un dato da leggere e non una congettura. Il catalogo [[EVENTI-GEN3]] è generato da quella tabella. La sigla BACD nomina l'ordine invertito con cui le estrazioni compongono personalità e valori individuali, ed è la firma di un esemplare da evento (vedi [[provenienza-ed-eventi]]).

Il 2026-09-02 il generatore è risultato chiuso: 172 esemplari caricati nei box di un salvataggio vuoto e riletti da PKHeX senza contrassegni di non conformità, con la sola voce del canale televisivo fuori portata. La campagna è costata otto difetti, tutti nel codice del progetto e tutti nei campi di contorno e non nel generatore pseudocasuale, mentre la suite interna restava verde: la lezione di metodo è che le prove interne servono dove il fallimento è visibile e il giudizio esterno dove non lo è. Da ADR-081 la libreria PKHeX.Core non solo giudica ma produce i lotti: al 2026-09-29 il giudizio era 2010 conformi su 2010, e ADR-082 ha rigenerato il Parco Amici con la libreria dopo che il giudizio contestava 148 esemplari su 203 della sintesi software.

Ogni esemplare ricreato ha una fedeltà che si misura sui campi che il verificatore incrocia (ADR-034), e un lotto resta un file completo (ADR-048). La scadenza è esterna e verificata su fonte ufficiale: Bank chiude il 2027-02-26 e con lei l'unico ingresso verso HOME per ciò che precede l'ottava generazione. Il tema della provenienza, cioè che byte uguali non sono storia uguale, è il filo che lega questo track a [[provenienza-ed-eventi]].

## Decisioni

ADR-017 apre il track e fissa l'obiettivo di collezione. ADR-028 sceglie il verificatore sul generatore quando discordano. ADR-034, ADR-036 e ADR-048 fissano il metodo di misura e di costruzione dei lotti. ADR-040 lascia aperte le ventotto voci coreane di quarta generazione. ADR-081 e ADR-082 fanno della libreria il generatore e chiudono la terza generazione. ADR-116 estende la produzione a tutti gli eventi della libreria. Il testo sta in [[decisioni]].

## Il sottoprogetto in breve

Ricreare, su hardware originale e su cartucce possedute, le distribuzioni di eventi della terza generazione, cioè i Pokemon che nei primi anni Duemila si ottenevano soltanto portando la propria copia del gioco in un luogo fisico, e che dopo la fine dell'evento non sono più ottenibili in alcun modo. Il track nasce il 2026-08-28 su richiesta dell'utente e serve un obiettivo più grande di sé, dichiarato nella sezione seguente.

## L'obiettivo finale, e perché ha una scadenza

L'obiettivo dichiarato non è ricreare una distribuzione: è completare la collezione, cioè avere in Pokemon Home tutte le 1025 specie e anche le forme alternative, e tenere quella collezione come lavoro di una vita. La ricreazione delle distribuzioni è la gamba mancante di quell'obiettivo, perché una parte delle specie e delle forme non è mai stata ottenibile per gioco normale: esisteva soltanto dentro un evento a tempo, e per la terza generazione quell'evento passava da un cavo, da una ROM di distribuzione o da una macchina in un negozio.

La scadenza è esterna, verificata su fonte ufficiale il 2026-08-28 e non negoziabile. Pokemon Bank chiude il 26 febbraio 2027 alle 12:00 JST, cioè il 25 febbraio 2027 alle 19:00 PST, e con Bank cessa la funzione che trasferisce verso Pokemon Home. Bank e Poke Transporter erano rimasti gli unici servizi in linea del Nintendo 3DS dopo la chiusura generale del 9 aprile 2024, e questa eccezione finisce là. Nintendo dichiara di spostare in Home ciò che si vuole conservare prima di quella data e non annuncia alcun periodo di tolleranza.

Da qui segue il fatto operativo che governa tutto il track: qualunque esemplare della prima, seconda, terza, quarta e quinta generazione che debba finire in Home deve avere completato l'intera catena di trasferimenti prima di quella data, perché dopo quella data non esiste più alcun ingresso per i giochi che non parlano direttamente con Home. Il tempo utile va scritto come conteggio a una data, perché una durata invecchia in silenzio: al 2026-09-01 sono centosettantotto giorni, cioè meno di sei mesi. Questo file aveva dichiarato diciotto mesi, sbagliando per un fattore tre nel verso che rassicura, e la differenza non è di margine ma di piano: sei mesi impongono di scegliere ciò che diciotto avrebbero permesso di completare.

## Che cosa c'è in questa cartella

La cartella contiene studi autorati, cataloghi e schede generate. `STUDIO-01-distribuzioni-gen3-e-ricreazione.md` è il primo studio tecnico: descrive che cosa erano le distribuzioni, come è fatta una ROM di distribuzione, quali sono le quattro ROM preservate e le tre categorie di evento, che cosa la comunità ha ricreato e con quale metodo, quali sono le quattro vie per far entrare un evento in una cartuccia vera, e quali punti restano aperti. È scritto dalle quattro fonti video registrate in `SOURCES.md` con la sigla EVT, lette per trascrizione il 2026-08-28.

`STUDIO-02-metodi-di-generazione.md` è il secondo studio, scritto il 2026-08-29 su fonti di livello superiore, ed è quello da leggere per primo su qualunque questione di dato: spiega che cosa sia la sigla BACD e perché l'ordine invertito delle estrazioni del generatore sia la firma di un esemplare da evento, conferma quattro affermazioni del primo studio nominandone i metodi, chiude il punto che il primo lasciava aperto sulla derivazione del sesso dell'allenatore, distingue i due canali di distribuzione che il primo confondeva, e riporta il fatto più notevole della ricerca, cioè che il metodo di generazione dipende da un'interruzione hardware e non soltanto dal codice.

`EVENTI-GEN3.md` è il catalogo delle distribuzioni, con 177 voci, ed è generato da `tools/catalogo-eventi-gen3.py` a partire dalla tabella di `PKHeX`: non si modifica a mano, si rigenera. Dice per ciascun evento la specie, il livello, l'allenatore di provenienza, la lingua, l'identificativo, il metodo di generazione, la lucentezza ammessa e la derivazione del sesso dell'allenatore. È l'inventario da cui il track lavora, e la riga che riguarda gli esemplari che l'utente possiede è nel blocco italiano.

Non c'è ancora codice, e questo track non è per ora un progetto software: è ricerca e procedura operativa su hardware fisico. Se produrrà codice, il candidato naturale è la costruzione e la verifica delle strutture `.pk3` con `pokebridge`, che il ponte fra generazioni ha già scritto e collaudato.

## Che cosa questo track condivide con gli altri

Il legame più stretto è con la correzione del salvataggio di Smeraldo, e non è tematico ma materiale: la via di iniezione che non richiede né e-Reader né seconda console passa dal backup e dal ripristino del salvataggio, cioè esattamente da GBxCart RW e FlashGBX, lo stesso lettore ordinato il 18 agosto 2026 per quel track. Finché il lettore non arriva, tre delle quattro vie di iniezione restano chiuse.

Il legame con il ponte fra generazioni è la struttura del dato: un Pokemon di evento è una struttura di generazione 3 come le altre, cifrata, permutata e con il suo checksum, e `pokebridge/gen3.py` la sa leggere e scrivere. Ciò che un evento aggiunge è il modo in cui quella struttura viene generata, cioè il metodo pseudocasuale, che è la parte che distingue una ricreazione fedele da un dato costruito a mano.

Il legame con il modding del 3DS è la catena di trasferimento verso Home, che passa dalla quarta e dalla quinta generazione e quindi dalle cartucce DS di quel track, e infine da Bank sulla console. Su quell'ultimo tratto pesa un limite di perimetro dichiarato altrove e non riaperto qui: vedi la sezione seguente.

## La nota da leggere per prima, se il tempo stringe

`STUDIO-04-campagna-di-trasferimento-e-il-tracciatore.md` è la nota operativa e risponde a tre domande poste insieme: che cos'è il tracciatore di Pokemon Home, se lo si possa scrivere da sé, e se il piano di iniettare esemplari in salvataggi e farli passare da Pokemon Bank prima della chiusura sia risolvibile.

Le risposte in breve, perché una lettura affrettata delle altre note scoraggia dal piano giusto. Il tracciatore lo assegna Home a chiunque entri per una porta vera, quindi non è un ostacolo per quel piano: è un ostacolo per una cosa diversa, cioè scrivere un esemplare di terza generazione dentro un salvataggio di nona, che è una via che non esiste e non una via che scade. Scriverlo da sé è impossibile per natura e non per difficoltà, perché non è un valore da calcolare ma una chiave verso un archivio che sta presso il servizio. E il piano è risolvibile: le difficoltà vere sono la coerenza degli esemplari, che il progetto sa già produrre e verificare, e il tempo.

## Perimetro

Vale tutto ciò che `.claude/rules/hardware-and-perimeter.md` prescrive, e due punti vanno ripetuti qui perché questo track li tocca da vicino.

Il primo è il backup prima di ogni scrittura, in doppia copia su percorsi distinti e verificato leggibile, e il read-back verificato dopo. Ogni via di iniezione di un evento scrive sul salvataggio di una cartuccia di vent'anni: non esiste una seconda occasione, e una fonte fra quelle lette avverte esplicitamente che un salvataggio può contenere un evento non ancora preservato dalla comunità, che va esportato prima di sovrascrivere qualunque cosa.

Il secondo è che l'assistenza tecnica di questo progetto non copre l'installazione e l'uso di Pokemon Bank e Pokemon Transporter su questa console. Il limite è dichiarato nella regola e la sua motivazione sta fuori dal version control. Questo track ha un obiettivo che dipende da quell'ultimo tratto, quindi la contraddizione è reale e va decisa esplicitamente dall'utente invece di essere aggirata dentro un altro lavoro: è registrata come decisione aperta in `.claude/memory/pending.md`. Limite tolto dal proprietario il 2026-11-17, ADR-132: al 2026-11-30 la decisione è chiusa e il paragrafo è storico.

Sulla legittimità degli esemplari ricreati questo progetto non fa finta di niente. Un evento ricreato fedelmente riproduce il metodo di generazione dell'originale, quindi è coerente rispetto ai controlli che un verificatore sa fare, ma non è l'esemplare distribuito allora: è una copia costruita con la stessa procedura. La distinzione va dichiarata quando un esemplare viene scambiato o mostrato, e la si tiene scritta accanto al dato invece che nella memoria di chi lo ha prodotto.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| lo studio tecnico delle distribuzioni e delle vie di iniezione | `STUDIO-01-distribuzioni-gen3-e-ricreazione.md`, in questa cartella |
| i metodi di generazione, i due canali e la firma di un esemplare da evento | `STUDIO-02-metodi-di-generazione.md`, in questa cartella |
| la verifica del metodo sui casi del corpus | `STUDIO-03-verifica-del-metodo-sul-corpus.md`, in questa cartella |
| la campagna di trasferimento e il tracciatore del deposito | `STUDIO-04-campagna-di-trasferimento-e-il-tracciatore.md`, in questa cartella |
| l'inventario dei 177 eventi con il metodo di ciascuno | `EVENTI-GEN3.md`, generato, in questa cartella |
| il conteggio dei doni nei titoli moderni | `CONTEGGIO-DONI-MODERNI.md`, generato, in questa cartella |
| la struttura di un Pokemon di generazione 3, byte per byte | `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md`, sezioni 5 e 6 |
| perché esistono cifratura e checksum, spiegato | `docs/04-cifratura-gen3.md` e `docs/03-integrita-checksum.md` |
| il multiboot, cioè il canale su cui viaggia una distribuzione | `docs/10-multiboot-hardware.md` |
| le fonti di questo track, con il livello di affidabilità | `SOURCES.md` alla radice, colonna EVT |
| il pedigree tecnico di ciascun esemplare prodotto per le prime tre generazioni | `SCHEDE-ESEMPLARI.md`, generato, in questa cartella |
| il pedigree tecnico dei 247 esemplari da evento di quarta generazione | `SCHEDE-ESEMPLARI-GEN4.md`, generato da `tools/schede-esemplari-gen4.py`, in questa cartella |
| il giudizio di conformità di ogni lotto su disco, ripetibile e legato all'impronta dei file | `giudizi-pkhex-core.json`, generato da `tools/pkhex-giudica`, in questa cartella; i giudizi fatti a mano stanno in `giudizi-esterni.json` |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-distributions-events.md` |

Lo stato canonico del track vive nella scheda, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`. Questo file dice cos'è il sottoprogetto; quelli dicono a che punto è. Dal 2026-09-02 il track porta anche `CATALOGO-EVENTI.md`, che è generato da `tools/catalogo-eventi.py` e non si modifica a mano: accanto a ciascun gruppo di evento sta la sua provenienza storica, cioè quando, dove e come quel dono venne consegnato, con il collegamento alla fonte e la data di lettura. I fatti meccanici vengono dalla tabella del verificatore e si rigenerano; i fatti storici sono autorati in `provenienze-eventi.json`, che è il file da modificare. Lo stato della copertura è scritto in testa al documento come numero, perché un catalogo che nasconda le proprie lacune è peggio di uno incompleto.

## Collegamenti

Concetti: [[provenienza-ed-eventi]], [[catena-verso-home]], [[collezione-e-sfide]]. Track: [[pokedex-home-completo]], che consuma i lotti, [[gba-save-extraction-smeraldo]], dove molti esemplari si scrivono, [[poke-ace]], che affronta la stessa gamba per un'altra via, [[pokemon-gen12-gen3-bridge-original-hardware]]. Dettaglio in [[recreate-pokemon-distributions-events]], [[recreate-pokemon-distributions-events/STUDIO-01-distribuzioni-gen3-e-ricreazione]] e [[recreate-pokemon-distributions-events/STUDIO-03-verifica-del-metodo-sul-corpus]].
