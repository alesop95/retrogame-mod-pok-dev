# Sottoprogetto: esecuzione di codice arbitrario come via di generazione

Studiare e, se la decisione lo consentirà, impiegare l'esecuzione di codice arbitrario nei giochi di terza generazione per scrivere dati di Pokemon direttamente nel salvataggio, come via per ottenere ciò che nessuna via di gioco può più dare. Il track nasce il 2026-08-31 su richiesta dell'utente e serve l'obiettivo dichiarato del progetto, cioè la collezione più completa possibile in Pokemon Home.

Studia, e se una decisione del proprietario lo consentirà impiega, l'esecuzione di codice arbitrario nei giochi di terza generazione per scrivere i dati di un esemplare direttamente nel salvataggio, come via per ottenere ciò che nessuna via di gioco può più dare. Aperto il 2026-08-31, serve l'obiettivo di collezione in HOME per una strada diversa dalla ricreazione delle distribuzioni: la stessa tecnica che il ponte fra generazioni usa per trasferire diventa qui strumento di generazione. Non c'è codice e probabilmente non ce ne sarà, perché gli strumenti esistono e li mantiene la comunità.

## Dove siamo

Al 2026-11-30 la scheda [[contesto/sub-poke-ace]] dà tre studi scritti e il track fermo su una decisione dell'utente; l'[[memoria/index|indice di stato]] non ne porta novità. La verifica pratica era impossibile prima di ottobre 2026, quando la compatibilità con HOME avrebbe dovuto renderla testabile.

## Che cosa conta

La domanda che governa il track non è se la tecnica funzioni ma se un esemplare così prodotto sia legittimo in HOME. I byte possono essere identici a quelli autentici, ma HOME conserva la via d'ingresso e assegna a ogni esemplare un tracciatore univoco e permanente, quindi a parità di dati la storia differisce. La politica ufficiale sui dati alterati elenca fra le sanzioni la sospensione dell'accesso a HOME, e il rischio ricade sull'account che custodisce la collezione.

Gli studi chiariscono tre punti. I marchi di origine sono categorici e visibili, e la riedizione della terza generazione ne ha uno proprio, quindi l'esemplare entrato dalla porta nuova si distingue a occhio da quello passato per la catena storica. La lista di controllo del proprietario è un insieme parametrico con quindici profili e non una lista. I verificatori sono tre con severità decrescente: lo strumento della comunità, il servizio e il gioco competitivo; legale e legittimo non sono sinonimi, e il progetto persegue il secondo. ADR-023 ha chiuso la componente tecnica: il costruttore della comunità e il metodo del track degli eventi concordano sui dati, quindi la scelta fra la via lenta e la rapida è interamente di provenienza.

## Che problema risolve, e in che rapporto sta con gli altri track

L'obiettivo di collezione ha una gamba che nessuna quantità di gioco può coprire: gli anni in cui non si è giocato, e gli eventi a tempo passati. Il progetto ha già un track che affronta quella gamba per una via, cioè `recreate-pokemon-distributions-events/`, che ricrea il meccanismo originale di distribuzione e lo esegue su hardware proprio. Questo track ne affronta un'altra: scrivere i byte dell'esemplare direttamente nel salvataggio, facendo eseguire al gioco codice che il gioco non prevedeva.

La distinzione fra le due vie non è di comodità ma di provenienza, e il capitolo di questo progetto sulla legittimità la enuncia con precisione: un dato prodotto attraverso il percorso previsto è coerente per costruzione, un dato costruito a posteriori è coerente soltanto rispetto ai controlli che il costruttore conosceva. Le due vie producono spesso i medesimi byte e non la medesima storia, e la differenza conta per la ragione che la sezione seguente spiega.

La tecnica in sé non è nuova per il progetto: `docs/09-esecuzione-codice.md` la documenta già, perché il ponte fra generazioni la usa per rimuovere un esemplare dal salvataggio di partenza. Ciò che questo track aggiunge è l'uso di quella tecnica come strumento di generazione invece che di trasferimento.

## Che cosa contiene

Lo Studio 01 di questo documento è lo studio principale, ed è il documento da leggere per primo. Contiene l'inventario degli strumenti della comunità con la funzione di ciascuno, la risposta verificata alla domanda che decide se questo track sia percorribile, cioè se un esemplare così prodotto sopravviva ai controlli di Pokemon Home, e la notizia del 13 agosto 2026 che cambia il calendario dell'intero progetto.

Lo Studio 02 di questo documento chiude con dati uno dei punti che il primo lasciava aperti, cioè la forma dell'informazione di provenienza: è categorica e visibile all'utente, e la terza generazione avrà un marchio proprio per la porta nuova, distinto dall'assenza di marchio che porta un esemplare passato per la catena storica. La medesima nota stabilisce che la lista di controllo indicata dall'utente non è una lista ma un insieme parametrico, con quindici profili la cui cardinalità differisce di un ordine di grandezza, e che l'obiettivo del progetto va quindi precisato scegliendo un profilo invece di essere enunciato come superlativo.

Non c'è codice e probabilmente non ce ne sarà: gli strumenti che servono esistono, sono mantenuti dalla comunità, e riscriverli sarebbe lavoro sprecato. Ciò che questo track produce è conoscenza e procedura.

## Il punto che governa tutto

La domanda non è se la tecnica funzioni, perché funziona ed è documentata. La domanda è se un esemplare prodotto così, portato in Pokemon Home, venga accettato come legittimo, e la risposta verificata è che **nessuno lo sa ancora; la prova è possibile dal 2026-10-07 e non è stata fatta**.

Il rischio dichiarato dal titolare del servizio non è la cancellazione dell'esemplare ma la sospensione dell'accesso a Pokemon Home, temporanea o indefinita a sua discrezione. Ne segue che una decisione va presa esplicitamente prima di usare la tecnica sull'account che custodisce la collezione, e non dentro un altro lavoro. Lo studio espone i termini reali di quella decisione; la decisione è dell'utente.

## Perimetro

Vale tutto ciò che `.claude/rules/hardware-and-perimeter.md` prescrive, e la sezione sui salvataggi di terze parti va riletta prima di procurare qualunque materiale.

Un punto è specifico di questo track e va dichiarato qui perché è la ragione per cui lo studio precede l'uso: la tecnica opera sui dati di un salvataggio proprio, quindi non tocca il perimetro dell'hardware posseduto, ma il suo esito attraversa un servizio in linea di terzi le cui condizioni d'uso vietano i dati alterati. Il confine fra ciò che è lecito sulla propria cartuccia e ciò che è lecito su un servizio in linea non coincide, ed è il confine che questo track deve tenere presente.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| lo studio, gli strumenti e la risposta sulla legittimità | lo Studio 01 di questo documento |
| i marchi di origine, e che cosa conta come collezione completa | lo Studio 02 di questo documento |
| la risposta della comunità, le tre severità e il tracciatore di Home | lo Studio 03 di questo documento |
| come si arriva a far eseguire codice a un gioco del 2004 | `docs/09-esecuzione-codice.md` |
| la struttura del dato che si scrive, byte per byte | `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md`, sezioni 5 e 6 |
| l'altra via verso gli stessi esemplari, cioè la ricreazione della distribuzione | `recreate-pokemon-distributions-events/` |
| la catena di trasferimento verso Home e la sua scadenza | `recreate-pokemon-distributions-events/STUDIO-01-distribuzioni-gen3-e-ricreazione.md`, sezione 10 |
| le fonti di questo track, con il livello di affidabilità | `SOURCES.md` alla radice, colonna ACE |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-poke-ace.md` |

Lo stato canonico del track vive nella scheda, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`. Questo file dice cos'è il sottoprogetto; quelli dicono a che punto è.

## Studio 01: l'esecuzione di codice come via di generazione, e la domanda sulla legittimità in Home

Questa nota è la prima del track e ne fissa la conoscenza di partenza. È scritta il 2026-08-31 dal materiale che l'utente ha procurato, cioè l'elenco degli strumenti dal canale dedicato di un server di community e un video del 26 agosto 2026, più due verifiche su fonte ufficiale che sono la parte su cui poggia tutto il resto.

L'ordine in cui è scritta non è quello dell'argomento ma quello della decisione: prima la domanda che stabilisce se il track sia percorribile, poi la notizia che cambia il calendario del progetto, poi gli strumenti, e infine la strategia che ne discende. Chi ha poco tempo legga le prime due sezioni.

### 1. La domanda, e la risposta verificata

La domanda è se un esemplare prodotto scrivendo i suoi byte nel salvataggio, tramite esecuzione di codice arbitrario, venga accettato come legittimo da Pokemon Home, e se il tentativo esponga l'account a una sanzione.

La risposta ha tre parti e nessuna delle tre è un sì o un no.

Va premesso un rinvio, perché questa sezione è stata superata in parte. Lo Studio 03 di questo documento, scritto il 2026-09-01 dopo la lettura del server della comunità, stabilisce che i verificatori non sono uno ma tre con severità decrescente, e che la domanda giusta non è se un esemplare passi ma quale dei tre lo esamini. Dove le due note divergono vale quella, e questa resta per il ragionamento che vi conduce.

La prima parte è tecnica e favorevole. I byte di un esemplare di terza generazione prodotti in quel modo possono essere identici a quelli di un esemplare autentico: la struttura è documentata, la cifratura e il checksum sono calcolabili, e il metodo di generazione pseudocasuale è noto evento per evento, come il track delle distribuzioni ha stabilito. Se il dato è coerente, un verificatore che guardi il dato non trova nulla.

La seconda parte è quella che rovescia la prima, e viene dall'autore degli strumenti stessi. Pokemon Home **conserva sul proprio lato l'informazione di quale via un esemplare abbia usato per entrare**. Un esemplare autentico di terza generazione entra attraverso Pokemon Bank; uno che venga dalla versione per console moderna di Rosso Fuoco e Verde Foglia entra per una via diversa. Ne segue, nelle parole della fonte, che anche a parità di dati sottostanti non è garantito che l'esemplare risultante in Home sia un clone indistinguibile da uno passato per Bank. La coerenza del dato non implica la coerenza della storia, e il servizio conosce la storia.

La terza parte è la politica dichiarata, e va citata perché è l'unico elemento non congetturale sul rischio. La verifica del 2026-08-31 sulle pagine ufficiali del titolare del servizio stabilisce che chi risulti impiegare dati alterati può subire la restrizione del gioco in linea, la restrizione delle funzioni di scambio nella versione per dispositivo mobile, e **la sospensione di Pokemon Home nelle versioni per console e per dispositivo mobile**, in forma temporanea o indefinita a discrezione del titolare, senza rimborso. La medesima fonte dichiara un'eccezione che va conosciuta perché delimita il rischio: non vi sono restrizioni per chi possieda dati alterati senza intenzione, per esempio ricevendoli in uno scambio senza saperlo. L'eccezione non copre chi li produce.

Sulla verificabilità pratica la risposta è netta e va scritta come tale: **non è verificabile oggi**. La compatibilità fra la versione per console moderna di quei due giochi e Pokemon Home non esiste ancora, e i controlli che il servizio applicherà a un esemplare proveniente da là non sono noti perché non sono ancora in funzione. Non è nemmeno noto se Home accetterà esemplari di provenienza dichiarata Rubino, Zaffiro o Smeraldo che si trovino dentro un salvataggio di quei due giochi, oppure se rifiuterà combinazioni che il titolare consideri impossibili.

### 2. La notizia che cambia il calendario del progetto

Questa sezione è la ragione per cui il track nasce ora e non dopo, e riguarda tutto il progetto e non solo questo sottoprogetto.

Il 13 agosto 2026 il titolare della serie ha annunciato che le versioni per console moderna di Rosso Fuoco e Verde Foglia **si collegheranno a Pokemon Home a ottobre 2026**, con l'aggiornamento 4.1.0 del servizio. Da quel momento un esemplare di quei giochi potrà entrare in Home direttamente, senza passare da Pokemon Bank. Lo stesso annuncio porta tre dettagli che vale registrare: il trasferimento è a senso unico, cioè un esemplare che lascia quei giochi non può rientrarvi e nessun esemplare di altri giochi può visitarli; la capienza del piano a pagamento sale da seimila a novemila esemplari; e chi completa il registro di quei giochi riceve un Celebi.

La conseguenza per il progetto è grande e va enunciata con precisione. Il progetto aveva registrato la chiusura di Pokemon Bank del 26 febbraio 2027 come la scadenza oltre la quale nessun esemplare anteriore all'ottava generazione può più raggiungere Home. **Per la terza generazione quella affermazione cessa di essere vera** se il nuovo collegamento funziona come annunciato, perché apre una seconda porta che non dipende da Bank. Resta vera per la prima, la seconda, la quarta e la quinta generazione, che non hanno alcun collegamento diretto e per cui la catena passa necessariamente da Bank.

Un secondo fatto viene dalla medesima fonte di quarto livello e conferma ciò che il progetto aveva già stabilito: i due passaggi interni alla catena, cioè dalla terza alla quarta generazione e dalla quarta alla quinta, sono funzioni locali dei giochi stessi e **continueranno a funzionare anche dopo la chiusura di Bank**. Ciò che muore il 26 febbraio 2027 è il solo tratto finale, da Bank a Home.

Ne segue una correzione operativa alla pianificazione: la corsa contro il tempo riguarda gli esemplari che devono attraversare Bank, non tutti. Un esemplare di terza generazione può attendere ottobre e provare la porta nuova; uno di seconda no.

### 3. Il fatto architetturale più importante, che nessuna fonte dice

Questa sezione era un'inferenza del progetto e non una citazione, e la marca va rimossa: il 2026-09-01 la via è stata trovata attribuita al suo autore nel server della comunità, in una forma più semplice di quella ipotizzata qui, perché non richiede lo scambio via rete locale ma la ricostruzione dell'esemplare dentro la riedizione per console. Il dettaglio sta in lo Studio 03, sezione 4. Ciò che segue resta come documentazione di come l'inferenza era stata costruita, che è il caso in cui una congettura del progetto si è rivelata corretta e vale conservarne il metodo.

Il progetto possiede già un track dedicato allo scambio fra un calcolatore e la versione per console moderna di Rosso Fuoco e Verde Foglia, attraverso il protocollo di rete locale: è `gba-switch-pokemon-trading/`, che è ricerca conclusa e codice non iniziato. Quel track prende strutture di terza generazione da un calcolatore e le fa entrare nel gioco su console tramite lo scambio, cioè attraverso il meccanismo di gioco previsto. E il progetto ha già registrato che quelle strutture si producono da cartucce proprie con il lettore che sta arrivando.

Componendo i due fatti si ottiene una via che nessuna delle due fonti nomina:

```
cartuccia Game Boy Advance propria
  -> dump del salvataggio con il lettore
  -> estrazione della struttura dell'esemplare
  -> scambio via rete locale verso la versione su console
  -> da ottobre 2026, trasferimento diretto in Pokemon Home
```

Il pregio di quella via, rispetto alla scrittura diretta dei byte, è che **il dato non è generato ma autentico**: viene da una cartuccia posseduta, con la sua storia vera, e il suo ingresso nel gioco su console avviene per scambio, cioè per il meccanismo che il gioco prevede. Resta la medesima incertezza della sezione 1 su ciò che Home registrerà come provenienza, perché anche qui l'ingresso in Home avviene dalla porta nuova e non da Bank; ma la differenza fra un dato autentico consegnato per una via non ufficiale e un dato costruito è la stessa differenza che questo progetto documenta altrove fra coerenza per costruzione e coerenza rispetto ai controlli noti.

Va dichiarato ciò che rende questa via non ancora praticabile, perché sono tre cose e nessuna è piccola. Il lettore di cartucce non è arrivato. Il codice del track dello scambio non è iniziato e la sua praticabilità dipende da una misura sull'adattatore senza fili che non è stata fatta. E il collegamento con Home non esiste fino a ottobre. La via è quindi una ipotesi di lavoro con tre precondizioni, non un piano.

### 4. Che cos'è l'esecuzione di codice arbitrario in questo contesto

Il progetto documenta già la tecnica in `docs/09-esecuzione-codice.md`, dove serve al ponte fra generazioni, quindi qui basta la parte che è propria di questo track.

Nella terza generazione la tecnica sfrutta punti in cui il gioco tratta come indirizzo o come istruzione un dato che l'utente controlla, tipicamente attraverso i nomi delle scatole del deposito, che sono stringhe scritte dal giocatore e che si trovano in memoria in una posizione raggiungibile. La conseguenza che interessa qui è che quelle stringhe diventano un canale di ingresso per codice: si scrive nei nomi delle scatole una sequenza che il gioco esegue, e quella sequenza scrive dove le si dice di scrivere.

Sopra quella primitiva la comunità ha costruito ciò che rende la tecnica utile invece che solo notevole, e la fonte lo chiama scrittore in base 64: un programma che, una volta in funzione, accetta dati codificati in una forma digitabile e li scrive nel salvataggio byte per byte. Da quel momento il problema non è più far eseguire codice ma comporre i byte giusti, che è precisamente il problema che il progetto ha già risolto per altre ragioni, con la referenza dei formati e con il pacchetto software del ponte.

### 5. Gli strumenti della comunità, e la funzione di ciascuno

L'elenco viene dal canale dedicato del server di community indicato dall'utente. Nessuno di questi strumenti è stato eseguito in questa sessione, e per la maggior parte le pagine non sono state aperte: quanto segue è la funzione dichiarata, e l'inventario serve a sapere che cosa esiste e quando serve, non a fidarsi del suo funzionamento.

Sulla generazione del codice da eseguire ci sono i due generatori di E-Sh4rk, uno generale e uno specifico per Rosso Fuoco e Verde Foglia, che producono la sequenza da digitare a partire da ciò che si vuole ottenere. Sono il primo strumento della catena e quello che rende la tecnica accessibile senza scrivere assembly a mano.

Sulla composizione dei dati ci sono tre strumenti di MankeyMite. Il convertitore da esadecimale a base 64 serve allo scrittore descritto nella sezione precedente. Lo strumento che ottiene un oggetto qualunque su Smeraldo converte la richiesta di un oggetto in nomi di scatola da digitare, ed è il caso semplice della medesima tecnica. E il costruttore di esemplari di terza generazione è il più rilevante per questo progetto, perché costruisce il dato completo di un esemplare comprese le vecchie distribuzioni di evento, con le opzioni di generazione legale attive per difetto e con l'avvertenza dichiarata dal suo autore che l'accettazione da parte di Home non è garantita.

Sulle procedure ci sono due guide di allestimento, una per Rosso Fuoco e Verde Foglia nelle versioni non giapponesi prima dei capi dei Quattro, l'altra per Rubino e Zaffiro, più una guida scritta generale che è un indice di rimandi e non un testo, e un archivio che raccoglie codici, guide, domande frequenti e risoluzione dei problemi. Su quest'ultimo va registrata una assenza, perché è significativa: l'archivio non contiene alcuna dichiarazione sulla legittimità degli esemplari prodotti, sulla loro accettazione da parte dei verificatori, né sui rischi per l'account. Tratta la tecnica come problema di implementazione e non di conseguenze.

Sull'ispezione e la correzione ci sono due editor. Il primo è quello di riferimento sui formati di salvataggio di tutte le generazioni e sulle regole di legittimità, che il progetto già registra fra le proprie fonti e che è lo strumento con cui si verifica ciò che si è prodotto. Il secondo è un editor di salvataggi pensato per chi usa i glitch, dello stesso autore dei generatori.

Vale registrare la convergenza con l'altro track, perché cambia le opzioni di entrambi. Il costruttore di esemplari genera anche le vecchie distribuzioni di evento, cioè lo stesso risultato che il track delle distribuzioni persegue ricreando la ROM di distribuzione e inviandola per multiboot su hardware proprio. Le due vie producono lo stesso esemplare per strade opposte: una fa rifare al gioco ciò che il gioco faceva allora, l'altra scrive il risultato. La prima è più lenta e più laboriosa; la seconda non ha la storia. Quale delle due convenga dipende interamente dalla risposta alla domanda della sezione 1, e questo è il modo in cui una domanda aperta governa una scelta di metodo.

### 6. La strategia che ne discende

La conclusione operativa non è mia ma dell'autore delle fonti, e coincide con ciò che il progetto aveva già stabilito per altra via, il che è la migliore conferma disponibile.

Ciò che si può trasferire ora per la via ufficiale, si trasferisce ora. Non si attende alcun aggiramento per gli esemplari che contano e che hanno una strada legittima aperta, perché quella strada ha una data di scadenza e gli aggiramenti hanno un rischio non quantificato. Per il progetto questo significa che la catena dalla terza alla quarta alla quinta generazione e poi a Bank va percorsa entro il 26 febbraio 2027 per tutto ciò che esiste su cartuccia, ed è già il passo dichiarato. Il tempo residuo, misurato il 2026-09-01, è di centosettantotto giorni: questa nota aveva scritto diciotto mesi, che era sbagliato per un fattore tre, e la correzione cambia la conclusione perché sei mesi non bastano a completare ciò che diciotto avrebbero permesso.

Ciò che non si può ottenere per alcuna via legittima è il solo caso in cui questo track ha senso. Gli anni non giocati e gli eventi passati sono quel caso, ed è la ragione per cui il track esiste.

La porta nuova di ottobre 2026 si prova quando esiste, su materiale sacrificabile e non sulla collezione. Il modo prudente di provarla è con un esemplare di nessun valore, verificando che cosa Home accetti, prima di esporvi qualunque cosa a cui si tenga.

E la decisione sull'uso della tecnica va presa esplicitamente, perché il rischio dichiarato non è la perdita dell'esemplare ma la sospensione dell'accesso al servizio che custodisce la collezione. È il medesimo genere di decisione già presa in questo progetto sul token personale di una piattaforma di conversazione, con una differenza che ne cambia il peso: là l'oggetto a rischio era un account di conversazione, qui è il contenitore dell'obiettivo dichiarato del progetto.

### 7. Punti aperti

Se Pokemon Home accetti esemplari prodotti per questa via, e con quali controlli: non verificabile prima di ottobre 2026, ed è la domanda che decide il track.

Se Home accetti esemplari di provenienza dichiarata Rubino, Zaffiro o Smeraldo che si trovino in un salvataggio della versione su console di Rosso Fuoco e Verde Foglia: non noto, e la fonte lo dichiara ignoto.

Che cosa esattamente il servizio conservi come informazione di provenienza, e se sia consultabile dall'utente: la fonte afferma che esiste ma non ne descrive la forma. Il titolo dello strumento di spunta della collezione indicato dall'utente nomina i marchi di origine, che sono la parte visibile di quella informazione, e vale approfondire perché tocca la definizione stessa di collezione completa.

Se la via composta della sezione 3 regga: è un'inferenza del progetto e ha tre precondizioni non soddisfatte.

Se il costruttore di esemplari produca, per le distribuzioni di evento, dati che coincidono con quelli che il track delle distribuzioni ricostruisce dal metodo di generazione: è un confronto fattibile senza hardware, e falsificherebbe o confermerebbe entrambe le vie in un colpo.

## Studio 02: i marchi di origine, e che cosa conta come collezione completa

Questa nota chiude uno dei punti aperti dello studio precedente, e lo chiude con dati e non con congetture. La domanda era se la lista di controllo indicata dall'utente fosse la lista completa di ciò che si può avere in Pokemon Home. La risposta è che quella domanda, così posta, non ha risposta: la lista non è una lista ma un insieme parametrico, e il numero che si ottiene dipende da quali dimensioni si decide di contare. Sapere quali sono le dimensioni è però esattamente ciò che serve, perché sono loro a definire l'obiettivo del progetto.

Va detto subito come la nota è stata prodotta, perché il metodo qualifica il grado di fiducia. La pagina è un'applicazione a pagina singola: una richiesta HTTP restituisce tremilaquattrocento byte di involucro e nulla di contenuto, e infatti il registro delle fonti la portava come non letta. Il contenuto vive in un fascio JavaScript compilato di cinquecentoquarantatremila byte, che è stato scaricato e sondato per costanti invece che reso: le enumerazioni, i valori di configurazione e le etichette di interfaccia sono leggibili in chiaro anche dopo la minimizzazione. Ciò che segue è quindi il modello dei dati di quello strumento, letto nel suo codice. Non è una dichiarazione del titolare del servizio, e la distinzione va tenuta: lo strumento è di terzo livello nella gerarchia delle fonti, cioè un'implementazione che incorpora conoscenza verificata dall'uso insieme a scelte arbitrarie del suo autore.

### 1. La scoperta che riguarda direttamente questo progetto

Fra gli undici marchi di origine che lo strumento conosce ce n'è uno chiamato `GBA`, e il codice lo tratta in modo diverso da tutti gli altri. La lista completa dei marchi è definita una volta, e immediatamente accanto ne è definita una seconda che è la prima meno il solo `GBA`. Lo strumento cioè distingue i marchi che esistono da quelli che si possono già ottenere, e l'unico marchio tenuto fuori dalla seconda lista è quello della terza generazione. Fra i giochi mappati ai marchi compare una voce dedicata, che associa al gioco `gba` il solo marchio `GBA`.

Questo chiude, per quanto una fonte di terzo livello possa chiudere, la domanda che lo studio precedente lasciava aperta sulla forma dell'informazione di provenienza. L'informazione esiste, è visibile all'utente, ha un nome, ed è categorica e non testuale: è un marchio scelto in un insieme di undici. La riedizione per console moderna della terza generazione ne porta uno proprio, distinto da quello delle riedizioni virtuali della prima e della seconda generazione, che nel medesimo insieme si chiama `GB`.

La conseguenza per la decisione aperta del track è pesante e va enunciata senza attenuarla. Un esemplare di terza generazione che entri in Home per la catena storica, attraverso il servizio di deposito, non porta alcun marchio, perché quella catena precede l'introduzione dei marchi e nell'insieme le corrisponde la voce `Sin marca`. Un esemplare che entri dalla porta nuova di ottobre 2026 porterà il marchio `GBA`. Ne segue che i due non saranno indistinguibili nemmeno all'occhio dell'utente, non soltanto negli archivi del servizio: la differenza sarà stampata sull'esemplare. Chi progetta di produrre esemplari per la via non ufficiale deve quindi sapere che l'esito non è un esemplare che sembra passato per la catena storica, ma un esemplare che dichiara di essere entrato da un'altra porta.

Va aggiunto ciò che questo non dimostra, perché la tentazione di concludere troppo è forte. Non dimostra che il servizio rifiuterà quegli esemplari, e non dimostra nemmeno che il marchio sia il criterio con cui li valuterebbe: un marchio dice da quale porta un esemplare è entrato, non se i suoi dati siano coerenti. Dimostra soltanto che la provenienza è una proprietà pubblica e non un dettaglio di implementazione, il che rende impossibile la strategia di sperare che nessuno guardi.

### 2. Perché la lista non è una lista

Lo strumento non ha un obiettivo unico ma quindici profili predefiniti, più uno personalizzato, e ciascuno definisce un insieme diverso di caselle da riempire. I nomi che il codice usa per essi sono `basic`, `shiny_basic`, `final`, `shiny_final`, `regional`, `shiny_regional`, `forms_lite`, `shiny_forms_lite`, `forms`, `shiny`, `origin`, `noah`, `original_generation`, `completionist` e `custom`. Le etichette italiane dell'interfaccia ne danno la definizione operativa, e conviene riportarne quattro perché mostrano quanto le cardinalità divergano: un profilo conta le forme regionali e tutti i cromatici ottenibili al loro ultimo stadio evolutivo; un altro ogni specie cromatica ottenibile e tutte le relative forme regionali cromatiche; un altro tutte le forme cromatiche ottenibili senza spazi aggiuntivi per le differenze di sesso; e un altro tutte le forme cromatiche ottenibili più le differenze di sesso visibili.

Sopra il profilo agiscono poi interruttori indipendenti, e sono loro a moltiplicare il conteggio. Il registro vivente normale conta una casella per specie. Il registro per marchio di origine conta una casella per specie e per marchio, che è l'interpretazione in cui la collezione completa comprende lo stesso esemplare undici volte. Un terzo interruttore rende il registro indipendente dall'origine, cioè disattiva i due precedenti e ignora il marchio. Le differenze di sesso si contano in due modalità, soltanto quelle notevoli o tutte. Le forme alternative si contano o no, con due eccezioni che hanno un interruttore proprio perché la loro cardinalità è sproporzionata, cioè le forme di due specie particolari che il codice nomina per numero.

Ne segue la risposta alla domanda dell'utente. Quella lista non è la lista di ciò che si può avere in Home: è uno strumento per dichiarare quale collezione si vuole e misurare la distanza da essa. Chiedersi se sia completa equivale a chiedersi se un metro sia lungo abbastanza. La domanda utile, e quella che il progetto deve porsi, è quale dei profili corrisponda all'obiettivo dichiarato, ed è una decisione e non un dato.

### 3. Le dimensioni, per esteso

Vale elencarle perché sono la definizione operativa dell'obiettivo del progetto, e perché un obiettivo che non nomina le proprie dimensioni non è verificabile.

Gli undici marchi di origine sono `Sin marca`, `GB`, `GBA`, `P`, `USUM`, `LGPE`, `SwSh`, `LA`, `BDSP`, `SV` e `LZA`; il marchio di Pokemon GO è trattato a parte nel codice. La funzione che normalizza il nome di un marchio accetta per ciascuno più grafie in più lingue, il che è un dettaglio di implementazione ma dice che i nomi visibili all'utente non coincidono con le sigle interne. Quattro di essi formano nel codice un insieme separato, cioè `Sin marca`, `GB`, `P` e `USUM`, e la lettura più naturale è che siano i marchi non più ottenibili; la lettura non è confermata dal codice sondato e resta da verificare.

Le undici collezioni sono `n`, `dream`, `radar`, `shadow-colosseum`, `shadow-xd`, `cherish`, `event-dex`, `mighty`, `battle-bond`, `trades` e `go`. Sono le provenienze speciali che non si esauriscono nel marchio: gli esemplari di un personaggio della quinta generazione, il mondo dei sogni, il radar dei sogni, i due giochi con gli esemplari oscuri, la sfera di pregio delle distribuzioni, il registro degli eventi, un distintivo assegnato in incontri a sette stelle, una forma legata a una mossa particolare, gli scambi interni al gioco, e Pokemon GO. Per questo progetto le quattro che contano sono `cherish` e `event-dex`, che sono il bersaglio del track delle distribuzioni, e le due degli esemplari oscuri, che sono un'altra gamba della collezione che nessuna delle vie studiate copre.

I quattro livelli di reperibilità sono `current`, `legacy`, `historical` e `hypothetical`, e per difetto sono tutti attivi. Il quarto è quello che vale notare, perché dice che lo strumento conta anche combinazioni che nessuno può oggi ottenere: una collezione che li includa tutti non è completabile per definizione, e questo è un fatto sull'obiettivo e non sullo strumento.

Ventitré numeri di specie formano nel codice un insieme separato, ed è l'insieme degli esemplari mitici distribuiti per evento; lo strumento ha un interruttore dedicato per includerli o no. Un'etichetta dell'interfaccia italiana conferma il totale delle specie, dicendo che Pokemon GO riserva i numeri da uno a milleventicinque anche dove il trasferimento non è disponibile.

### 4. Che cosa non è stato letto, e perché va detto

Il catalogo delle singole specie non è stato enumerato. I nomi delle specie non compaiono in chiaro nel fascio e non esiste alcun indirizzo esterno da cui l'applicazione li scarichi, poiché i soli indirizzi presenti sono quelli di quattro siti di riferimento citati come collegamenti e nessuno è un servizio di dati: il catalogo è quindi compilato dentro il fascio in una forma che questo sondaggio non ha decodificato. Ne segue che questa nota documenta la tassonomia e le regole, non l'elenco, e che una domanda su una singola specie o forma non si risponde da qui.

Va detto anche ciò che il sondaggio ha mostrato per inciso e che riguarda l'igiene del progetto: lo strumento importa e esporta i propri dati come foglio di calcolo con colonne riconosciute in cinque lingue, fra cui il marchio di origine, la sfera, l'allenatore di provenienza e l'identificativo, e importa anche il risultato di un riconoscimento ottico delle schermate di Home. Se un giorno servisse confrontare la collezione reale con l'obiettivo, quella è la via di trasferimento fra lo strumento e i nostri dati, ed è un formato di testo e non un formato proprietario.

### 5. Che cosa questa nota cambia, in concreto

Tre cose, in ordine di peso.

La prima è che il punto aperto sulla forma dell'informazione di provenienza è chiuso, e la risposta è sfavorevole alla via non ufficiale: la provenienza è visibile, categorica, e per la terza generazione avrà un marchio proprio dedicato alla porta nuova. La decisione aperta del track va presa sapendo questo, e non sperando che la provenienza resti interna al servizio.

La seconda è che l'obiettivo del progetto va precisato prima di essere perseguito. Dire collezione più completa possibile non identifica un insieme, e i quindici profili dello strumento mostrano perché: fra il profilo minimo e quello per marchio di origine il numero di caselle differisce di un ordine di grandezza. La scelta del profilo è una decisione dell'utente e va registrata come tale, perché determina quale lavoro sia necessario e quale sia superfluo.

La terza è che due gambe della collezione non hanno ancora un track. Gli esemplari oscuri dei due giochi per la console domestica dell'epoca sono nelle collezioni dello strumento e nessuna delle vie studiate li copre, e lo stesso vale per il mondo dei sogni e per il radar della quinta generazione. Non è una lacuna da colmare adesso, ma è una lacuna e va scritta invece di essere scoperta fra un anno.

## Studio 03: la risposta della comunità, e le due severità che il progetto confondeva

Questa nota corregge la parte più importante dello Studio 01 e va letta al suo posto dove le due divergono. La correzione non viene da un ripensamento ma da una fonte che il progetto non aveva ancora: il server della comunità dedicata all'esecuzione di codice in terza generazione, esportato il 2026-09-01 e interrogato per le domande che il progetto aveva dichiarato aperte. Sono ventiquattro canali e centounomilaottocentodiciassette messaggi; non sono stati letti ma interrogati, con termini derivati dalle domande, e le testimonianze citate sono attribuite al loro autore.

Va detto in apertura che cosa cambia, perché è sostanziale. Lo Studio 01 poneva la domanda come se ci fosse un verificatore solo, e chiedeva se un esemplare costruito passasse. La risposta della comunità è che i verificatori sono almeno tre, con severità decrescente, e che la domanda giusta non è se un esemplare passi ma quale dei tre lo esamini.

### 1. Le tre severità, in ordine decrescente

La formulazione più precisa viene da un membro che la ripete in due occasioni distinte a due mesi di distanza, il che le dà il valore di una posizione consolidata e non di un'opinione buttata là.

Il verificatore più severo è lo strumento di legittimità della comunità. Richiede, nelle parole della fonte, una corrispondenza valida fra valore di personalità, identificativo dell'allenatore e identificativo segreto, e rileva un esemplare a cui sia stata cambiata la natura dopo la generazione, perché il cambio di natura cambia il valore di personalità e rompe la corrispondenza con il seme e con il fotogramma dell'incontro (farrise, 2026-05-19; l'autore degli strumenti concorda sul medesimo meccanismo, mankeymite, 2026-01-04).

Il verificatore intermedio è Pokemon Home, e la fonte ne descrive la severità con una formula che vale citare: rileva gli errori clamorosi, per esempio un luogo di incontro impossibile, mentre non rileva l'incoerenza fine che lo strumento della comunità trova. La conseguenza dichiarata è che un esemplare a cui sia stata cambiata la natura è considerato legale per Home e non legittimo per lo strumento della comunità, e le due cose non sono in contraddizione perché non è la stessa domanda.

Il verificatore più severo di tutti in senso pratico non è un programma ma il gioco competitivo ufficiale, dove la fonte avverte che un esemplare alterato viene segnalato e comporta la squalifica.

Ne discende una distinzione che il progetto aveva già formulato per altra via e che qui trova la sua espressione operativa: *legale* e *legittimo* non sono sinonimi, e un membro della comunità lo dice in una riga che vale come sintesi di tutta questa sezione, cioè che è abbastanza evidente che quegli esemplari non siano legittimi anche quando sono legali per entrare in Home (likeguz, 2025-11-05).

### 2. La posizione dell'autore degli strumenti, e la sua evoluzione

Vale ricostruirla nel tempo, perché il progetto avrebbe potuto citare l'affermazione sbagliata leggendo il canale in un punto qualunque.

Nel 2024 la posizione era negativa e articolata su una distinzione fra creare e ottenere. Un esemplare scritto direttamente nella scatola del deposito non si trasferisce in Home; si trasferiscono invece i leggendari ottenuti dai titoli di accesso alle isole, perché in quel caso il codice produce l'oggetto e l'esemplare resta ottenuto per via di gioco e non creato (mankeymite, 2024-07-17 e 2024-10-14). Gli esemplari dell'Isola Miraggio non si trasferiscono, perché non nascono da un evento che li renda legittimi (2024-11-28). E su un incontro costruito che non corrisponda a una casella di incontro valida, l'aspettativa dichiarata è che il servizio lo rilevi (2025-03-07), aspettativa ribadita nel 2026 su un caso concreto (2026-03-15).

Nel 2025 la posizione cambia, e cambia perché cambia lo strumento. Con lo scrittore in base sessantaquattro di Mettrich diventa possibile comporre il dato completo di un esemplare in quattordici nomi di scatola, e l'autore annuncia un esemplare da evento ricreato interamente dentro Smeraldo senza il disco supplementare e senza scambi, dichiarandolo trasferibile in Home (mankeymite, 2025-07-30).

Nel 2026 la posizione è enunciata nella forma più netta, e va citata perché è la risposta diretta alla domanda dello Studio 01: mentre l'allestimento è un glitch, l'esemplare prodotto con lo scrittore può essere una copia identica di uno legittimo, e né il gioco né il servizio possono distinguerli (mankeymite, 2026-03-08).

La lettura corretta di questa evoluzione non è che l'autore abbia cambiato idea, ma che le due affermazioni riguardano due cose diverse. Un esemplare costruito male, con un incontro impossibile o una corrispondenza rotta, è rilevabile e viene rilevato. Un esemplare costruito bene, i cui campi sono tutti quelli di un esemplare reale, non è distinguibile perché non c'è nulla da distinguere. La differenza fra i due casi è interamente nella qualità della costruzione, ed è precisamente ciò che il confronto sul corpus documentato nello Studio 03 del track degli eventi ha reso verificabile.

### 3. Il tracciatore di Home, che è la forma concreta dell'informazione di provenienza

Lo Studio 02 aveva stabilito che il servizio conserva l'informazione della via di ingresso e che essa si manifesta come marchio di origine. Il canale aggiunge un secondo meccanismo che il progetto non conosceva e che ha conseguenze diverse.

A ogni esemplare che entra in Home viene assegnato un identificativo univoco di tracciamento. La conseguenza riferita è che un esemplare clonato prima di entrare in Home non è distinguibile, mentre un esemplare che entra, riceve il tracciatore e viene clonato dopo risulta segnalato (farrise, 2025-10-13). Che sia un ostacolo reale e non una nozione lo dice il fatto che qualcuno ne auspichi apertamente l'aggiramento (official.raidenmei, 2026-08-14).

Il 2026-09-01, lo stesso giorno, una seconda fonte indipendente ha descritto il medesimo meccanismo in modo più esteso, e la sua sintesi sta in `generation-from-switch/generation-from-switch.md`, Studio 01, sezione 2. Le due fonti non si citano fra loro, hanno autori diversi e distano un anno, e concordano: su una materia che il titolare del servizio non documenta, questo è il grado di fiducia massimo ottenibile e resta il quinto livello. La seconda fonte aggiunge il fatto che rende il tracciatore non aggirabile: non è un campo del dato ma un riferimento a un archivio che sta dall'altra parte, quindi un identificativo scritto a mano con un editor viene rilevato come falso perché il servizio non lo ha mai emesso.

Da quella descrizione l'altro studio ricava una distinzione che va portata anche qui, perché è favorevole alla via composta e sfavorevole a un'altra cosa. Il tracciatore non ostacola un esemplare che entri in Home per una porta vera, perché il servizio glielo assegna in quel momento come lo assegnerebbe a qualunque altro; ostacola la duplicazione dopo l'ingresso, che è rilevabile, e la fabbricazione di esemplari che potevano esistere soltanto attraversando Home, categoria in cui la fonte colloca gli esemplari dell'epoca della console a doppio schermo.

Per l'obiettivo di questo progetto la conseguenza va enunciata perché è più severa di quella dei marchi. Il marchio dice da quale porta un esemplare è entrato, ed è un dato statico. Il tracciatore rende ogni esemplare depositato identificabile in modo persistente, il che significa che l'esame non avviene una volta al momento dell'ingresso ma resta possibile per sempre. Due membri, indipendentemente, aggiungono la clausola che ne discende: la valutazione corrente è che quegli esemplari siano legali per Home, e la aggiungono entrambi con l'avvertenza che questo potrebbe cambiare in futuro (farrise, 2026-01-26 e 2026-05-19).

Questa è la formulazione più esatta del rischio per un obiettivo di collezione da tenere per tutta la vita, ed è diversa da quella dello Studio 01. Il rischio non è un cancello da superare una volta, ma un'esposizione permanente: ciò che oggi passa resta identificabile domani, e la regola con cui verrà esaminato domani non è quella di oggi.

### 4. La via composta esiste, non è un'inferenza, e non richiede lo scambio in rete

Lo Studio 01, nella sezione terza, proponeva una via composta e la marcava come inferenza del progetto non sostenuta da alcuna fonte. Va rimossa quella marca, perché la fonte esiste e la via è più semplice di come il progetto l'aveva immaginata.

L'autore degli strumenti la descrive così: per la terza generazione si può ancora trasferire in Home ricreando una copia perfetta dell'esemplare dentro la versione per console moderna di Rosso Fuoco e Verde Foglia tramite l'esecuzione di codice, dopo averne letto il valore di personalità e gli altri dati, ricostruendolo per esempio con il suo costruttore, e inviandolo a Home da là; aggiunge che per un registro vivente è un procedimento lungo (mankeymite, 2026-08-15).

Le differenze rispetto alla versione che il progetto aveva ipotizzato sono due e vanno registrate perché semplificano. La prima è che non serve lo scambio via rete locale: l'esemplare non viene trasferito nella versione su console, viene ricostruito dentro di essa. La seconda è che il presupposto non è possedere un canale di comunicazione ma possedere i dati, cioè avere letto la cartuccia originale, che è precisamente ciò che il lettore in arrivo consente.

Va detto che l'altra via, quella dello scambio, esiste anch'essa ed è nominata dalla medesima fonte con il nome del suo progetto: si tratta di trasferire file di struttura direttamente da un calcolatore alla console, e la fonte ne elenca i requisiti come Linux, Python, le chiavi del firmware della console e un adattatore compatibile, osservando che l'allestimento è più impegnativo; aggiunge che il costruttore può produrre il file da trasferire, e che per questa via non serve alcun codice (mankeymite, 2026-08-27). È il track dello scambio di questo progetto, riconosciuto dall'esterno, e su un punto il progetto è più aggiornato della fonte: il requisito di Linux è decaduto per ADR-015, perché esiste un demone che porta lo stack senza fili di Linux su Windows.

### 5. L'esecuzione di codice funziona sulla versione per console moderna

È il fatto che rende praticabile la via della sezione precedente, e il canale lo documenta come pratica corrente e non come possibilità. All'annuncio della riedizione, il 2026-02-20, la reazione della comunità fu chiedersi se la tecnica vi funzionasse e l'autore stesso ne dubitava. La risposta, nei mesi successivi, è affermativa: esistono guida e video dedicati all'allestimento sulle versioni per la console corrente e per il suo successore, i membri riferiscono di averlo fatto, e la conferma sintetica è che l'esecuzione di codice e lo scrittore in base sessantaquattro funzionano su quella piattaforma (ares4kt, 2026-08-16).

Due particolari operativi vanno registrati perché non sono deducibili e cambiano quale codice si usa.

Il primo è che i codici non sono gli stessi delle cartucce. La riedizione applica un filtro sulle parole vietate ai nomi delle scatole, e quel filtro sposta le sequenze digitabili: il generatore ha quindi opzioni distinte per la versione su cartuccia e per quella su console, e l'autore ha dovuto aggiungerle proprio per questo (mankeymite, 2026-06-03; e, sul fatto che un codice per la cartuccia non funzioni sulla console, 2026-08-01).

Il secondo è che quel filtro non è noto con esattezza nemmeno all'autore degli strumenti, il quale dichiara che l'elenco usato dal suo costruttore non è quello che il titolare impiega sulle immagini per console, che non ne ha trovato uno che corrisponda, e che il proprio è stato costruito accumulando i casi incontrati (mankeymite, 2026-08-12). È una ammissione che vale conoscere prima di fidarsi, e conferma per via indipendente ciò che il confronto sul codice del costruttore aveva già mostrato sulla sua tabella dei caratteri: alcune delle sue tabelle sono ricostruzioni empiriche e non dati verificati.

### 6. Il calendario, con una attesa e una avvertenza

Il canale porta due elementi di calendario che il progetto non aveva e che vanno tenuti distinti per grado di certezza.

Il primo è verificato dai fatti: la riedizione per console moderna dei due titoli è uscita, l'esecuzione di codice vi funziona, e da ottobre 2026 quei titoli si collegheranno a Home.

Il secondo è un'attesa della comunità e non un annuncio letto dal progetto su fonte ufficiale, e va etichettato come tale. Si attende una riedizione dei titoli di Hoenn, cioè Rubino, Zaffiro e Smeraldo, per la medesima console: più membri la danno per imminente, l'autore di uno degli strumenti dichiara di non poter adattare i propri payload prima di avere le immagini, un altro osserva che gli esemplari di Hoenn diventerebbero legali una volta portati i giochi, e un terzo aggiunge che a quel punto sarebbe possibile scambiare un esemplare di Hoenn verso la riedizione già uscita. Il progetto non ha verificato alcuna di queste affermazioni su fonte ufficiale e non le adotta come pianificazione: le registra come attesa della comunità, che è un dato sul contesto e non sul calendario.

L'avvertenza è dell'autore degli strumenti ed è la ragione per cui l'attesa conta: si chiede se convenga astenersi dall'usare il codice che completa il registro nazionale finché una riedizione di Hoenn non sia uscita, per possibili problemi con Home (mankeymite, 2026-08-27). È lo stesso genere di prudenza che questo progetto ha adottato in ADR-021 sulla porta di ottobre, formulata da chi conosce gli strumenti meglio di chiunque, e conferma che la cautela non è eccessiva.

### 7. La dimensione del problema, in un numero

Un dato pratico chiude questa nota e riguarda l'obiettivo di collezione più che la tecnica. L'autore degli strumenti, consegnando a un membro un documento per tenere traccia degli esemplari da distribuzione, ne dichiara il numero: sono quattrocento, e aggiunge il commento che vale come pianificazione, cioè che conviene scegliersene alcuni perché altrimenti non si finisce prima della chiusura del servizio di deposito (mankeymite, 2026-08-13).

Il progetto deve prendere quel numero per quello che è, cioè una dichiarazione di quinto livello non verificata, e insieme trarne la conseguenza che non dipende dalla sua esattezza: l'insieme completo delle distribuzioni di evento non è raggiungibile nel tempo che resta, quindi una selezione è necessaria e va fatta scegliendo invece di essere subita quando il tempo finisce. È l'informazione che mancava alla decisione sul profilo di collezione registrata in `pending.md`, e la rende meno astratta: non si tratta soltanto di dichiarare quali dimensioni contare, ma di ordinare per priorità dentro una dimensione che non si può esaurire.

### 8. Che cosa resta aperto, dopo questa nota

Se le tre severità della sezione uno siano descritte correttamente da una fonte di quinto livello. Sono testimonianze concordi di più membri, alcune ripetute a distanza di mesi, e questo è il massimo che quel livello possa dare; la verifica su fonte superiore non esiste, perché il titolare del servizio non pubblica i propri criteri.

Se il tracciatore della sezione tre sia ciò che il progetto ha chiamato informazione di provenienza oppure un secondo meccanismo distinto dai marchi di origine. Le fonti li nominano separatamente e non li mettono in relazione.

Se la riedizione di Hoenn attesa dalla comunità esista. Va verificata su fonte ufficiale prima di entrare in qualunque pianificazione, e fino a quel momento resta un'attesa.

Se il numero quattrocento della sezione sette sia esatto, e come si rapporti alle centosettantasette voci del catalogo generato dal track degli eventi. Le due cifre contano probabilmente cose diverse, e sapere quali è il presupposto per ordinare una selezione.

## Decisioni

ADR-020 apre il track insieme a [[generation-from-switch]] con una sola decisione di perimetro per entrambi, dichiarata aperta. ADR-021 corregge la scadenza dopo l'annuncio di ottobre ma non la pianificazione, e ADR-023 chiude il confronto fra le due vie. Il testo sta in [[decisioni]].

## Collegamenti

Concetti: [[tecniche-di-trasferimento]], [[provenienza-ed-eventi]]. Track: [[recreate-pokemon-distributions-events]], [[generation-from-switch]], [[pokemon-gen12-gen3-bridge-original-hardware]], [[pokedex-home-completo]].
