---
generated-from-commit: b828595
generated-from-branch: main
generated-date: 2026-08-28
covers-paths:
  - recreate-pokemon-distributions-events/
last-verified-commit: 6ee3543
stato: attivo; dal 2026-09-25 la libreria PKHeX.Core produce e giudica i lotti (ADR-081), 2010 conformi su 2010, il Parco Amici di quarta e' rigenerato con la libreria (ADR-082); la produzione che resta, le 40 voci da periferiche, si governa dalla coda del primo tempo, ADR-040 è chiusa (al 2026-11-30 27 delle 28 voci coreane sono già nelle copie per HOME, e la ventottesima, Rayquaza `EVT-4-0235`, ha la decisione finale)
---

# Sottoprogetto: ricreazione delle distribuzioni e degli eventi

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`.

Obiettivo: ricreare su hardware originale e su cartucce possedute le distribuzioni di eventi di generazione 3, come gamba mancante di un obiettivo dichiarato più grande, cioè avere in Pokemon Home tutte le 1025 specie e le forme alternative, e portare avanti quella collezione come lavoro di una vita.

## Dove siamo

Il track nasce il 2026-08-28. Le quattro fonti video indicate dall'utente sono state lette per trascrizione lo stesso giorno e la conoscenza sta in `recreate-pokemon-distributions-events/STUDIO-01-distribuzioni-gen3-e-ricreazione.md`: il canale è il multiboot, la difesa della ROM di distribuzione è un checksum additivo aggiustabile, i parametri dell'esemplare si impostano per indice e l'indice si può sostituire, e la comunità ha già ricreato l'intero corpus inglese, giapponese e da GameCube, lasciando aperti tre casi che dichiara tali. Le quattro vie di iniezione in una cartuccia vera sono documentate, e tre delle quattro passano dal backup e dal ripristino del salvataggio.

Il 2026-08-29 la ricerca è passata dal quarto al terzo livello di affidabilità, e il guadagno è sostanziale. La tabella degli eventi di PKHeX dichiara per ciascuna delle 177 distribuzioni il proprio metodo di generazione, quindi il metodo non è una congettura da ricostruire ma un dato da leggere: il catalogo è `EVENTI-GEN3.md`, generato e non scritto a mano. La seconda nota di studio spiega che la sigla BACD nomina l'ordine invertito con cui le estrazioni compongono valore di personalità e valori individuali, e che quell'inversione è la firma di un esemplare da evento; conferma quattro affermazioni della prima nota, chiude il punto che quella lasciava aperto, distingue i due canali di distribuzione che confondeva, e riporta che il metodo dipende da un'interruzione hardware e non dal solo codice. Gli esemplari che l'utente possiede dal Pokemon Day del 2006 sono identificati con precisione e sono il primo vettore di prova autentico del progetto.

La scadenza è verificata su fonte ufficiale e non è del progetto: Pokemon Bank chiude il 26 febbraio 2027, e con essa l'unico ingresso verso Home per tutto ciò che precede l'ottava generazione. Il tempo residuo va scritto come conteggio a una data e non come durata, perché una durata invecchia in silenzio: al 2026-09-01 restano centosettantotto giorni, cioè meno di sei mesi. La scheda ha dichiarato per quattro giorni diciotto mesi, che era sbagliato per un fattore tre nel verso che rassicura.

## Aggiunta del 2026-09-02: il generatore è chiuso

La domanda che questa scheda poneva come prossimo passo ha ricevuto risposta, e la risposta è sì. I centosettantadue esemplari che il progetto sa produrre sono stati caricati nelle scatole di un salvataggio vuoto di terza generazione e riletti da PKHeX: nessuna posizione porta il contrassegno di non conformità, e quel contrassegno riflette l'analisi completa di legittimità, quindi la sua assenza equivale a un rapporto senza rilievi. La sola voce del catalogo che resta fuori è quella del canale televisivo, dichiarata fuori portata prima di cominciare perché impiega un generatore pseudocasuale differente.

La campagna è costata otto difetti, tutti nel nostro codice, tutti corretti e tutti riverificati, e nessuno dei quali riguardava il generatore pseudocasuale: stavano tutti nei campi di contorno, cioè contrassegni, nomi, livelli, codici di versione e fiocchi. Il conto e la lezione stanno in `STUDIO-03` sezione 28 e nel capitolo 19 della tesi, ed è una lezione di metodo che vale oltre questo track: le prove interne servono dove il fallimento è visibile, il giudizio esterno dove non lo è, e la nostra suite era verde durante tutti e otto i difetti.

Resta una rigenerazione futura, che non è un difetto: sessanta voci prendono l'identificativo dell'allenatore dal salvataggio che le riceve, e il lotto attuale porta per esse un identificativo di esempio, quindi cambieranno seme e valore di personalità quando esisterà il salvataggio di destinazione. Il giudizio ottenuto resta valido perché esercita rami di codice e non byte particolari.

## Aggiornamento del 2026-09-09

Due cose che questa scheda dava per future sono avvenute, e una terza che dava per fatta va precisata. Il lettore di cartucce è arrivato, quindi cade la dipendenza dall'hardware che questa scheda dichiarava: la prova su dato autentico, l'identificativo vero dell'allenatore per le sessanta voci che lo prendono dal salvataggio ricevente, e le tre vie di iniezione che passavano dal backup del salvataggio diventano tutte percorribili, nell'ordine di rischio fissato dal runbook della prima sessione. Il conteggio e la catalogazione degli eventi delle generazioni successive alla terza, che questa scheda indicava come prossimo passo indipendente dall'hardware, sono stati fatti: esistono i lotti di quarta e di quinta generazione, con duecentoquarantasette e settecento voci, giudicati dall'esterno rispettivamente su duecentodiciannove su duecentoquarantasette e su tutte e settecento.

Il lavoro che resta su questo track è quindi di altra natura. Le ventotto voci coreane rifiutate non hanno un difetto nei byte e attendono la decisione di ADR-040. Il pedigree delle voci di quarta generazione esiste come manifesto delle impronte e non come schede, che è lo strumento fratello ancora da scrivere. E il generatore di quinta generazione resta da scrivere, con la forma dell'archivio e il censimento già chiusi: è il caso più estremo dei tre sull'asse della composizione, perché tutte e settecento le voci fanno comporre il valore di personalità e cento di esse sono sempre cromatiche.

## Prossimo passo concreto

Aggiornato il 2026-09-29. Il lettore è arrivato e gli eventi dalla quarta alla settima generazione sono contati, catalogati e prodotti, quindi il passo che questa sezione indicava fino al 2026-09-16 è fatto. La produzione che resta sotto la scadenza di Bank è quella delle voci da periferiche, cioè 29 dal Pokewalker, 8 da My Pokemon Ranch e 3 dal Dream Radar, e la si governa dalla coda del primo tempo del track del Pokedex, `pokedex-home-completo/CODA-PRIMO-TEMPO.md`, voce SECONDO di `pending.md`. ADR-040 sulle 28 voci coreane è chiusa: al 2026-11-30 27 sono già nelle copie per HOME e la ventottesima, Rayquaza `EVT-4-0235`, ha la decisione finale. Le 40 voci da periferiche sono prodotte dal 2026-09-30 e `pokedex-home-completo/ROADMAP.md` dichiara chiusa la produzione per HOME (2026-11-07).

Esiste un secondo passo che non richiede hardware e che la ricerca ha reso possibile: leggere l'archivio degli eventi di Project Pokemon per stabilire se i campioni degli eventi dichiarati non chiusi manchino davvero, cioè se il progetto possa contribuire alla conservazione invece di consumarla soltanto.

## Decisioni aperte

La contraddizione fra l'obiettivo e il perimetro è reale e va decisa dall'utente, non aggirata: l'ultimo tratto della catena passa da Pokemon Bank e Pokemon Transporter su questa console, e l'assistenza su quei due titoli è esclusa dalla regola `hardware-and-perimeter.md` per una motivazione che sta fuori dal version control. Fino a quella decisione il track lavora su tutto ciò che precede quel tratto. La voce sta in `pending.md`. Limite tolto dal proprietario il 2026-11-17, ADR-132.

Resta da decidere quali eventi ricreare e in quale ordine, perché il corpus è vasto e il criterio non è ovvio: le specie e le forme che mancano alla collezione non coincidono con gli eventi più facili da ricreare.

## Evidenze e materiale locale

Le trascrizioni delle quattro fonti stanno nell'area locale `_notes/fonti/`, non versionata, e sono sacrificabili una volta che ADR-016 è soddisfatto, cioè ora. Nessun dump, nessun salvataggio e nessuna ROM entra nel repository.

Il catalogo `EVENTI-GEN3.md` è generato da un clone di PKHeX che vive fuori dal repository: il percorso si passa sulla riga di comando a `tools/catalogo-eventi-gen3.py`, come per i disassemblati, e il comando di verifica è quello stesso strumento con `--check`.

Gli esemplari con allenatore `10ANNI` vivono sulla cartuccia dell'utente e sono il primo dato autentico del progetto. Non entrano in git in nessuna forma; ciò che entra è il confronto fra i loro campi e la riga del catalogo.

## Aggiunta del 2026-09-16: il generatore chiuso a 176, il seme stabilizzato, e il salto alla quarta generazione

Quattro voci del catalogo di 177 non venivano mai prodotte senza che il generatore lo dichiarasse: usano il metodo `BACD_U`, che il codice confondeva con `BACD_U_AX` per un'espressione regolare troppo stretta sulla sigla di versione (la fonte scrive `Gen3` per queste quattro, con una cifra che il pattern non ammetteva). Corretto in due passi, e il catalogo prodotto sale da 172 a 176 su 177, con il solo canale televisivo escluso per costruzione (genera con un generatore pseudocasuale diverso). Le quattro voci nuove sono le "uova gemelle" del gruppo AZUSA: Zigzagoon con Estrarapido, Swablu con Falsofinale, Skitty con Giornopaga, Pichu con Surf.

Inserire quelle quattro voci ha spostato l'indice con cui il generatore derivava il seme di ogni voce successiva, perché il seme dipendeva dalla posizione nell'elenco e non da un'identità propria della voce: diciotto esemplari già scritti sulla cartuccia vera del Rubino di prova hanno smesso di corrispondere a un file del lotto rigenerato. Non un dato perso, la cartuccia resta intatta, ma la riproducibilità byte per byte si era rotta. Corretto derivando il seme da un identificativo stabile (allenatore, specie, nota di distribuzione) invece che dalla posizione: verificato che le 172 voci storiche tornano a produrre esattamente i valori già sulla cartuccia, zero divergenze, controllato indipendentemente due volte.

Un audit richiesto dall'utente sui livelli di tutti gli scambi in gioco già prodotti (terza, quarta e quinta generazione, 42 voci) non ha trovato alcun caso a livello variabile: ogni scambio ha un livello fisso nella tabella del verificatore, incluso il Farfetch'd di FireRed/LeafGreen che sembrava contraddire questo (il gioco vero lega il livello a quello del Pokemon consegnato, ma il verificatore giudica solo il valore che registra come canonico).

Il fatto più grande della giornata è però un anello nuovo della catena: `pokemon-gen12-gen3-bridge-original-hardware/pokebridge/parco_amici.py`, che sintetizza in software il passaggio del Parco Amici verso la quarta generazione, letto dalla fonte vera del verificatore e verificato contro l'osservazione umana in `PKHeX` su due casi particolari (un esemplare da uovo, un esemplare con macchina nascosta). Applicato a tutte le 209 voci già prodotte in terza generazione (176 distribuzioni, 14 incontri sbloccati, 19 scambi in gioco), produce 203 record di quarta generazione in `_notes/lotti/lotto-parco-amici-gen4/`, sei esclusi per macchina nascosta e da decidere uno per uno. Elimina per la prima volta la necessità di hardware o emulazione DS per questo anello: dettaglio completo, con la fonte di ogni mutazione, in `pokedex-home-completo/CATENA-DI-TRASFERIMENTO.md`.

Il lotto della sintesi è superato dal 2026-09-24, vedi la sezione seguente: giudicato con la libreria del verificatore aveva 148 esemplari contestati su 203, ed è conservato in `_notes/archivio/`. Il modulo `parco_amici.py` resta nel pacchetto con la sua suite come descrizione della trasformazione e non produce più lotti (ADR-082).

## Aggiunta del 2026-09-25: la libreria del verificatore produce e giudica

Da ADR-081 la libreria PKHeX.Core, compilata dal clone `_notes/fonti/cloni/pkhex`, è il generatore del progetto: le richieste le decide uno strumento deterministico dai dati del progetto, la libreria costruisce l'esemplare e lo giudica, e i generatori Python di questo track restano come referenza e controllo indipendente. Gli strumenti sono cinque programmi C# sotto `tools/`, descritti in `docs/22-strumenti.md`: `pkhex-genera`, `pkhex-giudica`, `pkhex-parco-amici`, `pkhex-dono` e `pkhex-rigenera`.

`tools/pkhex-giudica` applica l'analisi di legittimità a ogni file di un lotto e scrive `recreate-pokemon-distributions-events/giudizi-pkhex-core.json`, con impronta, specie, contesto, esito e una descrizione in italiano. Alla rigenerazione del 2026-09-25 i conteggi sono 2010 conformi, nessun contestato e nessun illeggibile, su tutti i lotti di `_notes/lotti/`. Il giudizio si fa con un salvataggio vuoto attivo e non contiene i controlli che dipendono dal salvataggio reale che riceverà l'esemplare, come il file stesso dichiara in testa. Le 28 voci coreane di quarta generazione restano la decisione aperta di ADR-040, che quel giudizio non chiude.

Tre lotti sono stati prodotti o rifatti con la libreria. Il Parco Amici di quarta generazione, con `pkhex-parco-amici`, è a 203 conformi su 203, con le stesse sei esclusioni per macchina nascosta (ADR-082). I doni di sesta e settima generazione del primo tempo, con `pkhex-dono`, sono 84 su 84, comprese le sei uova della festa di primavera giapponese, che lo strumento ora fa schiudere. I 23 scambi di quarta e quinta generazione, ricostruiti con `pkhex-rigenera`, sono 23 su 23. Il Phanpy della tabella di seconda generazione, un evento riservato alla lingua giapponese, è rigenerato in giapponese ed è conforme. Il 2026-09-23 `CATALOGO-EVENTI.md` ha ricevuto la storia attribuita di tutti i 176 eventi di terza generazione presenti nel deposito di Smeraldo.

La collezione di terza generazione, cioè Smeraldo, il complemento del Rubino e i lotti di terza da cui dipende, non si riapre per ragioni di metodo, e si corregge solo un difetto misurato su un esemplare preciso (ADR-082). Mew e Deoxys su Smeraldo non si catturano, e gli incontri restano giocabili (ADR-083). Le schede di ogni voce speciale, cioè doni, scambi e periferiche, sono generate in `pokedex-home-completo/SCHEDE-ESCLUSIVI.md`.

## Aggiunta del 2026-09-01: la nota operativa, e la divisione del lavoro

`STUDIO-04-campagna-di-trasferimento-e-il-tracciatore.md` è la nota da leggere quando si opera, e contiene tre cose che le altre non avevano. La prima è che il tracciatore di Pokemon Home non ostacola il piano di iniettare esemplari e percorrere la catena ufficiale, perché il servizio lo assegna a chiunque entri da una porta vera: ostacola una cosa diversa, cioè scrivere un esemplare di terza generazione dentro un salvataggio di nona, che è una via che non esiste e non una via che scade. La seconda è il tempo residuo contato, che al 2026-09-01 è di centosettantotto giorni e non di diciotto mesi come tre file dichiaravano. La terza è la divisione del lavoro fra il nostro codice e il verificatore della comunità.

Quella divisione va tenuta presente perché evita di rifare ciò che esiste, e va corretta su un punto che avevo affermato senza verificarlo: la base di dati dei doni segreti del verificatore non contiene la terza generazione, perché quella generazione non ha mai avuto un formato binario uniforme per i doni e la sua tabella vive nel codice. L'esportazione integrale fatta il 2026-09-01 lo dimostra, cioè ottocentosettantuno file dalla quarta alla nona generazione e nessuno di terza. La produzione in volume per la terza generazione la fa quindi il nostro generatore, che dal 2026-09-01 legge direttamente la tabella del verificatore e copre centosettantatré voci su centosettantasette invece delle diciassette del corpus del costruttore. Il nostro codice serve a tre cose che quella via non dà: la comprensione, perché le formule sono scritte, svolte bit per bit e verificate; la verifica incrociata, che ha già trovato due difetti reali in una implementazione di terzi; e la ricerca inversa, che dato un esemplare autentico posseduto ne ricava il seme, ed è il solo modo di stabilire che una ricreazione sia fedele a un originale e non soltanto conforme a una tabella. Quest'ultima è quella che conterà quando il lettore arriverà e gli esemplari del decennale saranno estratti dalla cartuccia.

## Aggiunta del 2026-09-04: le cinque famiglie che erano dichiarate non lette

Fino a questa data il conteggio dei doni segreti portava cinque celle con la dicitura non letti, cioè Spada e Scudo, Leggende Arceus, Diamante Lucente e Perla Splendente, Scarlatto e Violetto e Leggende Z-A. La dicitura era onesta e distingueva uno zero non misurato da uno zero misurato, ma era un debito e non una conclusione: nessuna di quelle famiglie è sotto scadenza, ed è la sola ragione per cui erano rimaste indietro. La decisione di ambito di ADR-031 le rimette dentro il conto.

Sono ora lette tutte e cinque, con gli offset presi dalle classi omonime della fonte esattamente come per le generazioni precedenti. La sola difficoltà stava nella nona, dove la specie dentro il record non è il numero nazionale ma quello interno del gioco e i due divergono dal 917 in avanti: senza la conversione le voci avrebbero portato numeri di specie esistenti e sbagliati, che è il difetto peggiore fra quelli possibili perché non si manifesta. La tabella di conversione si legge dal clone e non è trascritta, per la stessa ragione per cui si leggono di là le tabelle degli eventi.

Le due grandezze che cambiano sono queste: gli esemplari saliti da 1860 a 2115 e le specie distinte portate dai doni senza scadenza salite da 9 a 130, con l'unione di tutti i doni che passa da 261 a 325. La prova che la lettura sia giusta e non soltanto plausibile è che il numero di specie più alto di ciascuna famiglia coincide con il tetto del proprio gioco, cioè 893 per Spada e Scudo, 905 per Leggende Arceus, 493 per Diamante Lucente, 1008 per Scarlatto e Violetto e 721 per Z-A: se gli offset o la conversione fossero sbagliati quei cinque numeri non tornerebbero tutti.

Il documento generato non porta più alcuna cella che dica non letti, e al loro posto dichiara in prosa che le dieci famiglie sono lette e perché le ultime cinque lo sono diventate.
