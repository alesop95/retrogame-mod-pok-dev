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

> Scritto il 2026-12-21 su domanda del proprietario, che il 2026-12-20 ha comprato Violetto e lo gioca sulla Switch 2, mentre la Switch del primo modello da modificare non è ancora comprata. La domanda: se Violetto si gioca sulla Switch 2, per lavorarci dalla console modificata bisogna portare quella in rete, e il rischio di ban torna. Ciò che è letto e ciò che è inferito sono distinti in ogni paragrafo; nessuna fonte nuova è stata letta per questo studio, salvo dove è detto; la sera del 2026-12-21 sono state lette quattro pagine di assistenza di Nintendo.

### Il principio: il salvataggio non si sposta, si spostano i Pokémon

Inferito dallo studio 01. Il salvataggio di Violetto con cui il proprietario gioca resta sulla Switch 2, che va in rete, usa HOME e non esegue niente di modificato. La Switch modificata non riceve quel salvataggio e non ne ha bisogno: lavora su un salvataggio suo. Spostare il salvataggio da una console all'altra chiederebbe il trasferimento dei dati dell'utente, che passa dai server, oppure la copia dei salvataggi nel cloud, che i giochi Pokémon per Switch non hanno (verificato il 2026-12-10, `PARCHEGGIO-SWITCH.md`); entrambe le vie metterebbero in rete la console modificata, ed è proprio ciò che si vuole evitare.

### La console modificata come banco di lavoro

Letto nella guida NH Switch Guide il 2026-11-17 (studio 01): la copia del sistema sulla microSD, cioè l'emuMMC, isola il lavoro modificato dalla memoria interna; sulla copia si consiglia 90DNS, che blocca i server; la memoria interna resta pulita e si avvia con il firmware originale. Inferito: tutto il lavoro di iniezione si fa sulla copia, che non va mai in rete; la memoria interna può andare in rete, ma non serve che ci vada.

Sulla copia gira un secondo salvataggio di Violetto, con un allenatore del proprietario. Il gioco deve poter partire sulla copia: serve una seconda copia di Violetto, su cartuccia o digitale, perché una cartuccia non può stare in due console nello stesso momento e lo scambio chiede le due console accese insieme. Il salvataggio si esporta sul PC con uno strumento di gestione dei salvataggi della copia (per esempio JKSV o Checkpoint per Switch), si apre con PKHeX, vi si mettono gli esemplari generati e giudicati conformi dalla libreria, e si rimette sulla copia. Il flusso è lo stesso del 3DS, dove il progetto lo ha usato per tutti i giri: riserva in doppia copia prima di scrivere, rilettura byte per byte dopo, come vuole `rules/hardware-and-perimeter.md`.

### Il passaggio alla Switch 2: lo scambio in locale, dentro la cartuccia che il proprietario usa

Il 2026-12-21, sera, il proprietario ha fissato la domanda: per il Pokédex più completo l'iniezione serve anche su Switch, serve quindi una console modificata, e gli esemplari devono arrivare dentro i giochi su cartuccia che usa sulla Switch 2, perché i posti di HOME non bastano e servono anche i box dei giochi. Ha l'abbonamento Nintendo Switch Online. Pagine di assistenza di Nintendo lette il 2026-12-21 (righe in `SOURCES.md`), con le parole delle pagine fra caporali.

Il salvataggio non sta nella cartuccia. Dalle domande frequenti di Nintendo sulla gestione dei dati: «game save data is stored in the console's system memory», e la cosa «will not change whether downloadable software or software from a game card is being played»; i salvataggi non si copiano neppure sulla microSD. Ne segue, per inferenza, che la cartuccia è solo il gioco: il salvataggio con cui il proprietario gioca vive nella memoria della Switch 2, e la cartuccia infilata nella console modificata partirebbe con un salvataggio diverso. Per questo gli esemplari non si portano nella cartuccia: si portano nel salvataggio della Switch 2, con uno scambio.

Lo scambio in locale. Dalla guida di Nintendo per Scarlatto e Violetto: nello Scambio link si preme L «to toggle between Local or Internet communication», la comunicazione locale serve quando i giocatori sono vicini, «such as in the same room», e i due giocatori inseriscono lo stesso codice di 8 cifre controllando di essere entrambi in «Offline Mode» o in «Online Mode». Il flusso diventa: sulla console modificata, nella copia del sistema senza rete, un secondo salvataggio con gli esemplari messi da PKHeX; le due console vicine, Scambio link in locale; l'esemplare entra nel salvataggio della Switch 2 e sta nei suoi box, 32 da 30 posti in Scarlatto e Violetto, cioè 960 (`PARCHEGGIO-SWITCH.md`); da lì va in HOME solo quando c'è posto. Gli scambi sono uno per volta: centinaia di esemplari chiedono centinaia di scambi.

Il locale fra Switch 2 e Switch del primo modello. La pagina di Nintendo «Play With Nearby Consoles», che alla lettura automatica rispondeva 403, è stata letta il 2026-12-22 dalle schermate catturate dal proprietario. Distingue due casi. Per un gioco Switch 2 servono, per ogni giocatore, «Nintendo Switch 2 console» e un gioco Switch 2 con il gioco in wireless, e la nota dice «The paid subscription to the "Nintendo Switch Online" service is not required». Per un gioco Switch, che è il caso di Scarlatto e Violetto, servono «A Nintendo Switch 2 console or any other console of the Nintendo Switch family» e un gioco Switch che supporti la comunicazione locale; in questo secondo caso la nota sull'abbonamento non è ripetuta. Ne segue, dalla fonte ufficiale, che lo scambio in locale fra la Switch 2 e la Switch modificata è ammesso per un gioco Switch; per inferenza, poiché la comunicazione locale non passa da internet, l'abbonamento non entra. La pagina avverte anche: quando si smette di giocare in locale si sceglie l'uscita dalla comunicazione locale invece di sospendere il gioco, perché la modalità riposo o il ritorno al menu HOME valgono come sospensione, e un'interruzione può far perdere i progressi e gli oggetti ottenuti in locale. Per gli scambi: si chiude lo Scambio link dal gioco, non spegnendo la console. Resta da provare con Violetto al primo scambio, perché la pagina usa come esempio Mario Kart World e non nomina Scarlatto e Violetto.

La seconda copia del gioco. Le due console devono avere il gioco acceso nello stesso momento, quindi serve una seconda cartuccia per la console modificata. Inferito: conviene Scarlatto, perché lo scambio fra Scarlatto e Violetto è ammesso dalla stessa guida («a copy of Pokémon Scarlet or Pokémon Violet») e la seconda copia dà anche le esclusive dell'altra versione. Una copia digitale non va bene sulla console modificata, perché si compra e si scarica in rete.

L'abbonamento per il solo locale. La guida elenca all'inizio, per tutto l'articolo, «An active Nintendo Switch Online membership» e «An Internet connection»; l'unico requisito di abbonamento legato a una modalità è quello della Battle Stadium in rete. La pagina degli aggiornamenti dice che l'abbonamento serve «to use the game's online features». In questa guida non è scritto se lo scambio in locale lo chieda; la pagina sul gioco con le console vicine (sopra) lo esclude per i giochi Switch 2 e non lo chiede per i giochi Switch. Si conferma comunque con la prima prova, prima di qualunque iniezione.

La stessa versione. La pagina degli aggiornamenti di Scarlatto e Violetto: «All players must be using the same version of the software to play together», ultima versione 4.0.0 del 2 giugno 2025. La copia senza rete non scarica aggiornamenti, ma Nintendo offre «Match Version With Local Users»: si evidenzia l'icona del gioco senza avviarlo, Aggiornamento software, si crea un gruppo e l'altra console vi entra; «An internet connection is not required to use this feature», i dati passano in comunicazione locale, e la funzione vale fra Switch 2 e Switch «to update compatible Nintendo Switch software». Limite letto: se il gioco è stato aggiornato con funzioni o prestazioni per Switch 2, la versione si allinea solo fra Switch 2. Non è verificato se la 4.0.0 di Scarlatto e Violetto sia un aggiornamento di quel tipo: se lo è, la Switch modificata non riceve la versione dalla Switch 2 e la via va ristudiata. Il controllo si fa sulla pagina della versione 4.0.0 prima di comprare la console. Risolto il 2026-12-22: la 4.0.0 è l'aggiornamento per Switch 2, e la via scelta sta nella sezione sulla versione 4.0.0 qui sotto.

### Ricerca nella comunità, 2026-12-21: che cosa aggiunge alle fonti di Nintendo

Estratti di ricerca del 2026-12-21, pagine non aperte una per una salvo dove detto; righe in `SOURCES.md`. Valgono come indicazione della comunità, non come fatto ufficiale.

La versione 4.0.0. Le notizie sulla versione 4.0.0 del 2 giugno 2025 (Serebii, Nintendo Life, PokéJungle, RPG Site) la descrivono come l'aggiornamento gratuito per Switch 2, con frequenza dei fotogrammi e grafica migliorate su Switch 2. Messo insieme al limite letto sulla pagina di Nintendo («if the Nintendo Switch software has already been updated with Nintendo Switch 2 features, performance enhancements or content, you will only be able to match versions with other Nintendo Switch 2 consoles»), ne segue per inferenza forte che la Switch modificata non può ricevere la 4.0.0 dalla Switch 2 con l'allineamento in locale. È il punto che cambia il piano: la versione va portata sulla copia del sistema in un altro modo.

Le due vie per la versione, come le vedeva la ricerca del 2026-12-21; la scelta del 2026-12-22 è una terza, più semplice, nella sezione sulla versione 4.0.0. La prima: la memoria interna della console modificata, che resta originale e può andare in rete come una Switch qualunque, scarica la 4.0.0; poi l'aggiornamento si estrae dalla console stessa e si installa nella copia del sistema, che ha i server bloccati. Le guide della comunità (la guida all'estrazione e all'installazione su emuMMC di dardel) avvertono che l'installazione va fatta solo nella copia del sistema con i server bloccati, mai nella memoria interna, pena il ban, e che una cartuccia di solito contiene solo il gioco base, quindi l'aggiornamento va comunque portato a parte. La seconda: una cartuccia stampata dopo giugno 2025 potrebbe contenere già una versione più recente; non trovato confermato.

L'abbonamento per il locale. Le guide della comunità (Game8, Nintendo Life, PowerPyx e altre) dicono che lo Scambio link in locale con una persona vicina non chiede l'abbonamento, che serve per lo scambio in rete e per lo scambio a sorpresa. Dal 2026-12-22 lo conferma in parte anche Nintendo, nella pagina sul gioco con le console vicine (sopra).

Il locale fra Switch 2 e Switch del primo modello. Nessuna fonte della comunità lo conferma o lo smentisce per Scarlatto e Violetto in particolare; la regola generale ora viene da Nintendo (sopra). Nintendo classifica il gioco su Switch 2 come compatibile, con comportamento uguale a quello su Switch. Un caso di comunità su PokéBase riguarda lo scambio fra Switch Lite e Switch e lo dà possibile. Resta da provare.

Il rischio. Le discussioni su Project Pokémon e GBAtemp concordano: ciò che fa segnalare una console è la copia del sistema modificata messa in rete; lo scambio in locale di esemplari conformi da una copia senza rete a una console originale è considerato il percorso prudente, con la cautela sui Pokémon insoliti depositati in HOME. Nel 2022 The Pokémon Company ha avvertito che chi scambia in rete Pokémon modificati può perdere le funzioni in rete dei giochi. Sono resoconti e notizie vecchie: il rischio per l'account resta quello che il progetto gestisce giudicando ogni esemplare con la libreria prima del deposito.

### Fonti ufficiali di Nintendo lette

- [Guida al gioco in locale e in rete di Scarlatto e Violetto](https://en-americas-support.nintendo.com/app/answers/detail/a_id/60279/)
- [Aggiornamenti di Scarlatto e Violetto, versione 4.0.0](https://en-americas-support.nintendo.com/app/answers/detail/a_id/60277/)
- [Allineare la versione con le console vicine, Switch 2 e Switch](https://www.nintendo.com/en-gb/Support/Troubleshooting/How-to-Update-Software-Data-Via-a-Local-User-on-Nintendo-Switch-2-and-Nintendo-Switch-1294572.html)
- [Domande frequenti sulla gestione dei dati](https://www.nintendo.com/en-gb/Support/Nintendo-Switch/Data-Management-FAQ-1508495.html)
- [Gioco con le console vicine su Switch 2](https://support.nintendo.com/ph/switch2/mastery/other-player/bring/index.html): 403 alla lettura automatica, letta il 2026-12-22 dalle schermate del proprietario

### La versione 4.0.0 nella copia del sistema: la soluzione, 2026-12-22

Il problema. Lo scambio in locale vuole la stessa versione sulle due console: la pagina degli aggiornamenti di Nintendo lo dice per il gioco insieme, e l'annuncio della versione 4.0.0 di The Pokémon Company, in un estratto di ricerca non aperto, aggiunge che la comunicazione locale non è compatibile con le versioni precedenti. Violetto sulla Switch 2 va in rete con l'abbonamento, quindi è alla 4.0.0. La copia del sistema della console modificata non va mai in rete e non la può scaricare; l'allineamento in locale dalla Switch 2 non vale, perché la 4.0.0 è l'aggiornamento per Switch 2 (sezione sopra). Lo stesso estratto dice che la patch serve per le funzioni in rete anche sulla Switch del primo modello: la 4.0.0 esiste e si scarica anche lì.

La soluzione: l'aggiornamento entra nella memoria interna originale prima che la copia del sistema esista, e la copia lo eredita. La copia del sistema si crea con Hekate («Create emuMMC», poi «SD Partition», dalla guida della comunità letta nella copia di wi-fi-labs), e una risposta della comunità del 2019 dice che Hekate la crea dallo stato attuale della memoria interna, con profili e salvataggi. Inferito, con buona confidenza: la copia è l'intera memoria interna, quindi porta con sé anche il firmware e gli aggiornamenti dei giochi installati in quel momento. La stessa guida avverte che memoria interna e copia del sistema non usano la stessa cartella `Nintendo` sulla microSD, cioè ciò che sta sulla microSD non passa da solo; per questo l'aggiornamento si scarica nella memoria della console, non sulla microSD. I passi, nell'ordine, il giorno in cui la console arriva:

1. Prima di qualunque modifica, con la console originale: niente microSD inserita, cartuccia di Scarlatto, connessione a internet. La console scarica l'aggiornamento di sistema che chiede e la versione 4.0.0 del gioco, nella memoria della console. È una console originale che fa una cosa normale, nessun rischio di ban.
2. Si controlla la versione dal menu HOME, opzioni del gioco, informazioni sul software: deve dire 4.0.0. Si controlla anche che la versione di Atmosphère del momento supporti il firmware che la console ha preso (note di rilascio di Atmosphère); se non lo supporta ancora, si aspetta la versione che lo supporta, perché il firmware non torna indietro.
3. Si scollega la rete, poi si fanno i backup previsti dallo studio 01 e si crea la copia del sistema con Hekate, sulla microSD. La copia nasce con il firmware e la 4.0.0 già dentro.
4. Prima del primo avvio della copia del sistema si bloccano i server di Nintendo con il file degli host di Atmosphère, `/atmosphere/hosts/emummc.txt` (letto nella documentazione di Atmosphère: è il file che vale per la copia del sistema, prima di `default.txt`). Il blocco predefinito di Atmosphère copre soltanto la telemetria, quindi l'elenco completo dei server Nintendo va scritto a mano; la modalità aereo resta accesa. L'opzione `blank_prodinfo_emummc` di Exosphère non serve e non si usa: il suo stesso commento dice che non è nota come sicura.
5. Nella copia del sistema si avvia Scarlatto, si controlla che dica 4.0.0, si crea il salvataggio d'iniezione e si fa la prima prova: uno scambio in locale con Violetto sulla Switch 2, chiuso dal menu del gioco.

Se esce una versione dopo la 4.0.0. La Switch 2 si aggiorna e le versioni non coincidono più. Si rifà lo stesso giro senza perdere niente: si esporta il salvataggio d'iniezione dalla copia del sistema con JKSV o Checkpoint (doppio backup e rilettura dei byte, come sempre), si aggiorna la memoria interna originale in rete, si ricrea la copia del sistema da essa e si reimporta il salvataggio. La 4.0.0 è del giugno 2025 e da allora non ne sono uscite altre; il caso è improbabile ma la via c'è.

La via esclusa. Estrarre l'aggiornamento dalla memoria interna con nxdumptool e installarlo nella copia del sistema con DBI, come propongono discussioni su GBAtemp, chiede di avviare il firmware modificato sulla memoria interna e di installare un pacchetto non ufficiale: più passi e più rischio per lo stesso risultato. Resta come riserva solo se la copia del sistema esistesse già con dentro lavoro da non perdere e il giro con l'esportazione del salvataggio non bastasse.

La guida di riferimento, letta dalle schermate del proprietario del 2026-12-22. Il sito switch.hacks.guide non risponde alla lettura automatica; il proprietario ne ha catturato le pagine dal telefono. L'indirizzo della pagina sulla creazione della copia del sistema che gli era stato indicato risponde 404, quindi quella pagina non è letta. La pagina «Keeping your system up-to-date» dice che dopo la guida la console ha tre parti da aggiornare, «Atmosphère, hekate and your system firmware», e al momento della lettura riporta «Firmware 23.6.0 is supported», Atmosphère 1.12.3 dell'11 dicembre 2026 e hekate v6.5.6 del 13 dicembre 2026, entrambi «Supports current firmware»: è il controllo del passo 2, e la pagina va riletta il giorno in cui la console arriva. Per aggiornare il firmware della copia del sistema la guida descrive l'estrazione del firmware dalla memoria interna, con nxdumptool o con TegraExplorer, e nella sezione catturata con Goldleaf: si avvia «Atmosphere PKG3 sysMMC», che la guida stessa chiama sysCFW, cioè il firmware modificato sulla memoria interna, e in Goldleaf «Console & Goldleaf settings», «Firmware and updates», «Export update», «Directory». Questo riguarda il firmware di sistema, non l'aggiornamento del gioco, e non cambia la procedura scelta: creando la copia del sistema dopo il download, firmware e 4.0.0 sono già dentro e l'estrazione non serve. Torna utile solo nel caso di una versione futura, come alternativa al ricreare la copia. Il blocco dei server: la FAQ della stessa guida, letta il 2026-11-17, indica la copia del sistema isolata e 90DNS; la pagina dedicata non è stata catturata.

Che cosa resta da provare con la console in mano: che la versione si legga 4.0.0 nella copia del sistema appena creata, e il primo scambio in locale. Non sono più punti aperti da studiare: sono due controlli del giorno in cui la console arriva, e lo studio si chiude qui.

### Quando: fase Switch, dopo Bank

Il 2026-12-21 il proprietario ha approvato lo schema e lo ha messo nel calendario dopo la chiusura di Bank, perché la priorità resta Bank; nel frattempo cerca una cartuccia di Scarlatto, che serve solo come gioco per il salvataggio d'iniezione (registro, voce 24d).

### Dove non si parcheggia: Leggende Z-A

Letto nelle foto del proprietario del 2026-12-20: HOME avvisa che un Pokémon portato in Leggende Z-A non va più in altri giochi. I box di Z-A quindi non servono da parcheggio: un esemplare che ci entra non torna a disposizione degli altri giochi. Il parcheggio si fa nei box di Scarlatto e Violetto, e degli altri giochi per Switch che lo permettono (`PARCHEGGIO-SWITCH.md`).

### Che cosa resta del rischio

Inferito. Il rischio di ban per la console nasce da ciò che la console modificata fa in rete, e con questo schema la console modificata non va in rete. Resta il rischio per l'account che porta gli esemplari in HOME, che dipende dalla legalità degli esemplari e non dalla console: è lo stesso rischio che il progetto ha già gestito con i giri dal 3DS, giudicando ogni esemplare con la libreria prima del deposito, e la misura resta quella. Gli esemplari degli eventi a tempo per Switch si portano solo come nel lotto scelto, con il giudizio di conformità di ciascuno.

### Lo stesso schema per gli altri giochi

Inferito: vale per ogni gioco per Switch che scambia in locale e parla con HOME, cioè Spada e Scudo, Diamante Lucente e Perla Splendente, Leggende Arceus e Leggende Z-A, con lo stesso limite: una seconda copia del gioco per la console modificata, se il gioco deve girare su entrambe nello stesso momento.

### Che cosa decide il proprietario

Approvato dal proprietario il 2026-12-21, per dopo Bank (registro, voce 24d). Dal 2026-12-21 sera si sa che Violetto è su cartuccia (il proprietario compra cartucce) e che l'iniezione su Switch serve; la proposta è una cartuccia di Scarlatto per la console modificata. Il 2026-12-22 il proprietario ha chiesto di risolvere l'ultimo punto, la versione 4.0.0, e di chiudere lo studio: chiuso, con la procedura nella sezione sulla versione 4.0.0.

## Decisioni

ADR-133 apre il track e somma alla collezione i lotti della fase Switch. Il testo sta in [[decisioni]].

## Collegamenti

Oggetti: [[hardware]], [[servizi-nintendo]]. Concetti: [[metodo]], [[catena-verso-home]]. Track: [[pokedex-home-completo]], [[3ds-related]], [[generation-from-switch]], [[gba-switch-pokemon-trading]].
