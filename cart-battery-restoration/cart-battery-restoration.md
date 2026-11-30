# Sottoprogetto: conservazione del supporto e sostituzione della batteria

Sostituire la batteria tampone delle cartucce di prima e seconda generazione, cominciando da Rosso e Argento, conservando il salvataggio che vi si trova. Il track nasce il 2026-09-01 su richiesta dell'utente e serve l'obiettivo dichiarato del progetto per una via che nessuno degli altri track copre: gli altri spostano un esemplare, questo evita che l'esemplare scompaia prima che qualcuno lo sposti.

Sostituisce la pila tampone delle cartucce di prima e seconda generazione, conservando il salvataggio dove ce n'è ancora uno. È il solo track la cui scadenza non è su un calendario ma nella carica residua di una pila saldata negli anni Novanta: quando finisce, il salvataggio non si degrada ma cessa di esistere. Aperto il 2026-09-01, evita che gli esemplari scompaiano prima che qualcuno li sposti.

## Dove siamo

Al 2026-11-30 la scheda [[contesto/sub-cart-battery]] dà il runbook scritto e la diagnosi conclusa il 2026-09-01; l'[[memoria/index|indice di stato]] non ne porta novità. Il runbook è lo Studio 01 di questo documento. La pila di Smeraldo è esaurita e per questo l'orologio interno della cartuccia è stato rimandato.

## Che cosa conta

Un salvataggio perduto per esaurimento della pila non si recupera: la memoria è volatile e i bit non sono danneggiati ma assenti. Tutto ciò che si può fare va fatto prima, e la finestra si chiude senza preavviso. Su Rosso e Argento si è già chiusa: la diagnosi del 2026-09-01 ha constatato che i due salvataggi sono perduti, e l'operazione sulle cartucce diventa di rischio basso.

Il risultato più importante riguarda il rischio. Il lettore del progetto, nella revisione a tensione controllata dal software, parte a 3,3 V, e inserire una cartuccia di seconda generazione in quella condizione può cancellarne il salvataggio prima di ogni backup. Il 2026-09-15 la domanda è stata chiusa sul sorgente di FlashGBX: la modalità Game Boy Advance scrive 3,3 V, la modalità Game Boy scrive 5 V, e il LED «Mode» è blu a 3,3 V e rosso a 5 V, quindi la modalità si legge a vista prima di inserire la cartuccia. Lo stesso giorno il lettore è stato validato su una cartuccia di prova (vedi [[hardware]]).

## Perché è un track a sé, e perché ha una scadenza che non si legge sul calendario

Gli altri sette track hanno una scadenza esterna o nessuna. Questo ne ha una che non è annunciata da nessuno e non è la stessa per due cartucce diverse: la carica residua di una pila al litio saldata dentro una cartuccia nel 1998. Quando finisce, il salvataggio non si degrada e non si corrompe: cessa di esistere, e nessuno strumento lo recupera. Il track esiste perché quella è la sola perdita, fra tutte quelle che questo progetto affronta, che non si può rimediare dopo.

La sua materia non è un formato di dati e non è un protocollo, ed è la ragione per cui non sta dentro un altro track. È il supporto fisico: una memoria statica volatile, una pila che la tiene alimentata quando la console è spenta, e due saldature. Il ponte fra generazioni legge quei salvataggi, la correzione di Smeraldo li scrive, e nessuno dei due si occupa di ciò che li tiene in vita.

## La domanda dell'utente, e la risposta

La domanda era se si possa riprendere un salvataggio dopo il guasto della batteria. La risposta è no, e va data senza attenuazioni perché una speranza mal fondata fa perdere il tempo che serve alla sola azione utile. Il salvataggio vive in una memoria che perde il contenuto quando perde l'alimentazione: quando la pila non tiene più la tensione di ritenzione, i bit non sono danneggiati ma assenti, e non esiste strumento, servizio o laboratorio che li ricostruisca.

Ciò che si può fare è tutto prima, e la finestra si chiude in silenzio. Le tre cose che contano stanno nello Studio 01 di questo documento: come sapere quanta finestra resta, come estrarre il salvataggio finché c'è, e come rimetterlo dentro dopo la sostituzione. Su una delle due cartucce, quella di seconda generazione, esiste anche un segnale d'allarme che il gioco stesso mostra, e riconoscerlo è la differenza fra arrivare in tempo e non arrivare.

## Che cosa contiene

Lo Studio 01 di questo documento è il documento da leggere, ed è un runbook e non uno studio: contiene la diagnosi dello stato della pila, la procedura di estrazione con il lettore, il trabocchetto di tensione che può cancellare il salvataggio prima che si sia fatto alcun backup, la sostituzione, e il ripristino con il seguito specifico della seconda generazione.

Non c'è codice. Gli strumenti sono quelli che il progetto ha già, cioè il lettore di cartucce con il suo software, e per la parte di seconda generazione l'editor di salvataggi che il registro delle fonti già elenca.

## Il punto che governa il track

L'operazione è irreversibile due volte, e vale distinguerle perché si prevengono in modi diversi. La prima irreversibilità è quella comune a tutto il progetto, cioè che una scrittura sbagliata sovrascrive. La seconda è propria di questo track e non ha analogo altrove: staccare la pila mentre la memoria dipende da essa cancella il contenuto nell'istante in cui il contatto si apre, e nessun backup fatto dopo serve a nulla. Da qui l'ordine dei passi, che non è una preferenza ma un vincolo: prima si estrae, poi si verifica ciò che si è estratto, poi si tocca il ferro.

## Perimetro

Vale tutto ciò che `.claude/rules/hardware-and-perimeter.md` prescrive, e in particolare il backup in doppia copia su percorsi distinti prima di ogni scrittura, e il read-back verificato dopo.

Un punto è specifico di questo track e va dichiarato qui. La saldatura è un'operazione manuale che l'agente non può eseguire né osservare, e su una cartuccia posseduta da vent'anni l'errore non è un file da riscrivere ma una piazzola di rame staccata. La procedura dichiara dove finisce l'assistenza tecnica e dove comincia una decisione dell'utente fra farlo da sé e affidarlo a chi lo fa di mestiere, che nella comunità del lettore è un servizio corrente e costa meno di una cartuccia.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| la diagnosi, l'estrazione, la sostituzione e il ripristino | lo Studio 01 di questo documento |
| il formato dei salvataggi che si estraggono, byte per byte | `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md`, sezioni 3 e 4 |
| il lettore, i driver e la porta seriale | `.claude/context/sub-smeraldo-save-fix.md` e `docs/22-strumenti.md` |
| il protocollo di verifica su hardware reale | `.claude/context/dev-testing.md` |
| le fonti di questo track, con il livello di affidabilità | `SOURCES.md` alla radice, colonna BAT |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-cart-battery.md` |

Lo stato canonico del track vive nella scheda, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`. Questo file dice cos'è il sottoprogetto; quelli dicono a che punto è.

## Studio 01: la batteria tampone, la ritenzione, e la finestra che si chiude in silenzio

Questa nota è un runbook e non uno studio, e la differenza è che ogni sua affermazione deve essere eseguibile o scartata. È scritta il 2026-09-01 e le sue fonti sono di due tipi: la documentazione del produttore del lettore per la parte di procedura, e la testimonianza di campo del canale di assistenza di quel produttore per la parte di diagnosi e di trabocchetti, che nessuna documentazione scrive perché nessun produttore documenta i modi in cui il proprio strumento distrugge un dato. Quel canale è stato esportato il 2026-08-31 e conta cinquantaquattromilasettecentocinquantuno messaggi; le testimonianze citate qui sono state selezionate per filtro e sono attribuite al loro autore, secondo la disciplina che il progetto si è data sul materiale di terzi.

### 1. Che cosa tiene in vita un salvataggio, e perché muore

Una cartuccia di prima e seconda generazione conserva il salvataggio in una memoria statica ad accesso casuale, che è volatile: mantiene il contenuto soltanto mentre è alimentata. Quando la console è accesa l'alimentazione viene dalla console; quando è spenta viene da una pila al litio a bottone saldata sulla scheda della cartuccia. Non c'è nulla di ridondante e non c'è nulla di persistente: quella pila è l'unica cosa che sta fra un salvataggio di vent'anni e il nulla.

Ne discende il modo in cui la perdita avviene, e va enunciato con precisione perché la parola sbagliata suggerisce una speranza che non esiste. Il salvataggio non si corrompe e non si degrada progressivamente: la memoria ha una tensione minima di ritenzione, e quando la pila scende sotto quella soglia il contenuto cessa di esistere. I bit non sono danneggiati, sono assenti. Nessuno strumento li ricostruisce, nessun servizio di recupero dati li estrae, e la risposta alla domanda se si possa riprendere un salvataggio dopo il guasto della batteria è no.

Sulla soglia esiste una testimonianza numerica, e vale citarla perché trasforma una nozione in una misura: la tensione di ritenzione tipica dei chip impiegati sta fra 1,8 e 2 volt, e chi la riporta aggiunge che oltre quel punto si opera fuori specifica e che conviene sostituire la pila già quando la si misura sui due volt e qualcosa (AlexiG, canale del produttore). Una pila nuova di quel tipo dà circa tre volt. Il margine fra tre e due volt è tutta la finestra, e non si consuma in modo lineare né prevedibile.

### 2. La differenza fra la prima e la seconda generazione, che decide l'ordine delle operazioni

Le due cartucce che questo track deve trattare non sono nella stessa condizione, e trattarle nello stesso ordine sarebbe un errore.

In prima generazione la pila alimenta soltanto la memoria. Il consumo è quello della ritenzione, che è minuscolo, ed è la ragione per cui esistono cartucce del 1998 il cui salvataggio è ancora là: una testimonianza del canale riferisce esattamente questo caso, un salvataggio d'infanzia sopravvissuto perché la pila ha tenuto (JstKillMe).

In seconda generazione la stessa pila alimenta anche l'orologio in tempo reale, che è un carico attivo e non una ritenzione. La conseguenza è che quelle cartucce si scaricano molto più in fretta, e la testimonianza del canale lo dice nella forma più utile, cioè come diagnosi a distanza: se una cartuccia di seconda generazione non ha mai avuto la pila sostituita, è probabile che sia già finita per via dell'orologio e che il salvataggio sia già perduto (NightmareJoker2).

Ne segue l'ordine operativo, che è l'unica raccomandazione di priorità di questa nota: si comincia dalla cartuccia di seconda generazione, perché è quella la cui finestra è più vicina alla chiusura, e non da quella di prima, che statisticamente ne ha di più.

### 3. Il segnale d'allarme della seconda generazione, e come non leggerlo male

I giochi di seconda generazione mostrano un messaggio quando il controllo sull'orologio in tempo reale fallisce, e la dicitura dice che la batteria interna si è esaurita, che il gioco si può giocare ma che gli eventi legati al tempo non avverranno più.

Quel messaggio va trattato come un allarme e non come un verdetto, e le due letture sbagliate sono simmetriche. Non è la prova che il salvataggio sia perduto, perché l'orologio è un carico maggiore della ritenzione e può cedere prima; e non è la prova che il salvataggio sia al sicuro, perché la tensione è un continuo e non un interruttore. La sola conclusione corretta è operativa: se quel messaggio compare, la finestra è nella sua fase terminale e l'estrazione va fatta subito, prima di qualunque altra cosa, compresa la lettura del resto di questa nota.

### 4. La diagnosi, in due prove che costano nulla

La prima prova non richiede alcuno strumento e viene da chi assiste su quel canale (Lesserkuma). Si crea un salvataggio nuovo sulla cartuccia, si spegne, si attende almeno cinque minuti, si riaccende e si guarda se il salvataggio c'è ancora. Se non c'è, la pila è finita. La ragione per cui l'attesa deve essere di minuti e non di secondi è che una pila agonizzante mantiene il contenuto per un tempo breve dopo lo spegnimento, e una prova fatta in dieci secondi darebbe un falso rassicurante.

Va detto quando questa prova si può fare e quando no, perché è il genere di dettaglio che rovina tutto. Si può fare soltanto su una cartuccia il cui salvataggio non interessa, oppure dopo che il salvataggio che interessa è già stato estratto e verificato. Creare un salvataggio nuovo su una cartuccia che porta il salvataggio da salvare significa sovrascriverlo, e su una cartuccia agonizzante è anche l'ultima operazione che quella pila vedrà.

La seconda prova richiede un multimetro e si fa a cartuccia aperta, misurando la tensione ai capi della pila. Tre volt e qualche centesimo è una pila sana; poco più di due volt è una pila alla fine della sua finestra; sotto i due volt si è già fuori specifica e ciò che è dentro la memoria è già perduto o lo sarà a breve. La misura va fatta senza rimuovere la pila, perché rimuoverla è precisamente l'operazione che cancella.

### 5. Il trabocchetto di tensione, che è il pericolo maggiore di tutta la procedura

Questa sezione va letta prima di collegare qualunque cosa, perché descrive un modo di perdere il salvataggio che avviene prima che si sia fatto alcun backup e senza che si sia premuto alcun pulsante.

Le cartucce di prima e seconda generazione funzionano a cinque volt, quelle della generazione successiva a tre virgola tre. Sul lettore di cartucce impiegato da questo progetto, nella revisione in cui la tensione è controllata dal software, l'interfaccia grafica parte in modalità della generazione successiva, cioè a tre virgola tre volt. Una testimonianza del canale riferisce che inserire una cartuccia di seconda generazione mentre il lettore è in quella modalità cancella il salvataggio, e aggiunge il dettaglio che rende il fatto pericoloso: avviene anche senza premere il pulsante di connessione (Reclaimer Shawn). La medesima testimonianza osserva l'asimmetria, cioè che la tensione della generazione precedente non danneggia i salvataggi della successiva mentre il contrario sì.

Il rimedio riferito dalla stessa fonte è una sequenza e non un'impostazione: si connette in modalità prima generazione con il lettore vuoto, si disconnette, si inserisce la cartuccia, e solo allora si connette.

La documentazione del produttore, citata sul canale nella sua formulazione originale, prescrive indipendentemente lo stesso ordine e aggiunge due regole che vanno rispettate insieme a quella. La prima è di selezionare la tensione corretta prima di inserire la cartuccia, e di verificare con il diodo luminoso dedicato che sia effettivamente quella. La seconda è di scollegare il cavo dal dispositivo prima di rimuovere la cartuccia, e non dopo. Da un intervento di chi produce il lettore risulta inoltre che sostituire una cartuccia con l'altra a dispositivo collegato non è raccomandato e può danneggiare il lettore stesso, e che questo sta nel manuale in una sezione che quasi nessuno legge (riferito da EchelonPrime).

Il criterio che ne discende, e che vale oltre questo caso, è che su un dispositivo dove la tensione è scelta dal software il valore predefinito non è mai una garanzia: si verifica sull'indicatore fisico, perché è l'unico testimone che non dipende dallo stesso software che potrebbe avere sbagliato.

Conferma di prima mano, letta il 2026-09-15 sul sorgente di FlashGBX (`FlashGBX/LK_Device.py`, metodo `SetMode`) invece che su una testimonianza di canale: selezionare la modalità Game Boy Advance nell'interfaccia fa scrivere al dispositivo il comando `SET_VOLTAGE_3_3V`, e selezionare Game Boy fa scrivere `SET_VOLTAGE_5V`. Non è quindi soltanto lo stato di partenza a essere a 3,3 V: scegliere GBA nel software lo riafferma esplicitamente. Resta DA VERIFICARE, perché nessuna fonte consultata lo conferma, a cosa corrisponda esattamente il LED etichettato "Mode" sul circuito della v1.4 Pro (acceso blu durante la prova del 2026-09-15, con la modalità GBA selezionata): se sia un indicatore di tensione o soltanto di dispositivo attivo. Il cartoncino informativo del produttore, consultato dall'utente, non tratta l'argomento.

Tentativo di verifica indipendente del 2026-09-15, con esito negativo sulle fonti e utile sul metodo. Sia i due manuali ufficiali (`GBxCart-RW-Manual-Rev40.pdf` e `-Rev25.pdf`, su `shop.insidegadgets.com`) sia la pagina prodotto dello stesso sito hanno rifiutato la richiesta con errore 403 sia dallo strumento locale sia dal recupero remoto della sessione: è lo stesso pattern già registrato nella regola sulle fonti non recuperabili per altri domini, il sito blocca l'accesso non da browser a prescindere da chi lo richieda. Il wiki di GitHub del produttore (`insidegadgets/GBxCart-RW`) esiste per dichiarazione ma non contiene pagine. La sola documentazione trovata online descrive con certezza soltanto le revisioni vecchie con switch fisico (v1.1/v1.2): LED 5V acceso per Game Boy/GBC, LED 3,3V acceso per Game Boy Advance; per le revisioni v1.3/v1.4 Pro confermano solo che il cambio è via software con LED che "cambiano colore o stato", senza specificare quali colori.

Va però registrata una precisazione che cambia la rilevanza pratica della domanda. Il rischio catastrofico che questa sezione documenta è asimmetrico e specifico: è l'inserimento di una cartuccia di **seconda generazione** (GBC, nativa a 5 V) mentre il lettore è in modalità terza generazione (3,3 V). Nessuna fonte qui raccolta descrive un rischio equivalente per una cartuccia di **terza generazione** (GBA) inserita mentre il lettore è correttamente in modalità terza generazione: è la condizione operativa normale, non un caso limite. Il Rubino, in altre parole, non è nella categoria di cartuccia per cui questa sezione mette in guardia.

La verifica che chiude la domanda senza bisogno di alcuna fonte esterna è un esperimento a rischio zero, proposto ed eseguibile subito: con il lettore collegato e nessuna cartuccia inserita, alternare la selezione del Platform Mode fra Game Boy e Game Boy Advance nell'interfaccia e osservare se il LED "Mode" cambia colore o stato fra le due scelte. Se cambia, il suo comportamento è correlato alla modalità (che sappiamo con certezza dal sorgente corrispondere a 5 V o 3,3 V) ed è quindi decifrato empiricamente, sul proprio dispositivo, senza attendere una fonte terza.

RISOLTO il 2026-09-15, con l'esperimento appena descritto, eseguito dall'utente e osservato su foto e video del dispositivo, poi eliminati per non lasciare materiale ridondante. Il LED "Mode", accanto al connettore USB-C, è **blu in modalità Game Boy Advance (3,3 V)** e **rosso in modalità Game Boy (5 V)**, con un breve lampeggio delle altre spie durante il cambio. È un LED multicolore, non un semplice indicatore di attività, e la sua lettura non richiede più alcun manuale: sul Rubino, con "Game Boy Advance" selezionato, il LED "Mode" acceso blu è la conferma indipendente dal software che la regola di questa sezione richiede. Va anche corretta una lettura del 2026-09-15 stesso: FlashGBX mostra un avviso esplicito passando a modalità Game Boy ("Game Boy Advance cartridges must not be inserted in Game Boy mode. Doing so can break the cartridge"), quindi il rischio per una cartuccia GBA non è solo ipotetico ma dichiarato dal produttore del software; nessun avviso equivalente compare passando a Game Boy Advance, il che è coerente con l'asimmetria già registrata sopra.

Ulteriore corroborazione, letta dall'utente il 2026-09-15 sul manuale ufficiale `GBxCart-RW-Manual-Rev40.pdf` nonostante copra hardware fino alla v1.3 e sia quindi superato per la v1.4 Pro: pagina 4 dichiara esplicitamente che dalla board v1.3 in avanti la tensione è controllata dal software scegliendo GB o GBA mode nell'interfaccia, e che collegando il cavo si deve accendere "the correct voltage LED", senza nominarne il colore. Non aggiunge un dato nuovo rispetto a quanto già verificato empiricamente, ma conferma che il principio è quello giusto. Lo stesso manuale raccomanda di verificare ROM e salvataggi apribili in un emulatore (BGB per Game Boy, VisualBoyAdvance per Game Boy Advance) come controllo aggiuntivo dopo il backup: un'idea utile da tenere per la verifica del salvataggio del Rubino, oltre al confronto byte per byte già previsto.

### 6. L'estrazione, e la verifica di ciò che si è estratto

L'estrazione del salvataggio è l'operazione che apre la finestra invece di chiuderla, e va fatta per prima. La sequenza, che incorpora la sezione precedente, è questa.

Si collega il lettore al calcolatore e si porta l'interfaccia nella modalità della prima generazione, verificando l'accensione del diodo corrispondente. Si disconnette. Si inserisce la cartuccia. Si connette e si legge il salvataggio.

Sulla verifica di ciò che si è ottenuto vale la regola generale del progetto, cioè che un'operazione riuscita secondo il software non è un'operazione verificata, e in questo caso esiste un modo diretto di verificarla che una testimonianza del canale illustra per contrasto: chi ha estratto un salvataggio di duecentocinquantasei byte da una cartuccia giocata per vent'anni ha sospettato correttamente che non fosse il suo salvataggio, e ha chiesto prima di sovrascrivere qualcosa (Sonofskywalker3). La verifica giusta è quindi in due parti. La prima è la dimensione, che deve corrispondere a quella attesa per quel titolo e non a un frammento. La seconda è aprire il file estratto in un emulatore, o negli strumenti di questo progetto, e riconoscervi la propria partita: il nome dell'allenatore, il numero di medaglie, ciò che si ricorda di avere avuto in squadra.

Il salvataggio verificato va poi in doppia copia su due percorsi distinti, secondo la norma del progetto, e questo è il momento in cui la parte irreversibile della procedura diventa sicura. Nessuna delle due copie entra nel repository.

### 7. La sostituzione, e dove finisce l'assistenza tecnica

Sul componente il progetto ha una risposta di campo e una regola. La risposta di campo è che le cartucce di questa famiglia usano una pila da tre volt del formato CR2025, e che il formato CR2032, un poco più spesso, funziona ugualmente purché sia della variante con le linguette (orangeglo, makho, sul canale del produttore); su altre famiglie di cartucce compaiono i formati CR1616 e CR1620, e una testimonianza riporta il CR1616 nella scheda tecnica di una cartuccia specifica (Ender). La regola che ne discende è la sola cosa da ricordare: il valore si legge sulla pila che sta dentro la cartuccia, prima di ordinare, e non su una guida, perché le revisioni di scheda differiscono e una guida non sa quale sia la propria.

Su come collegarla, il principio fisico non ammette scelta: una pila a bottone non si salda sul corpo, perché il calore necessario la fa sfiatare e nel caso migliore la rovina. Le due vie legittime sono saldare le linguette che chi l'ha prodotta ha già fissato alla pila, oppure saldare un porta-pila e inserirvi una pila nuda.

Fra le due questo progetto ha scelto il porta-pila il 2026-09-01, e la ragione va scritta perché non è di comodità immediata. Saldare le linguette risolve una volta e ripresenta il problema fra quindici anni nella medesima forma, cioè con un saldatore su una scheda invecchiata di altri quindici anni; il porta-pila sposta la saldatura una volta sola e rende ogni sostituzione successiva un gesto a mani nude. Su cartucce che si intende conservare per decenni, il criterio corretto non è il costo del primo intervento ma il numero totale di interventi sul rame, e il porta-pila lo porta a uno.

Ne discende un dettaglio d'acquisto che rovescia la raccomandazione consueta: con il porta-pila la variante a linguette non serve, e servono pile nude del formato corretto, che sono anche più facili da trovare. Va invece verificata prima dell'acquisto una cosa che nessuno pensa a verificare, cioè che l'altezza del supporto stia nello spazio che il guscio della cartuccia lascia sopra la scheda. Una testimonianza del canale segnala anche che la lega con piombo è più facile da lavorare per chi non lo fa di mestiere, e che il flussante aiuta più di quanto si pensi (xukkorz).

Qui finisce l'assistenza che questo progetto può dare, e va dichiarato invece di essere aggirato. La saldatura è manuale, l'agente non la esegue e non la osserva, e su una cartuccia di vent'anni l'errore non è un file da riscrivere ma una piazzola di rame staccata dalla scheda. Esiste un'alternativa corrente e va nominata perché è ragionevole: nella comunità del lettore il servizio di sostituzione con prova e spedizione di ritorno è offerto per una cifra dell'ordine dei venti dollari (imod.systems, con un commento di Lucy che la giudica un buon prezzo), cioè meno di quanto costi una cartuccia di quei titoli. La scelta fra farlo da sé e affidarlo è dell'utente; ciò che non è una scelta è farlo prima di avere estratto e verificato il salvataggio.

Una testimonianza va riportata come contro-esempio e non come pratica: chi ha rimosso la pila facendo leva e ha fissato la nuova con nastro isolante racconta di averlo fatto e di volerlo rifare come si deve ora che ha gli strumenti (gokumon). Funziona finché il contatto tiene, e il giorno in cui non tiene il salvataggio è perduto senza preavviso.

### 8. Il ripristino, e il seguito che riguarda la sola seconda generazione

Rimessa la pila, la cartuccia è di nuovo in grado di conservare un salvataggio, e il salvataggio estratto si riscrive con lo stesso lettore. Vale la norma del progetto sul read-back: dopo la scrittura si rilegge e si confrontano i byte, e soltanto dopo si accende la console per il controllo di aspetto, che è la terza verifica e non la prima.

Sulla seconda generazione la procedura non finisce qui, e questa è la parte che chi la salta scopre giorni dopo. Con la pila nuova l'orologio in tempo reale riparte, ma il salvataggio conserva l'istante in cui l'orologio si era fermato, e tutto ciò che nel gioco dipende dal tempo trascorso resta ancorato a quell'istante. Una testimonianza descrive il sintomo in modo riconoscibile: l'orologio scorre, ma ricaricando il salvataggio l'ora torna sempre allo stesso valore, che è quello dell'ultimo salvataggio prima del guasto (Cari).

La sequenza completa la riporta un'altra testimonianza del canale, ed è in tre passi con due deroghe dichiarate (FexCollects). Si sostituisce la pila, cosicché l'orologio riparta. Si corregge nel salvataggio, con l'editor che il registro delle fonti già elenca, lo scostamento dell'ora, che il gioco fissa una volta sola all'inizio della partita. Si imposta l'orologio alla data corrente, cosicché gli eventi a durata si aggiornino. Il secondo passo si può omettere se non importa che l'orologio dentro il gioco sia corretto; il terzo si può omettere se non importa degli eventi a durata già avviati, perché quelli nuovi funzionerebbero comunque.

Va registrato che il medesimo problema esiste in terza generazione e che il progetto lo incontrerà sul track di Smeraldo: una testimonianza riferisce che la sostituzione della pila ha alterato i tempi di crescita delle bacche e la definisce un problema comune (Speedy77). Non è una novità di questa nota ma un rinvio: quando quel track arriverà alla scrittura, questa sezione è il posto dove la conoscenza è già.

### 10. La diagnosi su Rosso e Argento, arrivata il 2026-09-01

Le nove sezioni precedenti descrivono una procedura che presuppone una finestra aperta. Su queste due cartucce la finestra è chiusa, e il fatto va scritto qui invece di lasciare il runbook a suggerire che ci sia ancora qualcosa da salvare.

L'osservazione dell'utente è che entrambe le cartucce, all'accensione, offrono soltanto la voce per una partita nuova e non conservano il salvataggio che si crea. Le due parti dell'osservazione sono ciascuna sufficiente e insieme non lasciano margine. L'assenza della voce di continuazione significa che il gioco non trova alcun salvataggio valido; il fatto che un salvataggio nuovo non sopravviva allo spegnimento è la prova di ritenzione della sezione 4 già eseguita, con esito negativo. Le pile sono esaurite e i due salvataggi non esistono più.

Ne discendono quattro conseguenze, e la seconda è controintuitiva.

La prima è che su queste due cartucce non c'è nulla da estrarre e l'ordine dei passi della sezione 9 non si applica: l'estrazione precede la saldatura perché protegge un dato, e qui il dato non c'è. Resta utile leggere la cartuccia una volta prima di intervenire, ma per una ragione diversa, cioè verificare che la memoria del salvataggio risponda e che la cartuccia sia autentica, il che è informazione sulla cartuccia e non sul suo contenuto.

La seconda è che l'operazione diventa di rischio basso invece che alto. Ciò che rendeva delicata la sostituzione era la possibilità di cancellare un salvataggio nell'istante in cui il contatto si apre, e quella possibilità presuppone un salvataggio. Su una cartuccia già vuota la sostituzione ha per unico rischio quello meccanico della saldatura, che è reale ma è di natura diversa e non è irreversibile sul dato.

La terza è che il seguito sull'orologio della sezione 8 si semplifica per la cartuccia di seconda generazione. Quella sequenza serve a rimettere in ordine un salvataggio che conserva l'istante in cui l'orologio si era fermato; una partita nuova, iniziata dopo la sostituzione, fissa lo scostamento dell'ora al momento in cui la si comincia e non ha eventi a durata già avviati. Dei tre passi resta quindi il primo.

La quarta è la sola che riguarda l'urgenza, e sposta la priorità del track. Queste due cartucce non hanno più una finestra e possono attendere; le cartucce di prima e seconda generazione non ancora provate, se esistono, ne hanno una e non si sa quanto sia larga. La prova della sezione 4 va quindi applicata a tutte le altre prima di ogni altra cosa, ricordando il vincolo che la limita, cioè che si esegue solo su un salvataggio irrilevante oppure dopo l'estrazione di quello che conta. Su una cartuccia il cui salvataggio interessa, la prima operazione non è la prova ma l'estrazione.

Va enunciato senza giri di parole ciò che questa diagnosi significa per l'obiettivo del progetto. I salvataggi di prima e seconda generazione di queste due cartucce non sono recuperabili e non lo saranno: quanto vi era dentro è perduto in modo definitivo, e nessuna delle vie che il progetto studia lo riporta indietro, perché tutte spostano o costruiscono un dato che esiste e nessuna ricostruisce un dato che non esiste più. Ciò che resta possibile è rimettere le cartucce in condizione di funzionare e ricominciarvi a giocare, oppure ottenere per altra via gli esemplari di quelle generazioni che l'obiettivo di collezione richiede, dove per altra via si intendono le vie già studiate e non un recupero.

### 9. Che cosa resta aperto

Chiuso il 2026-09-01 dalla sezione 10: entrambe le cartucce hanno la pila esaurita e i salvataggi non esistono più. La domanda che resta al suo posto è se esistano altre cartucce di prima o seconda generazione non ancora provate, perché quelle sono le sole che abbiano ancora una finestra.

Quale sia il valore effettivo della pila dentro ciascuna delle due cartucce. Si legge sulla pila, e va letto prima di ordinare.

Chiuso il 2026-09-01: non esiste più. La previsione della sezione due, secondo cui una cartuccia di seconda generazione mai sottoposta a sostituzione ha con buona probabilità già perduto il salvataggio per via dell'orologio, si è verificata; e si è verificata anche sulla cartuccia di prima generazione, che secondo la stessa sezione avrebbe dovuto avere più margine.

Se lo scostamento dell'ora della seconda generazione si corregga con l'editor già in uso nel progetto oppure richieda un passaggio ulteriore. La testimonianza lo dà per fatto con quell'editor; il progetto non l'ha verificato. La domanda perde urgenza per la cartuccia di questo track, per la ragione della sezione 10, e la conserva per il caso in cui si recuperasse un salvataggio di seconda generazione da un'altra cartuccia.

## Decisioni

ADR-022 apre il track come la sola priorità dichiarata del progetto. ADR-061 rimanda l'aggiornamento firmware del GBxCart RW da L14 a L15 come non necessario per cartucce genuine. Il testo sta in [[decisioni]].

## Collegamenti

Oggetti: [[hardware]], [[cartucce-e-giochi]]. Concetti: [[metodo]], [[riserve-dei-salvataggi]]. Track: [[gba-save-extraction-smeraldo]], [[pokemon-gen12-gen3-bridge-original-hardware]].
