# Sottoprogetto: una Switch modificata per la fase Switch

Procurare e modificare una Nintendo Switch su cui eseguire codice non firmato, per gestire i salvataggi propri, produrre e giudicare con la libreria di PKHeX gli esemplari dei giochi per Switch e, per il track del trading, estrarre le proprie chiavi. Il track nasce il 2026-11-17 su richiesta del proprietario, mentre la banca del 3DS era ferma, per portare avanti in parallelo i lotti della fase Switch (ADR-133).

Cerca una Switch su cui gestire salvataggi propri e produrre gli esemplari dei giochi per Switch, con la memoria interna pulita per HOME; i lotti che ne vengono si sommano alla collezione. Aperto il 2026-11-17 (ADR-133), è l'ultimo track e serve la fase che segue la chiusura di Bank.

## Dove siamo

Al 2026-11-30 la scheda [[contesto/sub-switch-modding]] dà il track attivo, in attesa che il proprietario trovi una Switch del primo modello usata: non ne ha una, e deve mandare all'agente il numero di serie del candidato prima dell'acquisto. Nessun acquisto fatto. Vedi [[memoria/index|indice di stato]].

## Che cosa conta

Lo Studio 01 di questo documento, su fonti lette (NH Switch Guide e un controllo di patch del numero di serie), dice che senza saldare si modificano solo le Switch del primo modello con numero di serie anteriore alla correzione, mentre V2, Lite e OLED chiedono un modchip saldato. La guida di riferimento scelta dal proprietario il 2026-11-17 è la NH Switch Guide, salvata sotto `_notes/fonti/raccolte/`. Le chiavi della Switch sono nella categoria del materiale non ruotabile di [[metodo]]: non si incollano, non si allegano, non si versionano.

Restano due decisioni aperte: se la console nuova avrà un account Nintendo diverso o lo stesso, con la regola della console principale, e quali giochi per Switch servono alle 19 voci di `ELENCO-PRODUZIONE.md` che si completano su Switch.

## Perché è un track a sé

Gli altri track lavorano sul 3DS, sulle cartucce o sui formati. Questo riguarda un'altra console, con un altro perimetro di rischio: la memoria interna resta pulita per andare online e usare Pokémon HOME, il lavoro modificato vive su una copia del sistema nella microSD, e i ban si evitano per costruzione e non per fortuna. Le regole di `rules/hardware-and-perimeter.md` valgono anche qui: solo hardware posseduto, nessun salvataggio di terzi, le `prod.keys` trattate come segreti non ruotabili.

## I lotti di questa fase si sommano

Per decisione del proprietario del 2026-11-17 (ADR-133), gli esemplari prodotti per i giochi della Switch si aggiungono alla collezione come esemplari in più: non sostituiscono quelli già in HOME e non si contano al loro posto.

## Che cosa contiene

Lo Studio 01 di questo documento dice quali console si modificano senza saldare, come si controlla un usato prima di comprarlo, come si tiene separata la memoria pulita e che cosa serve oltre alla console. Le fonti stanno in `SOURCES.md`, sezione del 2026-11-17. La guida di riferimento, scelta dal proprietario il 2026-11-17, è NH Switch Guide: https://switch.hacks.guide/user_guide/getting_started.

## Studio 01: una Switch usata da modificare, per la fase Switch

> Studio del 2026-11-17, chiesto dal proprietario per portare avanti i lotti della fase Switch mentre la banca è ferma. Fonti lette da un subagente di lettura web lo stesso giorno, registrate in `SOURCES.md` nella sezione del 2026-11-17. Ciò che è letto e ciò che è inferito sono distinti in ogni paragrafo.

### Perché serve e che cosa si chiede alla console

La fase Switch (voce «da ricordare sempre» di `.claude/memory/pending.md`) chiede di gestire salvataggi propri, di produrre e giudicare esemplari con la libreria di PKHeX sui propri giochi e, per il track del trading, di estrarre le proprie `prod.keys`. Tutto questo richiede una console che esegua codice non firmato. La console non serve per la pirateria e non si usa per quello: valgono `rules/hardware-and-perimeter.md` e il divieto di salvataggi di terzi.

### Quali console si modificano senza saldare

Letto su NH Switch Guide, pagina «Getting started», consultata il 2026-11-17: solo il primo modello di Switch, con il processore Tegra X1 detto Erista, ha la vulnerabilità del bootROM che si sfrutta in modalità di ripristino (RCM) senza aprire la console, e solo nei numeri di serie prodotti prima della correzione. Switch V2 (HAC-001-01) e Switch Lite hanno il processore Mariko con il bootROM corretto e senza un modchip non si modificano; la pagina non nomina l'OLED, che per inferenza, e per una fonte secondaria, è nella stessa condizione. La tabella corrente della guida è questa; fonti più vecchie davano limiti un po' diversi e va usata la corrente.

| Prefisso | Non corretta fino a | Forse corretta fino a | Oltre |
|---|---|---|---|
| XAW1 | XAW10065000000 | XAW10120000000 | corretta |
| XAW4 | XAW40011000000 | XAW40012500000 | corretta |
| XAW7 | XAW70017500000 | XAW70030000000 | corretta |
| XAJ1 | XAJ10020000000 | XAJ10030000000 | corretta |
| XAJ4 | XAJ40044000000 | XAJ40083000000 | corretta |
| XAJ7 | XAJ70040000000 | XAJ70050000000 | corretta |
| XAW9, XAJ9, XAK | nessuna | potenzialmente corrette | corretta |

Lo strumento della comunità `ismyswitchpatched.com` è in linea (letto) e confronta prefisso e sei cifre con i dati raccolti su GBAtemp. Il thread originale di GBAtemp risponde 403 e non è stato letto. Le Switch europee hanno di norma il prefisso XAW o XAJ; quale delle due sia più frequente in Italia non è verificato.

Per una console corretta, una Lite o una OLED la guida sostiene un solo modchip, il Picofly, e dice che l'installazione richiede esperienza di microsaldatura, con il rischio di una console che non si avvia. Per chi non salda, la via sensata è una V1 non corretta, oppure un installatore di fiducia: è una conclusione dell'agente, non della guida.

### Come si compra senza sorprese

Letto su `ismyswitchpatched.com`, guida al numero di serie: il numero comincia con X e sta sull'etichetta bianca del bordo inferiore, vicino alla porta USB-C; sulla scatola si legge dall'etichetta del codice a barre. La guida della comunità consiglia di leggerlo anche in Impostazioni di sistema, Console, Informazioni sul numero di serie, che è più affidabile dell'etichetta. Al venditore si chiedono quindi tre foto: l'etichetta della console a fuoco, l'etichetta della scatola e la schermata del numero di serie; poi la versione del firmware e la prova che si accenda. Il controllo di un ban non ha una procedura documentata: una console bannata non accede ai servizi online, quindi si chiede al venditore se è mai stata modificata e, se si prova di persona, si apre l'eShop. È una cautela dell'agente.

Il prezzo è una stima e non una misura, presa da risultati di ricerca non aperti, e sta nel livello privato del progetto perché il controllo di anonimizzazione non ammette importi nei file tracciati. Le piazze sono Subito, eBay italiano e tedesco, Wallapop e Vinted. Un annuncio che dice «unpatched» senza la foto del numero di serie non vale.

### Ban e separazione delle memorie

Letto nelle FAQ della guida: i ban colpiti finora riguardano pirateria online, trucchi in rete, immagini del profilo personalizzate e installazione di applicazioni homebrew rilevate dalla telemetria, e la guida avverte che in futuro potrebbe toccare anche l'homebrew innocuo. L'emuMMC, cioè una copia del sistema sulla microSD, isola il lavoro modificato dalla memoria interna e, secondo la guida, toglie il rischio di ban; si consiglia 90DNS sulla copia. La memoria interna resta pulita e si avvia con il firmware originale per andare online. Nessuna fonte letta tratta Pokémon HOME su una console modificata: per inferenza HOME si usa soltanto dalla memoria interna pulita, mai dalla copia modificata.

### Che cosa serve oltre alla console

Letto nella stessa guida: un jig RCM per la guida del Joy-Con destro (gli oggetti di casa non sono supportati), un computer con un cavo USB dati per inviare il payload, una microSD da almeno 128 GB per l'emuMMC. Versioni correnti lette il 2026-11-17: Atmosphère 1.12.2, hekate 6.5.5, firmware 23.5.0 dell'11 novembre 2026. Le FAQ della stessa guida consigliano la microSD in FAT32 e dicono che una scheda da 32 GB o meno non basta né per il dump completo della memoria interna né per l'emuMMC. Copie locali delle fonti in `_notes/fonti/raccolte/switch-modding-2026-11-17/`.

### Come si cercano gli annunci

Il proprietario non ha una Switch del primo modello e la compra usata (2026-11-17). Gli annunci italiani si cercano a mano: il motore di ricerca dell'agente copre soltanto i siti americani e non indicizza Subito né eBay.it, e una ricerca del 2026-11-17 ha restituito solo annunci di eBay.com, OfferUp e Mercari. Le parole da cercare su Subito, eBay.it, eBay.de, Vinted e Wallapop sono «switch unpatched», «switch v1», «switch HAC-001», «switch 2017», «XAW1» e «XAJ1». Le ricerche di eBay si aprono già pronte con https://www.ebay.it/sch/i.html?_nkw=switch+unpatched e https://www.ebay.de/sch/i.html?_nkw=switch+unpatched, quelle di Vinted con https://www.vinted.it/catalog?search_text=switch%20unpatched.

Un annuncio si scarta in pochi secondi con due segni che non chiedono il numero di serie. Sul retro della console, la sigla HAC-001(-01) indica il secondo modello, con il processore corretto, che non si modifica senza saldare; serve la sigla HAC-001 senza il suffisso. La scatola interamente rossa è quella del secondo modello, come dicono le FAQ della guida («red box»). Se il primo controllo passa, si chiede il numero di serie e lo si confronta con la tabella sopra o con ismyswitchpatched: solo «non corretta» è un acquisto sicuro, «potenzialmente corretta» è una scommessa.

Il messaggio da mandare al venditore chiede le tre foto e una conferma, con queste parole: «Buongiorno, mi interessa la Switch. Mi può mandare una foto dell'etichetta bianca sotto la console con il numero di serie (inizia con X), una della scatola se c'è, e dirmi se la console è mai stata modificata o bannata? Grazie.» Un venditore che non manda il numero di serie non vende una console verificabile.

Per la modifica la console basta da sola, con un paio di Joy-Con qualunque per il jig: la base e i controller originali non servono. A parte servono un jig RCM, un cavo USB-C dati e una microSD da 128 GB in FAT32 comprata in un negozio e non su un sito di aste, come consiglia la guida.

### Domande aperte

CORREZIONE del 2026-11-17: l'agente aveva supposto che il proprietario avesse già una Switch del primo modello, perché gioca a Leggende Z-A; il proprietario ha precisato che non ha una Switch 1 e deve comprarla. Resta da decidere se la console nuova avrà un account Nintendo diverso o lo stesso, con la regola di una sola console principale: è da decidere prima di comprare, e il proprietario non ha Scarlatto né Violetto (pending, ADR-120).

## Studio 02: l'iniezione nei giochi per Switch senza portare in rete la console modificata

> Scritto il 2026-12-21 su domanda del proprietario, che il 2026-12-20 ha comprato Violetto e lo gioca sulla Switch 2, mentre la Switch del primo modello da modificare non è ancora comprata. La domanda: se Violetto si gioca sulla Switch 2, per lavorarci dalla console modificata bisogna portare quella in rete, e il rischio di ban torna. Ciò che è letto e ciò che è inferito sono distinti in ogni paragrafo; nessuna fonte nuova è stata letta per questo studio, salvo dove è detto.

### Il principio: il salvataggio non si sposta, si spostano i Pokémon

Inferito dallo studio 01. Il salvataggio di Violetto con cui il proprietario gioca resta sulla Switch 2, che va in rete, usa HOME e non esegue niente di modificato. La Switch modificata non riceve quel salvataggio e non ne ha bisogno: lavora su un salvataggio suo. Spostare il salvataggio da una console all'altra chiederebbe il trasferimento dei dati dell'utente, che passa dai server, oppure la copia dei salvataggi nel cloud, che i giochi Pokémon per Switch non hanno (verificato il 2026-12-10, `PARCHEGGIO-SWITCH.md`); entrambe le vie metterebbero in rete la console modificata, ed è proprio ciò che si vuole evitare.

### La console modificata come banco di lavoro

Letto nella guida NH Switch Guide il 2026-11-17 (studio 01): la copia del sistema sulla microSD, cioè l'emuMMC, isola il lavoro modificato dalla memoria interna; sulla copia si consiglia 90DNS, che blocca i server; la memoria interna resta pulita e si avvia con il firmware originale. Inferito: tutto il lavoro di iniezione si fa sulla copia, che non va mai in rete; la memoria interna può andare in rete, ma non serve che ci vada.

Sulla copia gira un secondo salvataggio di Violetto, con un allenatore del proprietario. Il gioco deve poter partire sulla copia: serve una seconda copia di Violetto, su cartuccia o digitale, perché una cartuccia non può stare in due console nello stesso momento e lo scambio chiede le due console accese insieme. Il salvataggio si esporta sul PC con uno strumento di gestione dei salvataggi della copia (per esempio JKSV o Checkpoint per Switch), si apre con PKHeX, vi si mettono gli esemplari generati e giudicati conformi dalla libreria, e si rimette sulla copia. Il flusso è lo stesso del 3DS, dove il progetto lo ha usato per tutti i giri: riserva in doppia copia prima di scrivere, rilettura byte per byte dopo, come vuole `rules/hardware-and-perimeter.md`.

### Il passaggio alla Switch 2: lo scambio in locale

Inferito, da verificare prima di comprare la console: Violetto ha lo scambio con un'altra console vicina in comunicazione locale, senza internet, dal Poké Portal con la connessione in rete spenta. Il proprietario scambia dalla Switch modificata, sulla copia e senza rete, alla Switch 2; dalla Switch 2 l'esemplare va in HOME come uno catturato. La console modificata non parla mai con i server. Letto il 2026-12-21 sulla guida di Nintendo per Scarlatto e Violetto: il Poké Portal passa dalla comunicazione in internet a quella locale con il tasto L, lo Scambio link funziona in entrambe, ed è disponibile dopo il primo Centro Pokémon, a Los Platos; Nintendo dice che lo scambio in locale vale su Switch 2 e su Switch. La stessa pagina elenca fra i requisiti l'abbonamento e la connessione, senza dire se valgono anche per il solo locale: resta da provare. Inferito, e da verificare: per scambiare, i due giochi devono avere la stessa versione, e la copia del sistema senza rete non scarica aggiornamenti; l'aggiornamento di Violetto va quindi portato sulla copia in un altro modo, che va studiato prima di cominciare.

### Che cosa resta del rischio

Inferito. Il rischio di ban per la console nasce da ciò che la console modificata fa in rete, e con questo schema la console modificata non va in rete. Resta il rischio per l'account che porta gli esemplari in HOME, che dipende dalla legalità degli esemplari e non dalla console: è lo stesso rischio che il progetto ha già gestito con i giri dal 3DS, giudicando ogni esemplare con la libreria prima del deposito, e la misura resta quella. Gli esemplari degli eventi a tempo per Switch si portano solo come nel lotto scelto, con il giudizio di conformità di ciascuno.

### Lo stesso schema per gli altri giochi

Inferito: vale per ogni gioco per Switch che scambia in locale e parla con HOME, cioè Spada e Scudo, Diamante Lucente e Perla Splendente, Leggende Arceus e Leggende Z-A, con lo stesso limite: una seconda copia del gioco per la console modificata, se il gioco deve girare su entrambe nello stesso momento.

### Che cosa decide il proprietario

Se adottare questo schema (registro, voce 21b), e se Violetto è su cartuccia o digitale, perché da questo dipende come procurare la seconda copia.

## Decisioni

ADR-133 apre il track e somma alla collezione i lotti della fase Switch. Il testo sta in [[decisioni]].

## Collegamenti

Oggetti: [[hardware]], [[servizi-nintendo]]. Concetti: [[metodo]], [[catena-verso-home]]. Track: [[pokedex-home-completo]], [[3ds-related]], [[generation-from-switch]], [[gba-switch-pokemon-trading]].
