# Sottoprogetto: generazione e scambio dai giochi su console moderna

Studiare le vie con cui un esemplare entra nella collezione passando dai giochi per console moderna invece che dalle cartucce, e in particolare i bot di scambio automatico che la comunità ospita. Il track nasce il 2026-08-31 su richiesta dell'utente e serve, come gli altri, l'obiettivo dichiarato del progetto, cioè la collezione più completa possibile in Pokemon Home.

Studia le vie con cui un esemplare entra nella collezione passando dai giochi per console moderna invece che dalle cartucce, in particolare i bot di scambio automatico ospitati dalla comunità, per coprire specie e forme recenti che un giocatore assente in quegli anni non possiede. Aperto il 2026-08-31, è lo studio che ha reso più di quanto chiedesse: la sua parte di maggior valore riguarda il tracciatore di HOME e serve a tutti i track che producono esemplari.

## Dove siamo

Al 2026-11-30 la scheda [[contesto/sub-generation-from-switch]] dà il debito di lettura chiuso dal 2026-09-01, con entrambe le fonti lette, e il track bloccato sulla decisione di perimetro e non sulla conoscenza; l'[[memoria/index|indice di stato]] non ne porta novità. Lo studio è lo Studio 01 di questo documento.

## Che cosa conta

Il meccanismo di consegna non richiede di modificare la propria console: chi ospita il servizio genera l'esemplare e lo consegna con uno scambio ordinario. Il servizio individuato ha una limitazione dichiarata, cioè che il nome dell'allenatore di provenienza non si sceglie, quindi ogni esemplare così ottenuto è riconoscibile come costruito.

La descrizione del tracciatore di HOME, trovata in due fonti indipendenti, dice che viene assegnato quando un esemplare tocca il servizio la prima volta, è permanente, non cambia con modifiche successive e non è un campo del dato ma un riferimento a un archivio dall'altra parte: un identificativo scritto a mano si rileva come falso perché il servizio non lo ha emesso. Ne segue una distinzione che nessuna fonte enuncia: il tracciatore non ostacola un esemplare entrato da una porta vera, ma la duplicazione dopo l'ingresso e la fabbricazione di esemplari che potevano esistere solo passando dal servizio. Il servizio controlla cinque categorie, e due toccano campi che il generatore del progetto compone con provenienza debole: il contenitore di cattura e le sequenze di mosse per gioco.

## Perché è un track a sé, e non una parte degli altri

Il progetto ha ormai tre track che convergono sul medesimo obiettivo per vie diverse, e vale distinguerli perché confonderli porta a scegliere lo strumento sbagliato per il problema che si ha.

La ricreazione delle distribuzioni prende un evento passato e fa rifare al gioco ciò che il gioco faceva allora, su hardware proprio. L'esecuzione di codice arbitrario scrive i byte dell'esemplare dentro un salvataggio proprio. Questo track non produce nulla di locale: **riceve un esemplare da qualcun altro**, attraverso lo scambio, che è il meccanismo di gioco previsto per farlo.

La differenza è sostanziale sul piano che a questo progetto interessa, cioè la provenienza. Nei primi due casi chi ottiene l'esemplare è anche chi lo ha prodotto; qui no, e le condizioni d'uso del servizio distinguono esplicitamente i due casi, dichiarando che non vi sono restrizioni per chi possieda dati alterati senza intenzione, per esempio ricevendoli in uno scambio senza saperlo. Questa distinzione va capita bene prima di trarne conclusioni, e lo studio la esamina invece di usarla come scorciatoia.

## Che cosa contiene

Lo Studio 01 di questo documento è lo studio, ed è il documento da leggere. Contiene che cosa sono i bot di scambio, che cosa la comunità ne dichiara, la questione della provenienza con la clausola che la riguarda, e l'inventario di ciò che resta da verificare prima che il track possa diventare operativo.

Allo stato attuale il track è ricerca, e il materiale di partenza è un canale della comunità e un articolo di terze parti, entrambi registrati in `SOURCES.md`. Nessuno strumento è stato eseguito e nessun servizio è stato contattato.

## Il punto che governa il track

Un esemplare ricevuto in uno scambio da un bot non è un esemplare che la partita ha prodotto: è un esemplare che qualcuno ha costruito e messo in circolazione. Dal punto di vista dei dati vale quindi tutto ciò che questo progetto ha già stabilito sulla differenza fra un dato coerente per costruzione e un dato coerente rispetto ai controlli conosciuti dal costruttore.

Dal punto di vista della responsabilità la situazione è diversa da quella degli altri due track, e la differenza è dichiarata dal titolare del servizio, non inferita. Ma trattarla come una assoluzione sarebbe leggerla male: la clausola parla di chi possiede dati alterati **senza intenzione**, e chi si rivolge deliberatamente a un servizio di generazione sa che cosa sta ricevendo. Lo studio espone i termini; la decisione, come per gli altri track, è dell'utente e va registrata come tale.

## Perimetro

Vale `.claude/rules/hardware-and-perimeter.md`, e in particolare la sezione sui salvataggi di terze parti, che questo track tocca da vicino: la regola esclude i salvataggi scaricati perché il rischio ricade sull'account e sulla console, e un esemplare ricevuto da un bot è materiale di terze parti anche quando arriva attraverso il meccanismo di gioco.

La regola non si applica in modo automatico, perché non si tratta di importare un salvataggio, e proprio per questo la decisione va presa e non dedotta. È registrata come aperta in `.claude/memory/pending.md`.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| lo studio, la provenienza e ciò che resta da verificare | lo Studio 01 di questo documento |
| l'altra via che passa dalla console moderna, cioè lo scambio dal calcolatore | `gba-switch-pokemon-trading/` |
| la via che scrive i byte in locale | `poke-ace/` |
| la via che ricrea l'evento originale | `recreate-pokemon-distributions-events/` |
| la catena di trasferimento verso Home, la sua scadenza e la porta nuova di ottobre 2026 | `poke-ace/poke-ace.md`, Studio 01, sezione 2 |
| le fonti di questo track | `SOURCES.md` alla radice, colonna GEN |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-generation-from-switch.md` |

Lo stato canonico del track vive nella scheda, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`.

## Studio 01: lo scambio automatico, il tracciatore di Home, e che cosa il servizio controlla davvero

Questa nota sostituisce la versione del 2026-08-31, che era deliberatamente breve perché il materiale di partenza erano due fonti registrate e non lette. Entrambe sono state lette il 2026-09-01: la prima recuperata con una richiesta locale, la seconda consegnata dall'utente come schermata del canale in diretta. Il debito di lettura del track è chiuso, e la seconda fonte contraddice la prima su un punto che ne cambia il valore: la sezione 1 riporta la correzione con la sua data, perché una fonte di quarto livello che invecchia va corretta e non sostituita in silenzio.

Ciò che la lettura ha prodotto è più di quanto il track chiedesse. La fonte descrive il meccanismo con cui Pokemon Home identifica un esemplare in modo permanente, ed è una descrizione indipendente da quella trovata il medesimo giorno nel server della comunità dell'esecuzione di codice: due fonti che non si citano fra loro, di autori diversi e a un anno di distanza, concordano sul medesimo meccanismo. Su una materia dove il titolare del servizio non pubblica nulla, la concordanza di due testimonianze indipendenti è il grado di fiducia massimo ottenibile, e resta comunque il quinto livello.

### 1. Che cosa sono i servizi di generazione, e come si trovano

Il meccanismo è quello che il track supponeva, e la fonte lo descrive con precisione. Chi possiede una console modificata genera su richiesta un esemplare con gli strumenti della comunità e lo consegna al richiedente attraverso lo scambio ordinario del gioco. Il richiedente non modifica nulla e non installa nulla: compie uno scambio.

Il modo di trovare quei servizi è il dato operativo che al progetto mancava, e spiega perché la fonte che il track aveva registrato fosse un canale di trasmissione in diretta e non un sito. La pagina di una piattaforma di trasmissione dedicata a un titolo ospita quasi sempre, fra le trasmissioni più seguite, un servizio di generazione attivo ventiquattro ore al giorno. La procedura è uniforme: si entra nel loro canale di conversazione, si accettano le regole, si incolla nel canale indicato la descrizione dell'esemplare desiderato nel formato testuale del costruttore di squadre più diffuso, e il programma automatico risponde in privato con il codice per lo scambio.

La fonte di quarto livello nomina il servizio che questo track aveva registrato come proprio punto di partenza, lo indica come il più diffuso fra quelli gratuiti, e aggiunge il fatto che al settembre 2025 ne determinava l'utilità: quel servizio non consentiva di scegliere il nome dell'allenatore di provenienza, che restava sempre il proprio del servizio, con la conseguenza, scritta dalla fonte senza attenuazioni, che ogni esemplare con quel nome era riconoscibile come costruito. Osservava inoltre che i servizi a pagamento, di costo dell'ordine di un abbonamento mensile alla piattaforma, spesso consentono di scegliere il nome, e che la ragione per cui i gratuiti non lo facevano è che quel nome è la loro pubblicità.

Quella affermazione non è più vera, ed è la correzione più importante che questa nota porta. La consegna diretta del 2026-09-01 mostra che i pannelli descrittivi di quel canale dichiarano il contrario: le richieste vengono soddisfatte con l'identificativo di allenatore di chi le fa, senza che occorra dichiarare l'identificativo segreto, e la riga scorrevole in fondo alla pagina aggiunge che gli esemplari vengono inviati con il nome dell'allenatore del richiedente dove ciò sia possibile. La clausola finale va conservata perché è del servizio e non mia: dove ciò sia possibile.

La conseguenza per il track è sostanziale e va enunciata senza addolcirla in nessuna delle due direzioni. Un esemplare che porti il proprio nome di allenatore e il proprio identificativo non è riconoscibile come costruito nel modo banale in cui lo era uno che portasse il nome del servizio: cade il criterio di riconoscimento più economico che esistesse. Non cade invece nulla di ciò che le sezioni 2, 3 e 4 stabiliscono, perché quelle riguardano la storia dell'esemplare e non il suo nome, e un esemplare con il proprio nome di allenatore ma senza la storia che quel nome implicherebbe è esattamente il caso su cui il tracciatore e i cinque controlli operano. La correzione riguarda quindi l'apparenza e non la sostanza, ed è il genere di distinzione che questo progetto ha adottato come propria.

La copertura effettiva era la quarta domanda del track, quella che dice se esso serva all'obiettivo o soltanto lo tocchi, e la consegna diretta la risponde perché i pannelli la dichiarano per esteso. I titoli serviti sono cinque, cioè i due dell'ottava generazione, le riedizioni della quarta, il primo dei titoli a mondo aperto, i due della nona e il titolo più recente, ciascuno con un comando di richiesta proprio e un tempo di attesa dichiarato nell'ordine dei secondi o dei decimi di minuto. Il servizio dichiara di soddisfare qualunque richiesta di esemplare cromatico gratuitamente, e mostra fra i propri programmi automatici uno dedicato agli esemplari leggendari della nona generazione, qualificati nel pannello come conformi al deposito in rete.

Ne segue la risposta alla quarta domanda, ed è quella che il progetto aveva supposto senza saperla: la copertura è delle generazioni ottava e nona, cioè precisamente le specie e le forme che un giocatore assente in quegli anni non possiede e per le quali non esiste alcun evento passato da ricostruire. Il track è dunque complementare e non alternativo ai due che coprono le generazioni antiche, e la sua utilità per l'obiettivo di collezione è reale e circoscritta.

Va registrato che il canale svolge insieme due attività distinte che conviene non confondere. La prima è quella dei programmi automatici di scambio, che è l'oggetto di questo track. La seconda è l'ospitalità di incontri di gruppo a probabilità di lucentezza forzata, di cui la schermata mostra quattro codici attivi con una coda di successivi: è una via diversa per ottenere esemplari cromatici, che la fonte di quarto livello aveva nominato mettendola da parte, e la sua differenza rispetto alla prima è sostanziale sul piano della provenienza, perché in un incontro di gruppo l'esemplare lo si cattura da sé.

### 2. Il tracciatore di Home, descritto per esteso

Questa è la parte che vale più di tutto il resto, e va riportata con precisione perché è la conoscenza che decide sia questo track sia quello dell'esecuzione di codice.

Un esemplare riceve un tracciatore nel momento in cui tocca Home per la prima volta, sia che vi arrivi per trasferimento sia che provenga dal gioco per dispositivo mobile. La fonte lo descrive come un'impronta digitale permanente che segue quell'esemplare attraverso i giochi: assegnato una volta, non cambia più, qualunque modifica si faccia all'esemplare e in qualunque gioco lo si porti. È così che il servizio sa che si tratta del medesimo esemplare, e come stabilisce da dove esso provenga davvero.

La fonte enuncia poi la conseguenza che lo rende decisivo, e vale riportarla nella sostanza: è questo il tratto che distingue di più il controllo di Home da quello degli strumenti della comunità. Un tracciatore lo si ottiene da Home; se invece lo si scrive da sé con un editor, viene rilevato come falso, perché Home non ha mai assegnato quell'identificativo a quell'esemplare. Il tracciatore non è quindi un campo del dato ma un riferimento a un archivio che sta dall'altra parte, e questo lo rende non falsificabile in linea di principio e non soltanto in pratica.

Tre usi del tracciatore sono dichiarati. Distinguere gli esemplari individuali. Rilevare i caricamenti duplicati, per esempio quando qualcuno duplica un esemplare e lo carica da più account. E ricostruire lo stato di un esemplare gioco per gioco quando esso si sposta fra titoli.

Da qui la fonte trae una conclusione che il progetto deve adottare perché è la formulazione più precisa del limite: se si costruisce da zero un esemplare distribuito attraverso Home, oppure uno che non esista per alcuna strada che non passi da Home, il servizio si attende una storia di tracciatore che non c'è, e quegli esemplari tendono a essere impediti allo scambio o segnalati sul lato del servizio. La fonte chiama quel secondo caso obbligato a Home, e ne dà due esempi, cioè un esemplare dell'epoca della console a doppio schermo e uno contrassegnato dal gioco per dispositivo mobile.

Una precisazione della fonte va conservata perché mostra che il meccanismo non è uniforme: gli esemplari trasferiti direttamente dal gioco per dispositivo mobile alle riedizioni della prima generazione non hanno un identificativo di Home, perché entrano per un servizio diverso, e lo ricevono soltanto quando vengono depositati in Home.

### 3. La distinzione che questo studio deve enunciare, e che nessuna delle due fonti enuncia

Le due fonti dicono che il tracciatore non è falsificabile e che un esemplare obbligato a Home costruito da zero viene segnalato. Nessuna delle due dice esplicitamente ciò che ne segue per il caso di questo progetto, e ometterlo lascerebbe la conclusione sbagliata a portata di mano.

Il tracciatore non è un ostacolo per un esemplare che entri in Home per una porta vera. Chi ricostruisce un esemplare dentro la riedizione per console moderna e lo invia a Home non falsifica alcun tracciatore: Home glielo assegna in quel momento, come lo assegnerebbe a qualunque altro esemplare che entri da là. Ciò che il tracciatore impedisce è un'altra cosa, cioè fabbricare un esemplare che dichiari una provenienza incompatibile con l'assenza di storia, e scrivere a mano un identificativo che il servizio non ha emesso.

Ne segue che il tracciatore non tocca la via composta descritta nell'altro track, e tocca invece direttamente due cose: la duplicazione dopo l'ingresso, che è rilevabile, e la fabbricazione di esemplari che potevano esistere soltanto attraversando Home, categoria in cui la fonte colloca gli esemplari dell'epoca della console a doppio schermo. Questa è una distinzione del progetto e non una citazione, ed è marcata come tale; poggia però su affermazioni citate e non su congetture sul funzionamento del servizio.

### 4. Che cosa Home controlla, in cinque categorie

La fonte enuncia anzitutto la filosofia generale, e va riportata perché è il criterio con cui interpretare tutto il resto: l'idea è che se un esemplare potrebbe concepibilmente essere stato ottenuto in modo legittimo in quel gioco, esso supera il controllo ed è ammesso. La fonte aggiunge da sé che esistono eccezioni e che il controllo non è perfetto.

La compatibilità di gioco è la prima e la più semplice: un esemplare si può spostare soltanto in un gioco dove quella specie esiste, e un titolo incompatibile lo rifiuta.

La legalità del contenitore di cattura è la seconda, e porta un dettaglio che il progetto non conosceva: Home conserva il contenitore originale e lo mostra correttamente al proprio interno, mentre un gioco di destinazione che non lo preveda può mostrarne uno generico oppure uno dichiaratamente estraneo; riportando l'esemplare in Home ricompare l'originale. La conseguenza per questo progetto è indiretta ma reale, perché il contenitore è il campo con la provenienza peggiore fra quelli che il nostro generatore compone: sapere che il servizio lo conserva e lo mostra significa che un valore sbagliato non passa inosservato.

I dati di evento sono la terza, e la fonte li indica come la causa tipica del rifiuto di un esemplare costruito male. Home conosce quali distribuzioni di evento esistono e impone i vincoli evidenti: il contenitore di pregio, i formati fissi del nome e dell'identificativo dell'allenatore, il contrassegno dell'incontro fatidico, e certi nastri che devono o non devono essere presenti. La fonte osserva che i generatori hanno filtri di conformità per sistemare queste cose, che non sono tutti perfetti, e che a volte occorre essere estremamente precisi in ciò che si chiede.

Le sequenze di mosse sono la quarta, e il meccanismo è più fine di quanto il progetto supponesse: Home conserva le mosse separatamente per ciascun gioco, e quando un esemplare va in un titolo dove le sue mosse correnti sono impossibili esse vengono sostituite con mosse valide; riportandolo nel gioco precedente Home ripristina la sequenza che quel gioco conosceva.

I blocchi sulla lucentezza e le restrizioni sugli esemplari mitici sono la quinta: Home e il sistema di scambio globale filtrano le combinazioni teoricamente possibili nel codice ma non realmente disponibili, per esempio le distribuzioni con lucentezza bloccata. La fonte aggiunge che questo sembra gestito a mano dal titolare e non è sempre corretto.

### 5. Che cosa questa nota cambia per il track, e per gli altri

Per questo track, tre cose. Il meccanismo di consegna è noto e non richiede alcuna modifica della propria console. Il servizio che il track aveva registrato è identificato e la sua limitazione è dichiarata, cioè il nome dell'allenatore non scelto e riconoscibile. E l'utilità resta circoscritta alle generazioni recenti, che è ciò che il track supponeva e ora sa.

Per il track dell'esecuzione di codice, la conferma indipendente del tracciatore e la distinzione della sezione 3, che è quella da portare dentro la decisione di perimetro: il tracciatore non chiude la via composta, chiude la fabbricazione di esemplari obbligati a Home.

Per l'obiettivo di collezione, il dettaglio sul contenitore e quello sulle mosse per gioco vanno tenuti presenti, perché sono due campi che un esemplare costruito può sbagliare senza che alcuno strumento locale lo segnali.

Sulla posizione dell'autore della fonte, va riportato ciò che egli scrive nelle prime righe del proprio articolo, perché è una raccomandazione e non un fatto e non va confusa con il resto: non pagare per esemplari generati e, se si paga, pagare il servizio e non l'esemplare; e non lasciare che un esemplare generato esca dal proprio salvataggio, cioè non scambiarlo con altri. È la posizione di chi scrive, dichiarata come tale, e coincide con la distinzione fra legale e legittimo che questo progetto ha adottato.

### 6. Il debito di lettura è chiuso, e resta una tensione fra le due fonti

Le quattro domande che il track aveva aperto sono risposte. Il servizio è attivo. Opera su cinque titoli dell'ottava e della nona generazione. Il nome dell'allenatore non è più fisso e viene preso da chi richiede, contro quanto la fonte più vecchia affermava. E la copertura è delle generazioni recenti, che è la risposta che rende il track complementare agli altri e non alternativo.

Resta però una tensione fra le due fonti che è più interessante di ciascuna delle due, e va enunciata come domanda aperta perché il progetto non la può risolvere con ciò che ha. Il pannello del servizio dichiara che ogni richiesta è conforme, e qualifica come conformi al deposito in rete gli esemplari leggendari della nona generazione che uno dei suoi programmi automatici consegna. La fonte di quarto livello afferma invece che un esemplare che non possa esistere senza essere passato dal deposito viene atteso con una storia di tracciatore che non c'è, e che quegli esemplari tendono a essere impediti allo scambio o segnalati. Le due affermazioni non sono compatibili nel caso in cui l'esemplare consegnato appartenga a quella categoria, e nessuna delle due parti ha interesse a dichiarare il contrario di ciò che dichiara: il servizio ha interesse a dirsi conforme, l'autore dell'articolo ha una posizione dichiarata contro la circolazione degli esemplari generati.

Il modo di risolverla non è leggere una terza fonte ma misurare, e la misura costa nulla: si riceve un esemplare, lo si apre con il verificatore di conformità della comunità, e si guarda che cosa esso dica. È la prima delle due verifiche che restano.

La seconda è quale marchio di origine porti un esemplare così ottenuto, che è la domanda in cui questo track incontra la definizione di collezione completa registrata nell'altro, e si risponde con la medesima operazione.

Va aggiunto che entrambe le verifiche richiedono di aver ricevuto un esemplare, cioè di aver compiuto lo scambio, e che compierlo ricade nella decisione di perimetro aperta e non ancora presa. Fino a quel momento le due verifiche sono descritte e non eseguibili, e questo è un vincolo di decisione e non di conoscenza.

### 7. Nota di metodo, che vale oltre questo caso

La fonte era catalogata come non letta dal 2026-08-31, con la motivazione che fosse un articolo di terze parti di cui non si conosceva l'attualità. Il 2026-09-01 è stata recuperata con una richiesta locale al primo tentativo e senza alcuna difficoltà. Il tempo trascorso fra la catalogazione e la lettura non è servito a nulla, e la lezione è che la prima via della regola sulle fonti non recuperabili va tentata nel momento in cui si cataloga e non dopo: costa una richiesta, e il costo di non tentarla è avere tenuto per un giorno come ignoto un contenuto che era la risposta a due domande aperte di due track diversi.

## Decisioni

ADR-020 apre il track insieme a [[poke-ace]] con una sola decisione di perimetro, dichiarata aperta. ADR-023 ha chiuso la parte tecnica del confronto fra le vie di generazione. Il testo sta in [[decisioni]].

## Collegamenti

Concetti: [[provenienza-ed-eventi]], [[tecniche-di-trasferimento]], [[servizi-nintendo]]. Track: [[poke-ace]], [[switch-modding]], [[pokedex-home-completo]], [[gba-switch-pokemon-trading]].
