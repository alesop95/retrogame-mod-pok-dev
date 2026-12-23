---
tipo: nota di studio
livello: codice
tags: [strumenti, script, riproducibilità]
up: "[[index]]"
vedi_anche: ["[[05-testo-e-charmap]]", "[[04-cifratura-gen3]]", "[[21-collaudo]]", "[[SOURCES]]"]
---

# Gli strumenti del progetto

Questa nota documenta gli strumenti del progetto, che cosa fanno e come si rilanciano. Non sono più pochi. Al 2026-12-23 la cartella `tools/` conta 191 voci tracciate di primo livello, contate con `git ls-files tools`: 144 programmi (140 in Python, 3 in PowerShell, 1 in Bash), 40 cartelle `pkhex-*` in C# sulla libreria del verificatore e 7 file di configurazione e di dati. Restano fuori da quel conto gli strumenti che vivono nelle cartelle dei sottoprogetti, come `gba-save-extraction-smeraldo/tools/` e `pokemon-gen12-gen3-bridge-original-hardware/tools/`. Le sezioni che seguono coprono gli strumenti che hanno un ragionamento da spiegare, non tutti: un indice completo e tracciato non c'è ancora, e oggi l'elenco intero, con la prima riga di descrizione di ciascuno, sta soltanto nelle note locali dell'agente, fuori da Git. Ogni file in `tools/` dice comunque in testa perché esiste e come si usa. Tutti rispondono al principio, registrato nella regola di token economy del progetto, di spingere su codice deterministico tutto ciò che non richiede comprensione semantica, e di conservarne l'esito come stato ispezionabile su disco invece che come risposta in una conversazione.

## La catena verso HOME, vista dagli strumenti

Il fuoco del progetto è una catena: gli esemplari nascono come file, si giudicano con la libreria PKHeX.Core compilata dal sorgente, si scrivono in copie di salvataggi di Rubino Omega o di Ultraluna, arrivano sul 3DS con Checkpoint, passano da Bank e Transporter ed entrano in HOME. I vincoli di ciascun passaggio, con la loro fonte, stanno in `pokedex-home-completo/CATENA-DI-TRASFERIMENTO.md`, e i passi sulla console in `pokedex-home-completo/RUNBOOK-PASSO-2.md`; questa sezione dice soltanto quale strumento serve a quale anello, perché la maggior parte di questi strumenti non ha altrove una descrizione tracciata. Ogni strumento citato porta in testa al proprio file il perché e l'uso.

La produzione passa da `tools/pkhex-genera`, che dal 2026-09-23 è il generatore del progetto (ADR-081): uno strumento Python deterministico decide le richieste dai dati del progetto, la libreria costruisce e giudica. Le voci che la libreria non sa costruire da sola, perché chiedono la ricerca di un seme e, per i cromatici, una coppia di identificativi compatibile con il valore di personalità, le produce `tools/pkhex-rng-gc`, che accetta un esemplare solo se il giudizio lo dice conforme. Gli scambi in gioco con un valore di personalità fissato si compongono senza cercare un seme: `genera-scambio-gen3.py`, descritto più sotto, e i suoi analoghi `genera-scambio-gen4.py` e `genera-scambio-gen5.py`, sulle voci che `censimento-scambi.py` legge dalle tabelle del verificatore. I doni da carta con la data di incontro fuori dalla finestra dell'evento si rigenerano con `tools/pkhex-ridata`, sul piano di `tools/piano-ridata.py` (ADR-126), cambiando soltanto ciò che serve alla data: stesso valore di personalità, stessi valori individuali, stesse mosse.

Il giudizio è `tools/pkhex-giudica`, descritto più sotto. La scrittura nelle copie è `tools/pkhex-scrivi-salvataggio`, che giudica di nuovo ogni esemplare e non sovrascrive mai il salvataggio di partenza; `tools/pkhex-togli-posti` toglie dei posti da una copia già fatta scrivendone una nuova, senza spostare gli altri esemplari, così che i controlli dei box del runbook restino validi. Le copie si raggruppano in giri numerati, e prima che un giro vada sulla console due controlli di chiusura ne rispondono: `tools/doppioni-nei-giri.py` si ferma se un giro non ancora passato in HOME porta un esemplare già presente identico, e `tools/giri-pronti.py` verifica che le copie dei giri pronti siano quelle giudicate e tutte conformi.

Dopo HOME la domanda cambia da che cosa produrre a che cosa manca e che cosa avanza. Il modulo `tools/in_home.py` tiene in un posto solo lo stato di ogni gruppo di copie, cioè se è davvero in HOME, per tutti gli strumenti che misurano la copertura. `tools/controllo-prima-di-bank.py` rifà sullo stesso giudizio tutte le misure di ciò che deve passare da Bank prima della chiusura, scrive `pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK.md` e con `--check-obblighi` ferma la chiusura su una decisione senza misura; `tools/copertura-lotti.py` dice quali caselle di specie e forma fino alla settima generazione le copie non coprono. Per ciò che avanza, `tools/elenco-da-liberare.py` lega ogni esemplare con la data fuori finestra al suo sostituto e compone l'elenco da liberare in HOME, `tools/censimento-parcheggio.py` trova le copie secondarie da parcheggiare in Scarlatto o Violetto e `tools/elenco-parcheggio.py` stampa il foglio delle copie doppie da liberare, e `tools/pkhex-parcheggio-switch` dice quanti esemplari accoglie ciascun gioco per Switch (ADR-164).

L'ultimo anello è il proprietario, che lavora da fogli stampati. `tools/lista-priorita.py` legge la lista delle pendenze in ordine di priorità dal registro e ne scrive la pagina delle azioni manuali e il PDF «Da fare» (ADR-163), `tools/foglio-coppie-gts.py` scrive il foglio delle coppie da scambiare nel GTS, e `tools/gia-fatti.py` controlla che né il registro né i fogli chiedano una cosa già fatta. I due controlli dei giri, il controllo prima di Bank, il piano delle date, l'elenco da liberare, il censimento e il foglio del parcheggio e i tre strumenti dei fogli del proprietario sono elencati in `tools/controlli-progetto.txt`, che `chiudi` esegue prima di ogni commit; gli strumenti in C# della catena non lo sono.

## Il presupposto comune: i disassemblati in locale

I primi strumenti del progetto, a cominciare da `extract_charmaps.py`, leggono dai disassemblati, che non stanno nel repository e non devono starci. Si ottengono con cloni superficiali, che bastano perché serve solo lo stato corrente.

```
git clone --depth 1 https://github.com/pret/pokecrystal
git clone --depth 1 https://github.com/pret/pokeemerald
git clone --depth 1 https://github.com/pret/pokered
```

Conviene tenerli fuori dal repository, per esempio in una cartella di lavoro temporanea. Il vantaggio del clone rispetto alla lettura via web è che permette di cercare nel codice invece di leggere riassunti, ed è precisamente così che sono state trovate le quattro correzioni registrate in [[SOURCES]].

## Dove vivono gli strumenti esterni, e perché non nel repository

Questo documento descrive due famiglie di strumenti che vanno tenute distinte, perché la loro collocazione segue regole opposte. Gli strumenti di questo progetto sono programmi propri, in Python con le dipendenze fissate in `tools/requirements.txt` e in C# sulla libreria del verificatore compilata dal sorgente, vivono in `tools/`, sono versionati e si leggono come si legge il resto del repository. Gli strumenti esterni sono binari di terzi da decine di megabyte, e non entrano nel repository in alcuna forma.

I tre posti candidati sono tre e due sono sbagliati, e vale enunciare perché, perché la ragione del secondo errore non è evidente ed è stata scoperta ragionandoci sopra il 2026-09-01.

Dentro `tools/` è sbagliato perché quella cartella è tracciata. Un binario di terzi vi finirebbe in un commit, e il caso peggiore non è la dimensione: alcuni di quegli strumenti scrivono accanto a sé, e ciò che il verificatore di conformità scrive sono copie di riserva di salvataggi, cioè esattamente la categoria che ADR-005 esclude dal version control senza eccezioni. In una cartella tracciata quelle copie starebbero a un `git add -A` di distanza dall'essere pubblicate.

Dentro `_notes/` è sbagliato per una ragione diversa e meno visibile. Quella cartella è esclusa in blocco, quindi il rischio del commit non c'è; l'esclusione però protegge dal commit e non dalla cancellazione, e la pulizia profonda di git, che è un gesto di manutenzione ordinaria, elimina proprio i file ignorati. Uno strumento collocato là viene distrutto da un comando che si dà per rimettere in ordine un albero di lavoro, e con esso spariscono le copie di riserva che ha scritto accanto a sé. Sono le sole copie che non si possono riscaricare.

Il posto giusto è fuori dal repository, in una cartella condivisa fra i progetti che ne hanno bisogno, per esempio `<cartella condivisa degli strumenti>\pkhex` e `<cartella condivisa degli strumenti>\dce`, il cui percorso reale resta nel livello privato della postazione. Ne discendono tre proprietà che nessuna delle altre due collocazioni ha: lo strumento non interagisce con git in alcun modo, sopravvive a qualunque operazione sul repository, ed è condiviso con gli altri progetti che nasceranno dal template invece di essere scaricato una volta per ciascuno. Il prezzo è che il percorso è specifico della macchina e va comunicato allo strumento che lo invoca, e i nostri lo prevedono già: si passa con l'opzione dedicata oppure si mette in una variabile d'ambiente.

## extract_charmaps.py

Sta in `pokemon-gen12-gen3-bridge-original-hardware/tools/` e genera le tabelle di codifica dei caratteri leggendo i charmap dei disassemblati.

```
python tools/extract_charmaps.py --pokecrystal PATH --pokeemerald PATH --out data
```

Produce tre file in `data/`. Il primo è la tabella di generazione 1 e 2, il secondo quella di generazione 3, ciascuna con i caratteri stampabili separati dai token di controllo e con l'indicazione del commit da cui provengono. Il terzo è la traduzione diretta fra i due spazi di codifica, che è il file che un convertitore usa davvero, e che elenca a parte i caratteri privi di destinazione.

Alla corsa corrente le cifre sono duecento caratteri stampabili per generazione 1 e 2, duecentoquarantotto per generazione 3, centoquarantasette corrispondenze e cinquantatre caratteri senza destinazione.

La proprietà importante di questo strumento non è cosa produce ma cosa si rifiuta di produrre. Prima di scrivere verifica un insieme di sentinelle, cioè i byte del terminatore, dello spazio, di A, Z, a, z, 0 e 9 in entrambe le tabelle, e se anche una sola non corrisponde non scrive nulla e riferisce lo scostamento. Se un giorno il formato dei charmap a monte cambia, il fallimento è rumoroso invece che silenzioso, che è esattamente il contrario di come si comportava la trascrizione a mano descritta in [[05-testo-e-charmap]].

## emerald_bag_decode.py

Sta in `gba-save-extraction-smeraldo/tools/` e legge un salvataggio di generazione 3 per diagnosticare lo zaino.

```
python tools/emerald_bag_decode.py PERCORSO.sav
python tools/emerald_bag_decode.py PERCORSO.sav --game frlg --json rapporto.json
```

Non scrive nulla sul salvataggio: legge, valida e riferisce. La sequenza è quella descritta in [[03-integrita-checksum]] e [[04-cifratura-gen3]], cioè individua i due slot, valida la firma e il checksum di ciascuna sezione, sceglie lo slot più recente secondo la regola del contatore, ricompone il blocco di salvataggio dalle sezioni, identifica il gioco, legge la chiave di cifratura al suo offset e smaschera le quantità dello zaino lasciando in chiaro quelle del deposito PC.

L'identificazione del gioco non si fida di un parametro: lo verifica. Il motivo viene da un caso reale documentato su Project Pokemon, dove un editor aveva identificato un salvataggio di Smeraldo come Rubino o Zaffiro e gli oggetti sono finiti negli slot sbagliati, il che è esattamente ciò che accade se si applica la maschera sbagliata, dato che Smeraldo maschera le quantità e Rubino e Zaffiro no. Lo strumento assegna un punteggio a ciascun candidato sulla base di prove indipendenti, cioè la plausibilità del conteggio della squadra al suo offset, il denaro smascherato entro il tetto, e la chiave dedotta da uno slot vuoto, e stampa le prove di tutti e tre invece di dichiarare solo il vincitore. Se due candidati pareggiano si ferma e chiede di indicare il gioco a mano, perché un'identificazione ambigua è un'informazione e non un dettaglio da risolvere tirando a sorte.

Riferisce poi le anomalie che sa riconoscere: un identificatore di oggetto fuori intervallo, una quantità nulla su uno slot occupato, una quantità oltre il tetto della tasca, uno slot popolato dopo un buco, e un identificatore duplicato nella stessa tasca. Sono cinque classi di anomalia che coprono i sintomi tipici di uno zaino manipolato da codici trucco.

Ha due verifiche incrociate che valgono più del resto. La prima è che il denaro, smascherato con la stessa chiave, deve stare sotto il suo tetto: se non ci sta, la chiave o l'offset sono sbagliati, e lo strumento lo dice invece di produrre numeri senza senso. La seconda è che uno slot vuoto in una tasca mascherata contiene la chiave stessa, quindi la chiave si ricava per una seconda via indipendente e le due si confrontano.

Sul lato Rosso Fuoco e Verde Foglia una prima stesura di questa nota diceva che lo strumento leggeva soltanto la chiave, senza elencare le tasche, perché i loro offset non erano verificati. Non è più così: lo strumento porta ora le tasche di quei due giochi, con la chiave a 0xF20 dentro SaveBlock2, e il suo commento di testa le dichiara verificate su `pret/pokefirered` il 2026-08-25, con la correzione di una fonte secondaria che indicava la chiave a 0x0AF8.

## Il pacchetto pokebridge

Non è uno strumento ma la prima parte del software vero, e sta in `pokemon-gen12-gen3-bridge-original-hardware/pokebridge/`. Copre gli strati dal primo al terzo della stratificazione descritta in [[20-architettura-codice]], cioè i dati generati, i modelli e i lettori e scrittori, per il solo lato Game Boy. Non ha dipendenze esterne.

I primitivi stanno in `gb.py`, e sono il posto dove vive la conoscenza che non appartiene a una generazione sola: interi a 16 e 24 bit big-endian, scomposizione dei nibble dei DV con la derivazione del quinto, byte dei PP diviso sei più due bit, e il pattern di DV che in generazione 2 significa lucentezza. I lettori e scrittori stanno in `gen1.py` e `gen2.py`, uno per generazione perché fra le due c'è un riordino e non un'estensione, e in `gen3.py`, che porta la struttura cifrata con la sua permutazione e il suo checksum: è il modulo più grande dei tre perché il valore di personalità è immutabile per costruzione e ogni copia che lo cambia passa da `with_personality`, come richiede il vincolo di ordine di `20-architettura-codice`. La transcodifica sta in `charmap.py`, che legge le tabelle generate e non contiene alcun valore scritto a mano.

Le prove si lanciano con `python tests/run_tests.py` dalla cartella del sottoprogetto, usano solo `unittest` della libreria standard e oggi sono centoquattordici. Vale la pena sapere che la prima esecuzione ne ha fatta fallire una, e che il difetto era nella prova e non nel codice: avevo scritto a mano il byte 0xA4 credendo fosse la lettera a, che invece è 0xA0. La prova ora ricava i byte dalla tabella invece di dichiararli, ed è la stessa lezione dello strumento qui sopra applicata ai test.

## catalogo-eventi-gen3.py

Genera `recreate-pokemon-distributions-events/EVENTI-GEN3.md`, cioè l'inventario delle 177 distribuzioni di evento di generazione 3, dalla tabella `EncountersWC3.cs` di `PKHeX` e dall'enumerazione `PIDType.cs` dello stesso repository. Il percorso del clone si passa sulla riga di comando, esattamente come `extract_charmaps.py` riceve quello dei disassemblati: quel clone non è una dipendenza di questo repository e non viene scaricato dallo strumento.

La ragione per cui il catalogo si genera invece di essere scritto è la stessa delle tabelle di codifica dei caratteri. Quei dati vivono nel codice di chi verifica e non in un documento, perché, come dichiara il commento della tabella stessa, i dati di quella generazione non sono mai stati conservati in forma binaria uniforme e sono scritti a mano uno per uno; trascriverli qui garantirebbe che le due copie divergano alla prima correzione a monte. Lo strumento ha un `--check` che dice se il catalogo è ancora allineato alla fonte, ed è il controllo da lanciare quando il clone viene aggiornato.

Ciò che lo strumento non fa va dichiarato: non giudica la legittimità di alcun esemplare e non ricostruisce alcun metodo, riporta ciò che la fonte dichiara. Le date degli eventi compaiono soltanto dove la fonte le porta nei commenti di blocco, e dove non le porta restano assenti invece di essere indovinate.

## genera-evento-gen3.py

Compone un esemplare da evento di terza generazione e lo scrive nelle due forme del dato. È il passo che il progetto aveva dichiarato aperto il 2026-08-28 e non aveva mai eseguito, cioè costruire un esemplare con il proprio codice e sottoporlo a un verificatore di conformità indipendente. Non richiede hardware, non tocca alcun account, e non produce nulla destinato a una collezione: produce un caso di prova.

La parte che discende dal seme non è scelta ed è quella su cui il grado di fiducia è alto: valore di personalità, sei valori individuali e sesso dell'allenatore di provenienza vengono dalle formule di `pokebridge.eventi`, verificate su duecentonove esemplari conservati. Tutto il resto è metadato dell'evento e viene da fonti di grado diverso, e qui sta la scelta di progetto che rende utile questo programma: esso stampa un rapporto campo per campo con la provenienza di ciascuno, compresi i due che nel codice d'origine portano la parola segnaposto. La ragione è che l'esperimento consiste nel far dire al verificatore quali campi sono sbagliati, e un campo la cui provenienza non sia dichiarata non insegna nulla quando viene contestato.

```powershell
python tools/genera-evento-gen3.py --self-test
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --elenco
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --evento 10ANNI --specie Pikachu --seme 0x9DF6 --lingua ITA --gioco rossofuoco --out _notes/prova
python tools/genera-evento-gen3.py --derivazione --seme 0x9DF6 --soglia-sesso 127 --ace _notes/fonti/cloni/ace-builder --evento 10ANNI
```

```bash
python tools/genera-evento-gen3.py --self-test
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --elenco
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --evento 10ANNI --specie Pikachu --seme 0x9DF6 --lingua ITA --gioco rossofuoco --out _notes/prova
python tools/genera-evento-gen3.py --derivazione --seme 0x9DF6 --soglia-sesso 127 --ace _notes/fonti/cloni/ace-builder --evento 10ANNI
```

I due file prodotti hanno estensione `.pk3` e `.ek3`. Il primo è la forma decifrata a ordine fisso, che è quella che gli strumenti della comunità accettano in ingresso; il secondo è la forma che il salvataggio contiene, cioè permutata secondo il valore di personalità e cifrata. Contengono gli stessi dati e la conversione fra le due è esatta nei due versi, ed è stata aggiunta a `pokebridge.gen3` come `to_canonical_bytes` e `from_canonical_bytes`, con sei prove nella suite fra cui il controllo negativo che verifica che le due forme differiscano davvero nei quarantotto byte centrali.

Dal 2026-09-01 il programma legge anche la tabella del verificatore invece del solo corpus del costruttore, e la differenza è di copertura: diciassette eventi contro centosettantatre voci su centosettantasette. Le quattro che restano fuori impiegano una forma del costruttore che il lettore non copre, e appartengono all'insieme giapponese, dove serve comunque una codifica dei caratteri che il progetto non ha ancora estratto.

```powershell
python tools/genera-evento-gen3.py --elenco --pkhex _notes/fonti/cloni/pkhex
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --indice 59 --seme 0x9DF6 --out _notes/prova
```

```bash
python tools/genera-evento-gen3.py --elenco --pkhex _notes/fonti/cloni/pkhex
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --indice 59 --seme 0x9DF6 --out _notes/prova
```

Dal medesimo giorno esiste il modo a lotto, che produce in una corsa tutti gli esemplari producibili e dichiara con la ragione quelli che non lo sono. Il seme non si passa più: si cerca fra i sessantacinquemilacinquecentotrentasei ammessi verificando i vincoli che la tabella dichiara, cioè la lucentezza e, dove la derivazione è implementata, il sesso dell'allenatore; e la ricerca riparte da dove si era fermata, cosicché due esemplari del medesimo evento non ricevano il medesimo valore di personalità.

```powershell
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --lotto _notes/lotti/lotto-eventi
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --lotto _notes/lotti/lotto-eventi --solo-ot 10ANNI
```

```bash
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --lotto _notes/lotti/lotto-eventi
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --lotto _notes/lotti/lotto-eventi --solo-ot 10ANNI
```

Dal 2026-09-02 il seme di partenza della ricerca dipende dall'indice della voce e non da quanto è accaduto alle voci precedenti, e la ragione è pratica prima che estetica. Con il cursore a scorrimento che il programma usava prima, una correzione su una voce spostava il seme di tutte quelle che venivano dopo di essa, quindi ogni esemplare già sottoposto a giudizio andava sottoposto di nuovo: il lavoro di verifica fatto a mano si perdeva a ogni correzione. Con la partenza legata all'indice una correzione cambia i soli esemplari che quella correzione riguarda. Lo scopo per cui il cursore esisteva resta soddisfatto, cioè che due voci del medesimo evento non ricevano il medesimo valore di personalità, perché due indici distinti partono da punti distinti, e il controllo che nessuno dei centoventidue esemplari condivida il valore di personalità con un altro è stato eseguito.

Sulla tabella intera l'esito al 2026-09-01, dopo la chiusura dei metodi, è di centoventidue esemplari prodotti e cinquantuno non producibili, e l'inventario delle ragioni con il loro costo sta nella sezione 10 di `recreate-pokemon-distributions-events/STUDIO-04-campagna-di-trasferimento-e-il-tracciatore.md`. Delle cinquantuno che restano, cinquanta sono uova e una impiega un generatore pseudocasuale diverso: nessuna voce è più bloccata dal metodo di generazione né dalla codifica dei caratteri. Il programma non produce nulla per una voce che non sappia fare, e la scelta va difesa perché è la sola sicura: un generatore che produca qualcosa per ogni voce è peggio di uno che si rifiuti, poiché un esemplare sbagliato in mezzo a centosettanta giusti non si trova guardando.

Alcune voci non fissano il nome dell'allenatore, l'identificativo o il sesso, e quella non è una lacuna della tabella ma una istruzione: quegli eventi prendono i tre campi dal salvataggio in cui vengono riscattati. Si passano quindi al programma con `--allenatore`, nella forma `nome:identificativo:segreto:sesso`, e senza di esso quelle voci vengono dichiarate non producibili invece di ricevere un valore inventato. La ragione non è formale: un esemplare con un allenatore inventato porterebbe per sempre il nome di uno sconosciuto dentro la collezione.

```powershell
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --lotto _notes/lotti/lotto-eventi --allenatore "MARIO:31121:5432:maschio"
```

```bash
python tools/genera-evento-gen3.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --lotto _notes/lotti/lotto-eventi --allenatore "MARIO:31121:5432:maschio"
```

Due dati che il programma legge dalla fonte meritano una nota, perché sono i soli che non discendono da una formula e perché la loro lettura porta un controllo del conteggio. Il primo è l'elenco degli ottantasei semi dell'unico evento distribuito per semi noti, dal quale se ne esclude uno che la fonte dichiara distribuito in una sola delle sue cinque varianti. Il secondo è la tabella dei caratteri giapponese, che il progetto ha estratto lo stesso giorno da `PKHeX.Core/PKM/Strings/StringConverter3.cs` e che vive in `data/charmap-gen3-jp.json`. Su entrambi il controllo del conteggio non è una formalità: una lettura che perdesse una parte dell'elenco non produrrebbe un errore ma un insieme più povero dal quale si continuerebbe a generare esemplari validi, e una tabella letta con uno scostamento di una posizione produrrebbe nomi plausibili e sbagliati. Per questo l'estrazione della tabella verifica anche tre byte di cui si conosce il valore atteso, scelti fra quelli su cui la tabella internazionale dice altro.

L'elenco stampa le voci raggruppate per allenatore e identificativo con l'intervallo di indici di ciascun gruppo, e la composizione di una voce sola si chiede per indice. Serve comunque il sorgente del costruttore, perché da esso vengono tre dati che la tabella non porta, cioè la corrispondenza fra numerazione nazionale e identificativi interni di specie, i gruppi di crescita e i punti potenza delle mosse.

Un esito di questo doppio percorso vale registrare, perché è una verifica che nessuno aveva cercato. Il medesimo esemplare composto dalle due fonti indipendenti risulta identico byte per byte: un errore nella conversione fra le numerazioni, nella correzione registrata o nelle formule avrebbe prodotto una differenza, e non ce n'è. Due strade per lo stesso punto valgono una autorità esterna e costano meno.

Il passo successivo non è del programma: si apre il file `.pk3` con lo strumento di conformità e si legge che cosa esso obietta, confrontando ogni obiezione con la colonna della provenienza. È quella colonna a dire se un difetto sia nostro o dei dati di terzi, e senza di essa l'esito dell'esperimento sarebbe un elenco di errori senza responsabile.

Due difetti di questo programma valgono la menzione perché sono lo stesso difetto in due posti, e nessuno dei due produce un errore. Il costruttore indicizza gli eventi per sigla e le mosse per etichetta leggibile, e cercare per sigla nella tabella delle mosse restituisce zero risultati invece di un errore: l'esemplare esce senza mosse e sembra una lacuna della fonte. Il file delle mosse è la conversione di un foglio di calcolo e la colonna dell'identificativo ha per nome la stringa vuota, quindi cercare una chiave chiamata `id` restituisce un dizionario vuoto e i punti potenza restano a zero. Il principio che ne discende, e che vale oltre questi due casi, è che una ricerca per chiave dentro un dato di terzi va corredata di un controllo sul fatto che abbia trovato qualcosa, perché il silenzio di un dizionario vuoto è indistinguibile da un dato assente.

## PKHeX, il verificatore di conformità: dove si prende e come si usa

È lo strumento con cui si sottopone a giudizio esterno un esemplare prodotto da questo progetto, ed è la seconda metà dell'esperimento che `genera-evento-gen3.py` prepara. Il registro delle fonti lo elenca fra le implementazioni di riferimento; qui sta la procedura, perché una procedura che vive in una conversazione è perduta alla sessione successiva.

Sul dove prenderlo va detto il punto che fa perdere tempo, verificato il 2026-09-01. La pagina dei rilasci sul servizio di repository non contiene alcun binario: i soli due allegati del rilascio sono l'archivio del codice sorgente nelle due forme consuete, e quella pagina serve a leggere il registro delle modifiche e a sapere quale sia la versione corrente. Il binario si scarica dal sito della comunità che lo ospita, cioè `https://projectpokemon.org/home/files/file/1-pkhex/`.

Sul requisito, il file di presentazione del progetto dichiara che si tratta di un'applicazione Windows Forms che richiede la decima versione dell'ambiente di esecuzione. Serve quindi il pacchetto denominato Desktop Runtime nella variante a sessantaquattro bit, e non l'insieme di sviluppo né la variante per applicazioni web: in sua assenza il programma si avvia e termina subito, oppure il sistema propone da sé il download.

Due dettagli di primo avvio non sono deducibili dalla documentazione.

Il primo è che il programma propone di creare una cartella di riserva accanto al proprio eseguibile, dove conserverà una copia dei salvataggi che apre. La risposta corretta per questo progetto è affermativa, e non è una preferenza: la regola sull'hardware pretende un backup prima di ogni scrittura, e uno strumento che lo faccia da sé è un presidio in più e non un ingombro. Proprio perché quella cartella conterrà copie di salvataggi, l'eseguibile va collocato dove la sezione iniziale di questo documento prescrive, cioè fuori dal repository: le copie di riserva sono la ragione più forte di quella regola, perché sono irriproducibili e una pulizia profonda del repository le eliminerebbe insieme a tutto ciò che è ignorato.

Il secondo è che il programma si avvia caricando un salvataggio vuoto di una generazione recente, e questo determina il formato con cui l'editor lavora. Ne segue che per esaminare un esemplare di terza generazione conviene prima portare l'editor in quel contesto, creando un salvataggio vuoto della generazione giusta dal menu dei file, e soltanto dopo trascinare il file dell'esemplare sulla finestra. Trascinandolo mentre è caricato un salvataggio di un'altra generazione, il programma tenta una conversione di formato che non è ciò che si vuole misurare: l'esperimento chiede se l'esemplare sia conforme come esemplare di terza generazione, non se sia convertibile.

Sui menu vale registrare ciò che è stato verificato sulle schermate del 2026-09-01, perché una indicazione sbagliata costa tempo e io ne avevo data una. Il menu dei file non contiene alcuna voce per creare un salvataggio vuoto: ha soltanto l'apertura, il salvataggio di un esemplare, l'esportazione del salvataggio e la chiusura. Le tre voci utili stanno altrove. Sotto gli strumenti, nel sottomenu dei dati, ci sono il caricamento e l'esportazione delle scatole, un rapporto sul contenuto di una scatola, tre basi di dati e un editore a lotti; sotto la risoluzione dei problemi c'è il caricamento forzato di un salvataggio, che serve quando il programma non riconosce il formato; e sotto il sottomenu dedicato al formato testuale delle squadre c'è l'importazione di un insieme dagli appunti.

Delle tre basi di dati va corretta una affermazione che questo documento ha portato per poche ore, perché era sbagliata e la verifica costava una esportazione. Avevo scritto che la base di dati dei doni segreti contenesse la medesima tabella da cui `catalogo-eventi-gen3.py` genera il nostro catalogo. Non è così, e la prova è l'esportazione integrale di quella base fatta il 2026-09-01: ottocentosettantuno file, nessuno dei quali di terza generazione. Le estensioni presenti coprono dalla quarta alla nona generazione, cioè ottantaquattro carte di quarta, duecentoquattro di quinta, trecentosessantadue e centoventiquattro delle due successive, e il resto delle ultime.

La ragione è nella natura del dato e la conosciamo già: la terza generazione non ha mai avuto un formato binario uniforme per i doni, e la sua tabella vive nel codice del verificatore invece che in file distribuibili, come il commento della tabella stessa dichiara e come il nostro catalogo riporta. Ne segue che gli eventi di terza generazione non stanno nella base dei doni segreti ma in quella degli incontri, che espone i modelli di incontro fra cui i doni di quella generazione.

L'esportazione ha però un valore che non era il suo scopo, ed è maggiore di quello cercato. Ottocentosettantuno carte di dono dalla quarta alla nona generazione sono il materiale della campagna di trasferimento per le generazioni che hanno una porta sola: una carta iniettata in un salvataggio di quarta o quinta generazione si riscatta dentro il gioco, e l'esemplare lo genera il gioco. È la medesima logica per cui la ricreazione della distribuzione di terza generazione è coerente per costruzione, e su quelle due generazioni è la via più fedele che esista.

Il giudizio si legge dall'indicatore di conformità che il programma mostra accanto all'immagine dell'esemplare, in alto a sinistra: cliccandolo si apre il rapporto. Quel rapporto è il risultato dell'esperimento, e va confrontato voce per voce con la colonna delle provenienze che `genera-evento-gen3.py` stampa, perché è quella a dire se un difetto contestato sia nostro o dei dati di terzi da cui i metadati provengono.

## pkhex-giudica

Il giudizio di conformità con l'interfaccia di PKHeX descritto sopra è una prova fatta da una persona, e il suo resoconto in `recreate-pokemon-distributions-events/giudizi-esterni.json` dice che cosa è stato visto un certo giorno, non se i file che stanno oggi sul disco siano gli stessi. Dal 2026-09-24 la stessa prova è ripetibile senza interfaccia: `tools/pkhex-giudica` è un programma C# sulla libreria PKHeX.Core compilata dal clone in `_notes/fonti/cloni/pkhex`, la stessa usata da `tools/pkhex-genera`, e applica `LegalityAnalysis` a ogni file di esemplare delle cartelle ricevute, scrivendo un JSON con l'impronta SHA-256, la specie, il contesto, l'esito e, per i contestati, le righe del rapporto in inglese.

Il punto che decide l'esito è il contesto. La libreria giudica alcune regole in funzione del salvataggio attivo, e senza salvataggio applica le regole della Virtual Console: la prima corsa, fatta così, contestava 159 dei 165 esemplari del lotto di Game Boy per le mosse degli eventi dell'epoca delle cartucce, che quelle regole non ammettono. Il programma riproduce quindi ciò che l'interfaccia fa quando riceve un file all'avvio, cioè `StartupArguments.GetBlank`: un salvataggio vuoto del gioco predefinito per il contesto dell'esemplare, con allenatore e lingua dell'esemplare, attivato con `ParseSettings.InitFromSaveFileData`. Con quel contesto lo stesso lotto passa 164 su 165. Il salvataggio vuoto è intestato a chi detiene l'esemplare, non all'allenatore originale. Per un dono di sesta generazione l'allenatore originale è la sigla dell'evento, e la prima versione, che usava quel nome, contestava a 73 doni su 78 il detentore. Una cartella scritta come `CARTELLA=VERSIONE` usa un salvataggio vuoto di quella versione, e resta vero che un salvataggio vuoto non è il salvataggio reale che riceverà l'esemplare: la barriera coreana di ADR-040 si vede solo giudicando con la versione e la lingua del gioco di destinazione. Dal 2026-09-30 una cartella scritta come `CARTELLA=VC` si giudica nel contesto della Console Virtuale anche per il formato di Game Boy, che è il contesto giusto per ciò che parte verso la banca da quelle edizioni: la prima occorrenza è il Mew GF di `pkhex-mew-vc`, che nel contesto delle cartucce risulta senza incontro.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-giudica"
dotnet run -c Release -- "../../recreate-pokemon-distributions-events/giudizi-pkhex-core.json" "../../_notes/lotti/lotto-eventi" "../../_notes/lotti/lotto-eventi-gen4" "../../_notes/lotti/lotto-eventi-gen5"
```

L'uscita tracciata è `recreate-pokemon-distributions-events/giudizi-pkhex-core.json`, generata e non autorata; il registro dei giudizi umani resta accanto e non si fonde con essa, perché le due cose misurano oggetti diversi, cioè un file oggi e una prova di allora.

La chiave di ogni voce è, dal 2026-10-07, il percorso della cartella passata relativo alla cartella `lotti` che la contiene, con barre in avanti, una barra e il nome del file (`ChiaveDelLotto` in `Program.cs`); una cartella fuori da una cartella `lotti` ha per chiave il solo proprio nome. Per un lotto che tiene gli esemplari direttamente nella propria cartella la chiave è quella di prima, `lotto-gb/...`; per uno che li tiene in una sottocartella porta anche la sottocartella. Fino al 2026-10-06 la chiave era il solo nome dell'ultima cartella, e le 376 voci del complemento del Rubino, giudicato passando `_notes/lotti/lotto-complemento-rubino/esemplari`, avevano chiave `esemplari/...`, la stessa che sarebbe toccata ai file di `lotto-parco-lotta/esemplari/`, con la seconda corsa che sovrascriveva la prima nel file unito. Il 2026-10-07 le 376 chiavi sono state rinominate in `lotto-complemento-rubino/esemplari/...` sul testo del registro, con le impronte verificate sui file, e la stessa regola è passata ai tre lettori e scrittori che la ripetono: `tools/checklist-pokedex.py`, che cerca il giudizio con `os.path.relpath` da `_notes/lotti`, `tools/pkhex-scrivi-salvataggio`, che scrive l'origine nei rapporti delle copie, e `tools/stampa-collezione.py`, che accetta anche la forma breve finché le copie scritte prima non sono rifatte. Misure della verifica: rigiudicato il complemento con il giudice ricompilato, 376 voci identiche a quelle rinominate; checklist e coda rigenerate identiche byte per byte; la versione precedente della checklist, letta sul registro rinominato, dava invece 179 voci «giudizio da rifare», che è la prova che il confronto distingue. Le regole delle quattro copie vanno cambiate insieme.

## pkhex-genera

È il generatore di terza generazione sulla libreria, per ADR-080: legge le richieste scritte da `tools/manifesto-complemento-rubino.py`, oppure un manifesto scritto a mano nella stessa forma, e per ciascuna cerca fra gli incontri che la libreria dichiara per quella specie e quei giochi una voce della classe e del luogo richiesti. Costruisce l'esemplare con l'allenatore del gioco, mai cromatico, lo fa evolvere, gli insegna le mosse e gli assegna i fiocchi se la richiesta lo chiede, e lo scrive soltanto se `LegalityAnalysis` lo giudica legale, come `.pk3` in chiaro da ottanta byte con un `rapporto.json` che porta voce, specie, forma, livello, esito e impronta SHA-256. Per Rubino, Zaffiro, Colosseum e XD l'identificativo dell'allenatore si sceglie fra quelli che i metodi del gioco possono produrre, partendo dalla coppia del manifesto.

L'allenatore è italiano, salvo che il manifesto gli dia il campo `lingua` con il nome di una lingua della libreria, per esempio `Japanese`. L'opzione esiste dal 2026-10-05 per le tre Ombre delle carte e-Reader di Colosseum, Togepi di livello 20, Mareep di livello 37 e Scizor di livello 50 dell'elenco `Encounters3Colo.EReader`, luogo 128: la libreria le propone soltanto a un esemplare giapponese e contesta in ogni altra lingua un'Ombra di quell'elenco, perché le carte uscirono solo in Giappone. La lingua dell'allenatore è anche quella del modello con cui si interroga la libreria. La prima corsa ha dato 3 conformi su 3 in `_notes/lotti/lotto-ombre-ereader-jp/`, con IV a zero come la libreria impone, e `pkhex-giudica` sulla cartella dà 3 su 3 nel contesto predefinito, Smeraldo giapponese, e con `=E`. Un salvataggio vuoto di Colosseum, con `=COLO`, non si costruisce per un `.pk3` e il giudice si ferma con un'eccezione: il contesto giusto per ciò che parte verso la banca è comunque quello del portatile.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-genera"
dotnet run -c Release -- "../../_notes/lotti/lotto-ombre-ereader-jp/richieste.json" "../../_notes/lotti/lotto-ombre-ereader-jp"
```

## pkhex-parco-amici

È il primo anello della catena verso HOME eseguito dalla libreria invece che da una sua imitazione, per ADR-082. Legge in sola lettura i lotti di terza generazione già conformi ed esclude le voci con una macchina nascosta, che il Parco Amici rifiuterebbe e che restano una decisione del proprietario. Fa schiudere le uova in terza generazione, converte con `PK3.ConvertToPK4()`, giudica ogni risultato in un salvataggio vuoto di SoulSilver con la lingua dell'esemplare, e scrive il `.pk4` in chiaro con un manifesto. Rifiuta una destinazione che contenga già file `.pk4`, quindi un lotto precedente va spostato prima. La data di incontro viene dall'orologio, quindi due corse in giorni diversi danno file diversi e ugualmente conformi.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-parco-amici"
dotnet run -c Release -- "../../_notes/lotti/lotto-parco-amici-gen4" "../../_notes/lotti/lotto-eventi" "../../_notes/lotti/lotto-incontri-gen3" "../../_notes/lotti/lotto-scambi-gen3"
```

## pkhex-dono

Genera un dono segreto di sesta o settima generazione dalle carte ufficiali contenute nella libreria, cioè `EncounterEvent.MGDB_G6` e `MGDB_G7`, come lo riceverebbe il gioco di un salvataggio dato. Carica il salvataggio, che fornisce allenatore, lingua e contesto di giudizio. Prende le carte con la specie, ed eventualmente la forma, richiesta. Genera ciascun esemplare con `ConvertToPKM`, lo giudica con quel salvataggio attivo e lo scrive con un rapporto. Una stessa carta esiste in più lingue con lo stesso numero, e il nome del file porta anche la posizione per non sovrascriverle. Con `--descrivi` scrive i campi delle carte richieste senza generare nulla, e per le uova prova la conversione e ne riporta le date. Con `--copia-salvataggio` scrive il primo esemplare conforme nel primo posto libero di una copia del salvataggio, ricarica la copia e confronta byte per byte il posto riletto; il salvataggio di partenza non viene mai modificato. La prima prova, il 2026-09-24, è quella del Vivillon Motivo Poké Ball su un Y preso online, e resta sul PC per `rules/hardware-and-perimeter.md`. Con `--lotto` lo strumento legge le richieste di `tools/checklist-pokedex.py --richieste-doni` e scrive un lotto. Per ogni richiesta prende la carta nella posizione indicata fra i soli esemplari della base, e la rifiuta se specie o forma non coincidono. Genera con il salvataggio reale di sesta o settima generazione e, se l'esito è contestato, con salvataggi vuoti delle altre versioni intestati allo stesso allenatore. Il primo lotto, il 2026-09-24, ha dato 78 conformi su 84. Le 6 contestate erano uova non schiuse, e il 2026-09-25 lo strumento le fa schiudere quando la versione non schiusa è contestata, come farebbe il gioco prima del trasferimento: il lotto è a 84 su 84.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-dono"
dotnet run -c Release -- "../../_notes/salvataggi/terzi/main(7)" "../../_notes/salvataggi/prove/prova-vivillon-y-2" 666/19 --copia-salvataggio "../../_notes/salvataggi/prove/prova-vivillon-y-2/main-con-vivillon"
```

## pkhex-forme-battaglia

Scrive in JSON le coppie specie e forma che la libreria dichiara di sola battaglia, interrogando `FormInfo.IsBattleOnlyForm` su ogni specie del Dex Nazionale e su ogni indice di forma da 1 a 31, con il commit del clone da cui la risposta viene. Esiste perché fino al 2026-09-29 `checklist-pokedex.py` leggeva dal sorgente i due elenchi di specie `BattleMegas` e `BattleForms` e marcava di sola battaglia ogni forma non base di quelle specie: interrogata la regola sulle 170 forme così marcate, 29 si depositano, fra cui il Greninja con Morfosi, che scade con la banca. La regola per forma è un'espressione C# e non una tabella, quindi non la legge Python ma la valuta la libreria. La checklist legge l'uscita da `_notes/lavoro/dati/forme-di-battaglia.json`, oppure dal percorso passato con `--forme-battaglia`, e va rigenerata dopo ogni aggiornamento del clone.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-forme-battaglia"
dotnet run -c Release -- "../../_notes/lavoro/dati/forme-di-battaglia.json"
```

## pkhex-mew-vc

Genera il Mew GF della Console Virtuale, allenatore GF e identificativo 22796, che è il solo Mew di prima generazione che il deposito accetti. La libreria lo conosce come `Encounters1VC.Gift` e lo ammette soltanto fuori dall'epoca delle cartucce, quindi lo strumento imposta `ParseSettings.AllowEraCartGB` a falso, chiede l'incontro, genera un esemplare giapponese e uno internazionale, che è tutto ciò che il formato PK1 distingue, e li giudica. Il giudizio di controllo si fa con `pkhex-giudica` passando la cartella come `CARTELLA=VC`, perché un salvataggio vuoto di Game Boy è sempre dell'epoca delle cartucce e vi il Mew risulterebbe senza incontro.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-mew-vc"
dotnet run -c Release -- "../../_notes/lotti/lotto-mew-vc"
```

## pkhex-doni-gb

Genera dalla libreria i doni di Game Boy che il lotto di prima e seconda generazione, nato da `genera-evento-gb.py` prima di ADR-081, non copriva: i doni di Pokémon Stadium e Stadium 2 nella variante giapponese, allenatore スタジアム con identificativo 1999 per il primo, e le quattordici uova dell'Uovo Strano di Cristallo. Chiede alla libreria, nell'epoca delle cartucce, gli incontri di ogni specie da 1 a 251 e tiene gli `EncounterGift1` con tipo di allenatore `Stadium`, gli `EncounterGift2` con `GiftStadiumJPN` e gli incontri statici di Cristallo che sono uova e portano Stordipugno, perché l'elenco dell'Uovo Strano è interno alla libreria e si raggiunge così. Il giudizio di controllo si fa con `pkhex-giudica` senza contesto aggiuntivo.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-doni-gb"
dotnet run -c Release -- "../../_notes/lotti/lotto-doni-gb"
```

## pkhex-periferiche

Genera dalla libreria gli esemplari che le periferiche consegnavano: il Pokéwalker di Oro HeartGold e Argento SoulSilver, gli scambi di Hayley, Giulia in italiano, in My Pokémon Ranch, e il Dream Radar di Nero 2 e Bianco 2. Legge `_notes/lotti/lotto-periferiche/richieste.json`, scritto dalle voci periferiche della coda con i dettagli della checklist, e per ciascuna tiene l'incontro della classe giusta, `EncounterStatic4Pokewalker`, `EncounterTrade4RanchGift` o `EncounterStatic5Radar`, con il livello e il corso richiesti per il Pokéwalker, perché la stessa specie compare in corsi diversi allo stesso livello. I corsi Rally, Gita e Prato Amicizia erano distribuiti solo in Giappone, e il Gita anche in Corea: la libreria non lo impone, ma lo strumento li genera con un allenatore giapponese. Scrive `EVT-T-<numero>-<specie>.pkN`, che la checklist collega alle proprie voci attraverso `LOTTI_PER_CODICE`.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-periferiche"
dotnet run -c Release -- "../../_notes/lotti/lotto-periferiche/richieste.json" "../../_notes/lotti/lotto-periferiche"
```

Due dispositivi del file di richieste non sono periferiche ma incontri statici, e stanno qui perché la procedura è la stessa. Il dispositivo `statico5`, dal 2026-09-30, prende gli incontri di Nero e Bianco sbloccati da un oggetto distribuito, come il Victini del Passo Libertà. Il dispositivo `statico7`, dal 2026-10-05, prende i doni statici di Ultrasole e Ultraluna, cioè gli `EncounterStatic7`: la voce si sceglie per luogo, forma e livello, perché la spiaggia di Ohana, luogo 202, consegna specie diverse in forme totem diverse, e l'allenatore prende la versione dell'incontro quando questo è esclusivo di una delle due edizioni. Il primo lotto, in `_notes/lotti/lotto-statici-gen7/`, porta il Pikachu di Ohana di livello 40 (`Encounters7USUM.cs` riga 39) e gli undici doni di taglia totem, cioè il Mimikyu comune alle due edizioni (riga 43), i cinque di Ultrasole (righe 183-187) e i cinque di Ultraluna (righe 210-214), nella forma totem che al trasferimento torna alla base. La prima corsa ha dato 12 conformi su 12, e `pkhex-giudica` dà 12 su 12 nel contesto predefinito, Ultraluna, e in quelli imposti di Ultrasole e Ultraluna. Il rapporto porta anche la forma e il gioco di origine di ciascun esemplare.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-periferiche"
dotnet run -c Release -- "../../_notes/lotti/lotto-statici-gen7/richieste.json" "../../_notes/lotti/lotto-statici-gen7"
```

Il dispositivo `ranger`, dal 2026-10-06, genera l'uovo di Manaphy di Pokémon Ranger, che per decisione del proprietario di quel giorno è una voce a sé della collezione. La libreria non lo tiene fra le carte di `EncounterEvent.MGDB_G4` ma come una carta a parte, `EncounterGenerator4.RangerManaphy` (`EncounterGenerator4.cs` riga 14), che l'enumeratore propone prima delle carte per ogni Manaphy (`EncounterPossible4.cs` riga 84) e riconosce con `PGT.IsRangerManaphy` (`PGT.cs` righe 400-424): specie 490, lingua non coreana, luogo dell'uovo Pokémon Ranger, 3001, oppure Scambio, 2002. Lo strumento lo chiede alla libreria per Diamante e Perla, lo costruisce con `ConvertToPKM`, che passa da `SetDefaultManaphyEggDetails` (`PGT.cs` righe 287-316), con l'allenatore del progetto di `recreate-pokemon-distributions-events/allenatore.json`, Alessio, 42317 e identificativo segreto 58164, maschio, italiano, in Diamante, che è anche il gioco che la libreria sceglie da sé per un allenatore che non sia di quarta generazione. L'identificativo segreto è quello dei lotti di quarta generazione composti da `genera-evento-gen4.py` e da `genera-incontro-gen4.py`; fino al 2026-10-07 gli altri dispositivi di questo strumento portavano invece 5147, corretto con ADR-099 come descritto sotto. L'uovo si fa poi schiudere nello stesso gioco e si scrive schiuso, per tre ragioni: il Trasferimento verso la quinta generazione non accetta uova, `IsRangerManaphy` ammette un uovo soltanto nel formato di quarta generazione, e gli esemplari di `lotto-eventi-gen4` sono tutti consegnati fuori dall'uovo. È la stessa regola di `pkhex-dono` e di `pkhex-scrivi-salvataggio`, anticipata al gioco d'origine invece che lasciata al salvataggio di sesta generazione che riceve la copia, dove la schiusa darebbe un luogo che la catena reale non produce. Lo strumento scrive l'esemplare solo se la carta riconosciuta dal giudizio è proprio l'uovo di Manaphy, perché il nome dell'incontro, «Event Gift (PGT)», è quello di ogni carta di quarta generazione. Due difetti della libreria, visti nella prima corsa, sono a rapporto e non bloccano: l'uovo appena consegnato è contestato per la data di incontro, che `SetDefaultManaphyEggDetails` scrive anche se un uovo non schiuso non ne ha una, e l'amicizia esce a zero, perché `ConvertToPKM` la prende dai cicli di schiusa della specie letta prima di scriverla, cioè della specie 0; lo strumento la riporta a 120, il valore che il gioco dà a ogni esemplare appena nato, e la libreria lo giudica conforme in entrambi i casi.

La prima corsa, il 2026-10-06, ha dato 1 conforme su 1 in `_notes/lotti/lotto-manaphy-ranger/`: Manaphy di livello 1, schiuso a Flemminia, luogo 4, da un uovo di Pokémon Ranger, Poké Ball, Idratazione, mosse Codadiluce, Bolla e Docciascudo, incontro fatidico, non cromatico. `pkhex-giudica` dà 1 su 1 nel contesto predefinito, SoulSilver italiano, e in quello imposto di Diamante, ed è unito al registro con `unisci-giudizi.py`. Convertito alla sesta generazione come fa `pkhex-scrivi-salvataggio`, cioè `EntityConverter.ConvertToType` e `AdaptToSaveFile` sul Rubino Omega d'appoggio `terzi/main (1)` con il suo allenatore come riferimento, resta conforme e riconosciuto come la stessa carta, con luogo del Trasferimento 30001 e la geolocalizzazione del salvataggio; convertito ancora alla settima resta conforme. La prova non ha scritto alcuna copia.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-periferiche"
dotnet run -c Release -- "../../_notes/lotti/lotto-manaphy-ranger/richieste.json" "../../_notes/lotti/lotto-manaphy-ranger"
```

L'allenatore, dal 2026-10-07, viene da `recreate-pokemon-distributions-events/allenatore.json` per tutti i dispositivi, con nome, TID, SID, sesso e lingua; lo strumento cerca il file risalendo dalla cartella corrente, quindi i comandi sopra non cambiano. Fino a quel giorno nome e identificativi erano scritti a mano nel sorgente, e tutti i dispositivi tranne `ranger` portavano l'identificativo segreto 5147, senza fonte né motivo documentato, mentre il file e gli altri generatori dicevano 58164. ADR-099 ha unificato su 58164. Misura con `pkhex-identificativi`, prima: 201 esemplari dell'allenatore del progetto con SID 5147, cioè 32 in `lotto-periferiche`, 156 in `lotto-periferiche-secondo-tempo`, 12 in `lotto-statici-gen7`, 1 in `lotto-oggetti-gen5`. I quattro lotti sono stati rigenerati per intero con i comandi sopra, perché il PID del Pokéwalker e di quinta generazione dipende dal SID e correggere solo i byte dell'identificativo avrebbe prodotto esemplari non conformi. Le corse hanno dato 40, 170, 12 e 1 conformi, senza falliti; per il secondo tempo la corsa di correzione del 2026-09-30, `richieste-correzione.json`, non serve più, perché le due specie del Ranch che correggeva sono già giuste in `richieste.json`. Dopo: 201 su 201 con SID 58164, stessi nomi di file, stesse specie, stessi allenatori, nessun cromatico prima né dopo; `pkhex-giudica` dà 223 conformi su 223 negli stessi contesti di prima, e le 223 voci del registro sono state sostituite sul testo, con le impronte verificate sui file. Le 12 voci di settima generazione mostrano ora l'identificativo a sei cifre 878221 invece di 356109. I lotti vecchi sono in `_notes/archivio/lotti-sid-5147-2026-10-07/`.

## pkhex-scambi-gen67

Genera dalla libreria gli scambi in gioco di X e Y, Rubino Omega e Zaffiro Alpha, Sole e Luna, Ultrasole e Ultraluna, che per decisione del proprietario del 2026-10-05 entrano nella collezione perché arrivano al deposito soltanto attraverso la banca, che chiude il 2027-02-26. Gli scambi di Let's Go restano fuori, perché quei giochi si collegano al deposito direttamente. Lo strumento legge per riflessione le quattro tabelle interne `TradeGift_XY`, `TradeGift_AO`, `TradeGift_SM` e `TradeGift_USUM`, che sono le stesse da cui `CENSIMENTO-SCAMBI.md` è generato, e per ogni voce genera un esemplare con `ConvertToPKM` e un allenatore italiano della prima versione del gruppo, cioè X, Rubino Omega, Sole e Ultrasole, mai cromatico. Lo giudica con un salvataggio vuoto di quella versione intestato all'allenatore che lo riceve, come fa `pkhex-giudica`, e scrive soltanto i conformi, come `SCB-<generazione>-<gruppo>-<nn>-<numero>.pkN`, con un `rapporto.json` che porta gioco, specie, forma, soprannome, allenatore, identificativo, contesto di giudizio e impronta SHA-256. Rifiuta una cartella che contenga già esemplari.

Due voci di settima generazione evolvono durante lo scambio, il Graveler di Alola in Golem di Alola e il Phantump in Trevenant: la libreria consegna la specie evoluta, e il nome del file e il campo `specie` del rapporto portano quella, con la specie della tabella accanto. Le tabelle non hanno voci esclusive di una sola versione, quindi le voci sono 26 e gli esemplari 26: 9 di X e Y, 3 di Rubino Omega e Zaffiro Alpha, 7 di Sole e Luna, 7 di Ultrasole e Ultraluna, tutti con soprannome e allenatore in italiano. La prima corsa, il 2026-10-05, ha dato 26 conformi su 26, e `pkhex-giudica` sulla cartella dà 26 su 26 nel contesto predefinito, Zaffiro Alpha e Ultraluna, e in quelli imposti di X, Rubino Omega, Sole e Ultrasole. Le specie e gli identificativi coincidono con il censimento e con l'elenco di comunità del foglio `Pre-Switch era` in `_notes/fonti/corpus-residuo/recuperati-2026-10-05/foglio-b.xlsx`.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-scambi-gen67"
dotnet run -c Release -- "../../_notes/lotti/lotto-scambi-gen67"
```

Dal 2026-10-07 anche questo strumento prende l'allenatore che riceve lo scambio da `allenatore.json`, come `pkhex-periferiche`, invece del 5147 scritto a mano. Il lotto non è stato rigenerato: `pkhex-identificativi --tid 42317` non trova nessun esemplare dell'allenatore del progetto fra i 26, perché uno scambio in gioco porta l'allenatore e gli identificativi del personaggio che lo cede, quindi ADR-099 non lo tocca.

## pkhex-scrivi-salvataggio

È lo strumento del passo 2 della roadmap dopo ADR-092. Scrive gli esemplari dei lotti nei box di una copia di un salvataggio di sesta o settima generazione, da cui il proprietario li porta nella banca e nel deposito. Per ogni file converte l'esemplare nel formato del salvataggio con `EntityConverter.ConvertToType`, lo rende proprio del salvataggio con `SaveFile.AdaptToSaveFile` e lo giudica. Esclude, e mette a rapporto, chi è contestato, chi non si converte, per esempio un esemplare di settima generazione verso la sesta, e chi conosce una macchina nascosta sul passaggio che avrebbe dovuto attraversare. Il criterio di quest'ultimo punto è quello di `CATENA-DI-TRASFERIMENTO.md` e di `mosse-mn.py`, e l'opzione `--includi-mn` lo scavalca quando il proprietario deciderà su ADR-046. Poi scrive i conformi in ordine, salva la copia, la ricarica, confronta ogni posto byte per byte e rigiudica ogni esemplare riletto.

Il salvataggio di partenza non si modifica mai, e la copia non si sovrascrive. `--svuota` svuota i box della copia prima di scrivere, e gli esemplari del salvataggio di partenza restano soltanto nel file di partenza. `--epoca-cartucce` giudica prima e seconda generazione nell'epoca delle cartucce, dove la libreria ammette gli eventi da cartuccia. Il terzo argomento dice da quale file dei lotti partire, e il rapporto scritto accanto alla copia, `<copia>.rapporto.json`, dà il punto di ripartenza del giro successivo, box e posto di ogni esemplare, l'impronta SHA-256 e gli esclusi con il motivo. Una copia già scritta può fare da partenza di un'altra, senza `--svuota`, per aggiungere esemplari giudicati in un contesto diverso, come il Mew GF nell'epoca della Console Virtuale.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-scrivi-salvataggio"
dotnet run -c Release -- "../../_notes/salvataggi/terzi/main(6)" "../../_notes/salvataggi/prove/scrittura-oras/giro-1/main" 0 --svuota "../../_notes/lotti/lotto-eventi" "../../_notes/lotti/lotto-eventi-gen4"
```

Dal 2026-09-30, sera, tre regole in più. `--solo-stesso-formato` scrive soltanto gli esemplari già nel formato del salvataggio, perché un lotto che mescola doni di sesta e settima generazione va in due giochi. Un uovo contestato si fa schiudere nel salvataggio che lo riceve e si rigiudica, con la regola di `pkhex-dono`. Il punto di ripartenza si conta sui file considerati. Le opzioni `--solo-mn` e `--solo-epoca-cartucce` preparano le copie dei due caricamenti a parte.

Dal 2026-10-05 l'opzione `--regione-giappone` rende la copia di console giapponese, con regione 0, paese 1 e area 2, cioè Tokyo, nel profilo dell'allenatore, e fa di quell'allenatore il riferimento della conversione con `RecentTrainerCache.SetRecentTrainer`. Serve agli esemplari di Game Boy in lingua giapponese, che il verificatore ammette dalla Console Virtuale solo in una console giapponese, in `VerifyVCGeolocation` di `Legality/Verifiers/TransferVerifier.cs` con la tabella `IsRegionLockedLanguageValidVC` di `Legality/Restrictions/Locale/Locale3DS.cs`. La causa del rifiuto non era il salvataggio: la conversione legge regione e paese da `RecentTrainerCache`, che senza un allenatore impostato ripiega su uno americano, e per la lingua giapponese `PK7.SetTransferLocale` scrive regione 1 con paese 1, una coppia che il verificatore rifiuta per la lingua e per il paese. Senza l'opzione il comportamento non cambia, così le copie già fatte restano riproducibili. Dallo stesso giorno un lotto può essere anche un singolo file di esemplare, e l'origine nel rapporto resta `cartella/file`; il rapporto porta il campo `regione_giappone`.

La copia del passo 4 della roadmap, `per-home/luna-giappone/main`, si fa in due passate dalla Luna del proprietario, la copia di Checkpoint `20260823-backsicMoo` sulla copia della scheda SD: la prima nell'epoca delle cartucce, perché il Farfetch'd di Stadium 2 e il Phanpy `EVT-2-0146` lo chiedono, la seconda nell'epoca della Console Virtuale per il Mew GF giapponese, che nell'epoca delle cartucce non si riconosce.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-scrivi-salvataggio"
dotnet run -c Release -- "J:/3DS - 03092026/3ds/Checkpoint/saves/0x0175E Pokémon Moon/20260823-backsicMoo/main" "../../_notes/salvataggi/prove/intermedi/luna-giappone-a/main" 0 --svuota --epoca-cartucce --regione-giappone "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-001-Bulbasaur-00.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-004-Charmander-01.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-007-Squirtle-02.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-054-Psyduck-03.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-106-Hitmonlee-05.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-107-Hitmonchan-06.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-133-Eevee-07.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-138-Omanyte-08.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium-jp-140-Kabuto-09.pk1" "../../_notes/lotti/lotto-doni-gb/GB-stadium2-jp-083-Farfetch’d-04.pk2" "../../_notes/lotti/lotto-doni-gb/GB-stadium2-jp-207-Gligar-10.pk2" "../../_notes/lotti/lotto-gb/EVT-2-0146-Phanpy.pk2"
dotnet run -c Release -- "../../_notes/salvataggi/prove/intermedi/luna-giappone-a/main" "../../_notes/salvataggi/prove/per-home/luna-giappone/main" 0 --regione-giappone "../../_notes/lotti/lotto-mew-vc/MEW-VC-GF-Giapponese.pk1"
```

La prima corsa, il 2026-10-05, ha dato 12 scritti e poi 1, zero esclusi, zero differenze e zero contestati alla rilettura. Come per la copia degli eventi da cartuccia, il Farfetch'd e il Phanpy sono legali solo nell'epoca delle cartucce, e PKHeX, che apre un salvataggio di settima generazione in quella della Console Virtuale, li segnerà come non legali.

Dal 2026-10-05, sera, l'opzione `--regione-dal-salvataggio` fa dell'allenatore del salvataggio il riferimento della conversione con `RecentTrainerCache.SetRecentTrainer`, senza cambiarne il profilo. La ragione è un difetto delle copie fatte fino ad allora: ogni esemplare convertito aveva preso dall'allenatore di riserva della libreria regione della console 1, paese 49 e area 7, cioè la California, e non la regione del salvataggio in cui era scritto. La libreria li giudica legali lo stesso, ma un esemplare passato dal Banco e dal Trasferitore su una console europea porterebbe la regione di quella console. L'opzione agisce soltanto sugli esemplari che si convertono, perché la libreria scrive la geolocalizzazione dal riferimento in due punti soli, la conversione dalla Console Virtuale (`PK1.ConvertToPK7`, `PK2.ConvertToPK7`) e quella dalla quinta alla sesta generazione (`PK5.ConvertToPK6`); da sesta a settima `PK6.ConvertToPK7` conserva il paese dell'esemplare, e un esemplare già nel formato del salvataggio conserva quello con cui il suo lotto l'ha prodotto. Il rapporto porta il campo `regione_dal_salvataggio`, e senza l'opzione il comportamento non cambia.

I salvataggi di partenza, letti con la libreria, non sono tutti italiani, e le copie prendono ciò che portano: `terzi/main (1)`, il Rubino Omega d'appoggio, ha regione della console 2 (Europa), paese 110 (Regno Unito) e area 0, con lingua italiana; `terzi/main-ultraluna` ha 2, 105 (Spagna) e 12 (Comunità Valenciana), con lingua inglese; la Luna del proprietario, `20260823-backsicMoo`, ha 2, 83 (Italia) e 13 (Marche). Le sette copie di `per-home/` e `a-parte/` sono state rifatte il 2026-10-05 in cartelle sorelle con il suffisso `-eu`, con lo stesso salvataggio di partenza, gli stessi lotti nello stesso ordine, le stesse opzioni e le stesse passate, le cui copie intermedie stanno in `intermedi/oras3-a-eu`, `intermedi/luna-a-eu` e `intermedi/ultraluna-giro-1-eu`. Le opzioni che il rapporto non registra sono state ricostruite dagli esclusi e verificate dal risultato: `--solo-stesso-formato` per `oras3-a`, `luna-a` e `ultraluna-giro-1`, `--solo-mn` per le macchine nascoste, `--solo-epoca-cartucce` per gli eventi da cartuccia. La verifica, fatta con la libreria su ogni copia nuova contro il rapporto dell'originale, ha dato in tutte e sette lo stesso numero di esemplari, la stessa origine con la stessa specie e forma in ogni box e posto, la rilettura uguale all'impronta del rapporto e la legalità di ogni esemplare nel contesto della copia. La geolocalizzazione coincide con quella del salvataggio in tutti gli esemplari convertiti di sesta generazione e da Console Virtuale: 930 su 930 nel giro 1, 637 su 637 nel giro 2, 172 su 172 nel giro 3, 36 su 36 nelle macchine nascoste, 57 su 57 in Luna giro 1, 121 su 121 negli eventi da cartuccia. Restano diversi gli esemplari che l'opzione non tocca, cioè quelli già nel formato del salvataggio, che conservano la geolocalizzazione con cui il loro lotto li ha prodotti: 45 doni di sesta generazione nel giro 2 e 742 nel giro 3, con l'Italia e l'area 11 oppure con la California; 36 doni di settima generazione in Luna e 589 esemplari di settima generazione in Ultraluna, con il Regno Unito e l'area 0 oppure con la California. In Ultraluna restano diversi anche i 12 scambi in gioco di sesta generazione di `lotto-scambi-gen67`, che `pkhex-scambi-gen67` genera con l'allenatore di riserva americano e che la conversione verso la settima conserva. Nella copia degli eventi da cartuccia il lotto `lotto-doni-gb` ha oggi un file in più, il Mew `GB-tour-jp-151-Mew` aggiunto per la copia giapponese, che la copia nuova esclude come contestato per lingua e paese: gli scritti restano 121.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-scrivi-salvataggio"
dotnet run -c Release -- "../../_notes/salvataggi/terzi/main (1)" "../../_notes/salvataggi/prove/per-home/oras-giro-1-eu/main" 0 --svuota --regione-dal-salvataggio "../../_notes/lotti/lotto-eventi" "../../_notes/lotti/lotto-complemento-rubino/esemplari" "../../_notes/lotti/lotto-incontri-gen3" "../../_notes/lotti/lotto-scambi-gen3" "../../_notes/lotti/lotto-eventi-gen4" "../../_notes/lotti/lotto-incontri-gen4" "../../_notes/lotti/lotto-scambi-gen4" "../../_notes/lotti/lotto-periferiche" "../../_notes/lotti/lotto-eventi-gen5" "../../_notes/lotti/lotto-scambi-gen5" "../../_notes/lotti/lotto-doni-gen67"
```

Dal 2026-10-05, notte, l'opzione `--regione-del-ricevente`, che comprende `--regione-dal-salvataggio`, dà la geolocalizzazione del salvataggio anche agli esemplari che la libreria non riscrive, ma solo quando l'allenatore del salvataggio è chi li ha ricevuti. Il criterio viene dal sorgente della libreria. Regione della console, paese e area di un esemplare di sesta e settima generazione sono dati d'origine: li scrive una volta sola la console su cui l'esemplare nasce o viene ricevuto, con `tr.GetRegionOrigin` dell'allenatore che riceve, nei doni (`ConvertToPKM` di `MysteryGifts/WC6.cs` e `WC7.cs`), negli scambi in gioco (`EncounterTrade6.cs`, `EncounterTrade7.cs`) e negli incontri fissi (`EncounterStatic6.cs`, `EncounterStatic7.cs`). Uno scambio fra giocatori non li tocca: `PK6.TradeHT` e `PK6.TradeOT` aggiungono soltanto una voce alla storia dei paesi, `Geo1_Country` e `Geo1_Region` con `IGeoTrack.TradeGeoLocation`, e il Banco da sesta a settima, `PK6.ConvertToPK7`, li conserva. Il ricevente è il detentore attuale quando l'allenatore è fissato dall'incontro, cioè in un dono con allenatore impostato (`IsOriginalTrainerNameSet`, che fa scrivere a `ConvertToPKM` il detentore e `CurrentHandler` 1) e in un incontro `IFixedTrainer`, come gli scambi in gioco; negli altri casi è l'allenatore originale. Il verificatore non confronta questi campi con il salvataggio: `ConsoleRegionVerifier` controlla soltanto che il paese appartenga alla regione della console, `MysteryGiftVerifier` la regione di distribuzione di un dono, `FormVerifier` i disegni di Vivillon, `TransferVerifier.VerifyVCGeolocation` la lingua degli esemplari della Console Virtuale e `HistoryVerifier` l'ordine della storia dei paesi. L'opzione quindi riscrive la geolocalizzazione d'origine con quella del salvataggio quando il ricevente è l'allenatore del salvataggio, rigiudica l'esemplare e tiene la riscrittura solo se resta legale, altrimenti la riporta indietro; un esemplare ricevuto da un altro allenatore, per esempio un dono con l'allenatore del giocatore generato con un allenatore del lotto, conserva la sua, perché è la console di quell'allenatore. La riscrittura si tenta solo su un esemplare già legale, così l'opzione non cambia quali esemplari entrano. Il rapporto porta `regione_del_ricevente`, il conteggio `geolocalizzazione_al_ricevente` e l'elenco `geolocalizzazione_conservata` con il motivo.

Con l'opzione sono state fatte il 2026-10-05 le copie finali, con il suffisso `-fin` accanto a quelle con `-eu`, dagli stessi salvataggi di partenza, con gli stessi lotti nello stesso ordine, le stesse opzioni e le stesse passate, le cui copie intermedie stanno in `intermedi/oras3-a-fin`, `intermedi/luna-a-fin` e `intermedi/ultraluna-giro-1-fin`. Due lotti nuovi sono stati accodati: le tre Ombre giapponesi delle carte e-Reader di Colosseum, `lotto-ombre-ereader-jp`, in coda alla passata del giro 2 di Rubino Omega, dove la libreria le ammette in un salvataggio europeo, perché la conversione dalla terza alla sesta generazione non ha un vincolo di lingua e regione, che il verificatore applica solo alla Console Virtuale; i dodici doni fissi di Ultrasole e Ultraluna, il Pikachu di Ohana e i doni di taglia totem di `lotto-statici-gen7`, in coda alla seconda passata di Ultraluna. La verifica, fatta con la libreria su ogni copia finale contro la sua copia `-eu`, ha dato in tutte e sette gli stessi esemplari negli stessi box e posti più le aggiunte, la rilettura uguale all'impronta del rapporto, zero esemplari non legali e i posti non scritti identici; fra le due copie gli esemplari cambiano soltanto nella geolocalizzazione d'origine, nella somma di controllo e nel sentimento casuale dei ricordi del detentore e dell'allenatore originale, tranne quelli della Console Virtuale, la cui conversione sceglie a ogni corsa costante di cifratura, personalità e valori individuali. Gli esemplari con la geolocalizzazione del salvataggio sono 930 su 930 nel giro 1, 685 su 685 nel giro 2, 837 su 914 nel giro 3, 83 su 93 in Luna giro 1, 524 su 613 in Ultraluna, 36 su 36 nelle macchine nascoste e 121 su 121 negli eventi da cartuccia. I 176 che conservano la propria sono tutti ricevuti da un altro allenatore: 77 doni di sesta generazione dell'allenatore Jack nel giro 3, con la California; 10 doni di settima generazione dell'allenatore Elio in Luna e 77 in Ultraluna, con la California o con il Regno Unito; i 12 doni fissi di `lotto-statici-gen7`, dell'allenatore Alessio, con la California. Per quei 176 la geolocalizzazione è quella dell'allenatore di riserva con cui il lotto li ha generati, e darle un valore diverso significherebbe decidere su quale console quell'allenatore li abbia ricevuti, che è una scelta del proprietario e non un dato della libreria.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-scrivi-salvataggio"
dotnet run -c Release -- "../../_notes/salvataggi/terzi/main (1)" "../../_notes/salvataggi/prove/per-home/oras-giro-2-fin/main" 961 --svuota --regione-del-ricevente "../../_notes/lotti/lotto-eventi" "../../_notes/lotti/lotto-complemento-rubino/esemplari" "../../_notes/lotti/lotto-incontri-gen3" "../../_notes/lotti/lotto-scambi-gen3" "../../_notes/lotti/lotto-eventi-gen4" "../../_notes/lotti/lotto-incontri-gen4" "../../_notes/lotti/lotto-scambi-gen4" "../../_notes/lotti/lotto-periferiche" "../../_notes/lotti/lotto-eventi-gen5" "../../_notes/lotti/lotto-scambi-gen5" "../../_notes/lotti/lotto-doni-gen67" "../../_notes/lotti/lotto-ombre-ereader-jp"
dotnet run -c Release -- "../../_notes/salvataggi/prove/intermedi/ultraluna-giro-1-fin/main" "../../_notes/salvataggi/prove/per-home/ultraluna-giro-1-scambi-fin/main" 0 --regione-del-ricevente "../../_notes/lotti/lotto-scambi-gen67" "../../_notes/lotti/lotto-statici-gen7"
```

Dal 2026-10-07, per ADR-099, l'opzione `--sostituisci` aggiorna una copia già scritta invece di scriverne una nuova. Il SALVATAGGIO è la copia, con il suo rapporto, DA vale 0, e i LOTTI sono le cartelle i cui file sono cambiati. Per ogni voce del rapporto che viene da uno di quei lotti lo strumento riprepara il file di oggi e lo scrive nello stesso box e nello stesso posto, ma solo se è davvero un esemplare diverso; tutto il resto della copia resta com'era, disposizione compresa. Serve perché le copie per HOME sono nate a catena, da più passate che partivano ciascuna dalla precedente, e il rapporto registra la partenza solo come `main`: ricostruire la catena sarebbe un'ipotesi, e rifarla da capo cambierebbe la disposizione già pianificata.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-scrivi-salvataggio"
dotnet run -c Release -- "../../_notes/salvataggi/prove/per-home/oras-giro-1-fin/main" "../../_notes/salvataggi/prove/per-home/oras-giro-1-fin2/main" 0 --regione-del-ricevente --sostituisci "../../_notes/lotti/lotto-periferiche" "../../_notes/lotti/lotto-complemento-rubino/esemplari"
```

Tre scelte dell'implementazione vanno sapute. La prima: la preparazione di un esemplare, cioè lettura, filtri, conversione, adattamento, giudizio, schiusa dell'uovo contestato e geolocalizzazione del ricevente, è stata estratta dal ciclo in una funzione, `Prepara`, che le due modalità usano entrambe; la regressione è stata misurata eseguendo la scrittura ordinaria prima e dopo l'estrazione sugli stessi ingressi, con `pkhex-confronta-copie`: 930 posti su 930 uguali o uguali salvo il sentimento del ricordo, e rapporti identici a meno delle impronte. La seconda: lo strumento non è deterministico, e non per un suo difetto. `PK5.ConvertToPK6` assegna al ricordo del detentore un sentimento casuale con `Random.Shared` (`PK5.cs` riga 479), e `PK3.ConvertToPK4` pone la data d'incontro al giorno della conversione, come il Parco Amici (`PK3.cs` riga 255); due corse sugli stessi ingressi hanno dato 215 esemplari diversi su 245 scritti, tutti e soli in quel campo. Il confronto fra l'esemplare di prima e quello ripreparato ignora quindi quei due campi, con la funzione `CampiDiConversione`, uguale a quella di `pkhex-confronta-copie`, e se l'esemplare è lo stesso lo lascia com'era. La terza: la prova si scrive in un clone del salvataggio. Una prima versione provava nel salvataggio vero e rimetteva poi l'esemplare di prima; la prova a vuoto, cioè una sostituzione con un solo lotto non cambiato, dava i box identici ma il file diverso all'offset 0x1586B, nella zona del Pokédex, perché la scrittura con le impostazioni predefinite aggiorna anche quello. Con la prova nel clone la stessa sostituzione a vuoto produce un file identico byte per byte all'originale, e sul salvataggio vero si scrivono solo gli esemplari che cambiano, con le stesse impostazioni della scrittura ordinaria. Una voce il cui file manca, la cui specie non coincide o che non si prepara più ferma lo strumento senza scrivere; così si è fermata la prima corsa su `oras-giro-2-mn-fin`, dove una voce del complemento ha una macchina nascosta, e la corsa giusta per quella copia porta anche `--includi-mn`. Il rapporto porta `sostituzione`, `sostituiti` e `invariati`, e le voci dei lotti dati prendono l'origine nella forma di `ChiaveDelLotto`. Le copie fatte così il 2026-10-07 sono descritte in `pokedex-home-completo/COPIE-PER-HOME.md`.

Dal 2026-11-09 (ADR-120) due correzioni riguardano gli esemplari di Game Boy. Un esemplare della Console Virtuale che il lotto porta già nel formato della settima generazione, perché evoluto in una forma di Alola o in una specie nata dopo, prende con `--regione-dal-salvataggio`, e quindi con `--regione-del-ricevente`, la regione della console del salvataggio, come i file `.pk1` e `.pk2`: Poké Transporter scrive quella della console su cui gira, mentre la conversione del generatore lascia la California dell'allenatore di riserva della libreria. E `--sostituisci` accetta `--solo-stesso-formato`, che limita la sostituzione ai file già nel formato del salvataggio: rifare la conversione di un esemplare di Game Boy gli darebbe PID, costante e valori individuali nuovi, cioè un esemplare diverso da quello giudicato. Misura: su HOME7 la sostituzione senza l'opzione ha cambiato 101 posti, con l'opzione 28, e il confronto con `pkhex-confronta-copie` trova differenze solo agli offset 06, 07, E0, E1 ed E2.

## pkhex-confronta-copie

Confronta due salvataggi posto per posto sui byte decifrati degli esemplari. Per ogni posto dice se è vuoto in entrambi, uguale, uguale salvo i campi che la conversione assegna da sé (il sentimento del ricordo del detentore e la data d'incontro, nominati di volta in volta), diverso, oppure presente in uno solo; per un posto diverso elenca gli offset dei byte che cambiano, che dicono quali campi sono cambiati. Se accanto ai salvataggi ci sono i rapporti di `pkhex-scrivi-salvataggio`, riporta l'origine del posto in entrambi. Esce con 0 se nessun posto è diverso o presente in uno solo. Nasce il 2026-10-07 per due verifiche: che una modifica allo strumento di scrittura non cambi ciò che scrive, e che una copia rifatta differisca dalla precedente soltanto negli esemplari voluti. È anche ciò che ha trovato la data d'incontro: la prova a vuoto su `oras-giro-3-fin` dava quattro Ombre di Colosseum «diverse» agli offset 06, A6 e D6, cioè somma di controllo, sentimento e giorno d'incontro (`PK6.cs` righe 333 e 360), perché la copia era stata scritta un altro giorno.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-confronta-copie"
dotnet run -c Release -- "../../_notes/salvataggi/prove/per-home/oras-giro-1-fin/main" "../../_notes/salvataggi/prove/per-home/oras-giro-1-fin2/main" "../../_notes/confronto.json"
```

Il confronto delle quattro copie `-fin` con le `-fin2` del 2026-10-07 ha dato «diverso» in 141, 3, 168 e 12 posti, tutti e soli quelli dei lotti cambiati, e «uguale» in tutti gli altri.

## pkhex-identificativi

Legge allenatore, TID, SID, PID e stato cromatico di ogni esemplare di una cartella di lotto, di un singolo file o dei box di un salvataggio, e li scrive in JSON; a video stampa per ciascun argomento i conteggi per terna allenatore, TID e SID. Con `--tid N` si limita agli esemplari con quel TID, cioè all'allenatore del progetto con 42317. Nasce il 2026-10-07 per ADR-099, perché il registro dei giudizi mostra l'identificativo nel formato del gioco, cioè il solo TID fino alla sesta generazione e un numero a sei cifre che mescola TID e SID dalla settima, e il SID non vi si legge. L'indagine del 2026-10-06 aveva fatto la stessa misura su 33858 file con script di sessione che non sono rimasti; questo strumento la rende ripetibile per le tre verifiche di ADR-099, cioè i lotti, le copie per HOME e la cartuccia del Rubino. Non scrive nulla oltre al file di uscita.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-identificativi"
dotnet run -c Release -- "../../_notes/identificativi.json" --tid 42317 "../../_notes/lotti/lotto-periferiche" "../../_notes/lotti/lotto-complemento-rubino/esemplari"
```

La prima corsa, sui lotti prima della rigenerazione, ha riprodotto esattamente le misure dell'indagine: 201 esemplari con SID 5147 nei quattro lotti di `pkhex-periferiche`, 101 con SID 0 fra quelli di origine Smeraldo del complemento del Rubino, il Manaphy di Ranger già a 58164, nessun esemplare dell'allenatore del progetto negli scambi di sesta e settima generazione. La seconda corsa, sulle sei copie `-fin` per HOME, ha confermato che contengono ancora i vecchi valori: 32 esemplari con 5147 e 101 con SID 0 in `oras-giro-1-fin`, 2 con 5147 in `oras-giro-2-mn-fin`, 155 in `oras-giro-3-fin`, 12 in `ultraluna-giro-1-scambi-fin`. Ha anche trovato 14 esemplari con SID 0 in `luna-giro-1-fin`, che l'indagine del 2026-10-06 non elencava: sono le Uova Strane di Cristallo di `lotto-doni-gb`, arrivati dalla Console Virtuale, e il loro SID 0 non è un difetto ma una proprietà del formato, perché per la prima e la seconda generazione la libreria restituisce sempre 0 e ignora l'assegnazione (`PKHeX.Core/PKM/Shared/GBPKM.cs` righe 136-137) e la conversione verso la settima copia il solo TID (`PK2.cs` riga 162). Un SID 0 in un esemplare nato su Game Boy va quindi letto così, e non corretto.

## pkhex-correggi-sid

Corregge il solo identificativo segreto degli esemplari in cui non entra nel PID, e li rigiudica. Nasce il 2026-10-07 per i 101 esemplari di origine Smeraldo del complemento del Rubino, che `tools/manifesto-complemento-rubino.py` aveva generato con SID 0 scritto a mano e che ADR-099 porta a 58164. Quei 101 sono già sulla cartuccia del Rubino, e per ADR-082 si corregge il difetto misurato senza produrre individui nuovi. In terza generazione, per gli incontri di Smeraldo, PID e valori individuali vengono dal generatore pseudocasuale e il SID entra solo nella cromaticità; la somma di controllo copre i soli dati da 0x20 e non l'intestazione dove sta il SID, all'offset 6 (`PKHeX.Core/PKM/PK3.cs` righe 56 e 204). Non si usa per il Pokéwalker né per la quinta generazione: là il PID dipende dal SID (`PokewalkerRNG.cs` riga 280; `MonochromeRNG.cs` righe 14-25, dove il bit alto del PID è legato alla parità di TID xor SID, e 5147 e 58164 hanno parità opposta rispetto a 42317), e i lotti si rigenerano.

Lo strumento legge la cartella, tiene gli esemplari con il TID e il SID dati, imposta il SID nuovo, ricalcola la somma di controllo e controlla quattro cose: che l'esemplare riserializzato prima della correzione coincida con il file, che il PID e la cromaticità non cambino, e che la libreria lo giudichi conforme con un salvataggio vuoto della versione data. Se una sola fallisce non scrive nulla. Altrimenti scrive gli esemplari corretti in una cartella di uscita vuota, con un `rapporto.json` che porta impronta vecchia e nuova di ciascuno; l'originale non si tocca, e la sostituzione nel lotto è un passo a parte.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-correggi-sid"
dotnet run -c Release -- "../../_notes/lotti/lotto-complemento-rubino/esemplari" "<cartella vuota>" --tid 42317 --da 0 --a 58164 --versione E
```

La corsa del 2026-10-07 ha dato 101 corretti e conformi, 0 rifiutati, 275 di altri allenatori lasciati fuori. Un confronto indipendente byte per byte fra i file vecchi e i nuovi trova differenze solo agli offset 6 e 7 in tutti i 101. Installazione: il complemento intero è stato copiato in `_notes/archivio/lotti-sid-5147-2026-10-07/lotto-complemento-rubino-sid-0/`, i 101 file corretti sostituiti nel lotto, il rapporto della correzione conservato come `rapporto-correzione-sid-2026-10-07.json`, e nel `rapporto.json` del complemento le 101 impronte e l'allenatore di Smeraldo sono stati aggiornati sul testo, con le 376 impronte riverificate sui file. Il complemento rigiudicato nel contesto di Smeraldo dà 376 conformi; nel registro cambiano 101 voci, solo nel campo `sha256`. `COMPLEMENTO-RUBINO.md` rigenerato cambia la riga dell'allenatore di Smeraldo e le 101 impronte; checklist, coda e schede degli esclusivi restano identiche. Il manifesto prende ora l'allenatore di Smeraldo da `allenatore.json`. Resta da fare la stessa correzione sulla cartuccia del Rubino, con l'estrazione nuova del proprietario.

## pkhex-allinea-gen3

Allinea un salvataggio di terza generazione estratto da una cartuccia, in un file nuovo: porta a un SID dato gli esemplari di squadra e box con un TID e un SID dati, e registra nel Pokédex come viste e catturate le specie presenti. Nasce il 2026-10-07 per la cartuccia del Rubino, dove attua insieme ADR-099, i 101 esemplari di origine Smeraldo del complemento da SID 0 a 58164, e ADR-089, le specie scritte nel deposito che il Pokédex non registra; la procedura completa, con i passi del proprietario, è `gba-save-extraction-smeraldo/RUNBOOK-RUBINO-SID-POKEDEX.md`.

Il Pokédex si scrive come lo legge Rubino. In pokeruby (`src/pokedex.c` riga 3986, `GetSetPokedexFlag`) un «visto» vale solo se è acceso in tre copie, `gSaveBlock2.pokedex.seen`, `gSaveBlock1.dexSeen2` e `gSaveBlock1.dexSeen3`, e se non concordano il gioco le spegne tutte; un «catturato», in `gSaveBlock2.pokedex.owned`, vale solo se coincide con le tre. Gli offset sono in `include/global.h`: Pokédex a 0x18 di SaveBlock2 con catturati a +0x10 e visti a +0x44, `dexSeen2` a 0x938 e `dexSeen3` a 0x3A8C di SaveBlock1. La libreria fa lo stesso con `SetSeen` e `SetCaught` (`SAV3.cs` righe 539-562, `SaveBlock3LargeRS.cs` righe 22 e 171), e lo strumento usa quelle. Una differenza fra il gioco e la libreria riguarda la personalità di Unown e Spinda, che il gioco scrive alla prima cattura (`battle_script_commands.c` riga 9525) e la libreria al primo avvistamento: lo strumento la scrive solo se la specie non è né vista né catturata, dove le due regole coincidono. Il Pokédex nazionale non si sblocca, perché cambia la progressione della partita.

Gli esemplari corretti si riscrivono con `EntityImportSettings.None`, così che la riscrittura non tocchi il Pokédex per conto suo, e la libreria scrive soltanto lo slot di salvataggio attivo (`SAV3.cs` riga 158). Lo strumento rifiuta se un esemplare cambia PID o cromaticità o viene contestato, rilegge l'uscita e la cancella se una verifica cade, e scrive accanto `USCITA.allineamento.json`. Il nome non è `.rapporto.json` per una ragione emersa alla prima prova: `pkhex-elenco-copie` legge come rapporto di scrittura qualunque file con quel nome accanto a un salvataggio, e si fermava su un formato diverso.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-allinea-gen3"
dotnet run -c Release -- "<estrazione>.sav" "<estrazione>-CORRETTO.sav" --tid 42317 --da 0 --a 58164
```

La prova a secco del 2026-10-07 sulla rilettura del Rubino del 2026-09-28, con l'uscita nello scratchpad, ha dato 101 SID corretti, 286 specie presenti, 6 catturate e 8 viste prima, 280 accese; il Pokédex di Hoenn passa da 6 catturati e 8 visti a 134 e 135. La verifica indipendente, scritta con `pokebridge` senza la libreria: slot inattivo e coda del file identici, 102 byte cambiati nella sezione piccola e 98 nella grande, tutti dentro le zone del Pokédex, 101 posti del deposito cambiati solo ai byte 6 e 7 con i dati decifrati identici, nessun byte cambiato nel deposito fuori dai record, squadra identica, indice di salvataggio invariato. `pkhex-elenco-copie` dà 376 conformi su 376 prima e dopo. La personalità di Unown scritta coincide con il PID del primo Unown nei box; Spinda non è sul Rubino.

## unisci-giudizi.py

Aggiunge al registro unico `recreate-pokemon-distributions-events/giudizi-pkhex-core.json` le voci dei file di giudizio che `pkhex-giudica` scrive per un lotto, inserendole sul testo per non cambiare la formattazione .NET del registro, e aggiorna il conteggio dei conformi. Rifiuta una voce già presente e una non conforme.

```powershell
cd "E:/retrogame-mod-pok-dev"
python tools/unisci-giudizi.py "_notes/lotti/lotto-periferiche-secondo-tempo/giudizio.json"
```

## pkhex-produci-elenco, e il lettore delle liste di Bulbapedia

`tools/pkhex-produci-elenco` costruisce esemplari con la libreria del verificatore e tiene solo quelli che `LegalityAnalysis` giudica conformi; non forza mai un campo che la libreria rifiuta. Ha una modalità per ciascun tipo di lavoro, e il 2026-11-07 (ADR-119) ne ha ricevute due nuove e tre correzioni. La modalità ordinaria produce le voci dell'elenco unico di `ELENCO-PRODUZIONE.md`. `--carte` confronta tutte le carte e i doni della libreria fino alla settima generazione con gli esemplari conformi delle copie, riconoscendo l'incontro di ciascuno, e con `--produci` costruisce quelli che mancano; dal 2026-11-07 il raggruppamento distingue anche livello e mosse, perché a New York la stessa specie uscì in settimane diverse con dati diversi. `--statici`, nuova, fa lo stesso con gli statici, i doni e le uova dono, raggruppando i modelli gemelli fra versioni sorelle: è la modalità che ha prodotto gli 814 esemplari di ADR-106. `--comunita` riproduce esemplari documentati da una lista JSON: con `metodo` uguale a `criteri` chiede alla libreria valori individuali, natura, cromaticità, sesso, allenatore, ID, lingua e, dal 2026-11-07, livello e luogo d'incontro, livello attuale, mosse, forma e numero di carta; se la libreria costruisce una pre-evoluzione la evolve nella specie chiesta e lascia decidere al verificatore. `--carte-specie NUMERO`, nuova, elenca le carte della libreria di una specie con allenatore, ID e regola di cromaticità, ed è la verifica rapida di un ID che una fonte riporta.

Le tre correzioni del 2026-11-07 sono difetti che il verificatore non vedeva. Il primo: la conversione della libreria schiude un uovo di terza generazione con l'allenatore della sua cache, che per difetto si chiama PKHeX, e così è nato uno Skitty con quell'allenatore; ora la cache prende l'allenatore del progetto prima della costruzione, e `pkhex-scrivi-salvataggio` fa lo stesso prima di convertire un uovo vecchio. Il secondo: la modalità a criteri accettava un esemplare di una specie diversa da quella chiesta, cioè la pre-evoluzione che la libreria aveva costruito, e il controllo che lo ha scoperto è il confronto fra la specie della richiesta e quella del giudizio di `pkhex-giudica`. Il terzo è il raggruppamento delle carte detto sopra.

Dal 2026-11-09 (ADR-120) una voce dell'elenco può portare `ec_multiplo`: l'esemplare passa nel formato della settima generazione, se non c'è già, perché lì la costante di cifratura nasce con il trasferimento, la costante si porta al multiplo più vicino verso il basso e il giudizio si rifà; se non è conforme la voce fallisce. Serve al Dunsparce che su Scarlatto e Violetto diventa il Dudunsparce a tre segmenti, con la costante multipla di 100. La richiesta del marchio Game Boy, `pokedex-home-completo/marchio-game-boy.json`, lo usa insieme a `forma_n` per le forme di Alola, che lo strumento ottiene evolvendo in settima generazione.

`tools/leggi-bulbapedia-eventi.py` legge le liste di distribuzioni di Bulbapedia salvate in HTML, ne estrae le schede degli esemplari (specie, livello, allenatore, ID, natura) e le cerca nel giudizio delle copie per specie e allenatore, poi per specie e livello. Nasce il 2026-11-07, quando l'API di Bulbapedia rispondeva con una verifica anti-bot e le pagine sono state lette dalla Wayback Machine: 103 pagine su 108, 802 schede. Le pagine di sesta e settima generazione nell'archivio hanno i soli titoli delle distribuzioni, e per quelle generazioni vale il confronto di `--carte`.

## pkhex-elenco-copie e stampa-collezione.py

Il catalogo stampabile della collezione. `pkhex-elenco-copie` legge i box delle copie dei salvataggi, date come `GRUPPO=PERCORSO`, e ne scrive in JSON ogni esemplare con i nomi in italiano e l'origine presa dal rapporto accanto alla copia; legge le copie e non il registro dei giudizi, perché nelle copie le uova sono schiuse e il detentore è l'allenatore del salvataggio. `stampa-collezione.py` ne compone un documento LaTeX, dal 2026-10-01 con una riga per esemplare, una miniatura dalla raccolta delle illustrazioni di Sugimori e il dettaglio dell'evento al posto del box, raggruppato per generazione d'origine, e con `--pdf` lo compila con LuaLaTeX; il margine sinistro è largo per i fori di un quaderno ad anelli, e un carattere di ripiego stampa i nomi giapponesi, coreani e cinesi.

## Il residuo del corpus: leggi-residuo-corpus.py, leggi-immagini-corpus.py, confronta-fogli-corpus.py, verifica-affermazioni-corpus.py

Quattro strumenti nati il 2026-10-01 per leggere i 2582 indirizzi del corpus che il censimento aveva soltanto catalogato. `leggi-residuo-corpus.py` li legge per tipo (Reddit da Arctic Shift, fogli e documenti Google, Drive, Imgur, Bulbapedia dalla Wayback Machine, pagine dirette con ripiego sulla Wayback Machine) e scrive gli esiti in `_notes/fonti/corpus-residuo/esiti.json`, riprendibile; decomprime il gzip che alcuni server mandano anche a chi chiede `identity`, il difetto che aveva reso illeggibili 104 testi. `leggi-immagini-corpus.py` estrae il testo delle immagini con RapidOCR. `confronta-fogli-corpus.py` confronta riga per riga le forme dei fogli di calcolo con il dataset di PokePC. `verifica-affermazioni-corpus.py` cerca nelle copie ogni distribuzione che gli estratti nominano con allenatore e ID.

```powershell
cd "E:/retrogame-mod-pok-dev"
python tools/leggi-residuo-corpus.py --thread 2
python tools/leggi-immagini-corpus.py
python tools/confronta-fogli-corpus.py
python tools/verifica-affermazioni-corpus.py
```

## pkhex-eventi-switch

Genera tutti gli eventi dei giochi per Switch dalla base della libreria: ogni carta di dono che porta un Pokémon (WB7, WC8, WB8, WA8, WC9, WA9), provata nei giochi della sua famiglia fino al primo esito conforme, e ogni incontro distinto di distribuzione (tane di Spada e Scudo, raid Teracristal, raid a sette stelle, focolai distribuiti). Usa l'allenatore del progetto per i soli campi che l'evento lasciava a chi riceveva. Al 2026-10-01: 29449 esemplari conformi; le carte dei regali di HOME, dal numero 9000 in su, non sono generabili fuori dal servizio e si riscattano in HOME.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-eventi-switch"
dotnet run -c Release -- "../../recreate-pokemon-distributions-events/allenatore.json" "../../_notes/lotti/lotto-eventi-switch-completo"
```

## pkhex-incursioni-swsh

Censisce le incursioni di evento di Spada e Scudo, cioè le tane di distribuzione delle Wild Area News, che per ADR-097 contano come esemplari da distribuzione. Legge per riflessione le tabelle interne `Dist_SW` e `Dist_SH` di `Encounters8Nest` (classe `EncounterStatic8ND`), con indice dell'evento, specie, forma, abilità, livello, livello Dynamax, fattore Gigantamax, blocco o garanzia del cromatico, IV perfetti e mosse, e scrive il dump in `_notes/lavoro/dati/incursioni-swsh.json`: le righe distinte con le versioni in cui compaiono, e le chiavi di collezione, cioè specie, forma, Gigantamax e cromatico garantito, con l'indicazione se la chiave esiste anche fuori dagli eventi (tane ordinarie, statici, grotte di cristallo, avventure Dynamax, incontri selvatici, lette dalle altre tabelle di `Encounters8` e `Encounters8Nest`). Con il terzo argomento confronta la pagina Bulbapedia della Wild Area News del 2021 con la libreria e assegna a ogni evento l'indice con più specie in comune; con il quarto giudica ogni `.pk8` della cartella dei lotti e segna come coperta la chiave il cui incontro riconosciuto è una tana di distribuzione, o il cui file nasce da una tana di distribuzione anche quando la libreria lo attribuisce a una tana ordinaria; con il quinto genera un esemplare per ogni chiave che `lotto-eventi-switch-scelta` non copre, in una sottocartella per versione che porta il nome del lotto seguito dalla versione, perché `pkhex-giudica` chiama ogni voce del registro con la cartella del file, con `rapporto.json`. Le cartelle che cominciano con `lotto-incursioni-` sono uscite dello strumento e non contano come copertura, e una cartella di uscita che contenga già esemplari si rifiuta.

Una riga a cromatico garantito si genera chiedendo il cromatico, perché nelle tane la lucentezza viene dal seme e la libreria non la forza: un esemplare non cromatico nato da quella riga non vi si accorda, e la libreria lo attribuisce a un'altra riga dello stesso evento o lo rifiuta. È la causa delle 20 voci di tana che `pkhex-eventi-switch` rifiutava in `lotto-eventi-switch-completo`, cinque incontri distinti per specie, forma, indice e livello, tutti su righe a cromatico garantito. All'opposto, ogni altra riga si genera chiedendo il non cromatico: sulle righe con il blocco la libreria lo impone da sé, su quelle libere un seme cromatico capiterebbe una volta su 4096 e darebbe all'esemplare la chiave sbagliata. Dopo la generazione lo stato ottenuto si confronta con quello atteso, e un esemplare che non vi corrisponde non si scrive. Un limite della libreria resta: per un esemplare cromatico di tana non verifica la correlazione con il seme e lo attribuisce al primo incontro compatibile, spesso una tana ordinaria, quindi alcuni cromatici generati sono conformi ma non riconosciuti come evento. Il campo che dice se una riga è riconosciuta come distribuzione dipende dal seme, che è casuale, e fra una corsa e l'altra varia di qualche unità.

Corsa del 2026-10-06, con la gestione del cromatico completata: 1286 righe distinte (1171 di Spada, 1179 di Scudo, 107 solo di Spada e 115 solo di Scudo), 68 indici di evento, 359 chiavi, di cui 323 per specie, forma e Gigantamax, 41 Gigantamax e 36 a cromatico garantito; tutte le 1286 righe legali alla prova, 1152 riconosciute come distribuzione. Sui 5154 `.pk8` dei lotti esistenti, 298 chiavi coperte dal lotto scelto, 323 da qualunque lotto, nessuna delle 36 a cromatico garantito. Generati 61 nel lotto `_notes/lotti/lotto-incursioni-evento-swsh`, cioè le 36 a cromatico garantito, tutte cromatiche, e le 25 che solo `lotto-eventi-switch-completo` copriva, nessuna cromatica; 61 conformi con `pkhex-giudica` nei contesti di Spada e di Scudo, uniti al registro con `unisci-giudizi.py`; 13 dei 61, tutti cromatici, la libreria non li riconosce come tana di distribuzione. Della Wild Area News del 2021, 27 eventi e 206 voci distinte: 205 nella libreria, 200 nell'indice con più specie in comune, e la mancante è il Cinderace Gigantamax, che la pagina dice non catturabile. Il censimento è `pokedex-home-completo/CENSIMENTO-INCURSIONI-SWSH.md`, scritto da `tools/censimento-incursioni-swsh.py` dal dump, dal rapporto del lotto e dal registro; con `--check` non scrive e dice se il documento è allineato al dump, e senza `_notes/` non può girare.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-incursioni-swsh"
dotnet run -c Release -- "../../recreate-pokemon-distributions-events/allenatore.json" "../../_notes/lavoro/dati/incursioni-swsh.json" "../../_notes/fonti/corpus-residuo/recuperati-2026-10-05/wan2021.txt" "../../_notes/lotti" "../../_notes/lotti/lotto-incursioni-evento-swsh"
cd "E:/retrogame-mod-pok-dev/tools/pkhex-giudica"
dotnet run -c Release -- "../../_notes/lotti/lotto-incursioni-evento-swsh/giudizi.json" "../../_notes/lotti/lotto-incursioni-evento-swsh/lotto-incursioni-evento-swsh-SW=SW" "../../_notes/lotti/lotto-incursioni-evento-swsh/lotto-incursioni-evento-swsh-SH=SH"
cd "E:/retrogame-mod-pok-dev"
python tools/unisci-giudizi.py "_notes/lotti/lotto-incursioni-evento-swsh/giudizi.json"
python tools/censimento-incursioni-swsh.py
```

Correzione del 2026-10-06 sul confronto con le altre fonti. Il confronto cercava soltanto la stessa terna di specie, forma e Gigantamax, e dichiarava «solo da incursioni di evento» Bulbasaur e Squirtle senza fattore, mentre in Spada e Scudo il loro unico incontro è il dono del Dojo dell'Isola dell'Armatura, che ha il fattore (`Encounters8.cs` righe 39-40), e Venusaur e Blastoise stanno nelle tane ordinarie. Per una chiave senza fattore la funzione `Disponibilità` guarda ora anche la stessa specie con il fattore, gli altri membri della famiglia evolutiva nella stessa forma (`EvolutionTree.Evolves8`), le pre-evoluzioni per evoluzione e le evoluzioni di una specie che si alleva per uovo, e la classe nuova si chiama «anche per allevamento o evoluzione da altri incontri»; una chiave con il fattore resta confrontata alla sola terna. Il confronto è deterministico, quindi si ricalcola nel dump esistente senza rigenerare né riprovare nulla, con la seconda forma d'uso. Esito sul dump del 2026-10-06: le chiavi solo da incursioni di evento passano da 17 a 12, tutte con il fattore (Meowth, Hattrem, i due Milcery e gli otto Alcremie), e le 5 uscite sono Bulbasaur e Squirtle, per i rispettivi Venusaur e Blastoise delle tane ordinarie, Ivysaur e Wartortle delle avventure Dynamax e il dono del Dojo, Rapidash e Darmanitan di forma normale, per Ponyta e Darumaka degli scambi in gioco, e Archeops, per Archen selvatico e statico.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-incursioni-swsh"
dotnet run -c Release -- --disponibilità "../../_notes/lavoro/dati/incursioni-swsh.json"
cd "E:/retrogame-mod-pok-dev"
python tools/censimento-incursioni-swsh.py --check
```

## pkhex-incontri-switch e studio-switch.py

Il primo chiede alla libreria, per ogni specie e forma presente nei dieci giochi per Switch, gli incontri con versione, metodo, luogo e livello, e li giudica rigenerando l'esemplare con la specie e la forma cercate; scrive `_notes/lavoro/dati/incontri-switch.json`. Il secondo collega gli incontri alle voci di `LISTA-COMPLETA.md`, scarta quelli a tempo, attribuisce i DLC dal luogo, calcola l'ordine di acquisto a partire dai giochi posseduti e scrive `pokedex-home-completo/STUDIO-SWITCH.md`. I giochi posseduti stanno nella costante `POSSEDUTI`.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-incontri-switch"
dotnet run -c Release -- "../../_notes/lavoro/dati/incontri-switch.json"
cd "E:/retrogame-mod-pok-dev"
python tools/studio-switch.py
```

## pkhex-esclusivi-cxd

Risponde alla domanda se esistano specie di terza generazione ottenibili soltanto da Colosseum e XD, o soltanto dai giochi portatili. Per ogni specie da 1 a 386 chiede alla libreria gli incontri che la producono, evoluzioni comprese, in Rubino, Zaffiro, Smeraldo, Rosso Fuoco e Verde Foglia e in Colosseum e XD, e scrive in JSON le specie con incontri da una parte sola. Al 2026-10-01: nessuna solo in Colosseum e XD.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-esclusivi-cxd"
dotnet run -c Release -- "../../_notes/lavoro/dati/esclusivi-cxd.json"
```

## pkhex-rigenera

Ricostruisce un lotto dall'incontro che la libreria riconosce in ciascun file. Per ogni esemplare chiede a `LegalityAnalysis` l'incontro. Se non ne trova uno, cerca fra gli incontri della libreria per quella specie e quella versione uno scambio in gioco, che è la sola classe di cui lo strumento si occupa oggi. Poi lo ricostruisce con `ConvertToPKM` per un salvataggio vuoto della stessa versione, intestato all'allenatore e alla lingua dati. È nato il 2026-09-25 per gli scambi di quarta e quinta generazione del 2026-09-15, contestati per intero, e li ha portati a 23 conformi su 23. Due correzioni dicono che cosa il generatore scritto a mano sbagliava. Il soprannome era tutto maiuscolo («SPARVY» invece di «Sparvy»). La sfera estesa di HeartGold e SoulSilver restava a zero, e lo strumento la scrive uguale alla sfera normale, come fa il gioco e come pretende `MiscVerifierG4.IsValidBallHGSS`. Rifiuta una destinazione che contenga già file di esemplare.

```powershell
cd "E:/retrogame-mod-pok-dev/tools/pkhex-rigenera"
dotnet run -c Release -- "../../_notes/archivio/lotto-scambi-gen4-generatore-2026-09-15" "../../_notes/lotti/lotto-scambi-gen4" Alessio Italian
```

## schede-esclusivi.py

Genera `pokedex-home-completo/SCHEDE-ESCLUSIVI.md`, cioè le schede delle voci speciali che non avevano un documento proprio. Sono il Pokewalker, My Pokemon Ranch, il Dream Radar, i doni di sesta e settima generazione del primo tempo, gli scambi in gioco di quarta e quinta, l'uovo di Manaphy di Pokémon Ranger, dal 2026-10-06, e il Phanpy di seconda. Per ogni voce dice da dove viene, perché è esclusiva e a che punto è. Legge la checklist come modulo, la pagina archiviata di Bulbapedia sul Pokewalker, `giudizi-pkhex-core.json` con le descrizioni scritte da `pkhex-giudica` e le carte descritte da `pkhex-dono --descrivi`. Abbina il corso del Pokewalker per indice, specie e livello, e controlla che ogni nome inglese di corso compaia nella pagina. Così ha trovato i due nomi che nella pagina si scrivono diversamente. Con `--check` non scrive e dice se il documento è allineato.

```powershell
cd "E:/retrogame-mod-pok-dev"
python tools/schede-esclusivi.py --pkhex _notes/fonti/cloni/pkhex --ace _notes/fonti/cloni/ace-builder
```

## confronta-ace-builder.py

Confronta il costruttore di esemplari della comunità con ciò che questo progetto ha verificato, e serve a una domanda che era aperta: se ricreare la distribuzione originale e scrivere direttamente i byte producano lo stesso esemplare. Esegue cinque confronti, in ordine di durezza decrescente per i primi quattro e con il quinto di natura diversa.

I primi quattro mettono a paragone due dichiarazioni scritte in codice: la tabella delle ventiquattro permutazioni delle sottostrutture, la tabella dei caratteri della terza generazione sull'intersezione dei caratteri che entrambe dichiarano, il vocabolario dei metodi come confronto fra insiemi, e l'inventario delle distribuzioni congiunto sulla coppia formata dal nome dell'allenatore e dall'identificativo. Il quinto esegue il nostro `pokebridge.eventi` sul corpus di esemplari conservati che il costruttore porta con sé, e verifica che riproduca valore di personalità, valori individuali e sesso dell'allenatore a partire dal solo seme.

```powershell
python tools/confronta-ace-builder.py --scarica _notes/fonti/cloni/ace-builder
python tools/confronta-ace-builder.py --ace _notes/fonti/cloni/ace-builder
python tools/confronta-ace-builder.py --ace _notes/fonti/cloni/ace-builder --verbose
```

```bash
python tools/confronta-ace-builder.py --scarica _notes/fonti/cloni/ace-builder
python tools/confronta-ace-builder.py --ace _notes/fonti/cloni/ace-builder
python tools/confronta-ace-builder.py --ace _notes/fonti/cloni/ace-builder --verbose
```

Il primo comando scarica il sorgente seguendo il grafo degli import a partire dal modulo di ingresso, e prende a parte il corpus, che il costruttore carica a tempo di esecuzione e che quindi il grafo non raggiunge. Il sorgente non è una dipendenza di questo repository e non vi entra: vive sotto `_notes/`, come i disassemblati e gli export delle chat.

Due dettagli di implementazione valgono la menzione perché sono lezioni e non scelte. Il filtro sui riferimenti degli import rifiuta ciò che contiene caratteri non ammessi in un percorso, e non è pedanteria: senza di esso l'espressione regolare aggancia le stringhe dentro i commenti, e la prima versione ha spedito al servizio un percorso che conteneva un blocco di codice intero. E l'uscita è riconfigurata in UTF-8, perché i nomi degli allenatori giapponesi non passano dalla codifica predefinita della console di Windows e senza quella riga il programma muore alla stampa finale dopo avere eseguito tutti i confronti, che è il modo peggiore di fallire.

L'esito registrato il 2026-09-01 sta in `recreate-pokemon-distributions-events/STUDIO-03-verifica-del-metodo-sul-corpus.md`, e il codice verificato sta in `pokebridge/eventi.py` con `tests/test_eventi.py`.

## fetch-discord.py

Legge la cronologia di un canale Discord attraverso un bot account ufficiale, con impaginazione, un cursore che permette di leggere soltanto il delta fra due corse, e gli stessi tre filtri di `read-chat-export.py`, cioè parola chiave, lunghezza minima e data, per non avere due grammatiche di filtro nello stesso progetto.

Sette difese sono state aggiunte il 2026-08-31, dopo che il collaudo su un server di prova aveva mostrato quanto poco un canale vuoto eserciti. Il limite di frequenza è gestito in due modi e non in uno: quello reattivo attende ciò che il servizio dichiara nel rifiuto, prendendo il maggiore fra il valore dell'intestazione e quello del corpo perché attendere di più è sicuro e attendere di meno rifiuta ancora; quello preventivo legge a ogni risposta quante richieste restano nella finestra e fra quanto si azzera, e attende quando sono esaurite, cioè evita il rifiuto invece di reagirvi. Un guasto di rete, un timeout o un errore del servizio non fermano una cronologia a metà ma fanno riprovare con attesa raddoppiata fino a un tetto, e dopo i tentativi dichiarati si abbandona riferendo l'ultimo esito invece di un messaggio generico. Le discussioni e i post di forum sono canali con un identificativo proprio e nelle community di sviluppo sono il posto dove sta la conoscenza: l'elenco dei canali le include leggendo l'endpoint dedicato, e la lettura funziona su un loro identificativo come su quello di un canale. Il contenuto che non è testo, cioè i blocchi incorporati e la citazione del messaggio a cui una risposta si riferisce, entra nella resa e nei filtri, perché ignorarlo renderebbe vuoti messaggi che di contenuto ne hanno e scarterebbe per lunghezza proprio quelli. Il testo di terzi che apre con un cancelletto viene protetto, perché altrimenti forgerebbe un'intestazione e spezzerebbe la nota, e dentro un blocco di codice recintato non si tocca nulla. La data del filtro viene verificata nella forma, perché una data scritta con le barre passerebbe senza errore e scarterebbe tutto o nulla. E si può aggiungere in coda a un file invece di sovrascriverlo, con l'intestazione scritta una volta sola.

Esiste perché il progetto conosceva due sole vie di accesso a una fonte di quel tipo, il token personale e la copia manuale, e la prima è vietata dalle condizioni d'uso mentre la seconda è manuale per definizione. La terza via, cioè un account dedicato all'automazione creato nel portale per sviluppatori, era ignota al progetto fino al 2026-08-31; la norma `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md` documenta il criterio che la separa dalla prima, e il limite che la rende inapplicabile dove il consenso di chi amministra il canale non si ottiene.

La parte di questo strumento che vale conoscere è il presidio. Invia sempre l'intestazione di autorizzazione nella forma prevista per i bot e, prima di qualunque lettura, verifica che l'account autenticato sia dichiarato tale, arrestandosi con la ragione se non lo è: un token personale inserito per errore nella variabile d'ambiente non produce una lettura riuscita ma un rifiuto. La prova che il presidio funzioni è un controllo negativo dentro `--self-test`, che esercita l'intera logica contro un trasporto finto e non richiede credenziali: sono trentasette controlli, e quattro di essi sono negativi, cioè fallirebbero se un presidio venisse rimosso. Il trasporto finto accetta un programma di risposte, cosicché un rifiuto o un guasto si possano collocare in una posizione precisa della sequenza e si possa verificare non soltanto che la lettura riesca, ma quanto si è atteso e quante richieste sono state fatte.

Il flusso è stato eseguito contro il servizio il 2026-08-31 su un server di prova di proprietà dell'utente, e ha funzionato in ogni passo: elenco dei server, elenco dei canali di testo, lettura della cronologia con il testo dei messaggi presente, filtro per parola chiave che riduce cinque messaggi a due, e cursore che alla corsa successiva riferisce che non c'è nulla di nuovo. Resta non provato sul servizio ciò che un server di prova non può esercitare, cioè l'impaginazione oltre i cento messaggi e l'attesa dopo un rifiuto per eccesso di frequenza: entrambe sono provate contro il trasporto finto e nessuna delle due è stata osservata sul campo.

Due osservazioni vengono da quella corsa e valgono per chi la ripeterà. Fra i messaggi letti compare anche la riga di sistema che annuncia l'ingresso del bot nel canale, perché per il servizio è un messaggio come gli altri, e chi vuole escluderla usa `--min-length`. E il nome predefinito del file di uscita dipende da canale e data, quindi due corse dello stesso giorno sullo stesso canale finiscono sullo stesso file: lo strumento ora avvisa quando sovrascrive, e con `--out` si scrive altrove.

Una scelta di progetto va motivata perché il materiale di partenza suggeriva altro, cioè un server MCP dedicato. In un agente residente che deve poter chiamare quel tool durante una conversazione quella è la scelta giusta; qui il lavoro è deterministico, cioè leggere una fonte e trasferirla nel registro, e la regola sull'economia dei token prescrive di tenerlo su codice invece che su modello. Un programma sulla sola libreria standard fa quel lavoro senza aggiungere una dipendenza su Node, un pacchetto di terze parti da fidare con un token, e uno strato di protocollo fra noi e una richiesta HTTP.

## DiscordChatExporter, e la procedura di esportazione dei canali

> BLOCCATO dal 2026-10-02, ADR-093. L'esportazione con il token personale ha causato il 2026-10-01 la disattivazione dell'account del proprietario e una violazione per «platform manipulation». `tools/export-discord.py` si arresta prima di chiedere il token. La procedura qui sotto resta come documentazione di ciò che è stato fatto, non come istruzione; la via lecita è `tools/fetch-discord.py` con un bot invitato dagli amministratori, oppure la lettura a mano nel client.

Non è uno strumento del progetto ma di terze parti, e sta qui perché la procedura d'uso è parte della conoscenza operativa: una procedura che vive in una conversazione è una procedura perduta alla sessione successiva. La fonte è registrata in `SOURCES.md` al livello 3, la decisione che ne autorizza l'uso in questo progetto è ADR-019, e il criterio che distingue le vie di accesso a un canale sta nella norma `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md`.

### Che cosa fa, e come si colloca rispetto allo strumento proprio

Esporta la cronologia di un canale in HTML, testo semplice, JSON o CSV, scarica gli allegati, e ha comandi per un canale singolo, per un server intero, per i messaggi diretti e per tutto ciò che è accessibile. È maturo e completo, e su tre cose è superiore a `tools/fetch-discord.py`: scarica i media in locale, produce una resa HTML che replica l'interfaccia di Discord ed è quindi il formato migliore per rileggere una discussione lunga, e ha una interfaccia grafica comoda quando si deve girare fra molti server per capire quali canali esistano.

Lo strumento proprio resta per ciò che DCE non fa: il cursore che legge il solo incremento fra due corse senza gestire identificativi a mano, l'uscita già filtrata nella convenzione del progetto, e il presidio sul tipo di token. La divisione naturale è quindi che DCE faccia le esportazioni grosse e periodiche, poche volte l'anno, e che il lettore proprio faccia gli aggiornamenti incrementali dove il bot è stato invitato.

Il ponte fra i due esiste già e non va costruito: `tools/read-chat-export.py` era stato scritto per digerire il JSON di DCE, con le chiavi `guild`, `channel` e `messages`.

### Dove vivono i file

Il programma non entra nel repository e va nella cartella condivisa fuori da esso, secondo la convenzione enunciata in apertura di questo documento: per esempio `<cartella condivisa degli strumenti>\dce` per la riga di comando e `<cartella condivisa degli strumenti>\dce-gui` per l'interfaccia grafica. Va notato che tenerlo nella cartella dei download del sistema, come è accaduto durante il primo allestimento, è la collocazione peggiore di tutte fra quelle fuori dal repository, perché quella cartella si svuota per abitudine o per strumento di pulizia e il percorso che si è scritto nei comandi smette di esistere senza preavviso. Gli export vanno sotto `_notes/fonti/discord/dce/`, che il `.gitignore` esclude in blocco: restano locali per costruzione, e questo è voluto perché sono contenuto di terzi.

### Gli export si conservano compressi

Dal 2026-10-14 gli export in quella cartella stanno compressi con gzip, cioè con il nome originale più il suffisso `.gz`, e la ragione sta in una misura: nel formato di DCE il testo dei messaggi è meno di un decimo del file, perché la scheda completa dell'autore, l'indirizzo della sua immagine di profilo e cinque liste sempre vuote vengono riscritti per esteso sotto ogni singolo messaggio. La cartella è passata da 2,58 GB a 181 MB, con rapporti per file fra 11,5x e 27,6x; restano in chiaro i ventidue export sotto il megabyte, dove il guadagno non vale la comodità di un `grep` diretto. La decisione, con le alternative scartate, è ADR-104; il dettaglio tecnico sta in `.claude/context/refactor-10-export-discord-compressi.md`.

Non cambia nulla nell'uso: `tools/read-chat-export.py` riconosce un export compresso dai suoi primi due byte e lo decomprime da sé, senza opzioni nuove e senza che il file vada scompattato prima. Cambia invece una cosa nella manutenzione, ed è vincolante. Quegli export sono fonti non recuperabili e `_notes/` è fuori da git, quindi nessuna operazione su quella cartella ha una rete di protezione: `tools/verifica-integrita-export.py` tiene in `MANIFEST-integrita.txt` l'impronta SHA-256 del contenuto non compresso di ogni file, e il suo modo `verifica` si rilancia in qualunque momento per dimostrare che la cartella contiene ancora bit per bit ciò che conteneva il giorno della compressione.

```powershell
python tools/verifica-integrita-export.py verifica _notes/fonti/discord/dce
```

Chi aggiunge un export nuovo alla cartella rigenera il manifesto con il modo `manifesto` prima di comprimere, altrimenti la verifica segnala il file come ignoto e, per la regola del verde totale, rifiuta di cancellare qualunque originale.

### Il rilascio e i file da scaricare

Il rilascio corrente alla data di questa nota è il 2.48, del 27 agosto 2026, e la pagina che dice sempre quale sia l'ultimo è `https://github.com/Tyrrrz/DiscordChatExporter/releases/latest`. I file sono autonomi e non richiedono di installare alcun runtime.

Per Windows su processore Intel o AMD servono i due archivi con il suffisso `win-x64`: `DiscordChatExporter.Cli.win-x64.zip` per la riga di comando, circa 11 MB, e `DiscordChatExporter.win-x64.zip` per l'interfaccia grafica, circa 48 MB. I suffissi `win-arm64` e `win-x86` sono rispettivamente per i processori ARM e per i sistemi a 32 bit, e non servono qui. Esistono anche gli archivi per Linux e macOS e una immagine Docker, `tyrrrz/discordchatexporter`, che è la via da preferire su una macchina dove non si voglia estrarre nulla.

### Il token, e le tre cose da sapere

DCE accetta sia un bot token sia il token di un account personale, e la scelta determina la portata: con il primo vede i soli canali in cui il bot è stato invitato, con il secondo tutto ciò che vede l'account. Le implicazioni della seconda via, e la decisione del progetto, stanno in ADR-019.

Il token di un account si ottiene con la procedura che DCE stesso documenta. In Discord aperto nel browser, non nell'applicazione desktop, si aprono gli strumenti di sviluppo con la combinazione di tasti per l'ispezione e si va sulla scheda della console; se la console rifiuta di incollare, si scrive `allow pasting` e si conferma, che è una protezione contro le truffe e non un errore. Poi si esegue la riga che la documentazione di DCE riporta, la quale recupera il token dal modulo interno dell'applicazione e lo stampa.

Due inciampi di questa procedura sono stati osservati sul campo il 2026-08-31 e vanno registrati, perché entrambi sembrano un errore di chi esegue e non lo sono. Il primo è che la frase da scrivere per sbloccare l'incollamento va scritta soltanto se il browser la chiede: se non compare alcun avviso, quelle parole vengono interpretate come codice e producono un errore di sintassi, che è innocuo e non impedisce nulla. Il secondo è che, con l'interfaccia degli strumenti di sviluppo in una lingua diversa dall'inglese, la frase richiesta può essere tradotta: va scritta quella che l'avviso indica, non quella riportata in una guida.

Esiste una seconda via per il medesimo token, documentata da DCE e utile quando la prima non funziona, e non passa dalla console. Nella scheda della rete si ricarica la pagina, si filtra per il nome dell'endpoint dei messaggi, si apre la voce che compare e si legge il valore dell'intestazione di autorizzazione fra quelle della richiesta.

Il comando si lancia da qualunque cartella, perché il percorso dell'eseguibile è assoluto; su PowerShell un percorso fra apici va preceduto dall'operatore di chiamata, cioè dalla e commerciale, altrimenti la shell tratta la stringa come testo e non la esegue.

Tre cose operative su quel token, e nessuna è una formalità. Non va scritto in alcun file, nemmeno in `.env`: si incolla nel comando al momento dell'uso, perché un token in un file è un token che prima o poi finisce in un commit, e l'esportazione avviene poche volte l'anno. Cambia quando si cambia la password dell'account, quindi dopo un cambio password va ripreso. E dà accesso completo all'account, quindi non va incollato in una conversazione né condiviso in alcuna forma.

### I comandi, nell'ordine in cui si usano

Dalla cartella dove è stata estratta la riga di comando. Su PowerShell il nome dell'eseguibile va prefissato con `.\`, su un prompt tradizionale no, e su Linux o macOS il file si chiama senza estensione.

Il primo comando elenca i server accessibili con il loro identificativo, e serve a sapere su che cosa si sta lavorando: `DiscordChatExporter.Cli.exe guilds -t "TOKEN"`.

Il secondo elenca i canali di un server: `DiscordChatExporter.Cli.exe channels -t "TOKEN" -g ID_DEL_SERVER`. È il passo che non va saltato, perché su un server di sviluppo con decenni di cronologia distribuita su decine di canali l'esportazione totale è inutile prima che costosa: la conoscenza che serve sta in pochi canali, e il resto è rumore che poi va filtrato.

Il terzo esporta un canale: `DiscordChatExporter.Cli.exe export -t "TOKEN" -c ID_CANALE -f Json -o "PERCORSO\%G-%C.json"`. Il formato JSON è quello che il convertitore del progetto digerisce; i segnaposto `%G` e `%C` diventano il nome del server e quello del canale, cosicché i file si riconoscano senza aprirli.

Esistono le varianti per un server intero e per tutto ciò che è accessibile, cioè `exportguild -g ID` e `exportall`, e vanno usate sapendo che producono volumi grandi.

### Le tre opzioni che cambiano il risultato

L'intervallo di date, con `--after 2023-01-01` ed eventualmente `--before`, limita l'esportazione nel tempo. Sulla prima passata di un canale con anni di storia conviene, perché la parte antica di un canale tecnico è spesso superata dal codice che nel frattempo è stato scritto.

Il download degli allegati, con `--media`, porta in locale immagini e file. Su un canale tecnico pieno di schemi elettrici e schermate vale molto, ma moltiplica il volume: non alla prima passata, e poi soltanto sui canali che si è deciso di conservare.

Il formato leggibile, con `-f HtmlDark` oppure `-f HtmlLight`, produce una resa che replica l'interfaccia di Discord. Conviene esportare due volte lo stesso canale, in JSON per la catena automatica e in HTML per la lettura umana, perché sono due usi diversi dello stesso materiale.

Un'ultima nota di comportamento: una esportazione lunga rallenta da sola, perché DCE rispetta i limiti di frequenza dichiarati dal servizio. È il comportamento corretto e va lasciata girare, non interrotta e rilanciata.

### Scegliere i canali per track, e non per gruppo

La selezione dei canali nasce con due filtri, cioè il gruppo di priorità con `--tier` e il server con `--server`, e il 2026-09-14 si è visto che nessuno dei due risponde alla domanda che si pone davvero a inizio sessione, cioè quali canali servano al track su cui si sta lavorando. I quattro canali che servono al fuoco corrente stanno su tre gruppi diversi, quindi chiederli per gruppo significa chiedere anche tutto il resto di quei gruppi.

Il filtro `--track` prende le sigle di `SOURCES.md` e seleziona i canali che la tabella dichiara utili a quel track. Il confronto è per appartenenza all'insieme delle sigle e non per sottostringa, perché la colonna ne porta più d'una separate da virgola e una ricerca per sottostringa farebbe corrispondere una sigla contenuta in un'altra.

```powershell
python tools/export-discord.py --track EVT --dry-run
python tools/export-discord.py --track EVT --dce "$env:DCE_PATH"
```

```bash
python tools/export-discord.py --track EVT --dry-run
python tools/export-discord.py --track EVT --dce "$HOME/DiscordChatExporter.Cli/DiscordChatExporter.Cli.exe"
```

Nel blocco per PowerShell il percorso dell'eseguibile arriva dalla variabile d'ambiente `DCE_PATH`, che lo strumento legge anche da sé quando `--dce` manca, così che il percorso reale della postazione non stia nel repository. La prova a vuoto serve a due cose e non a una: dice quali canali verrebbero esportati, e dice quali sono già sul disco e verrebbero saltati, cosicché il conto di ciò che manca si legge senza consultare la tabella dei server in `pending.md`. Sul track degli eventi al 2026-09-14 riferisce sei canali, due dei quali già esportati, e i quattro che restano sono esattamente quelli che quella tabella dichiara mancanti: è una verifica incrociata gratuita fra lo strumento e la memoria del progetto.

### I server piccoli, esportati interi

Dal 2026-08-31 la tabella dei canali ha una compagna, `GUILDS`, che elenca i server da esportare interi invece che canale per canale. Serve al caso in cui la selezione costerebbe più di quanto risparmi, cioè un server piccolo e monotematico di cui il progetto non conosce gli identificativi dei canali, e si appoggia al sottocomando `exportguild` dello strumento, che non richiede alcun identificativo di canale. Il primo server così trattato è quello dedicato all'esecuzione di codice arbitrario in terza generazione.

Vale dire perché questa via esiste accanto all'altra e non al suo posto. Un identificativo di canale inventato produce un errore che non nomina il campo sbagliato, come questa stessa giornata ha mostrato quando un segnaposto è stato incollato alla lettera, quindi dove gli identificativi non si conoscono la scelta corretta non è indovinarli ma cambiare granularità. Dove invece si conoscono, la selezione per canale resta preferibile, perché un archivio di trenta canali scelti è leggibile e uno di un server intero no.

```powershell
python tools/export-discord.py --guilds --dry-run
python tools/export-discord.py --guilds --dce "$env:DCE_PATH"
```

```bash
python tools/export-discord.py --guilds --dry-run
python tools/export-discord.py --guilds --dce "$HOME/DiscordChatExporter.Cli/DiscordChatExporter.Cli.exe"
```

L'uscita non è un file ma una cartella per server sotto `_notes/fonti/discord/dce/`, perché i nomi dei canali si conoscono soltanto a esportazione avvenuta: lo strumento nomina da sé i file quando riceve una cartella come destinazione. La protezione contro la sovrascrittura è la stessa dell'altra via, cioè una cartella che esiste e non è vuota viene saltata a meno di `--forza`.

### La catena verso il progetto

L'esportazione non è il risultato: il risultato è la sintesi con l'attribuzione nel registro delle fonti. Il passo intermedio è `python tools/read-chat-export.py PERCORSO.json --grep PAROLA --min-length 40`, che riduce il JSON a Markdown filtrato, tenendo autore, momento, testo, allegati e citazioni e scartando la struttura di navigazione. Il percorso può indicare indifferentemente un export in chiaro o il suo `.gz`, perché lo strumento riconosce la compressione dal contenuto.

Da lì vale il flusso che il progetto ha già stabilito, e la ragione per cui vale è che una fonte grezza conservata accanto alla sua sintesi produce il dubbio su quale sia quella buona. Si legge il Markdown filtrato, ciò che documenta entra in `SOURCES.md` in prosa con la profondità che rende il file grezzo sacrificabile, ciò che tocca la referenza dei formati o la tesi entra nei documenti corrispondenti, e il grezzo si elimina quando non porta più informazione che non sia scritta altrove. È ADR-016.

Una avvertenza che vale per il filtro e non per lo strumento: la ricerca per parola chiave sul contenuto di un canale è un filtro cieco alla domanda, mentre la ricerca interna al canale fatta da chi conosce la domanda incorpora la domanda. La regola sulle fonti non recuperabili registra che la seconda ha reso, su un caso reale, più della prima; ne segue che un export in blocco non sostituisce la ricerca mirata ma la precede, e che la lista dei termini da cercare va scelta prima di lanciare il filtro.

## lint-md-tables.py

Verifica la struttura delle tabelle Markdown, e copre un punto cieco che nessun altro strumento del progetto poteva coprire. La convenzione di scrittura vuole ogni paragrafo su una riga sorgente unica e lo strumento che la attua è `md-unwrap`, il quale ha però per contratto di non toccare le tabelle, che conserva riga per riga e senza riallineare: è la scelta giusta, perché in una tabella l'a capo è strutturale, e proprio per questo dentro una tabella non c'è nessuno che guardi.

Due difetti, entrambi osservati sul campo il 2026-09-01 e con in comune di non produrre alcun errore e di superare una revisione a video. Il primo è una riga vuota dentro una cella: chi scrive una cella lunga è tentato di spezzarla in paragrafi, e il risultato è che la tabella si chiude a quella riga vuota, il renderer mette il resto della cella fuori dalla griglia come prosa, e le righe successive escono dalla tabella. Il secondo è una riga con meno colonne dell'intestazione: il renderer non protesta e lascia le celle mancanti vuote, quindi un campo obbligatorio per convenzione può essere assente senza che nessuno lo noti, e due voci del registro delle fonti sono rimaste prive della colonna dei track per un giorno.

```powershell
python tools/lint-md-tables.py
python tools/lint-md-tables.py SOURCES.md docs
python tools/lint-md-tables.py --self-test
```

```bash
python tools/lint-md-tables.py
python tools/lint-md-tables.py SOURCES.md docs
python tools/lint-md-tables.py --self-test
```

Il criterio con cui la cella spezzata si riconosce merita di essere raccontato, perché le prime due versioni dello strumento lo avevano sbagliato nello stesso modo. Esse guardavano ciò che segue la tabella e sospettavano una cella spezzata quando vi trovavano prosa: la prima sospettava qualunque prosa, la seconda escludeva titoli ed elenchi. Erano entrambe euristiche sul contenuto, e la prosa piana fra due tabelle è legittima, tanto che il catalogo generato degli eventi la impiega per etichettare i propri blocchi e produceva quattordici falsi positivi su sedici segnalazioni.

Il criterio giusto è strutturale e sta dentro la tabella e non fuori di essa: una riga di tabella si chiude con la barra verticale, e una cella tagliata da una riga vuota lascia l'ultima riga del blocco priva di quella barra, perché è stata interrotta a metà. Non ha falsi positivi sulle tabelle del progetto, si applica anche quando dopo la tabella non segue nulla, e non richiede di interpretare la prosa. La generalizzazione vale oltre il caso: quando un controllo richiede di indovinare l'intenzione di un testo, conviene cercare se il medesimo difetto lasci una traccia nella forma, perché la forma si verifica e l'intenzione si congettura.

Va registrata anche una cattiva pratica di cui questo strumento è stato l'occasione, perché è più insidiosa del difetto che cercava. Nella prima versione avevo scritto il caso del titolo fra due tabelle con esito atteso pari a uno, cioè avevo dichiarato il falso positivo come comportamento voluto: la suite passava mentre lo strumento sbagliava. Una prova che si adatta al codice invece di misurarlo è peggio dell'assenza di prove, perché produce fiducia senza fondarla.

## Gli strumenti di infrastruttura

Nella cartella `tools/` della radice una parte degli strumenti serve al repository e non ai giochi. Quando questa sezione è stata scritta erano due, e i due restano il caso tipico; oggi accanto a loro ci sono i controlli di prosa e di formato (`lint-md-tables.py`, descritto sopra, `lint-memoria.py`, `lint-prosa.py`, `lint-didattica.py`, `fix-accents.py`, `fix-missing-accents.py`, `fix-dashes.py`, `caratteri-di-controllo.py`), le guardie di pubblicazione (`guardia-pubblicazione.py`, `Test-Anonymization.py`), la scrittura sicura dei file generati (`rigenera_sicuro.py`), il generatore dell'indice dei track nel README (`aggiorna-readme.py`) e lo script di chiusura `chiudi-sessione.ps1`, con la sua gemella `chiudi-sessione.sh`, che prima di ogni commit esegue i controlli propri e quelli elencati in `tools/controlli-progetto.txt`. Il primo dei due originari, `md-unwrap.py`, attua la convenzione di formattazione Markdown del progetto, cioè un paragrafo per riga sorgente, e ha una modalità di sola verifica per il controllo prima di un commit.

```
python tools/md-unwrap.py .
python tools/md-unwrap.py --check .
```

Il secondo dei due originari, `lint-md-commands.py`, verifica che i comandi di shell dentro i blocchi recintati non siano spezzati su più righe, perché `md-unwrap` per contratto non tocca il contenuto dei blocchi recintati e quindi un comando spezzato là dentro non lo corregge nessuno.

## marchi.py, l'asse che il formato teneva nascosto accanto ai fiocchi

Enumera i marchi leggendo le loro posizioni dal formato che il deposito conserva, cioè da `PKHeX.Core/PKM/HOME/GameDataCore.cs`, e non da quello di un gioco: la collezione che il progetto persegue vive nel deposito, quindi la domanda su che cosa sia un marchio va posta a chi lo conserva. La scelta di leggere invece di trascrivere è la stessa di `fiocchi.py` e per la stessa ragione, cioè che un bit letto nella posizione sbagliata restituisce comunque un booleano plausibile e nessun controllo interno se ne accorge.

```
python tools/marchi.py --pkhex _notes/fonti/cloni/pkhex --out pokedex-home-completo/MARCHI.md
python tools/marchi.py --pkhex _notes/fonti/cloni/pkhex --out pokedex-home-completo/MARCHI.md --check
python tools/marchi.py --self-test
```

L'esito è di cinquantatre marchi su otto byte, raggruppati in sei famiglie per la circostanza che li conferisce, di cui otto appartengono all'insieme che il verificatore della nona generazione tratta a parte. Il risultato che conta per la pianificazione è negativo: nessun marchio è sotto la scadenza, perché i marchi vivono nell'ottava e nella nona generazione, che parlano al deposito per via diretta.

Una cosa che questo strumento non fa va detta, perché la prima stesura la faceva e produceva un numero. La copertura sui lotti si misura soltanto su file dei formati in cui quelle posizioni significano ciò che si pretende, cioè dall'ottava generazione in avanti; puntarle contro i nostri lotti, che arrivano alla quinta, riferiva quattordicimilacinquecentosettantotto marchi accesi su millequattrocentottantasette esemplari, che non era un conteggio sbagliato ma la lettura di punti esperienza e bandierine di sistema interpretati come marchi. Senza file di quei formati lo strumento riporta zero esemplari esaminati, che è un'informazione onesta, invece di un conto privo di senso.

## Il recupero di una corsa del lettore del corpus, e il difetto che lo ha reso necessario

`fetch-reddit.py` ha ricevuto il 2026-09-12 due correzioni che vale conoscere insieme, perché la seconda senza la prima non sarebbe servita a nulla e la prima senza la seconda avrebbe riprovato all'infinito.

La prima distingue due rifiuti che il codice trattava allo stesso modo. Un divieto scritto in `robots.txt` è una proprietà del sito e la registrazione definitiva del nodo come catalogato è corretta; un `robots.txt` che non si è potuto leggere non dice nulla del sito e dice tutto dell'istante, quindi il nodo va fra i pendenti, che è dove il programma metteva già ciò che un tetto aveva escluso e per la medesima ragione. Senza questa distinzione un guasto di pochi minuti diventa un'esclusione permanente che nessuna ripresa ritenta, perché il nodo risulta già deciso.

La seconda riguarda la verifica dei certificati, ed è la causa vera del caso osservato. L'archivio delle radici di sistema di questa macchina contiene nove certificati scaduti, e fra essi una copia di ISRG Root X2 scaduta il 15 settembre 2025; i siti che si appoggiano a quell'autorità servono una catena che termina in X2 controfirmata da ISRG Root X1, valida fino al 2035, ma la verifica si ferma sulla radice di cui si fida e la dichiara scaduta invece di proseguire sul ramo valido. Il programma usa ora l'archivio di radici di `certifi` quando è disponibile, e quando la verifica fallisce lo dichiara come problema di certificato invece di chiamarlo guasto di rete, perché la diagnosi sbagliata nominava il sito remoto mentre il difetto stava nella macchina locale. La verifica non è stata disattivata e non esiste un'opzione per disattivarla: il difetto stava nell'elenco di chi ci si fida, non nel fatto di fidarsi.

Il recupero di una corsa fatta prima della distinzione è un'operazione dello strumento e non un intervento a mano sul suo stato, perché il caso tornerà.

```
python tools/fetch-reddit.py riprendi "_notes/fonti/<corsa>" --riprova-transitori --solo-transitori --esterni --max-profondita 2
```

La prima opzione rimette fra i pendenti i nodi che portano quel motivo, la seconda restringe la ripresa a quelli lasciando dove sono i pendenti rinviati da un tetto: riparare un difetto e proseguire una frontiera sono due operazioni diverse e vanno potute fare separatamente. Sulla corsa del corpus della collezione il recupero ha riportato il conto dei documenti da duecentonovantadue a quattrocentocinque.

## genera-scambio-gen3.py, la sola classe che si compone senza cercare un seme

Gli scambi in gioco di terza generazione non richiedono alcun generatore pseudocasuale: la fonte scrive il valore di personalità, i sei valori individuali, l'identificativo dell'allenatore, il suo sesso, il sesso dell'esemplare, l'abilità e le statistiche di gara. Ne segue che la fedeltà non è un argomento ma una identità, e che lo strumento è un compositore e non un cercatore.

Gli scambi in gioco di terza generazione che la fonte descrive per intero.

tabella              dex   lv personalità  id       soprannome IT nota TradeGift_FRLG       122    5 0x00009CAE   01985    MIMIEN       Abra (Level 5 Breeding) -> Mr. Mime TradeGift_FRLG       124   20 0x498A2E1D   36728    ZYNX         Poliwhirl (Level 20) -> Jynx TradeGift_FRLG        83    3 0x151943D7   08810    CH'DING      Spearow (Level 3 Capture) -> Farfetch'd TradeGift_FRLG       101    3 0x06341016   50298    ESPHERE      Raichu (Level 3) -> Electrode TradeGift_FRLG       114    5 0x5C77ECFA   60042    TANGENY      Venonat (Level 5 Breeding) -> Tangela TradeGift_FRLG        86    5 0x482CAC89   09853    SEELOR       Ponyta (Level 5 Breeding) -> Seel * TradeGift_FR          29    5 0x4C970B89   63184    MS. NIDO     Nidoran♀ TradeGift_FR          30   16 0x00EECA15   13637    NINA         Nidorina * TradeGift_FR         108   25 0x451308AB   01239    MARC         Golduck (Level 25) -> Lickitung  * TradeGift_LG          32    5 0x4C970B9E   63184    MR. NIDO     Nidoran♂ * TradeGift_LG          33   16 0x00EECA19   13637    NINO         Nidorino  * TradeGift_LG         108   25 0x451308AB   01239    MARC         Slowbro (Level 25) -> Lickitung  * TradeGift_RS         296    5 0x00009C40   49562    AGATA        Slakoth (Level 5 Breeding) -> Makuhita TradeGift_RS         300    3 0x498A2E17   02259    SKITIT       Pikachu (Level 3 Viridian Forest) -> Ski TradeGift_RS         222   21 0x4C970B7F   50183    COROSO       Bellossom (Level 21 Oddish -> Gloom -> B TradeGift_E          273    4 0x00000084   38726    DOTS         Ralts (Level 4 Route 102) -> Seedot TradeGift_E          311    5 0x0000006F   08460    PLUSES       Volbeat (Level 5 Breeding) -> Plusle TradeGift_E          116    5 0x0000007F   46285    SEASOR       Bagon (Level 5 Breeding) -> Horsea* TradeGift_E           52    3 0x0000008B   25945    MEOWOW       Skitty (Level 3 Trade)-> Meowth*

19 voci. ok   l'ordine dei valori individuali coincide con quello dello strato di terza generazione ok   la velocità sta al quarto posto e non al sesto, che è la trappola di questa classe ok   i sei valori individuali si leggono nell'ordine della fonte ok   negativo: un insieme con meno di sei valori non si completa a caso ok   negativo: una proprietà assente non produce valori individuali a zero ok   il codice del luogo si legge dalla tabella invece di essere trascritto ok   negativo: le abilità note sono due e non si indovina una terza

7 prove, 0 fallite.

Tre cose vanno conosciute prima di usarlo. La prima è l'ordine dei valori individuali, che nella fonte è punti salute, attacco, difesa, VELOCITà, attacco speciale e difesa speciale: la velocità sta al quarto posto e non al sesto, e chi assumesse l'ordine consueto otterrebbe sei numeri plausibili nelle posizioni sbagliate. Lo strumento verifica a ogni corsa che quell'ordine coincida con quello che lo strato di terza generazione impacchetta, invece di fidarsi della coincidenza.

La seconda è che l'apostrofo dritto che la fonte scrive dentro alcuni soprannomi non esiste nella codifica di terza generazione, che conosce i due apostrofi tipografici: la sostituzione verso quello destro è una traduzione verso il carattere vero e non una pulizia, ed è la medesima che il censimento fa nel verso opposto quando confronta i nomi delle specie con i commenti della fonte.

La terza è che lo strumento riusa due cose invece di riscriverle, ed è la ragione per cui è corto: la risoluzione della sigla di versione e le tabelle di gioco vengono dal generatore delle distribuzioni, che le porta già con la disciplina di sollevare su una sigla ignota invece di cadere su un valore predefinito.

Il lotto prodotto conta diciannove esemplari. Tre giri di giudizio esterno ne hanno corretti sette campi in tutto, e l'ultimo vale la nota perché è una regola di formato e non un valore: i byte che stanno dentro un campo di nome dopo il terminatore devono essere azzerati, mentre l'encoder del pacchetto del ponte riempie l'avanzo ripetendo il terminatore. La correzione sta qui e non là, perché quel riempimento è ciò che le duecentosei prove del ponte danno per buono e una regola che vale per una classe non si impone a tutto il sistema. Il campo del nome dell'allenatore è lungo sette byte, quindi un nome di sei o sette caratteri non lascia spazzatura e uno più corto sì: era la ragione per cui otto voci su diciannove passavano già prima della correzione.

## save-deploy.py, il controllo del file prima dell'hardware

I track che scrivono su cartuccia o su SD convergono sulla stessa operazione: prendere un file di salvataggio e metterlo su un supporto fisico, cioè una cartuccia tramite il lettore oppure la scheda SD della console modificata. È l'operazione irreversibile del progetto, e per questo esiste uno strumento alla radice invece di procedure separate dentro i sottoprogetti.

La cosa da capire di questo strumento è che non scrive. Quando è nato il lettore non c'era ancora, e la sezione diceva che non avrebbe scritto finché l'hardware non fosse stato presente e collaudato. Il lettore è arrivato il 2026-09-09, e le scritture vere sono state fatte senza passare da qui: Rubino e Smeraldo il 2026-11-20, e prima ancora, il 2026-09-23, il lotto del Parco Lotta su Smeraldo, con FlashGBX e la sua voce «Restore from save data file», seguendo i passi di `pokedex-home-completo/RUNBOOK-ESTRAZIONI.md` e dei runbook del track Smeraldo. Il doppio backup su due volumi e la rilettura confrontata con l'impronta SHA-256 del file scritto li hanno fatti il proprietario e l'agente a mano, passo per passo; le copie dei giri verso HOME arrivano invece sulla SD del 3DS con Checkpoint, secondo `pokedex-home-completo/RUNBOOK-PASSO-2.md`. Oggi quindi lo strumento è un controllo facoltativo del file e delle precondizioni, che non scrive e che nessun runbook chiama; se debba diventare obbligatorio prima di ogni scrittura, o essere ritirato, è una decisione del proprietario non ancora presa. Ciò che fa è la parte che evita i danni prima della scrittura. Esamina il file: la dimensione confrontata con quelle che hanno un significato, l'impronta SHA-256 che identifica il contenuto, il numero di settori che portano la firma 0x08012025, il numero di settori il cui checksum torna, l'identificazione del gioco con il margine sul secondo candidato, e i due casi degenerati del file interamente a zero e del file interamente a 0xFF, che è lo stato di una flash cancellata. Poi verifica le precondizioni della destinazione e produce il piano dei passi.

La validazione non è duplicata: lo strumento importa `emerald_bag_decode.py` dal track Smeraldo e usa le sue funzioni di validazione dei settori, di ricostruzione dello slot e di identificazione del gioco. Un secondo esemplare della stessa formula di checksum sarebbe un secondo posto dove sbagliarla.

```
python tools/save-deploy.py check "percorso/salvataggio.sav"
python tools/save-deploy.py targets
python tools/save-deploy.py plan "salvataggio.sav" --target gbxcart --backup "X:/bk1/pre.sav" --backup "E:/bk2/pre.sav"
```

La parte più importante è il cancello dei backup, che mette in atto in codice il vincolo normativo di `.claude/rules/hardware-and-perimeter.md`. Lo strumento pretende due backup dichiarati, verifica che i percorsi siano distinti, che i file esistano e siano leggibili, che la dimensione coincida con quella dell'originale e che le due impronte coincidano fra loro, e rifiuta anche il caso in cui i due backup stiano sullo stesso volume, perché un guasto del supporto li perderebbe insieme. Quando una di queste condizioni manca, il piano non viene stampato affatto: è una scelta deliberata, perché una lista di passi mostrata sotto un elenco di problemi invita a eseguirla comunque.

Il piano, quando esce, ha cinque passi nell'ordine che la regola impone: dump del contenuto attuale del supporto, confronto con i backup dichiarati, scrittura, rilettura confrontata byte per byte, e infine avvio del gioco, che è un controllo diverso dal precedente e non lo sostituisce. Poi lo strumento dichiara che la scrittura non viene tentata e dice cosa manca a quella destinazione: per la scheda SD la decisione su quale percorso sia quello giusto per il titolo installato; per la cartuccia il testo dello strumento dice ancora che mancano il lettore e un collaudo su un esemplare sacrificabile, che è lo stato di quando è nato e non quello di oggi.

Il collaudo è avvenuto su un salvataggio Smeraldo sintetico generato per l'occasione, con quattordici settori firmati e coerenti, e ha verificato i tre casi che contano: il file valido identificato come Smeraldo con punteggio sei contro zero e meno tre, il rifiuto del file interamente a zero e della dimensione non riconosciuta, e il rifiuto del piano nei tre modi in cui i backup possono essere insufficienti, cioè uno solo, inesistente, oppure due sullo stesso volume.

## prepare-cover-sprite.py, lo sprite del frontespizio

Serve soltanto allo sprite del frontespizio della tesi locale, che sta in `tesi/` e non si trova in un clone. Lo sprite scaricato ha uno sfondo opaco grigio chiarissimo, che su una pagina bianca si vede come un rettangolo attorno alla figura: lo strumento rende trasparenti i pixel di sfondo, con una soglia che si può rileggere e cambiare, e ritaglia i margini vuoti. Non ricampiona e non ridimensiona, per non perdere i bordi netti della pixel art, e la dimensione finale si stabilisce in LaTeX, dove l'immagine si rimpicciolisce. Richiede Pillow.

```
python tools/prepare-cover-sprite.py <sorgente.png> <destinazione.png>
python tools/prepare-cover-sprite.py <sorgente.png> <destinazione.png> --soglia 12
```

## Che cosa manca

Il prossimo strumento naturale è il generatore della tabella dagli indici interni di generazione 1 ai numeri nazionali, che oggi non esiste e che va costruito con lo stesso metodo, cioè leggendolo dal disassemblato e verificandolo con sentinelle. La referenza tecnica lo elenca fra i punti aperti, ed è l'ultimo dato costante del progetto che sarebbe tentante trascrivere a mano.

## Cosa leggere dopo

[[20-architettura-codice]] colloca questi strumenti nella stratificazione del software, e [[21-collaudo]] racconta come il collaudo del secondo ha trovato un difetto reale.
## Il catalogo delle distribuzioni, e perché la provenienza sta in un file a parte

Lo strumento `tools/catalogo-eventi.py` produce `recreate-pokemon-distributions-events/CATALOGO-EVENTI.md`, che è il documento da leggere quando serve sapere non che cosa un esemplare sia ma da dove venga. Esiste perché il generatore scrive file i cui nomi dicono la specie e poco altro, mentre un esemplare da evento è un oggetto storico prima che un dato: è stato consegnato in un luogo, in una finestra che a volte durava tre ore e a volte tre anni, e in un modo che ne spiega la rarità.

La struttura del documento riflette una distinzione che vale enunciare perché è il motivo per cui esistono due file invece di uno. I fatti meccanici, cioè specie, livello, mosse, lingua, metodo di generazione, lucentezza e derivazione del sesso dell'allenatore, vengono dalla tabella del verificatore di conformità, che è codice eseguito, e si rigenerano a ogni corsa: se la tabella cambia, il documento cambia da sé. I fatti storici non stanno in nessuna fonte di primo livello, perché nessun disassemblato sa in quali negozi un dono venne distribuito, e sono quindi autorati in `provenienze-eventi.json` con il collegamento alla fonte e la data di lettura accanto a ciascuna voce.

```powershell
python tools/catalogo-eventi.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex
python tools/catalogo-eventi.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --check
```

```bash
python tools/catalogo-eventi.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex
python tools/catalogo-eventi.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --check
```

Il secondo modo non scrive nulla e riferisce se il documento in repository sia allineato alle fonti, cosicché una modifica alla tabella o alle provenienze che non sia stata rigenerata risulti visibile prima di un commit invece che dopo.

Due scelte del programma vanno difese perché sono il genere di cosa che si toglie per fare pulizia. La prima è che i gruppi senza provenienza documentata non vengono taciuti ma elencati con la dicitura esplicita, e il programma stampa quanti sono: un catalogo che nasconda le proprie lacune è peggio di uno incompleto, perché toglie a chi legge la possibilità di colmarle. La seconda è che le divergenze fra la fonte storica e la tabella si scrivono invece di essere risolte in silenzio, con la regola che sui fatti meccanici vale la tabella e sui fatti storici vale l'enciclopedia, che è la sola a occuparsene.

Il file delle provenienze porta anche l'unico campo meccanico che gli appartiene di diritto, ed è l'oggetto tenuto documentato dalla storia. Nel catalogo esistono due specie di oggetto tenuto con gradi di verità diversi: quello derivato, che l'evento del desiderio estrae dal generatore pseudocasuale e che è quindi una funzione del seme, e quello storico, come la Sfera Luminosa del Pikachu del decennale, che non discende da nessun calcolo. La tabella del verificatore non dichiara il secondo e non lo pretende, perché un oggetto tenuto si può togliere o scambiare e non è un vincolo di legittimità; resta un tratto dell'esemplare originale, e la distinzione fra un esemplare che passa i controlli e uno fedele all'originale passa esattamente per fatti di questo genere.
## La copertura della verifica esterna, e il registro dei giudizi

Lo strumento `tools/copertura-verifica.py` risponde a una domanda che il rapporto fra due numeri non sa affrontare: sapere che sette esemplari su centoventidue sono stati giudicati non dice dove stia il rischio residuo, perché gli esemplari non sono intercambiabili. Esso legge il registro dei giudizi in `recreate-pokemon-distributions-events/giudizi-esterni.json`, che è autorato perché ciascuna voce è il resoconto di una prova eseguita da una persona, e lo confronta con la tabella del verificatore per calcolare la copertura lungo ciascuna dimensione in cui gli esemplari differiscono.

```powershell
python tools/copertura-verifica.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex
```

```bash
python tools/copertura-verifica.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex
```

La distinzione che il programma applica va conosciuta perché cambia come si legge l'esito. Le dimensioni strutturali, cioè metodo di generazione, ramo della lucentezza, derivazione del sesso dell'allenatore e lingua, sono rami di codice: provarne uno lo prova per ogni esemplare che vi passi, quindi la loro copertura si può chiudere e va chiusa. Le dimensioni di dato, cioè specie e livello, sono righe di tabella: provarne una prova quella riga e nessun'altra, quindi la loro copertura resta parziale per costruzione e il rischio si riduce per un'altra via, cioè generando i dati da una fonte invece di trascriverli. Fra le due sta il gruppo di crescita, che è una formula scelta da un dato: le formule sono sei e provarle tutte è fattibile.

Per ciascun valore non ancora provato il programma nomina la voce che lo esercita, con il nome del file che il lotto scrive per essa, perché un elenco di valori dice dove sta il rischio e non dice che cosa fare.

Dal medesimo giorno lo strumento risponde anche alla domanda su quante prove servano, e la risponde in modo esatto invece di stimarla. Il modo `--minimo` formula la questione come problema di copertura di insiemi: l'universo sono le coppie fra dimensione e valore, ciascun esemplare copre esattamente una coppia per dimensione, e si cerca la sottofamiglia di cardinalità minima che copra tutto.

```powershell
python tools/copertura-verifica.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --minimo
```

```bash
python tools/copertura-verifica.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --minimo
```

Due cose vanno conosciute per leggerne l'uscita. La prima è che il massimo delle cardinalità delle dimensioni è un limite inferiore e non il minimo: su una dimensione con nove valori servono almeno nove esemplari perché ciascuno ne copre uno solo, ma che nove bastino richiederebbe che quei nove coprano simultaneamente anche tutti i valori delle altre dimensioni, cioè una condizione di ortogonalità che un catalogo di eventi storici non ha ragione di soddisfare. Al 2026-09-02 il limite inferiore vale nove e il minimo esatto quattordici. La seconda è che il numero utile non è il minimo assoluto ma il minimo residuo, cioè quanti esemplari restino dato ciò che è già stato provato, e non si ottiene sottraendo: i giudizi già eseguiti sono stati scelti per esercitare rami sospetti e non per minimizzare le prove, quindi non formano un sottoinsieme di una soluzione ottima. Il programma risolve quindi una seconda istanza sulle sole coppie residue, e ne stampa gli esemplari da aprire.

Il problema nella forma generale è NP-difficile, e qui si risolve in modo esatto perché è piccolo: le firme di copertura distinte fra i centoventidue esemplari sono trentaquattro, perché molti esemplari coprono le medesime coppie e uno per firma basta, e le coppie da coprire sono ventinove.

## Le due forme in cartelle separate, e la via di massa che ciò rende possibile

Dal 2026-09-02 il modo a lotto scrive la forma di scambio nella cartella indicata e la forma cifrata in una sottocartella. La ragione non è di ordine ma operativa, ed è ciò che rende praticabile la verifica di massa.

Il verificatore offre di caricare una cartella intera dentro le scatole di un salvataggio, e da lì si leggono in poche schermate quali posizioni portino il contrassegno di non conformità: centoventidue esemplari occupano cinque scatole, quindi cinque schermate sostituiscono centoventidue aperture. Quel caricamento però riconosce un file dalla sua dimensione, e le due forme hanno entrambe ottanta byte: tenendole insieme si otterrebbero duecentoquarantaquattro voci di cui la metà illeggibile, perché la forma cifrata letta come forma di scambio produce byte senza senso. Il caricamento di massa non scende nelle sottocartelle, quindi la separazione basta.
## Le schede tecniche degli esemplari

Lo strumento `tools/schede-esemplari.py` produce `recreate-pokemon-distributions-events/SCHEDE-ESEMPLARI.md`, che per ciascuna voce producibile porta ogni campo derivato con la propria provenienza, e accanto al titolo lo stato del suo giudizio esterno.

```powershell
python tools/schede-esemplari.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex
python tools/schede-esemplari.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --check
```

```bash
python tools/schede-esemplari.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex
python tools/schede-esemplari.py --ace _notes/fonti/cloni/ace-builder --pkhex _notes/fonti/cloni/pkhex --check
```

La ragione per cui il documento esiste è che un giudizio di conformità riguarda una configurazione precisa di byte e non una categoria: registrare soltanto che un esemplare è conforme perde l'informazione su che cosa esattamente sia stato dichiarato tale, e senza quella non si può né riprodurre il caso né riconoscere che una modifica successiva lo ha cambiato.

Una scelta del programma va conosciuta perché è controintuitiva: esso non legge i file prodotti ma li ricalcola dalle sorgenti con il medesimo codice che li scrive. Un documento che leggesse i file descriverebbe il disco di una macchina, che non è versionato; questo descrive ciò che il progetto produce e resta vero in un clone dove i file non esistono ancora. L'effetto collaterale è una verifica del determinismo: se due corse dessero schede diverse, la scelta del seme non sarebbe riproducibile e il difetto si vedrebbe come una modifica del documento che nessuno ha fatto.

## Il convertitore dei salvataggi di Virtual Console, ereditato da uno strumento interattivo

`tools/converti-salvataggio-vc.py` porta nel progetto la logica del convertitore web dell'iniettore Crystal Clear, che il residuo del corpus citava come applicazione interattiva e che lo smistamento del 2026-10-05 in [[strumenti-esterni]] ha giudicato l'unico da ereditare. Converte un salvataggio di Game Boy o Game Boy Color fra il formato grezzo di 0x8000 byte e il `sav.dat` della Virtual Console del 3DS di 0x8010 byte, accodando o togliendo 16 byte finali, come fa la pagina; non ricalcola somme di controllo, rifiuta un file della dimensione sbagliata invece di troncarlo, non scrive mai sul file di partenza e rilegge ciò che ha scritto. Il significato di quei 16 byte non è verificato dal progetto: PKHeX li tratta come coda di orologio e la scarta alla lettura (`SaveHandlerFooterRTC.cs`), e prima di portare su una console un file prodotto qui vale `rules/hardware-and-perimeter.md`. Le prove interne si lanciano con `python tools/converti-salvataggio-vc.py --autotest`.

## censimento-fonti-codice.py, raccogli-fonti-codice.py e schede-fonti-codice.py, le fonti con codice

Tre strumenti per ADR-100, che chiede di potenziare il codice del progetto su tutte le fonti tecniche e con codice, e per la richiesta del proprietario del 2026-10-07 che quelle fonti compaiano tutte con una descrizione tecnica. `censimento-fonti-codice.py` trova nelle righe di tabella di `SOURCES.md` i repository di github.com, gitlab.com, codeberg.org, bitbucket.org e dei gist, e scrive `docs/censimento-fonti-codice.md`: per ciascuno le righe del registro, i track, l'esito di lettura scritto nella riga, se il codice del progetto lo usa e dove il progetto lo nomina, più linguaggio, licenza, ultimo aggiornamento e stato quando la raccolta c'è. `raccogli-fonti-codice.py` interroga l'API di GitHub con la CLI `gh` autenticata e salva metadati e README in `_notes/fonti/raccolte/fonti-codice/`, fuori da Git; è riprendibile e registra in `esiti.json` i repository che non rispondono. `schede-fonti-codice.py` unisce le schede tecniche, scritte leggendo README e metadati, e scrive `docs/fonti-codice-schede.md`, raggruppato per track; rifiuta di scrivere se una scheda manca o se ne esiste una per un repository che il censimento non conosce.

Misure del 2026-10-07: 110 repository distinti, 98 nominati dal progetto, 43 usati dal codice, 67 no; raccolti 107, con 100 README. Non hanno risposto `adanscotney/gameboy-spoof`, rimosso o rinominato su GitHub ma conservato nel clone locale, `pret/pokeemerald.wiki`, che è il wiki di un repository e non un repository, e `wiki/FlagBrew`, che non è un repository ma un indirizzo di wiki letto come tale dal censimento. Il censimento esclude dal conto dell'uso se stesso e `docs/potenziamento-dalle-fonti.md`, che nominano tutti i repository per definizione.

```powershell
cd "E:/retrogame-mod-pok-dev"
python tools/raccogli-fonti-codice.py
python tools/censimento-fonti-codice.py
python tools/schede-fonti-codice.py
```

## conta-letti.py, le righe del registro senza traccia di lettura

Conta le righe di `SOURCES.md` che portano un indirizzo e nessuna traccia di lettura. Una riga è chiusa se il suo testo dichiara un esito (letto, trascritto, scaricato, clonato o clone superficiale, verificato, irrecuperabile, saltato, scartato, fuori perimetro e simili) oppure se il suo indirizzo ha un esito finale nel residuo del corpus o è stato scaricato dalla corsa del lettore. Il perimetro sono le sole righe di tabella di `SOURCES.md` con un indirizzo; i collegamenti scritti negli altri documenti sono il perimetro di `verifica-link-progetto.py`. Nato come script di sessione il 2026-10-05, quando il proprietario chiese se tutte le fonti fossero lette, e tracciato il 2026-10-07 con la mappa di riorganizzazione. La prima corsa dello strumento tracciato ha dato 1639 righe con un indirizzo e una aperta che non lo era, la riga del clone del wiki di pokeemerald, scritta come «clone superficiale» mentre il vocabolario conosceva solo «clonato»; aggiunta la forma, la conta è a zero.

```powershell
cd "E:/retrogame-mod-pok-dev"
python tools/conta-letti.py
```

## verifica-link-progetto.py, i collegamenti che il progetto cita e il registro non conosce

`tools/verifica-link-progetto.py` risponde alla domanda che il registro delle fonti da solo non sa porsi: quali indirizzi scritti nei documenti del progetto non stanno in nessun elenco. Nasce il 2026-10-06, quando il proprietario ha scoperto che la dichiarazione «tutte le fonti lette» copriva `SOURCES.md`, il residuo del corpus e le consegne, ma non i collegamenti incollati negli handoff, nelle note, negli studi e nelle decisioni, e che i collegamenti brevi di Reddit nella forma `/r/<sub>/s/<codice>` non erano mai stati risolti. Percorre i file tracciati con le estensioni di testo e di codice e il materiale scritto sotto `_notes/`, esclusi i testi di terzi scaricati sotto `_notes/fonti/` salvo le consegne del proprietario, i lotti, i salvataggi, i cloni, i modelli del template e le guide copiate intere; il 2026-10-06 erano 589 file, 530 tracciati e 59 sotto `_notes/`. Confronta ogni indirizzo, ridotto a una chiave che fa coincidere le forme dello stesso contenuto, con il registro, con il censimento della collezione, con gli esiti e i dimenticati del residuo del corpus e con l'elenco `_notes/fonti/link-non-fonti.json` degli indirizzi che non sono fonti.

Dal 2026-10-06 lo strumento è la copia identica del pacchetto `verifica-link` del template (`.claude/templates/verifica-link/` nel repository del template, commit `ffcbdb3`): il perimetro non sta più nel codice ma in `tools/verifica-link-progetto.json`, lo strumento esclude il proprio sorgente, stampa a ogni corsa la riga del perimetro (590 file, 531 tracciati e 59 sotto `_notes/`, 3609 indirizzi noti da 5 registri, alla prima corsa della copia) e ha 37 prove interne. In `tools/chiudi-sessione.ps1` il controllo gira solo se la configurazione esiste, come nel modello.

```
python tools/verifica-link-progetto.py --check --senza-rete
python tools/verifica-link-progetto.py --json <file>
python tools/verifica-link-progetto.py --prova
```

La prima stesura riportava 1268 indirizzi non classificati, e il numero era quasi tutto rumore. 1124 erano le immagini di un manifesto scaricato, `_notes/qr-pokedex/album.json`, che enumera gli album di una fonte già registrata. Gli altri erano in gran parte gli esempi che le prove interne degli strumenti scrivono nel proprio sorgente, cioè domini fittizi come `esempio.it` o `a.b`, modelli di formato come `web.archive.org/web/%sid_/%s`, video con un identificativo troppo corto come `youtu.be/xyz`, e un segnaposto di collegamento breve, `CODICE1`, che lo strumento aveva perfino provato a risolvere in rete. Le correzioni sono di principio e non di elenco: un `%` che non introduce una codifica valida, una graffa o un parametro finale vuoto fanno di un indirizzo un modello; un nome riservato dalla RFC 2606 non indica alcuna pagina; un video di YouTube ha un identificativo di undici caratteri e un collegamento breve di Reddit un codice di dieci, misurato sulle diciassette risoluzioni in cache; un collegamento OneDrive aperto nel browser porta nel parametro `redeem` il collegamento `1drv.ms` da cui è nato, e la chiave è quella. Quel che resta di fittizio sta in `link-non-fonti.json` con una restrizione che lo rende innocuo: una voce può dichiarare `solo_in`, i file in cui vale, così che `esempio.it` sia escluso dentro `tools/fetch-reddit.py` e torni non classificato se qualcuno lo scrive in un documento.

Tolto il rumore, i non classificati erano 56, tutti veri: 54 fonti mai registrate e 2 registrate in un'altra forma. Sono lette e registrate nella sezione di `SOURCES.md` del 2026-10-06, con le lacune trovate confrontandole con ciò che il progetto ne afferma. Da allora `--check` esce a zero ed è fra i controlli di `tools/chiudi-sessione.ps1`, con `--senza-rete` perché un controllo prima del commit non deve dipendere dalla rete: un collegamento breve nuovo lo fa fallire finché qualcuno non lancia lo strumento senza quell'opzione, che lo risolve e lo tiene in `_notes/fonti/link-brevi.json`. Le prove interne sono venticinque, e quelle sulla normalizzazione falliscono sulla versione del commit `4cf8b06`.

## controlla-eventi-nuovi.py, il controllo delle fonti di eventi a ogni apertura

Nasce il 2026-11-03 su richiesta del proprietario, che vuole un controllo delle fonti di eventi nuovi a ogni riapertura del progetto, perché la collezione continua anche dopo la fine di Bank. Lo stesso giorno ha chiesto che le fonti sorvegliate siano tutte quelle necessarie alla completezza.

Le fonti sono cinque, perché un evento passa per tre stati. Annunciato: i titoli delle notizie di Serebii, filtrati sui giochi che portano esemplari collezionabili, e la pagina dei doni di HOME di Serebii. Registrato: le 103 liste di distribuzioni di Bulbapedia collegate dalla pagina indice, compresa quella di HOME, confrontate per numero di revisione attraverso l'API MediaWiki. Conservato: i file sotto `Released/` dell'archivio `projectpokemon/EventsGallery`, e la libreria `kwsch/PKHeX` confrontata con l'ultima release. La pagina degli eventi in corso di Serebii è stata scartata perché ferma al 2024.

Lo stato censito sta in `pokedex-home-completo/data/controllo-eventi.json`, tracciato perché su una macchina nuova il controllo deve sapere fino a dove si è censito. Si aggiorna solo con `--segna`, a censimento fatto, e rifiuta di farlo se una fonte non risponde. Finché non lo si fa, ogni apertura ripete il promemoria. Una fonte che non risponde dice «non verificabile», e l'uscita resta zero. Gira come hook `SessionStart` di `.claude/settings.json`, con `--breve` e un tempo massimo di 30 secondi; una corsa misurata il 2026-11-03 ha impiegato 5 secondi. `--autotest` passa 8 casi senza rete.

La prima corsa, il 2026-11-03, ha trovato due cose. Nell'archivio, il commit `6c59354` con due doni di soli strumenti di Leggende Z-A. In PKHeX, il clone 52 commit dietro la release 26.10.18; lo stesso giorno il clone è stato aggiornato, e i giudizi delle copie sono rimasti identici. Lo stato di partenza di Bulbapedia e di Serebii è stato registrato lo stesso giorno.

```powershell
cd "E:/retrogame-mod-pok-dev"
python tools/controlla-eventi-nuovi.py
python tools/controlla-eventi-nuovi.py --segna
```

## sfide-bank.py, le sfide di HOME che dipendono da Bank contro le copie

Nasce il 2026-11-03, quando il proprietario ha deciso di completare tutte le sfide di HOME (ADR-107) e ha chiesto di controllare subito quelle che dipendono da Bank. Ogni sfida è scritta come regola: specie per numero nazionale, giochi d'origine ammessi, cromatico se richiesto, forma se la sfida ne nomina una, oppure un numero minimo di specie distinte. Lo strumento cerca negli esiti di `tools/pkhex-elenco-copie` un esemplare che la soddisfi, e distingue le copie per HOME dai gruppi a parte. L'elenco viene da quattro fonti, tutte in `SOURCES.md`: il post di r/PokemonHome `1voa411`, la pagina delle sfide di Serebii e due fogli comunitari. La prima corsa ha dato 46 sfide, 22 coperte e 24 da generare. Con `--scrivi` rigenera `pokedex-home-completo/SFIDE-BANK.md`. Dallo stesso giorno `pkhex-elenco-copie` scrive anche le mosse e l'abilità di ogni esemplare, in inglese, nei campi `mosse_en` e `abilita_en`, che servono al controllo delle mosse e delle abilità registrabili solo da Bank.

```powershell
cd "E:/retrogame-mod-pok-dev"
python tools/sfide-bank.py --scrivi
```

`tools/pkhex-mosse-evento`, dal 2026-11-09, divide gli esemplari dell'epoca delle cartucce Game Boy fra chi porta una mossa che la Console Virtuale non ammette e chi no: li giudica come `pkhex-giudica` con `=VC`, annota le mosse non valide, prova la versione senza di esse e la scrive accanto, senza toccare l'originale. È nato per la decisione finale sui 121 di FINALE. Lo stesso giorno `tools/pkhex-produci-elenco --comunita` ha ricevuto `metodo: pid`, per un PID calcolato fuori dallo strumento, come il Metodo 4 del Rayquaza di Pokémon Box, che la libreria ammette solo per gli statici di Rubino e Zaffiro.
