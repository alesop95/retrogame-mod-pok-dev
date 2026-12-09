---
generated-from-commit: 26909c4
generated-from-branch: main
generated-date: 2026-08-24
covers-paths:
  - 3ds-related/
  - gba-save-extraction-smeraldo/
  - pokemon-gen12-gen3-bridge-original-hardware/
  - gba-switch-pokemon-trading/
  - poke-automation-study/
  - recreate-pokemon-distributions-events/
  - poke-ace/
  - generation-from-switch/
  - cart-battery-restoration/
  - pokedex-home-completo/
  - switch-modding/
last-verified-commit: 82afbe1
---

# Direzione

Gli undici sottoprogetti (dieci più `switch-modding/` del 2026-11-17) sono task paralleli e non fasi di una sequenza, quindi questa scheda non è un ordine di esecuzione ma una mappa di cosa sblocca cosa. Il progetto è pensato per accoglierne altri: aggiungerne uno significa creare la cartella, istanziare una scheda da `templates/context/sub-subproject.md`, aggiungere una riga in tre posti, cioè la tabella di verifica e il punto di ripresa in `memory/index.md` e la tabella dei track in `current-work.md`, e come quarto passo estendere il `covers-paths` delle schede trasversali che parlano di quel track. Quest'ultimo passo è quello che si dimentica, e dimenticarlo non produce un errore visibile: produce un punto cieco, perché `sync-context` non segnalerà mai un drift su un'area che nessuna scheda dichiara di coprire.

## L'obiettivo che sta sopra i track

Fino al 2026-08-28 questa scheda descriveva track paralleli senza un fine comune, e la descrizione era corretta. Dal 2026-08-31 non lo è più, e la novità va scritta qui perché cambia il modo di leggere tutto il resto: il progetto ha un obiettivo dichiarato dall'utente che sta sopra i singoli track, cioè avere in Pokemon Home la collezione più completa possibile, comprese le forme regionali, gli esemplari di evento e le forme speciali, e tenerla come lavoro di una vita.

Quattro degli undici track sono vie diverse verso quell'obiettivo, e conviene tenerle distinte perché confonderle porta a scegliere lo strumento sbagliato per il problema che si ha. Il modding del 3DS fornisce gli anelli intermedi della catena di trasferimento, cioè le cartucce di quarta e quinta generazione. La ricreazione delle distribuzioni prende un evento passato e fa rifare al gioco ciò che il gioco faceva allora, su hardware proprio. L'esecuzione di codice arbitrario scrive i byte dell'esemplare dentro un salvataggio proprio. E la generazione dai giochi su console moderna riceve un esemplare da terzi attraverso lo scambio.

Le quattro vie differiscono per provenienza del dato, e la provenienza è ciò che decide se l'esito serva all'obiettivo, perché l'obiettivo dichiarato è una collezione legittima e non soltanto numerosa. La prima via produce esemplari autentici. La seconda produce esemplari coerenti per costruzione, perché il metodo di generazione è quello originale. La terza produce esemplari coerenti rispetto ai controlli che il costruttore conosceva. La quarta riceve esemplari di cui non si conosce la costruzione.

Il track nato il 2026-09-01 non è una quinta via e non va messo in fila con le altre quattro, perché non porta un esemplare in Home: impedisce che un esemplare scompaia prima che qualcuno lo porti. La sua materia è il supporto fisico, cioè una memoria volatile tenuta viva da una pila saldata, e la sua scadenza è l'unica del progetto che nessuno annuncia. Ne segue la sola regola di priorità che questa scheda contiene: quel track precede gli altri, non perché sia più importante ma perché è il solo la cui finestra si chiude da sé e senza preavviso, e perché ciò che perde non è recuperabile in alcun modo mentre tutto il resto è rimandabile.

Gli altri track restanti servono l'obiettivo indirettamente e non vanno confusi con le vie: il ponte fra generazioni fornisce la conoscenza dei formati e il codice che li manipola, lo scambio con la console moderna fornisce un canale, e la correzione dell'inventario di Smeraldo è un problema a sé che condivide gli strumenti.

## La scadenza, corretta il 2026-08-31

La scheda ha dichiarato per tre giorni che la chiusura di Pokemon Bank del 26 febbraio 2027 fosse la scadenza oltre la quale nessun esemplare anteriore all'ottava generazione può raggiungere Home. L'affermazione era corretta quando è stata scritta e non lo è più, e la correzione poggia su un annuncio ufficiale del 13 agosto 2026: le versioni per console moderna di Rosso Fuoco e Verde Foglia si collegheranno a Pokemon Home a ottobre 2026, quindi per la terza generazione si apre una seconda porta che non dipende da Bank.

Ne discendono tre conseguenze di pianificazione, e la terza è la più importante. La prima è che la scadenza resta assoluta per la prima, la seconda, la quarta e la quinta generazione, la cui catena passa necessariamente da Bank. La seconda è che i due passaggi interni, dalla terza alla quarta e dalla quarta alla quinta generazione, sono funzioni locali dei giochi e sopravvivono alla chiusura, quindi la corsa contro il tempo riguarda il solo tratto finale. La terza è che la porta nuova non va data per buona: non si sa quali controlli il servizio applicherà a un esemplare che entri da là, e la prudenza è provarla su materiale sacrificabile quando esisterà, non pianificare come se funzionasse.

## Cosa sblocca cosa

Il sottoprogetto 3DS è l'unico che può procedere senza dipendere da nulla: le cinque cartucce DS rimanenti si dumpano quando c'è tempo. La scadenza esterna che lo tocca, cioè la chiusura di Pokemon Bank il 26 febbraio 2027, ha però cambiato peso il 2026-08-28 e questa scheda va letta con la modifica: finché la strada verso Pokemon Home era dichiarata chiusa quella data non imponeva urgenza, mentre il sesto track ne fa il proprio vincolo, quindi la scadenza è tornata a contare e le cinque cartucce DS rimanenti non sono più soltanto conservazione. Quattro di esse, cioè Diamante, Perla, Platino e SoulSilver, sono di quarta generazione e Nera 2 è di quinta: sono esattamente gli anelli intermedi della catena di trasferimento.

Il sottoprogetto Smeraldo non è più bloccato da nulla di fisico: il lettore è arrivato, i driver sono risolti, e due giri completi di correzione sono stati scritti sulla cartuccia vera il 2026-09-17 e verificati con read-back a hash identico. Resta solo il controllo visivo in gioco del secondo giro e, dopo, il censimento di legalità del resto del box e la produzione della squadra del Parco Lotta: lavoro residuo dello stesso track, non un blocco.

Il ponte fra generazioni non è bloccato come lo era alla stesura di questa scheda, e la differenza conta. La decisione di ADR-008 resta aperta e resta a valle di un inventario hardware, ma gli strati di formato e di conversione sono identici in tutte e quattro le opzioni, quindi si costruiscono prima della decisione, ed è ciò che sta avvenendo: il lato Game Boy è scritto e collaudato. È il track a più alto valore e a più alto costo, e la scelta fra le quattro opzioni cambia radicalmente soltanto l'ultimo tratto, cioè come i byte arrivano da una console all'altra.

Lo scambio fra PC e Switch ha ora un obiettivo scritto, ed è un track autonomo: non è la via verso Pokemon Home che si era ipotizzata quando la cartella era vuota, ma un lavoro di rete e reverse engineering sul protocollo LDN. Il fatto materiale su cui era bloccato ha ora una risposta e non è quella che si aspettava: questa macchina non ha alcuna interfaccia Wi-Fi, quindi l'adattatore non va accertato ma procurato, e la scelta è registrata fra le pendenze. Resta una tensione di piattaforma, perché richiede Linux mentre lo Smeraldo richiede Windows.

Lo studio dell'automazione su Switch è il quinto track e non è bloccato da nulla di materiale, perché oggi è lettura: è bloccato da una decisione di scopo, cioè se resti studio, se diventi il riuso della parte su microcontrollore in comune con l'opzione D del ponte, o se sia automazione vera come obiettivo indipendente. Non sblocca nessuno degli altri quattro e nessuno lo blocca, ma tocca due volte il resto del progetto: condivide il microcontrollore con l'opzione D del ponte e condivide un titolo con il track LDN, perché fra i giochi automatizzati compaiono Rosso Fuoco e Verde Foglia nella versione Switch. La visione artificiale che quel progetto usa è invece una capacità che nessun altro track ha.

La ricreazione delle distribuzioni di eventi è il sesto track, nato il 2026-08-28, ed è il primo che porta con sé una scadenza invece di dipendere da un acquisto o da una decisione interna. Non sblocca gli altri e non è bloccato da loro sul lavoro di ricerca, ma dipende da tre cose che stanno altrove: dal lettore di cartucce del track Smeraldo, perché tre delle quattro vie di iniezione passano dal backup e dal ripristino del salvataggio; dalle cartucce DS del track 3DS, che sono gli anelli intermedi della catena verso Home; e da `pokebridge`, che sa già costruire e verificare una struttura di generazione 3. Ciò che lo blocca davvero non è materiale ma normativo, e sono le due decisioni di perimetro registrate in `pending.md`: l'ultimo tratto della catena passa da due titoli su cui l'assistenza era esclusa (limite tolto il 2026-11-17, ADR-132), e la via più economica di iniezione richiede materiale di terze parti che la regola sull'hardware esclude. Fino a quelle decisioni il track lavora su ricerca, verifica di legittimità e preparazione, che è comunque il lavoro maggiore.

I due track nati il 2026-08-31 non sono bloccati da nulla di materiale e sono bloccati dalla medesima cosa, che non è tecnica: una decisione dell'utente sull'esposizione dell'account che custodisce la collezione. Vanno decisi insieme perché espongono il medesimo account e perché la politica ufficiale che li riguarda è la stessa. Fino a quella decisione producono conoscenza e non risultati, e per l'esecuzione di codice esiste un passo che non la richiede, cioè il confronto fra ciò che il costruttore di esemplari produce e ciò che il track degli eventi ricostruisce dal metodo di generazione: è fattibile senza hardware, senza toccare alcun account, e falsificherebbe o confermerebbe entrambe le vie in un colpo.

Vale registrare una convergenza che cambia le opzioni di due track. Il costruttore di esemplari del track dell'esecuzione di codice genera anche le vecchie distribuzioni di evento, cioè lo stesso risultato che il track delle distribuzioni persegue ricreando la ROM originale. Le due vie producono lo stesso esemplare per strade opposte, e quale convenga dipende interamente dalla risposta alla domanda sulla legittimità: se Home accetta soltanto ciò che ha una storia, la via lenta è la sola; se guarda i dati, la via rapida basta.

## Aggiornamento del 2026-09-09, e le tre affermazioni che erano diventate false

Questa scheda è stata riletta per intero il 2026-09-09, dopo essere rimasta ferma al 2026-08-31 mentre i suoi percorsi coperti accumulavano centoquattro file cambiati. Tre delle sue affermazioni erano diventate false e una sua sezione taceva il track più grosso: le correzioni stanno qui invece di essere applicate sopra, perché il modo in cui una scheda invecchia è esso stesso un dato e cancellarlo nasconderebbe la lezione.

La prima affermazione falsa era che il sottoprogetto Smeraldo fosse bloccato dall'arrivo del lettore. Il lettore GBxCart RW v1.4 Pro è arrivato il 2026-09-09, resta il solo cancello dei driver, e la sequenza della prima sessione è in `gba-save-extraction-smeraldo/RUNBOOK-PRIMA-SESSIONE.md`, ordinata per rischio e non per interesse. Con esso cadono tre dipendenze che questa scheda dichiarava, cioè le vie di iniezione che passano dal backup e dal ripristino del salvataggio, la prova del ponte da un capo all'altro su dati reali, e il collaudo del protocollo del cavo, che richiedeva una ROM dumpata da una cartuccia propria.

La seconda era la tensione di piattaforma fra il track LDN e quello di Smeraldo, cioè che il primo richiedesse Linux e il secondo Windows. Non esiste più per ADR-015, perché il demone `ldnd` porta lo stack wireless di Linux su Windows senza macchina virtuale, e la sezione della toolchain in `STACK.md` lo dichiara già; questa scheda continuava a nominarla. Con essa cade anche l'affermazione che l'adattatore vada procurato: l'utente ne possiede uno e il primo passo è una misura, cioè leggerne l'identificatore USB, non un acquisto.

La terza era che il ponte fra generazioni avesse davanti lo strato del salvataggio. Quello strato esiste dal 2026-09-09 in `pokebridge/save3.py`, la suite è a duecentosei prove, e il caricatore `tools/carica-lotto-gen3.py` porta un lotto nelle scatole di un salvataggio reale: ciò che resta davanti è il confronto del salvataggio sintetico con il contenitore che il verificatore genera.

## Il track che questa scheda non nominava

La sezione su cosa sblocca cosa è stata scritta quando i track erano otto e non è mai stata estesa al decimo, cioè il completamento del Pokedex nel deposito, aperto il 2026-09-02. È il track a cui l'obiettivo che sta sopra gli altri appartiene, ed è il fuoco corrente: tacerlo qui significava che la mappa delle dipendenze descriveva tutto tranne il punto in cui le dipendenze convergono.

La sua posizione nella mappa è questa. Non sblocca nessun altro track e nessuno lo blocca del tutto, ma consuma l'esito di quattro. Dal track delle distribuzioni prende i lotti prodotti, che sono cinque e coprono dalla prima alla quinta generazione. Dal ponte prende il codice che scrive quei lotti dentro un salvataggio reale, che prima del 2026-09-09 non esisteva. Dal track 3DS prende gli anelli intermedi della catena, cioè le cartucce di quarta e quinta generazione da dumpare. E dal track di Smeraldo prende il lettore, che è lo strumento con cui un salvataggio esce da una cartuccia e vi rientra.

Ciò che lo blocca non è materiale ed è di due specie. La prima è la lettura, perché l'utente ha chiesto di leggere tutto il corpus prima di produrre altro, e il corpus è a circa un terzo. La seconda sono due decisioni che restano sue, cioè l'ambito delle sfide del deposito e la scelta del profilo di collezione fra i quindici che lo strumento della comunità distingue; le altre sono state prese fra ADR-049 e ADR-054, e con esse il criterio di produzione, l'ordinamento della coda per scadenza e il perimetro allargato agli incontri ordinari.

La regola di priorità che questa scheda contiene resta una sola e non cambia: il track della conservazione del supporto precede gli altri, perché è il solo la cui finestra si chiude da sé e senza preavviso. Va però letta con la diagnosi del 2026-09-01, che l'ha in parte svuotata: su Rosso e Argento i salvataggi non esistono più, quindi su quelle due cartucce non c'è nulla da perdere e la sostituzione della pila si fa quando conviene. La precedenza vale sulle eventuali altre cartucce di prima e seconda generazione non ancora provate, che sono le sole con una finestra ancora aperta.

## Aggiornamento del 2026-09-15, e la prova da un capo all'altro che non era più bloccata

Questa sezione registrava dal 2026-09-09 che il lettore di cartucce arrivato "blocca la prova da un capo all'altro su dati reali". Il 2026-09-15 quel blocco è stato rimosso per intero, non solo annunciato: il GBxCart RW v1.4 Pro è collegato, i driver CH340/CH341 sono risolti (da Windows Update, non dal download manuale previsto), FlashGBX 5.1 è installato e riconosce il dispositivo, e la catena è stata provata su una cartuccia di Pokemon Rubino italiana posseduta dall'utente, usata come cavia a basso rischio prima di toccare Smeraldo. Il salvataggio è stato letto due volte in modo indipendente e le due copie coincidono byte per byte sull'hash SHA-256: la catena hardware-driver-software-verifica funziona da un capo all'altro, su dati reali, per la prima volta nel progetto.

Ne segue una possibilità che la sezione "Cosa sblocca cosa" aveva solo previsto in astratto: usare questa stessa cartuccia, che non ha nulla da perdere perché la partita è appena iniziata, per una prova di scrittura reale del sottoprogetto delle distribuzioni, cioè iniettare uno degli esemplari da evento che `pokebridge` sa già generare e verificare se il gioco e un verificatore esterno lo accettino. È esattamente la prova che roadmap.md auspicava senza poterla ancora fare, e completarla darebbe al track delle distribuzioni la sua prima conferma su hardware reale invece che sul solo salvataggio sintetico. Non è stata ancora eseguita: la scrittura su cartuccia, anche su un esemplare di scarso valore, è un'operazione diversa dalla sola lettura appena completata e merita un proprio allestimento, con la scelta dello strumento di iniezione (`Gen3-WCTool` di Project Pokemon, già in `pending.md`, oppure una via propria via `pokebridge`) e i medesimi presidi di backup e read-back già rispettati oggi.

## Aggiornamento del 2026-09-29, e le affermazioni che erano diventate false

Come le due correzioni precedenti, anche questa si scrive qui invece di riscrivere sopra, perché il modo in cui la scheda invecchia è esso stesso un dato. La scheda era ferma al 2026-09-15 e le sue aree coperte hanno accumulato novanta file cambiati.

La prima affermazione falsa è che al track di Smeraldo resti il controllo visivo del secondo giro, il censimento di legalità e la squadra del Parco Lotta. Sono fatti tutti e tre, e il track è andato molto oltre: dal 2026-09-23 la cartuccia porta la collezione completa di terza generazione, giudicata 423 legale su 423 da PKHeX e riletta identica, e dal 2026-09-28 il Rubino porta il complemento di 376 esemplari (ADR-076-080, ADR-088). La collezione di terza generazione è chiusa e non si riapre per ragioni di metodo (ADR-082).

La seconda è che la prova di scrittura reale sul Rubino non sia stata eseguita. È stata fatta il 2026-09-15 con un carico di prova, e il 2026-09-28 quel carico, che risultò fatto di 205 copie di esemplari di Smeraldo, ha lasciato il posto al complemento.

La terza, nella sezione sull'infrastruttura qui sotto, è che il lettore di cartucce blocchi la prova da un capo all'altro: non la blocca più dal 2026-09-15, come dice già la sezione precedente, e la frase era rimasta.

La quarta riguarda il track del Pokedex, che la scheda dava bloccato dalla lettura del corpus a circa un terzo. La lettura è chiusa dal 2026-09-16, e la produzione ha cambiato strumento: dal 2026-09-23 la libreria del verificatore PKHeX.Core genera e giudica gli esemplari (ADR-081), e i lotti su disco sono 2010 conformi su 2010. Ciò che resta sotto la scadenza di Bank sono le 40 voci da periferiche della coda del primo tempo, cioè 29 dal Pokewalker, 8 dal Ranch e 3 dal Dream Radar.

La quinta riguarda il server MCP code-context, che la sezione sull'infrastruttura dà da riproporre: è stato riproposto al gate dei pacchetti del 2026-09-29 e rifiutato (ADR-091). Resta invece aperta la condizione del `CLAUDE.md` annidato nella cartella del ponte, che non esiste ancora.

Si aggiungono due fatti che cambiano la mappa. Il primo è un difetto nuovo da sanare, trasversale ai due track che scrivono su cartuccia: gli esemplari scritti direttamente nel deposito non risultano catturati nel Pokédex del gioco, e il proprietario ha deciso che ogni cartuccia registri le specie che contiene (ADR-089). Tocca i soli contrassegni del Pokédex e non gli esemplari, quindi non riapre la collezione, e va studiato sul sorgente prima della scrittura dedicata. Il secondo riguarda la porta di ottobre 2026 per la terza generazione: un video del 2026-09-24 mostra uno scambio fra Rosso Fuoco su GBA reale e su Switch 2 attraverso GB-Link e una scheda ESP32, che richiede le `prod.keys`. La via va chiusa sul piano del perimetro prima di usarla, verificando che le chiavi non partano verso un server, ed è in `pending.md` e in `sub-gba-switch-trading.md`.

## Conseguenze sull'infrastruttura

Sul ponte fra generazioni esiste ora un ordine di lavoro che non dipende dall'hardware, dettagliato in `docs/30-opzioni-implementative.md`: conformità con `PKHeX` su salvataggi sintetici, tabella degli indici di specie generata dal disassemblato, strutture di generazione 3, tabelle di dati per la conversione, strato di conversione con il risolutore di vincoli, e vettori di prova esternalizzati. Il lettore di cartucce blocca la prova da un capo all'altro su dati reali, e blocca anche il collaudo del protocollo del cavo su emulatore, perché quello richiede una ROM e la ROM richiede di dumpare una cartuccia propria.

Due decisioni erano rimandate a quando il ponte avesse prodotto codice, e quella condizione si è verificata il 2026-08-25, quindi vanno riaperte invece di restare al futuro. Il server MCP code-context andava riproposto al primo modulo scaffoldato: i moduli sono cinque più sei file di prove, quindi ora c'è del codice da cui estrarre e la proposta va rifatta, ferma restando la facoltà di rimandarla ancora. Un `CLAUDE.md` annidato nella cartella del ponte andava scritto quando ci fossero stati comandi di build, lint e test da dichiarare: il comando di test esiste, cioè `python tests/run_tests.py`, e conterrà solo quel genere di cosa, mai stato, che resta nella scheda. Entrambe le condizioni sono ora registrate in `pending.md`, perché una condizione verificata scritta solo qui è una condizione che nessuno ricorda.

L'architettura a schede verticali regge comodamente fino a una dozzina di sottoprogetti. Oltre, la tabella di `memory/index.md` smette di leggersi a occhio e diventa sensata una skill di roll-up dello stato, che oggi sarebbe prematura.

## Aggiornamento del 2026-12-07, e le affermazioni diventate false

Come le correzioni precedenti, questa si scrive qui invece di riscrivere sopra. La scheda era ferma al 2026-09-29, e di quanto dice sopra è superato quanto segue.

La scadenza di Bank non è più il vincolo da cui il track del Pokedex è lontano: è il vincolo che ne ordina il lavoro. Pokemon Bank chiude il 2027-02-26 e il progetto ha dichiarato di chiudere i lotti prima, non a giri successivi (ADR-155). Lo stato al 2026-12-07 è che il giro 19 è in HOME (HOME a 8649), il giro 20 è pronto dopo il controllo definitivo (625 Pokémon conformi con PKHeX 26.12.02, copia `ultraluna-giro-20-v6`, un giro solo con 25 box che portano il nome del gioco d'origine, ADR-163) e la simulazione di HOME dopo il giro non lascia mancanze in nessuna misura di `pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK.md`, salvo ciò che HOME non può rappresentare (quattro voci del Safari di HeartGold e SoulSilver e un Unown di quarta generazione). Il giro 20 sblocca la chiusura della catena: prima del suo passaggio il proprietario libera le 996 voci, perché HOME ha un tetto di posti. Restano al proprietario i tre salvataggi con J: (Verde Foglia al 100%, Smeraldo e Rubino con lo scambio della Grotta Mutevole, ADR-149, ADR-150, ADR-151, non ancora scritti), le sfide di scambio nel GTS (ADR-158: 37 su 50, 8 coppie chiuse, 11 rimaste più Cranidos e Shieldon) e le catture da Pokémon GO. La decisione sulla misura per singola cartuccia, 2488 esemplari contro i 9000 posti di HOME, è aperta (ADR-163). La ridatazione dei 1964 è rimandata (ADR-156).

La seconda affermazione superata è che le cinque cartucce DS rimanenti siano da dumpare perché sono gli anelli intermedi della catena. Il proprietario ha deciso il 2026-11-30 che le cartucce DS oltre a Diamante non contengono niente e si ignorano; di Diamante è estratto il salvataggio con Checkpoint (ADR-129, ADR-130, ADR-131). Il track 3DS non ha più azioni aperte.

La terza è la dipendenza dal limite di assistenza su Bank e Transporter, che la sezione sul sesto track dava come blocco normativo: tolto il 2026-11-17 (ADR-132). Il blocco delle vie di iniezione per materiale di terzi resta una decisione di perimetro, con l'eccezione di ADR-124.

La quarta è lo stato di Smeraldo e delle cartucce: Smeraldo, Rubino e Zaffiro sono estratti e la collezione di terza generazione è chiusa (ADR-134, ADR-135); il track non è bloccato da nulla di fisico. Restano le scritture con J: e il controllo in gioco.

La quinta riguarda i due track nati il 2026-08-31 e la via di Discord: il track dell'esecuzione di codice resta studio in attesa di una decisione del proprietario, e Discord è fuori perimetro (ADR-093, ADR-094). La porta di ottobre 2026 per la terza generazione risulta aperta dalla notizia di HOME del 2026-10-07, e non è stata provata su materiale sacrificabile.

Il track nato il 2026-11-17, `switch-modding/` (ADR-133), non è bloccato da nulla di tecnico e lo blocca un dato del proprietario, il numero di serie della Switch del primo modello da comprare; i suoi esemplari si sommano alla collezione, e dalla fase Switch dipendono le taglie (Alfa XL, XXL, XXS, marchi Jumbo e Mini), che un Pokémon passato da Bank non ha (ADR-162, ADR-163). La lista degli Alfa di Leggende Z-A è in `pokedex-home-completo/ALFA-ZA.md`. Il track delle distribuzioni ha la produzione per HOME chiusa e legge le revisioni nuove delle fonti vive a ogni apertura.

## Come si aggiunge un sottoprogetto

Spostata qui da `CLAUDE.md` il 2026-12-07 per riportarlo sotto il tetto di 15000 byte di `tools/misura-istruzioni.py`; il testo è quello di prima.

Si crea la cartella con un nome in ASCII puro e la sua pagina `<cartella>/<cartella>.md`, collegata da `brain/INIZIO.md`, si istanzia una scheda da `.claude/templates/context/sub-subproject.md` con il `covers-paths` sulla nuova cartella, e si aggiunge una riga in tre posti: la tabella di verifica e il blocco del punto di ripresa in `memory/index.md`, e la tabella dei track in `current-work.md`.

C'è un quarto passo che non va dimenticato, e va detto perché dimenticarlo non produce alcun errore visibile: il `covers-paths` delle schede trasversali che parlano del nuovo track va esteso alla sua cartella. Una scheda che descrive un'area senza dichiararla fra i percorsi coperti è un punto cieco permanente, perché `sync-context` non segnalerà mai un drift su un'area che nessuno dichiara di coprire, e la scheda resta indefinitamente verde mentre invecchia. È esattamente ciò che era accaduto a `dev-testing.md`, che ha dichiarato per un giorno l'assenza di test automatici mentre 63 prove passavano.
