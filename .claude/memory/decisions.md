# Decisioni

Registro append-only in forma ADR-lite. Una decisione registrata non si riscrive: se cambia, si aggiunge una voce nuova che supera la precedente e si annota il rimando.

Nota di onestà sulla provenienza. Questo progetto non aveva storia git al momento dell'adozione del sistema, quindi le decisioni non sono state ricostruite dai commit come prevede la procedura di allineamento. Le voci da ADR-006 in avanti sono ricostruite leggendo gli handoff esistenti, con il riferimento puntuale alla sezione da cui provengono, e le loro date sono quelle dichiarate nei documenti, non date di commit.

## ADR-001 Adozione del sistema di progetto portabile

Data: 2026-08-24. Stato: accettata.

Il progetto adotta lo standard del bundle in `E:\template-claude-developing`. Il caso è ibrido fra i due previsti: esiste contenuto ma non esiste storia git, e la repository remota era già creata e vuota. Ne segue che si applicano l'inventario e la clausola di riconciliare invece di duplicare dalla procedura di allineamento, mentre la ricostruzione della memoria dalla storia e la scansione dei segreti sulla storia sono sostituite dalle rispettive operazioni sul solo working tree, e i frontmatter nascono con il segnaposto PENDING-FIRST-COMMIT come in un progetto greenfield.

## ADR-002 Architettura mono-radice con schede verticali

Data: 2026-08-24. Stato: accettata.

Il template ha un'anatomia mono-radice e non prevede il caso multi-sottoprogetto. Si tiene un'unica anatomia e si aggiunge una famiglia di schede sub-slug sotto `context/`, una per sottoprogetto, ciascuna con `covers-paths` limitato alla propria cartella. Le sei schede canoniche restano e diventano l'asse trasversale.

Respinta l'ipotesi di replicare l'anatomia dentro ogni sottoprogetto: produrrebbe quattro `memory/index.md` senza un punto d'ingresso unico, e `sync-context` scopre le schede con un Glob sulla sola `context/` di radice, quindi non funzionerebbe. Respinta anche l'ipotesi di appoggiarsi a `CLAUDE.md` annidati come portante primario, per tre ragioni: il caricamento è opportunistico e dipende da quali file la sessione tocca, un `CLAUDE.md` annidato non porta il frontmatter di riconciliazione e quindi accumula drift senza rilevatore, e aggiungerebbe un terzo luogo dove vive lo stesso stato.

Resta un trigger di revisione per quella seconda ipotesi, in forma ristretta: quando il sottoprogetto del ponte inizierà a produrre codice con comandi propri di build, lint e test, un `CLAUDE.md` annidato che contenga soltanto quelle convenzioni imperative, e nessuno stato, sarà la casa corretta, perché sono istruzioni e non stato.

Il `covers-paths` si scrive come prefisso di cartella con lo slash finale e non come glob, perché il confronto di `sync-context` è un pathspec git, dove la semantica dei wildcard non coincide con quella di `.gitignore`, e il prefisso di cartella è la forma meno ambigua e identica fra Windows e POSIX.

## ADR-003 Handoff in loco, coperti invece che duplicati

Data: 2026-08-24. Stato: accettata, con deviazione dichiarata.

I tre handoff esistenti restano nelle cartelle dei rispettivi sottoprogetti e restano tracciati. Non migrano sotto `.claude/`, perché hanno riferimenti relativi a file fratelli che si romperebbero, perché `.claude/` è il namespace del comportamento dell'agente e non l'archivio dei documenti di progetto, e perché la richiesta esplicita dell'utente che ogni sottoprogetto abbia il suo handoff è soddisfatta solo se l'handoff resta l'artefatto del sottoprogetto.

Il frontmatter di riconciliazione si mette sulla scheda del sottoprogetto e non sull'handoff, e il `covers-paths` della scheda include la cartella del sottoprogetto, quindi copre anche l'handoff. Quando l'handoff cambia, il diff sui `covers-paths` lo restituisce, la scheda risulta stale e si aggiornano le sole righe di stato.

La deviazione rispetto alla lettera del prompt di allineamento, che dice di dotare di frontmatter il documento esistente, è voluta: l'alternativa raddoppierebbe i `last-verified-commit` da aggiornare per ogni singola modifica. Nella sostanza la clausola è rispettata, perché l'handoff non viene duplicato ma coperto.

La divisione di competenza è netta. L'handoff è conoscenza: procedura, troubleshooting, fonti, log e motivazione delle scelte. La scheda è stato: dove siamo, prossimo passo, decisioni aperte, evidenze. Copiare un paragrafo dall'uno all'altra è il segnale che la divisione è stata violata.

## ADR-004 Identificatori in ASCII e date in ISO

Data: 2026-08-24. Stato: accettata.

Nomi di file e di cartelle in ASCII puro, e date negli identificatori in formato YYYY-MM-DD. Le cartelle scritte con l'accento grave sono state portate ad ASCII, e non alla forma con l'accento acuto che sarebbe quella ortograficamente corretta in prosa, perché anche quella è non-ASCII e risolverebbe l'ortografia lasciando intatto il problema tecnico: git memorizza i path come byte grezzi e la stessa stringa si normalizza in modo diverso fra Windows e macOS, producendo rename spuri su un clone; inoltre quei nomi finiscono dentro i `covers-paths`, cioè dentro un pathspec git.

La rinomina di una delle cartelle ha eliminato anche spazi, parentesi e un punto interno al nome, che sono gli elementi che rendono un nome fragile davanti a qualunque pattern e a qualunque riga di comando.

La normalizzazione si applica solo agli identificatori. La prosa non si tocca, quindi una data scritta come 18/08/2026 dentro un handoff resta com'è.

La cartella del sottoprogetto Smeraldo è stata rinominata da action-replay-filesavextraction a gba-save-extraction-smeraldo perché il nome era factualmente superato: il percorso Action Replay è chiuso e quello attivo è l'estrazione fisica del salvataggio.

## ADR-005 Politica sui binari e sui media

Data: 2026-08-24. Stato: accettata.

Dump di cartucce e backup di salvataggio non si versionano mai, indipendentemente dalla dimensione, e sono esclusi per estensione prima ancora di esistere. Il materiale di chiave console-unica è escluso come categoria di segreti, non di binari.

Foto, video e screenshot non si versionano: sono evidenza personale e non conoscenza tecnica. Restano sul disco accanto alle note che li citano, mentre ciò che documentano si registra in prosa nella scheda del sottoprogetto, dove diventa diffabile. Gli screenshot con dati personali sono stati portati in `_notes/media-riservati/` prima del primo commit, che era l'unica finestra in cui l'operazione costava zero.

Git LFS è stato valutato e respinto per il video da diciotto megabyte: consuma la quota gratuita di storage e di banda, obbliga a un client su ogni clone, e non si disfa senza riscrivere la storia.

Il PDF che documenta il bug dell'inventario segue la politica sui media perché è un bundle di sette foto, pur non contenendo dati personali. La riga di eccezione per tracciarlo esiste già, commentata, nel `.gitignore`.

Si escludono le estensioni e mai le cartelle contenitore, perché `.gitignore` non permette di re-includere un file se una cartella genitore è esclusa: questo tiene aperta la possibilità di un'eccezione curata in futuro.

## ADR-006 Smeraldo, Action Replay chiuso ed estrazione fisica attiva

Data: 18/08/2026, ricostruita dalle sezioni 2.3 e 3.1 dell'handoff. Stato: accettata.

Il percorso Action Replay è abbandonato. Master Code e Anti-DMA erano verificati su più fonti indipendenti, ma per i codici specifici della tasca Strumenti Base non esisteva alcuna fonte affidabile, e si è scelto di non indovinare indirizzi di memoria su un salvataggio irripetibile. Il percorso attivo è l'estrazione fisica con GBxCart RW, FlashGBX e PKHeX, su Windows 11 perché PKHeX è un'applicazione .NET Windows Forms e il supporto a Mono e Wine è stato abbandonato dal 2023.

## ADR-007 3DS, MSET9 come punto di ingresso del custom firmware

Data: ricostruita dalla sezione 4.1 dell'handoff. Stato: accettata, eseguita.

MSET9 è stato scelto come exploit di installazione di boot9strap sul firmware 11.17.0-50E, per le ragioni documentate nella sezione 4.1 dell'handoff del sottoprogetto 3DS. La procedura è stata eseguita e MSET9 è stato rimosso a fine installazione.

## ADR-008 Ponte fra generazioni, decisione aperta

Data: 2026-08-24. Stato: proposta, non decisa.

Questa voce registra una decisione che non è stata presa, e la registra perché un'opzione lasciata implicita si perde. Le quattro strade sono: usare o contribuire a Poke Transporter GB così come è; costruire un tool software offline su PC che applichi PCCS su dump della SRAM; riprodurre da zero il ponte hardware con devkitARM; costruire un bridge su microcontrollore.

La scelta è bloccata su una discovery hardware, che l'handoff raccomanda esplicitamente perché la disponibilità di console, flashcart, cavo Link e capacità di saldare cambia radicalmente lo stack. Finché la discovery non è fatta, nessuna delle quattro è preferibile sulla carta.

## ADR-009 Deviazioni dichiarate dall'anatomia canonica

Data: 2026-08-24. Stato: accettata.

Due adattamenti al caso multi-track, dichiarati invece che introdotti di soppiatto. In `context/current-work.md` il campo di stato diventa un aggregato e il corpo si apre con una tabella dei track invece di descrivere una sola feature attiva. In `memory/index.md` la tabella di verifica prende una colonna che attribuisce ogni scheda al suo sottoprogetto, e il punto di ripresa diventa un blocco di righe preceduto da una riga che nomina il track attivo.

La regola di precedenza che ne consegue: la riga del fuoco corrente è la fonte di verità unica su cosa è attivo adesso, mentre `current-work.md` tiene il dettaglio di tutti i track. Questo conserva il requisito che una sessione nuova abbia un solo punto di ingresso deterministico.

## ADR-010 MCP rimandato

Data: 2026-08-24. Stato: accettata, con trigger di revisione.

Il gate del server MCP è stato aperto come prevede la procedura, e la risposta è no per ora. Il server consigliato in allineamento estrae struttura e simboli del codice con tree-sitter, e su un corpus fatto di documenti Markdown, note di testo e collegamenti non ha nulla da estrarre. Va riproposto nel momento esatto in cui il sottoprogetto del ponte scaffolda il primo modulo.

## ADR-011 Media raccolti sotto _notes/media, materiale con dati personali eliminato

Data: 2026-08-24. Stato: accettata. Raffina ADR-005, che resta valido nella sostanza.

ADR-005 stabiliva che i media non si versionano e restano sul disco accanto alle note che li citano. La pratica ha mostrato il difetto di quella seconda metà: media sparsi in sette cartelle diverse, invisibili a git ma visibili a chi apre il progetto, e un albero che sembra misto mentre è di sola conoscenza tecnica. Tutti i media sono stati quindi raccolti sotto `_notes/media/`, che rispecchia la struttura del progetto, cartella di sottoprogetto e cartella-data comprese, così il percorso di un media resta deducibile da dove sta la nota che lo cita. L'albero tracciato è ora solo testo.

Due cartelle-data del sottoprogetto Smeraldo contenevano soltanto media e sono sparite dall'albero di progetto: esistono ora solo dentro `_notes/media/`, dove conservano il loro nome.

Gli undici screenshot con dati personali sono stati eliminati dal disco, non solo tolti da git. Non erano mai entrati nella storia, quindi la loro presenza era una scelta e non un'eredità, e conservare indirizzo di casa, numero di telefono e il cognome di un terzo senza una ragione operativa è un rischio senza contropartita. Il fatto tecnico che documentavano, cioè l'ordine del 18 agosto 2026 e la configurazione acquistata, era già scritto in prosa e senza dati personali nella scheda del sottoprogetto, che è esattamente lo scopo per cui la politica dei media impone di scrivere in prosa ciò che un media mostra. Una copia sopravvive nel backup pre-bonifica fuori dal repository, finché quel backup esiste.

La regola che ne discende, scritta nel README di `_notes/media-riservati/`: quel percorso è una zona di transito, non un archivio. Il materiale con dati personali ci passa, il fatto tecnico si scrive nella scheda, il file si elimina.

## ADR-012 Definito l'obiettivo del quarto track: trading LDN fra PC e Switch

Data: 2026-08-24. Stato: accettata. Chiude la lacuna dichiarata in `sub-gba-switch-trading.md` alla creazione dell'anatomia.

Il sottoprogetto che era stato aperto come cartella vuota e senza obiettivo ha ora un handoff proprio, `HANDOFF_frlg-ldn-trade.md`. L'obiettivo è far comunicare un PC Linux con una Nintendo Switch attraverso LDN, il protocollo wireless locale proprietario di Nintendo, per scambiare Pokemon con una copia di FireRed o LeafGreen sulla console, appoggiandosi a `kinnay/LDN` e a `tornadus/frlg-ldn-trade`.

L'obiettivo ribalta l'ipotesi con cui il track era stato registrato. Quando la cartella era vuota si era supposto che potesse essere una via verso Pokemon Home e quindi una possibile sovrapposizione con il sottoprogetto 3DS. Non lo è: è lavoro di rete e di reverse engineering, autonomo, ed è il secondo track destinato a produrre software vero accanto al ponte fra generazioni. Resta una sovrapposizione hardware non documentata, perché il lettore GBxCart RW del track Smeraldo compare fra i requisiti senza che sia spiegato in quale fase entri.

Tre conseguenze sull'infrastruttura, registrate qui perché nessuna era prevista.

La prima è di sicurezza ed è stata sanata subito. Le `prod.keys` della Switch sono materiale di chiave console-unica con le stesse proprietà di `movable.sed`, e il blocco dei segreti del `.gitignore` copriva solo il 3DS. È stato esteso alle chiavi della Switch e ai file di dati Pokemon esportati, prima che il nuovo handoff venisse committato.

La seconda è una tensione di piattaforma non risolta: questo track richiede Linux, mentre il track Smeraldo richiede Windows 11 per PKHeX. Come farli convivere, in dual boot o su supporto avviabile, è una decisione aperta che non è urgente finché il track resta in ricerca.

La terza è che i track destinati a produrre codice sono ora due, non uno. Questo avvicina i due trigger di revisione già registrati: il gate del server MCP di lettura del codice, rimandato per ADR-010, e il `CLAUDE.md` annidato con le sole convenzioni di build previsto da ADR-002. Nessuno dei due scatta adesso, perché in locale non esiste ancora una riga di codice.

## ADR-013 Handoff del ponte ritirato, conoscenza assorbita

Data: 2026-08-25. Stato: accettata. Raffina ADR-003, che resta valido per gli altri tre sottoprogetti.

ADR-003 stabiliva che gli handoff restano nelle cartelle dei rispettivi sottoprogetti, coperti dal `covers-paths` della scheda invece di essere duplicati. Quella decisione vale ancora per i tre track che sono runbook su hardware fisico, dove l'handoff è la procedura e non esiste nulla che lo sostituisca. Non vale più per il ponte fra generazioni, dove l'handoff era un documento di ricerca: la sua conoscenza è stata verificata sul disassemblato, e la verifica ne ha corretto quattro affermazioni e chiuso undici punti dubbi.

Un documento di ricerca superato che resta accanto a un documento verificato non è storia, è una seconda risposta alla stessa domanda, e in una sessione futura sarebbe una fonte di errore. Il file `HANDOFF_Pokemon_Gen1-2_to_Gen3_Bridge.md` è stato quindi rimosso, dopo aver trasferito tutto ciò che conteneva e che non era superato: il formato dati in `DATA-FORMATS_Gen1-Gen2-Gen3.md`, il meccanismo e i concetti nelle note di `docs/`, le quattro opzioni implementative e i fatti sul progetto di riferimento in `docs/30-opzioni-implementative.md`, il glossario in `docs/31-glossario.md`, e i link in `SOURCES.md`. La cronologia delle release non è stata trasferita perché si rilegge su GitHub, tranne i due punti che confermano dall'esterno la ricostruzione fatta sul codice.

Resta recuperabile dalla storia git, dove vive fino al commit cdb09e2. La sua rimozione è quindi reversibile, che è la ragione per cui non serve conservarne una copia inerte nel working tree.

La stessa domanda, posta su tutti i sottoprogetti, ha prodotto tre rimozioni ulteriori e sette conferme. Sono stati rimossi `3ds-related/handoff/Notes.txt`, sei righe di appunti grezzi di conversazione il cui contenuto è interamente nella sezione 7 dell'handoff in forma ordinata; `3ds-related/handoff/flusso-3ds.html`, una pagina HTML generata che disegnava il flusso verso i servizi in rete, superata dalla stessa sezione e dal fatto che quel percorso è fuori perimetro, e comunque un artefatto non testuale in un albero che per ADR-005 è di solo testo; e `gba-save-extraction-smeraldo/handoff/progetto_smeraldo_contesto.md`, la cui struttura di sezioni è un sottoinsieme stretto dell'handoff che lo ha sostituito.

Restano invece i quattro handoff dei tre track su hardware fisico, più i due file di passo del track 3DS, e la ragione non è prudenza. Sono runbook di procedure irreversibili, non documenti di ricerca: `step03_dump_cartucce.md` è la procedura del passo attivo, `HANDOFF_progetto_smeraldo.md` contiene il dettaglio dello step corrente sui driver, `HANDOFF_frlg-ldn-trade.md` è l'unica cosa che definisce un track non ancora iniziato, e `step02_cfw_mset9.md` è il resoconto di come è stato modificato questo specifico esemplare di console, cioè materiale di troubleshooting non sostituibile da una guida generale. Cancellarli perderebbe procedura, non ridondanza.

A compensazione della rimozione, ogni sottoprogetto ha ora un `README.md` come punto di ingresso, che dichiara lo scopo di quella cartella e instrada verso la conoscenza pertinente, e `docs/index.md` porta la tabella che associa ciascuno dei quattro scopi alle note che gli servono. Era la lacuna vera: la conoscenza tecnica era stata scritta ma non era navigabile partendo da un sottoprogetto.

## ADR-014 Circostanza personale fuori dai file tracciati

Data: 2026-08-25. Stato: accettata.

Sei file tracciati registravano, come motivazione di un limite di perimetro, una circostanza personale su come Pokemon Bank e Pokemon Transporter sono arrivati su questa console. Il repository è pubblico su GitHub e riconducibile a una persona identificabile, quindi quella motivazione non ha ragione di stare in un file tracciato: ciò che serve a una sessione futura è il limite, non il perché.

I sei file sono stati riscritti conservando il limite in forma neutra e rimandando a `_notes/perimetro-bank-transporter.md`, fuori dal version control per la riga 6 del `.gitignore`. Sono la regola `hardware-and-perimeter.md`, le schede `design-and-security.md`, `sub-3ds-modding.md` e `roadmap.md`, e le sezioni 2, 5.8 e 7 dell'handoff 3DS più il suo `step03_dump_cartucce.md`. Dalla sezione 7 dell'handoff è stata conservata l'analisi di dominio, che è pubblica e utile, cioè il prerequisito dell'NNID e la chiusura del servizio, ed è stato rimosso soltanto il riferimento alla situazione dell'utente e alla richiesta rifiutata.

La prima passata era incompleta, e vale la pena registrarlo perché è il tipo di errore che si ripete. Una seconda passata, fatta cercando i termini identificanti invece delle frasi, ha trovato altro. Due riferimenti testuali sopravvissuti, uno in `sub-3ds-modding.md` che nominava la procedura e il percorso della cartella dei media, e uno dentro un ADR precedente. Una cartella tracciata il cui nome e quello del collegamento che conteneva dicevano dove scaricare quel software. Tre file tracciati che puntavano a fonti di ROM, cioè un collegamento e una raccolta di link a due comunità di condivisione, in contraddizione diretta con la sezione sul solo hardware posseduto della regola di perimetro. Due file di prompt iniziale, della stessa natura del `PROMPT MASTER.txt` che l'utente aveva già cancellato. E sei occorrenze del nome e cognome dell'utente in chiaro, dentro due trascrizioni di conversazione incollate come testo, che la scansione dei dati personali fatta all'adozione del sistema aveva mancato perché guardava le immagini.

Tutto questo è stato rimosso o neutralizzato, e ne discende una regola operativa: uno scrub si verifica cercando i termini che identificano, non le frasi che si ricorda di aver scritto, e si verifica su tutto l'albero tracciato compresi i nomi dei file e delle cartelle, non solo sul contenuto.

Il caveat va registrato perché è la parte che la bonifica non risolve: il testo originale resta nei commit da d1e1a3a in avanti, che sono già sul remoto pubblico. Rimuoverlo davvero richiede una riscrittura della storia con `git filter-repo` e un push forzato, e anche allora GitHub conserva i commit orfani raggiungibili per hash finché non fa garbage collection, mentre eventuali fork o cache di terze parti non si riscrivono affatto. La decisione se procedere resta dell'utente e non è presa qui.

## ADR-015 La tensione fra Windows e Linux decade: il track LDN gira su Windows

Data: 2026-08-26. Stato: accettata.

Il progetto aveva registrato come decisione aperta il modo di far convivere due sistemi operativi obbligati da track diversi: Windows per il sottoprogetto dello Smeraldo, perché PKHeX è un'applicazione .NET Windows Forms il cui supporto a Mono e Wine è stato abbandonato dal 2023, e Linux per il track dello scambio con la Switch, perché la libreria del protocollo di rete locale richiede la modalità monitor dello stack wireless del kernel. Le alternative in campo erano il dual boot e il supporto avviabile.

La lettura del canale di Pokemon Multiplayer Research e del sorgente del demone `ldnd`, fatta il 2026-08-26, mostra che quella scelta non è necessaria. Esiste una seconda implementazione che gira su Windows senza macchina virtuale: collega il kernel Linux come libreria statica tramite LKL dentro un eseguibile costruito con MinGW, riceve l'adattatore wireless USB attraverso WinUSB e gli fa caricare i driver e i file di `linux-firmware`. Lo stack wireless di Linux non viene riscritto né emulato: viene portato dentro il processo.

La decisione è quindi di considerare Windows la piattaforma di riferimento per entrambi i track e di chiudere la decisione aperta, con tre riserve dichiarate. La prima è che la via Windows funziona soltanto con adattatori wireless USB, mai con schede interne, perché WinUSB può prendere soltanto un dispositivo USB; su Linux va bene anche una scheda interna se il suo driver collabora. La seconda è che, dopo la riassegnazione del dispositivo a WinUSB, quello non funziona più come scheda di rete ordinaria, quindi la macchina ha bisogno di un altro accesso a internet. La terza è che le due implementazioni non hanno la stessa compatibilità hardware, verificato sul campo, e in caso di guasto inspiegabile la via Linux resta un'alternativa da provare e non una strada abbandonata.

Non si acquista nulla e non si installa nulla in conseguenza di questa decisione: il primo passo resta leggere l'identificatore USB dell'adattatore che l'utente ha già.

## ADR-016 La fonte unica vale anche per il materiale procurato a mano

Data: 2026-08-26. Stato: accettata.

La cartella `_notes/fonti/` era stata istituita come luogo dove l'utente consegna il materiale che l'agente non riesce a recuperare da sé. La regola della fonte unica, scritta nel registro delle fonti, dice che quel materiale è una cache di contenuto grezzo e non un archivio, e che ciò che documenta va trasferito in prosa nel registro con la profondità necessaria a citarlo senza riaprirlo.

Si decide di applicare quella regola fino in fondo e di svuotare la cartella una volta compiuto il trasferimento, invece di lasciarvi il materiale già assorbito. La ragione è che due copie della stessa conoscenza, una citabile e una grezza, producono il dubbio su quale sia quella buona, e il dubbio costa più di quanto valga la copia. Il 2026-08-26 la cartella è stata svuotata dall'utente dopo la conferma che tutto il materiale, comprese le sei trascrizioni video, era confluito nelle fonti e nelle note di studio.

Ne segue un obbligo per l'agente, che è la parte vincolante di questa decisione: il trasferimento va fatto con la profondità che rende il file grezzo sacrificabile, e non con un riassunto che costringerebbe a riaprirlo. Quando ciò non è possibile, per esempio perché la fonte è una tabella lunga da citare per intero, il materiale resta e la voce del registro lo dichiara.

## ADR-017 Sesto sottoprogetto: la ricreazione delle distribuzioni, e l'obiettivo di collezione

Data: 2026-08-28. Stato: accettata per la parte di adozione, con due questioni di perimetro dichiarate aperte.

Il progetto accoglie un sesto sottoprogetto, `recreate-pokemon-distributions-events/`, con l'obiettivo di ricreare su hardware originale e su cartucce possedute le distribuzioni di eventi di terza generazione. La richiesta dell'utente dichiara anche il fine a cui quel lavoro serve, e va registrata perché cambia la lettura di tutto il progetto: avere in Pokemon Home tutte le 1025 specie e le forme alternative, come collezione da portare avanti per tutta la vita.

Ne discendono tre conseguenze che questa decisione mette per iscritto.

La prima è che il progetto acquisisce una scadenza esterna e verificata, cioè la chiusura di Pokemon Bank il 26 febbraio 2027 alle 12:00 JST, con la fine contestuale del trasferimento verso Home. Fino a oggi la scheda della direzione dichiarava quella data irrilevante, perché la strada che vi passa era considerata chiusa; da oggi è il vincolo del sesto track, e la scheda è stata corretta di conseguenza. Il fatto tecnico che la rende vincolante è che Poke Transporter accetta come sorgente soltanto la quinta generazione e le riedizioni su Virtual Console della prima e della seconda, quindi un esemplare di terza generazione deve attraversare quattro passaggi irreversibili e il primo di essi richiede una console con lo slot Game Boy Advance.

La seconda è che il nome della cartella è stato reso conforme alla convenzione del progetto. L'utente l'aveva creata come `recreate-pokèmon-distributions-events`, con una lettera accentata, mentre `CLAUDE.md` prescrive nomi in ASCII puro per le cartelle dei sottoprogetti e `pending.md` registra già una violazione analoga come debito. La cartella era vuota, quindi il costo della conformità era nullo e il rinvio avrebbe prodotto un percorso che compare in un `covers-paths`, in un pathspec git e in una dichiarazione di copertura della tesi: tre luoghi dove un carattere non ASCII è un difetto che si manifesta tardi. La decisione è reversibile e il rinominare resta una scelta dell'utente.

La terza è che due questioni di perimetro restano aperte e non vengono decise qui, perché non sono tecniche. La prima è che l'ultimo tratto della catena passa da Pokemon Bank e Pokemon Transporter su questa console, cioè dai due titoli su cui l'assistenza è esclusa dalla regola sull'hardware e sul perimetro: la contraddizione fra quella norma e l'obiettivo dichiarato è reale, non ha soluzione tecnica, e va decisa dall'utente con un ADR proprio. La seconda è che tre delle quattro vie di iniezione di un evento richiedono materiale di terze parti, cioè una ROM di distribuzione o un salvataggio precostituito per l'e-Reader, mentre la regola esclude i salvataggi scaricati da internet; la norma non si applica in modo automatico, perché non si tratta di importare il salvataggio di un gioco Pokemon, e proprio per questo la decisione va presa e non dedotta. Fino ad allora il track lavora su ricerca, verifica di legittimità e preparazione, che è la parte maggiore del lavoro.

## ADR-018 Le fonti Discord si leggono con un bot account, non con il token personale

Data: 2026-08-31. Stato: accettata. Sostituisce parzialmente la decisione del 2026-08-26 sul token utente, che resta valida per ciò che decideva.

Il 2026-08-26 il progetto ha deciso di non usare il token del proprio account Discord per gli export, perché automatizzare un account personale è vietato dalle condizioni d'uso e la sanzione dichiarata è la terminazione dell'account. Quella decisione era corretta e non viene riaperta. Era però incompleta, e vale registrare in che modo, perché è un errore di forma che si ripete: aveva valutato l'unica via che il progetto conosceva, l'aveva trovata inaccettabile, e aveva concluso che il problema non avesse soluzione. Le vie sono tre.

La terza è un bot account creato nel portale per sviluppatori di Discord, e si decide di adottarla. La distinzione dal self-bot non è una sfumatura interpretativa e poggia su fatti verificabili: il tipo di token è diverso e la documentazione ufficiale descrive il bot account come dedicato all'automazione; l'accesso a un server passa da un invito che chi amministra autorizza esplicitamente scegliendo i permessi e potendoli revocare; il bot porta un contrassegno visibile a tutti, quindi non finge di essere una persona; l'API è pubblica e documentata, con limiti di frequenza pensati per traffico automatico; e il rischio in caso di uso scorretto ricade sull'applicazione e non sull'account personale dell'utente.

Lo strumento è `tools/fetch-discord.py`, che parla direttamente con l'API ufficiale invece di passare da un server MCP, e la scelta va motivata perché il materiale che ha aperto la questione raccomandava l'MCP. Quella raccomandazione è corretta nel contesto per cui era scritta, cioè un agente residente che deve poter chiamare quel tool in conversazione; qui il lavoro è deterministico e la regola sull'economia dei token prescrive di tenerlo su codice, quindi un programma sulla sola libreria standard evita una dipendenza su Node, un pacchetto di terze parti a cui affidare un token, e uno strato di protocollo fra noi e una richiesta HTTP. Le due vie non si escludono, perché usano il medesimo bot account.

Il presidio contro l'uso accidentale del token personale è parte della decisione e non un dettaglio di implementazione: lo strumento invia sempre l'intestazione nella forma prevista per i bot e verifica che l'account autenticato sia dichiarato tale prima di qualunque lettura, con un controllo negativo nella sua suite a dimostrare che il presidio non è dichiarato ma operante. Il principio generale che ne discende, e che vale oltre questo caso, è che una distinzione normativa diventa effettiva soltanto quando è resa meccanica nel punto in cui potrebbe essere violata per distrazione.

Va registrato il limite, perché è la parte che nessuna configurazione risolve. Il meccanismo di consenso che rende lecita la terza via la rende inapplicabile dove il consenso non si ottiene: dei quattro server che il progetto consulta nessuno appartiene all'utente, quindi per tutti e quattro serve l'autorizzazione di chi li amministra. La prescrizione è chiedere, dichiarando a che cosa serve e quali permessi si chiedono, e accettare che un no sia un esito dopo il quale resta la copia manuale. Una via lecita non è una via disponibile.

L'esportazione dello strumento e della sezione di regola verso il template è prevista e non è fatta qui: è registrata fra le pendenze, perché la regola sulle fonti non recuperabili è già nel template e vi va aggiornata insieme allo strumento, con la stessa procedura usata per gli strumenti tipografici.

## ADR-019 Il token personale di Discord si usa, con DiscordChatExporter e con cadenza rara

Data: 2026-08-31. Stato: accettata. Rovescia la decisione del 2026-08-26 e non sostituisce ADR-018.

Il 2026-08-26 il progetto aveva deciso di non usare il token del proprio account Discord per le esportazioni. Il 2026-08-31, dopo che la via del bot account ufficiale era stata trovata, allestita, provata contro il servizio e irrobustita, si è constatato che essa non copre i server dove serve: dei quattro server di community consultati nessuno appartiene all'utente, la schermata di invito elenca il solo server di prova, e l'invito richiede il consenso di chi amministra, che va chiesto e può essere negato.

L'utente ha deciso di usare comunque il token personale con DiscordChatExporter, e la decisione si registra con i suoi termini reali. I fatti gli sono stati esposti tre volte e non in forma attenuata: che automatizzare un account utente è vietato dalle condizioni d'uso, che la sanzione dichiarata è la terminazione dell'account, che il rilevamento è probabilistico e non certo, che un indirizzo aziendale è un segnale peggiore e non migliore di uno residenziale, e che l'autore stesso di quello strumento consiglia nel proprio README di usare un bot dove possibile. Ha riaffermato la scelta dichiarando di accettare il rischio, e ha precisato la cadenza: poche esportazioni all'anno, non un presidio continuo.

La decisione è sua perché il rischio ricade sul suo account, e la cadenza dichiarata è precisamente il fattore che abbassa la probabilità di rilevamento, poiché ciò che la piattaforma cerca sono schemi di traffico anomali. Vale registrare che si tratta di una violazione di condizioni contrattuali e non di un illecito, che il materiale letto è quello che l'utente vede già come membro legittimo di quei server, e che l'archivio è personale e non redistribuito.

Ne discendono quattro conseguenze operative. Il token non entra in alcun file, nemmeno in `.env`, e si incolla nel comando al momento dell'uso: un token in un file è un token che prima o poi finisce in un commit, e la cadenza rara rende il costo di incollarlo nullo. Gli export vivono sotto `_notes/fonti/dce/`, escluso dal version control, e restano locali perché sono contenuto di terzi. La via del bot resta preferibile e non viene abbandonata dove il consenso si ottenga, perché non mette a rischio nulla e produce aggiornamenti incrementali che una esportazione periodica non dà. E i quattro accorgimenti sul materiale di terzi restano invariati, perché non dipendono dalla via con cui il materiale è stato ottenuto: identificativo dell'autore conservato accanto al contenuto, luogo unico, eliminazione del grezzo quando la sintesi lo ha reso superfluo, e nessuna redistribuzione.

Una prescrizione riguarda l'agente e sta anche nella regola, perché è la parte che rende la decisione operativa invece di litigiosa: il fatto va esposto una volta, con i suoi termini e senza ammorbidirlo né gonfiarlo, e dopo la riaffermazione dell'utente si procede e si registra, senza riproporre l'obiezione a ogni passo. Riproporla è inutile per chi ha già deciso e trasforma una avvertenza in un ostacolo.

La procedura d'uso completa, dai file da scaricare al token ai comandi alla catena verso il registro delle fonti, sta in `docs/22-strumenti.md`, e non in una conversazione: una procedura che vive in chat è perduta alla sessione successiva.
## ADR-020 Settimo e ottavo sottoprogetto, e una sola decisione di perimetro per entrambi

Data: 2026-08-31. Stato: accettata quanto all'apertura dei track; la decisione di perimetro che essi aprono è dichiarata aperta e non è presa qui.

Il progetto accoglie due sottoprogetti nuovi, `poke-ace` e `generation-from-switch`. Il primo impiega l'esecuzione di codice arbitrario nei giochi di terza generazione per scrivere i dati di un esemplare direttamente nel salvataggio. Il secondo studia le vie con cui un esemplare entra nella collezione passando dai giochi per console moderna, e in particolare i bot di scambio automatico che la comunità ospita.

Vale dire perché non sono un unico track e perché non sono un ampliamento di quelli esistenti, dato che entrambe le letture erano disponibili. Non sono un track solo perché la tecnica, l'hardware e la comunità di riferimento non hanno nulla in comune: uno scrive byte in un salvataggio proprio con un difetto del motore di testo, l'altro riceve un esemplare da un servizio di terzi attraverso lo scambio in rete. E non sono un ampliamento del ponte fra generazioni, che pure documenta già la medesima tecnica in `docs/09-esecuzione-codice.md`, perché là essa serve a trasferire un esemplare che esiste, e qui a produrne uno che non esiste: è la differenza fra un canale e una sorgente, e confonderla porterebbe a valutare con i criteri del trasferimento un problema che è di provenienza.

La ragione per cui nascono adesso non è tecnica ma è l'obiettivo dichiarato dall'utente, cioè avere in Pokemon Home la collezione più completa possibile e tenerla come lavoro di una vita. Quell'obiettivo, registrato in ADR-017 e ora scritto in `roadmap.md` sopra i singoli track, rende pertinente ogni via che produca un esemplare, e ne rende pertinente anche il costo.

La parte sostanziale di questa decisione è che la questione di perimetro che i due track aprono è una sola, non due, e va decisa insieme. Le due vie differiscono per tecnica e coincidono in ciò che conta: entrambe mettono in Home un esemplare la cui provenienza non è una partita giocata, entrambe cadono sotto la medesima politica ufficiale sui dati alterati, ed entrambe espongono il medesimo account alla medesima sanzione dichiarata, cioè la sospensione dell'accesso a Home, temporanea o indefinita a discrezione del titolare e senza rimborso. Deciderle separatamente produrrebbe la contraddizione di accettare il rischio per una via e rifiutarlo per l'altra a parità di esposizione.

La decisione resta aperta e la sua istruttoria è chiusa, cioè non manca conoscenza per prenderla ma manca la scelta. Ciò che si sa è scritto e verificato: i byte prodotti possono essere identici a quelli autentici, Home conserva sul proprio lato la via da cui un esemplare è entrato, quindi a parità di dati la storia differisce, e l'eccezione della politica per chi possiede dati alterati senza intenzione non copre chi li produce o li richiede consapevolmente. Ciò che non si sa, e non si può sapere prima di ottobre 2026, è quali controlli il servizio applicherà, perché la compatibilità che li renderebbe osservabili non esiste ancora.

Ne discende la prescrizione operativa. Fino alla decisione i due track producono conoscenza e non esemplari, e questo va scritto nelle loro schede invece di lasciarli con l'aspetto di essere in corso. Esiste un passo che non richiede la decisione e che va fatto prima, perché è quello che ha il maggiore potere di falsificazione a costo nullo: confrontare i dati che il costruttore di esemplari della comunità produce per una distribuzione di evento con quelli che il track delle distribuzioni ricostruisce dal metodo di generazione originale. È fattibile senza hardware e senza toccare alcun account, e il suo esito ricade su entrambe le vie, perché se i due risultati coincidono la via lenta perde la sua unica giustificazione tecnica e resta soltanto quella di provenienza, mentre se divergono la via rapida è falsificata sui dati e non sulle congetture.

Il registro delle fonti porta le due sigle nuove, `ACE` e `GEN`, e gli undici strumenti della comunità sono inventariati con la funzione di ciascuno e con lo stato di lettura dichiarato voce per voce, perché la maggior parte non è stata aperta e il registro non deve far sembrare consultato ciò che non lo è.

## ADR-021 La porta di ottobre 2026 corregge la scadenza ma non la pianificazione

Data: 2026-08-31. Stato: accettata. Corregge un fatto su cui poggiavano ADR-017 e la roadmap, senza rovesciarne le conclusioni operative.

Il progetto ha dichiarato per tre giorni che la chiusura di Pokemon Bank del 26 febbraio 2027 fosse la scadenza oltre la quale nessun esemplare anteriore all'ottava generazione potesse raggiungere Pokemon Home. L'affermazione era corretta quando è stata scritta e non lo è più: un annuncio ufficiale del 13 agosto 2026, letto il 2026-08-31, dice che le versioni per console moderna di Rosso Fuoco e Verde Foglia si collegheranno a Home a ottobre 2026 con l'aggiornamento 4.1.0 del servizio. Per la terza generazione si apre quindi una seconda porta che non dipende da Bank.

La correzione va registrata come decisione e non come nota, perché cambia che cosa è urgente. La scadenza resta assoluta per la prima, la seconda, la quarta e la quinta generazione, la cui catena verso Home passa necessariamente da Bank e da Poke Transporter. I due passaggi interni, dalla terza alla quarta generazione con il Parco Amico e dalla quarta alla quinta con il Trasferitore, sono funzioni locali dei giochi e sopravvivono alla chiusura del servizio: la corsa contro il tempo riguarda quindi il solo tratto finale, e non l'intera catena come la pianificazione precedente assumeva.

La parte che si decide, e che è il motivo per cui questa non è una semplice rettifica, è che la porta nuova non entra nella pianificazione come se funzionasse. Non si sa quali controlli il servizio applicherà a un esemplare che entri da là, la stessa fonte che ne annuncia l'apertura raccomanda di trasferire per la via ufficiale ciò che si può trasferire ora invece di attendere un aggiramento, e il trasferimento verso quei giochi è dichiarato a senso unico. Si decide quindi di continuare a pianificare sulla catena storica per tutto ciò che essa può portare, di trattare la porta nuova come una possibilità da provare su materiale sacrificabile quando esisterà, e di non rimandare alcun passaggio già possibile in attesa di essa. Il costo di questa prudenza è nullo se la porta funziona, mentre il costo dell'assunzione opposta, se non funziona, è la perdita definitiva di tutto ciò che sarebbe passato da Bank.

Va registrato inoltre un fatto che il progetto non aveva e che pesa sulla pianificazione più di quanto sembri: il trasferimento da Bank a Home richiede il piano a pagamento di Home, mentre Bank in chiusura è gratuito, e il piano gratuito di Home conserva trenta esemplari. Una catena completata fino a Bank non è quindi una collezione al sicuro, e il piano a pagamento va messo nel conto del tratto finale invece di scoprirlo là.
## ADR-022 Nono sottoprogetto: la conservazione del supporto, e la sola priorità dichiarata del progetto

Data: 2026-09-01. Stato: accettata.

Il progetto accoglie un nono sottoprogetto, `cart-battery-restoration`, il cui oggetto è sostituire la batteria tampone delle cartucce di prima e seconda generazione conservando il salvataggio che vi si trova. Nasce da una richiesta dell'utente su due cartucce precise, Rosso e Argento, accompagnata da una domanda: se un salvataggio si possa riprendere dopo il guasto della batteria.

La risposta a quella domanda è no, ed è la prima cosa che questa decisione registra perché una speranza mal fondata consuma il tempo che serve alla sola azione utile. Il salvataggio vive in una memoria statica volatile alimentata, a console spenta, da una pila al litio saldata sulla scheda; quando la pila scende sotto la tensione di ritenzione il contenuto cessa di esistere. I bit non sono danneggiati ma assenti, e nessuno strumento, servizio o laboratorio li ricostruisce.

Vale dire perché è un track a sé e non una sezione di un altro, dato che entrambe le letture erano disponibili. Non sta nel track del ponte fra generazioni, che legge quei salvataggi ma non si occupa di ciò che li tiene in vita, e non sta nel track di Smeraldo, che è di terza generazione e ha un problema diverso. La sua materia non è un formato né un protocollo ma il supporto fisico, e il progetto non aveva alcun luogo dove quella materia stesse.

La parte sostanziale di questa decisione è una priorità, ed è la sola che la roadmap contenga. Quel track precede gli altri otto. La ragione non è che sia più importante ma che è il solo la cui scadenza non è annunciata da nessuno: le altre scadenze del progetto stanno su un calendario e si possono pianificare, questa è la carica residua di una pila saldata nel 1998 e si consuma in silenzio. Tutto il resto è rimandabile senza perdita definitiva; questo no. Ne segue anche un ordine interno al track, cioè che la cartuccia di seconda generazione precede quella di prima, perché la sua pila alimenta anche l'orologio in tempo reale, che è un carico attivo, e si scarica molto più in fretta.

Una conseguenza operativa va registrata qui e non soltanto nel runbook, perché è un rischio e non una procedura. Il lettore che questo progetto impiega, nella revisione in cui la tensione è controllata dal software, avvia l'interfaccia nella modalità della terza generazione, cioè a tre virgola tre volt; una testimonianza del canale di assistenza del produttore riferisce che inserire una cartuccia di seconda generazione in quella condizione cancella il salvataggio, e aggiunge il dettaglio che rende il fatto pericoloso, cioè che avviene anche senza premere il pulsante di connessione. È un modo di perdere il dato prima di avere fatto alcun backup, il rimedio è una sequenza e non un'impostazione, e la regola generale che ne discende entra nel patrimonio del progetto: su un dispositivo dove la tensione è scelta dal software, il valore predefinito non è una garanzia e si verifica sull'indicatore fisico, perché è il solo testimone che non dipende dallo stesso software che potrebbe avere sbagliato.

Il perimetro del track dichiara dove finisce l'assistenza. La saldatura è manuale, l'agente non la esegue e non la osserva, e su una cartuccia di vent'anni l'errore non è un file da riscrivere ma una piazzola di rame staccata. Nella comunità del lettore esiste un servizio di sostituzione con prova e spedizione di ritorno per una cifra dell'ordine dei venti dollari, cioè meno di quanto costi una cartuccia di quei titoli: la scelta fra farlo da sé e affidarlo è dell'utente ed è registrata come aperta. Ciò che non è una scelta è l'ordine dei passi, perché prima si estrae e si verifica, e solo dopo si tocca il ferro.

## ADR-023 Il confronto sul corpus chiude la componente tecnica della scelta fra le vie di generazione

Data: 2026-09-01. Stato: accettata. Chiude il passo che ADR-020 dichiarava di maggior valore fra quelli disponibili.

ADR-020 aveva individuato, fra le verifiche possibili, quella con il maggiore potere di falsificazione a costo nullo: confrontare i dati che il costruttore di esemplari della comunità produce per una distribuzione di evento con quelli che il track delle distribuzioni ricostruisce dal metodo di generazione originale. Il confronto è stato eseguito e ha prodotto un esito e uno strumento.

L'esito è che le due vie concordano sui dati. La tabella delle ventiquattro permutazioni delle sottostrutture coincide su tutte le righe, e le due derivazioni sono indipendenti perché la nostra viene dalla macro del disassemblato del gioco. Sull'inventario delle distribuzioni le chiavi in comune sono trentacinque, con accordo sul metodo di generazione su venticinque casi confrontabili su venticinque e sulla derivazione del sesso dell'allenatore su diciannove su diciannove. E sul corpus di esemplari conservati che il costruttore porta con sé, il modulo scritto per questa verifica riproduce i valori individuali su duecentonove vettori su duecentonove, il valore di personalità su duecentotto, e il sesso dell'allenatore su cento su cento per la derivazione a scorrimento di sette, sbagliando con la frequenza del caso sulle altre, che è la controprova che la formula è una formula e non una coincidenza.

Ne discende la decisione, che è di chiudere una questione e non di aprirne una. La scelta fra ricreare la distribuzione originale su hardware proprio e scrivere i byte dell'esemplare non ha più alcuna componente tecnica: non esiste un vantaggio della prima via sul piano dei valori, perché i valori sono gli stessi. Ciò che le distingue è soltanto la provenienza, che è la grandezza su cui il progetto ha già stabilito, in `poke-ace/STUDIO-02`, che il servizio di destinazione tiene un archivio proprio e appone un marchio visibile. La decisione fra le due vie diventa dunque interamente una decisione di perimetro dell'utente, e non è più rimandabile in attesa di una verifica tecnica, perché la verifica tecnica è stata fatta.

Il guadagno collaterale è codice, e va registrato perché resta al progetto anche se la decisione andasse nel senso di non usare mai la via rapida. Il modulo `pokebridge/eventi.py` porta le formule verificate e la ricerca inversa dei semi a sedici bit, che è esaustiva e non euristica perché lo spazio ha sessantacinquemilacinquecentotrentasei elementi; `tests/test_eventi.py` la collauda con undici prove, fra cui un controllo negativo sul vettore deviante del corpus; e `tools/confronta-ace-builder.py` rende il confronto ripetibile invece che aneddotico. Da un esemplare autentico del decennale, quando il lettore arriverà, si ricaverà il seme che lo ha generato: è il modo di verificare che una ricreazione sia fedele a un originale posseduto e non soltanto conforme a una tabella.

Due difetti trovati nel costruttore vanno registrati perché uno ha conseguenza operativa. La sua tabella dei caratteri colloca gli accentati nella fascia che il sorgente del gioco riserva ai sillabari giapponesi e alle cifre, dichiarando nel proprio commento di derivare dalla documentazione di dominio, e la sua stessa tabella assegna due caratteri al medesimo byte, il che la rende non invertibile indipendentemente da qualunque confronto: un soprannome con una lettera accentata scritto con quello strumento non produce l'accento. Per l'allenatore della distribuzione italiana del decennale la conseguenza è nulla, perché è di sole maiuscole e cifre. L'altro difetto è una voce del corpus il cui valore di personalità il proprio seme non produce, mentre i valori individuali dallo stesso seme tornano esatti: la voce è internamente incoerente, ed è conservata nella nostra suite come controllo negativo perché un modello che spiega anche il caso deviante è di natura diversa da uno che ha avuto fortuna.
## ADR-024 I salvataggi di terze parti si impiegano, con l'obbligo di controllarli

Data: 2026-09-01. Stato: accettata. Riapre esplicitamente la sezione sui salvataggi di terze parti di `rules/hardware-and-perimeter.md`, che prescriveva questa forma di decisione.

La regola sull'hardware escludeva i salvataggi scaricati da internet, con la motivazione che sono la causa principale delle sanzioni quando poi vengono impiegati in linea o depositati, e che il rischio ricade sull'account e sulla console e non sul file. La medesima regola prevedeva che, se un giorno servisse importarne uno, la decisione fosse presa esplicitamente e registrata come ADR invece di essere fatta scivolare dentro un altro lavoro. È il caso che si è presentato.

Il fatto è stato esposto una volta, nei suoi termini e senza attenuarlo, nella sezione dedicata di `recreate-pokemon-distributions-events/STUDIO-04-campagna-di-trasferimento-e-il-tracciatore.md`. L'utente ha riaffermato la scelta aggiungendo una condizione propria, cioè la consapevolezza che quei salvataggi vanno controllati. La condizione entra nella decisione e non è un commento: è la parte che la rende diversa da un uso incauto.

Ne discende la decisione in quattro punti.

Il primo è che i salvataggi procurati in rete si possono impiegare, e che l'uso preferito resta la lettura. Aprire un salvataggio sul calcolatore per ricavarne i valori di campo non tocca la console né l'account, e per i circa centosessanta eventi che il catalogo del progetto elenca senza disporre di un corpus di esemplari conservati, un archivio letto è la sola fonte dei valori storici. Da un esemplare letto la ricerca inversa ricava il seme, e da quel seme il progetto rigenera l'esemplare con il proprio codice: ciò che entra in un salvataggio proprio è allora prodotto qui, e la questione dell'importazione non si pone nemmeno.

Il secondo è che l'importazione, dove serva, è ammessa e subordinata al controllo. Nessun esemplare di provenienza altrui entra nella catena senza essere prima passato dal verificatore di conformità nel contesto della propria generazione. La procedura è quella già stabilita e provata il 2026-09-01: si apre, si giudica, si corregge ciò che il verificatore contesta, si registra la correzione con la sua autorità, e soltanto allora si prosegue. Un esemplare che il verificatore rifiuti e che non si sappia correggere non entra: è la forma operativa della condizione posta dall'utente.

Il terzo è che la provenienza della fonte va distinta e scritta, perché la parola scaricato copre cose che non si somigliano. Un archivio di conservazione mantenuto da un progetto della comunità, che il registro delle fonti di questo lavoro elenca già fra le implementazioni di riferimento, e un salvataggio anonimo trovato in un forum hanno verificabilità diverse: il primo è citabile e il secondo no. La regola come era scritta non faceva la distinzione, e questa decisione la introduce senza applicarla in silenzio. Ogni salvataggio impiegato va registrato in `SOURCES.md` con la propria provenienza e il proprio livello, come qualunque altra fonte.

Il quarto è il perimetro che resta chiuso, e va detto perché una decisione che non dichiari i propri limiti li perde. Nessun salvataggio di terze parti viene ridistribuito, nessuno entra nel version control, e gli esemplari che ne provengono non si scambiano con altri presentandoli come propri. Il rischio residuo resta quello che la politica ufficiale dichiara, e la clausola che due fonti indipendenti ripetono, cioè che la valutazione corrente potrebbe cambiare, resta valida: il tracciatore rende ciò che entra identificabile in modo persistente, e questa decisione non lo cambia.

Va registrato per onestà che questa decisione riguarda l'importazione e non risolve la decisione più grande, che resta aperta: se impiegare esemplari la cui provenienza non è una partita giocata dentro l'account che custodisce la collezione. Quella è registrata in `pending.md` dal 2026-08-31 e non viene presa qui.
## ADR-025: la tabella dei caratteri giapponese viene dal verificatore e non dal disassemblato

Data: 2026-09-01. Stato: accettata.

Contesto. Il progetto ha una regola che non ha mai violato, cioè che le tabelle di dati non si trascrivono ma si generano da un disassemblato, e la regola è nata da un difetto concreto: le fonti secondarie sbagliavano la tabella dei caratteri in due punti, con un errore che produce nomi plausibili invece di un fallimento visibile. Per la tabella giapponese della terza generazione quella via non è disponibile, perché il disassemblato che il progetto clona è quello della versione internazionale e la sua tabella è quella internazionale. Senza la tabella giapponese cinquanta voci del catalogo degli eventi e il soprannome di ogni uovo restano non scrivibili.

Decisione. La tabella giapponese si estrae dal codice della implementazione di riferimento, cioè dal verificatore di conformità che la comunità usa, e la sua provenienza si dichiara dentro il file di dati come di rango diverso da quella delle altre tabelle. L'estrazione resta programmatica e non manuale, quindi la regola sul non trascrivere è rispettata; ciò che cambia è il rango della fonte, e cambiarlo in silenzio sarebbe stato il difetto.

Conseguenze. La scelta è difendibile per una ragione che vale enunciare perché è più forte della necessità: quella tabella non è soltanto la migliore disponibile, è anche la tabella con cui i nostri esemplari verranno letti quando saranno giudicati. Se il verificatore leggerà i nostri byte con la sua tabella, la tabella con cui li scriviamo deve essere la sua, e in questo caso specifico una fonte di rango inferiore è preferibile a una di rango superiore che descriva un'altra edizione del gioco. Resta aperto che se un giorno il progetto clonasse un disassemblato della versione giapponese, la tabella andrebbe rigenerata da quello e le due andrebbero confrontate: una divergenza fra loro sarebbe informazione, non un fastidio.

## ADR-026: il completamento del Pokedex in Home è l'obiettivo principale, e diventa un sottoprogetto

Data: 2026-09-02. Stato: accettata.

Contesto. Il progetto nasce come raccolta di sottoprogetti paralleli, e il `CLAUDE.md` li descrive esplicitamente come obiettivi diversi che avanzano in parallelo e non come fasi di una sequenza. L'obiettivo del completamento della collezione in Pokemon Home era invece dichiarato nella prosa di più track senza avere una casa propria, e la sua assenza produceva due difetti. Il primo è che le decisioni che lo riguardano finivano nella scheda del track degli eventi, che non dichiara fra i propri percorsi coperti nulla che riguardi le altre generazioni, cioè il punto cieco esatto contro cui il `CLAUDE.md` mette in guardia. Il secondo è che senza una casa nessuno misurava la sua grandezza, e il progetto pianificava il tempo su una stima invece che su un numero.

Decisione. Il completamento del Pokedex in Home diventa un sottoprogetto, `pokedex-home-completo/`, con la sua scheda di contesto, la sua riga nella tabella di verifica, la sua riga nel blocco del punto di ripresa e la sua riga nella tabella dei track, e con il quarto passo della procedura eseguito, cioè l'estensione del `covers-paths` delle schede trasversali. Nello stesso tempo esso è dichiarato obiettivo principale: gli altri sottoprogetti possono concorrervi e restano ciascuno autonomo, con uno scopo proprio che vale anche se questo non si completasse.

Conseguenze. La prima è che il numero si è potuto misurare, e la misura ha cambiato il piano: la chiusura della banca non vincola il Pokedex, né al livello delle specie né a quello delle forme. La seconda è che la relazione fra i track diventa dichiarata invece di implicita, e questo ha un effetto sulle priorità che vale enunciare: un track può essere prioritario per il proprio scopo autonomo pur non essendolo per l'obiettivo principale, e viceversa. La terza è che la parola completo resta da definire, ed è ora una decisione aperta con un posto dove stare.

## ADR-027: la disponibilità per titolo si genera, e la deroga dichiarata poche ore prima si ritira

Data: 2026-09-02. Stato: accettata, e sostituisce una dichiarazione della medesima giornata.

Contesto. La sezione 12 di `recreate-pokemon-distributions-events/STUDIO-04`, scritta poche ore prima, dichiarava che la tabella di disponibilità per specie e per gioco sarebbe stata autorata da fonti e non generata, in deroga alla regola del progetto, e ne dava la ragione: l'implementazione di riferimento tiene i propri dati di legittimità in duecento file binari compressi con struttura diversa per generazione, e leggerli avrebbe richiesto di riscriverne i lettori uno per generazione.

Decisione. La deroga si ritira, perché era fondata su un errore di ricognizione. La domanda sulla disponibilità non richiede i dati degli incontri ma quelli di presenza, che stanno altrove e in forma molto più semplice: le tabelle delle statistiche di base sono array di record a dimensione fissa, un record per voce, con un contrassegno di presenza in un bit noto, e si leggono in cinquanta righe senza riscrivere alcun lettore. La tabella si genera dunque, e `tools/disponibilita-titoli.py` la genera.

Conseguenze. La prima è che la regola del progetto resta intatta e non ha eccezioni su questo dato. La seconda è una lezione sul metodo che vale registrare, perché l'errore è del genere che si ripete: avevo guardato l'insieme dei file che *nomina* la cosa cercata, cioè gli incontri, e avevo concluso dalla loro difficoltà che la cosa fosse difficile. La domanda giusta non era quali incontri esistano in un titolo ma quali voci quel titolo contenga, che è un dato diverso e più vicino. Prima di dichiarare una deroga a una regola conviene chiedersi se la difficoltà stia nel dato o nella formulazione della domanda.

## ADR-028: fra il generatore e il verificatore della fonte vince il verificatore

Data: 2026-09-02. Stato: accettata. Promuove a criterio una osservazione fatta due volte.

Contesto. L'implementazione di riferimento che questo progetto impiega come fonte contiene due parti che possono contraddirsi: un generatore, che compone un esemplare da un incontro, e un verificatore, che giudica se un esemplare sia legittimo. Nei due giorni fra il 2026-09-01 e il 2026-09-02 le due parti si sono contraddette due volte. La prima sul vincolo che lega il seme al bit del sesso dichiarato, dove il generatore scrive il valore dichiarato e il verificatore pretende che il seme lo produca. La seconda sul nome dell'allenatore di un uovo, dove il generatore, incontrando un carattere che la tabella della lingua non contiene, interrompe la scrittura e lascia il campo vuoto, mentre il verificatore rifiuta un nome di lunghezza nulla con una regola esplicita.

Decisione. Dove il generatore e il verificatore della fonte divergono, si segue il verificatore. La ragione non è di gerarchia fra le due parti ma di funzione: è il verificatore a giudicare gli esemplari che questo progetto produce, quindi è la sua nozione di correttezza a determinare se un esemplare sarà accettato.

Conseguenze. La prima è che un difetto del generatore della fonte non è nostro da correggere, e adeguarsi a esso significherebbe ereditarlo. La seconda è un vincolo su come si legge quella fonte: osservare che cosa il suo generatore faccia in un caso limite non stabilisce quale sia il comportamento corretto, perché ciò che un programma fa in un caso che non ha previsto è soltanto ciò che accade. La terza, che è la più utile, è che le due parti della fonte formano insieme un presidio più forte di ciascuna: quando divergono, la divergenza stessa segnala un caso limite che vale studiare, ed è esattamente così che sono stati trovati i due difetti.

## ADR-029: iniettare uno stato di avanzamento non è importare un esemplare

Data: 2026-09-02. Stato: accettata. Introduce una distinzione che ADR-024 non faceva e che il lavoro corrente ha reso necessaria.

Contesto. Il collo di bottiglia della catena verso il deposito è il primo passaggio, cioè il Parco Amici, che muove sei esemplari per sessione e ha un limite giornaliero. Per usarlo serve un salvataggio di quarta generazione in cui il Parco Amici sia disponibile, e questo richiede di avere completato la storia principale di quel gioco. L'utente possiede tre cartucce di quarta generazione, più una quarta di Johto che ha dichiarato il 2026-09-02, e ha indicato la via di iniettare in quelle non completate un salvataggio che abbia già il Parco Amici disponibile, invece di completare tre giochi prima di poter cominciare.

ADR-024 aveva deciso che i salvataggi di terze parti si possono impiegare, con l'obbligo di controllarli, e aveva subordinato l'importazione al giudizio del verificatore esemplare per esemplare. Quella decisione parlava però di esemplari, e questo caso non ne muove nessuno: ciò che entra è uno stato di avanzamento, cioè un insieme di bandiere di evento che dicono che una storia è stata completata.

Decisione. Importare uno stato di avanzamento è ammesso e non richiede la procedura esemplare per esemplare, a tre condizioni. La prima è che il deposito e la squadra del salvataggio importato siano svuotati prima dell'uso, cosicché nessun esemplare di terzi resti nel percorso: se il salvataggio serve a sbloccare il Parco Amici, gli esemplari che ci sono dentro non servono a nulla e la loro presenza è solo un rischio. La seconda è che il salvataggio sia verificato integro e della lingua giusta prima di essere scritto, perché ogni passaggio della catena pretende la stessa lingua ai due capi e l'utente possiede cartucce italiane. La terza è che valga comunque il vincolo generale della regola sull'hardware, cioè il backup in doppia copia del salvataggio originale della cartuccia e il read-back verificato dopo la scrittura: qui non si sta importando un file, si sta sovrascrivendo una cartuccia.

Conseguenze. La prima è che il rischio dichiarato da ADR-024, cioè la sanzione legata a esemplari di provenienza altrui usati in linea o depositati, non si applica a questo caso, perché nessun esemplare di provenienza altrui arriva a destinazione. Resta il rischio proprio della scrittura su cartuccia, che è di natura diversa e che la regola sull'hardware già governa. La seconda è che questa decisione non tocca la questione grande che ADR-024 lasciava aperta e che resta aperta: se impiegare esemplari la cui provenienza non è una partita giocata dentro l'account che custodisce la collezione. La terza è che la distinzione fra stato ed esemplare va tenuta anche in avanti, perché ricorrerà: sbloccare una funzione, ottenere un oggetto necessario a un evento, avere una medaglia sono tutti stati, e nessuno di essi porta con sé la questione della provenienza degli esemplari.

Una nota sulla ridondanza, che è la ragione per cui questa decisione costa poco. La raccolta verificata il 2026-09-02 contiene sei salvataggi di quarta generazione, cioè due di Sinnoh in versione Diamante o Perla, uno di Platino e tre di Johto. Sono più di quelli che servono, quindi la scelta di quale usare si può fare sul criterio della lingua e dello stato invece di essere imposta dalla scarsità.
## ADR-030: sullo stato della catena si scrive, sulla procedura del deposito intermedio no

Data: 2026-09-03. Stato: accettata. Non modifica il limite di perimetro sul deposito intermedio: ne definisce il confine su un caso che si è presentato e che il limite, come era scritto, non distingueva.

Contesto. Il progetto porta un limite dichiarato in quattro file tracciati e motivato in una nota locale fuori dal controllo di versione: l'assistenza tecnica non copre l'installazione e l'uso del deposito intermedio e del suo strumento di trasferimento su questa console, e il limite non si riapre implicitamente dentro un altro lavoro. Il 2026-09-03 l'utente ha collegato quel deposito da sé e ha consegnato settantanove fotografie della sequenza, chiedendo che i passaggi fossero registrati.

La richiesta cade esattamente sul confine. Una parte di ciò che quelle fotografie contengono è procedura, cioè come si arriva a far partire quel software; un'altra parte è stato del progetto e vincoli che la catena impone al piano, cioè capienza del deposito, sorte degli oggetti tenuti, legame fra identificativo di rete e console, e un conto alla rovescia in corso. Il limite come era scritto non distingueva le due, e senza una distinzione scritta sarebbe eroso dalla prima richiesta che le mescola.

Decisione. Si registra lo stato e si tacciono le procedure. Entrano nei file tracciati i fatti che servono a pianificare e non a operare: che l'ultimo anello della catena risponde, quali vincoli numerici impone, quali conseguenze quei vincoli hanno sul lotto che il progetto produce. Non entrano, in nessuna forma e in nessun file, le istruzioni per ottenere, installare o far funzionare quel software, né il troubleshooting dei suoi errori. Un codice di errore incontrato si può nominare come fatto accaduto quando serve a spiegare perché un requisito esista; non si può accompagnare con la sua soluzione.

Conseguenze. La prima è che le fotografie restano materiale locale e non entrano nel repository, come già prescrive la regola sugli screenshot, e la nota di studio che ne discende dichiara in apertura la distinzione invece di applicarla in silenzio. La seconda è che una circostanza della motivazione del limite va aggiornata senza che il limite cada: quella motivazione poggiava fra l'altro sull'assenza di un identificativo di rete anteriore alla chiusura del negozio digitale, e un identificativo è stato creato il 2026-09-03; poiché non produce alcuna cronologia di acquisti anteriore, la via ufficiale per ottenere quel software resta inesistente e la ragione del limite è intatta. È cambiato un presupposto tecnico e non il motivo. La terza è che questa decisione non autorizza nulla di nuovo: descrive dove passa una linea che esisteva già, cosicché la prossima sessione non debba ricavarla da capo e non rischi di spostarla senza accorgersene.
## ADR-031: l'ambito è tutti gli esemplari da distribuzione, e le classi restano separate

Data: 2026-09-04. Stato: accettata.

L'utente ha deciso che la collezione comprende tutti gli esemplari da distribuzione esistenti, senza eccezione e senza selezione, e che la ricerca deve andare a cercarli ovunque siano invece di fermarsi alle fonti che il progetto già leggeva. La decisione supera l'ambito registrato il 2026-09-03, che parlava di 2686 voci: quel numero veniva da due sole fonti e non era l'insieme.

Ne discende la struttura dell'asse degli eventi, che nasce ora da tre fonti e non da una. La prima è la tabella delle carte meraviglia di terza generazione, che vive nel codice del verificatore. La seconda sono i file binari della base dei doni segreti, dalla prima alla nona generazione. La terza sono le tabelle degli incontri del verificatore, dove stanno le distribuzioni in cui il dono era un oggetto, le periferiche, i giochi da console fissa, i doni interni condizionati e le incursioni da distribuzione.

Le classi restano dichiarate e separate nell'uscita, e questa è la parte della decisione che vale più del numero. Una distribuzione in cui il dono era un oggetto è un evento a tutti gli effetti, e la sola ragione per cui sfuggiva è che il verificatore la tiene fra gli incontri statici; un esemplare di Colosseum non è invece una distribuzione ma un incontro ordinario di un gioco diverso, irripetibile altrove; un dono condizionato di ottava generazione pretende il salvataggio di un altro gioco e non una consegna. Sommarle in un totale unico darebbe un numero grande e inutilizzabile, e toglierebbe a chi colleziona la possibilità di ridiscutere l'ambito senza rifare la misura.

Una classe resta fuori dall'asse per scelta motivata, ed è quella dei trasferimenti da Pokemon GO. Non sono esemplari da distribuzione ma una porta di ingresso permanente: dire che una specie è ottenibile da quel gioco è un'affermazione sulla sua reperibilità, cioè la materia dell'asse delle specie, e non un collezionabile in più con un allenatore e una data propri. Sono contati e visibili nel censimento, dove la loro classe dice che cosa sono, e non entrano nel conto che misura la coda di produzione. Non sono nemmeno entrati fra le fonti dell'asse delle specie, e la ragione è diversa: quella colonna dichiara i materiali che il progetto possiede, e un account di quel gioco con quelle specie non lo possediamo.

Resta dichiarato il limite che nessuna di queste scelte può togliere: il censimento copre ciò che il verificatore sa. Una distribuzione che nessuna sua tabella conosce non comparirebbe, e da dentro non avremmo modo di accorgercene. Il rimedio non è tecnico ma di metodo, cioè il confronto con elenchi indipendenti, e il primo è stato fatto lo stesso giorno con il deposito di Pokemon Box.

## ADR-032: l'ottenibilità sostituisce la presenza, e il risultato precedente era un limite inferiore

Data: 2026-09-04. Stato: accettata. Supera in parte il risultato registrato con ADR-026 e nella scheda del track.

Il progetto rispondeva alla domanda su quali specie la chiusura della banca porti via usando il contrassegno di presenza delle tabelle delle statistiche, cioè l'affermazione che una specie esiste nei dati di un gioco. Da lì veniva il risultato per cui tutte e milleventicinque le specie sono raggiungibili per via diretta e nessuna è vincolata dal 26 febbraio 2027.

La presenza non è però l'ottenibilità. Un gioco moderno porta i dati di una specie anche soltanto perché il deposito gliela possa mandare: la specie esiste nel gioco, si può allenare e mostrare, e non si può prendere. Contarla fra le raggiungibili per via diretta significa dichiarare raggiungibile senza banca qualcosa che per entrare in quel gioco dalla banca deve passare, che è il contrario del vero.

Si adotta quindi la misura per incontro. Per ciascun titolo a via diretta si leggono le tabelle dei luoghi selvatici, degli incontri fissi, dei doni, degli scambi interni e delle incursioni, e l'insieme si chiude rispetto alle evoluzioni di quel titolo nei due versi, perché chi prende la forma base ottiene le evolute e dalla riproduzione si ottiene la forma base di una linea. Ai risultati si aggiungono le specie consegnate come dono nelle generazioni che parlano al deposito direttamente, perché un dono non è un incontro e nessuna tabella degli incontri lo dichiara, ma un esemplare consegnato in quelle generazioni arriva al deposito senza toccare la banca.

L'esito numerico non cambia, cioè zero specie vincolate dalla scadenza, e il cambiamento non è nel numero ma in ciò che il numero significa: prima era un limite inferiore, ora è una misura. L'esito nuovo è che quattro specie non hanno alcun incontro in alcun gioco moderno, cioè Celebi, Deoxys, Victini e Zarude: non sono vincolate dalla scadenza perché un dono di ottava generazione le consegna, ma non si prendono giocando, quindi stanno sull'asse degli eventi e chi pianificasse di catturarle perderebbe tempo.

Si accetta infine che la misura sbagli in due versi opposti e che vadano dichiarati entrambi, perché una prima stesura ne dichiarava uno solo e concludeva che l'errore fosse tutto prudente. Il verso prudente è che le tabelle lette non sono tutte, e dove una fonte manca la specie che solo quella consegnerebbe risulta non ottenibile. Il verso rischioso è che gli incontri scritti in codice si leggono con una regola generosa che potrebbe raccogliere un numero che specie non è, e allora una specie risulterebbe ottenibile senza esserlo. Il presidio contro il secondo non è automatico ed è un campione fatto a mano sulle voci più sospette: chi tocchi quella regola rifaccia il campione.

## ADR-033: i gate di igiene si leggono nel testo dello strumento e non nel suo codice di uscita

Data: 2026-09-04. Stato: accettata.

Per un'intera sessione il codice di uscita di `tools/fix-accents.py --check` è stato usato come gate di igiene, e quel programma esce sempre a zero riferendo le sostituzioni nel testo e non nello stato. Ne è seguita una serie di dichiarazioni di igiene a zero che erano vere per quattro controlli su cinque e non stabilite per il quinto, mentre cinque file tracciati portavano seicentoquaranta forme non accentate.

Si stabilisce quindi che per gli strumenti della famiglia tipografica il gate è il testo prodotto e non il codice di uscita, e che il controllo si fa sui soli file per cui la convenzione vale, cioè i file Markdown tracciati: i sorgenti e gli script portano prosa in forma ASCII per scelta e non vanno contati.

Si stabilisce inoltre che una violazione trovata in un documento generato si corregge nella stringa del programma che lo genera e mai nel documento, perché correggere l'uscita di un programma la fa tornare sbagliata alla corsa successiva. È lo stesso principio per cui i documenti generati portano in testa l'avvertenza di non modificarli a mano.

## ADR-034: la fedeltà di un esemplare ricreato si misura sui campi che il verificatore incrocia

Data: 2026-09-04. Stato: accettata.

Il giudizio esterno sul lotto di prima e seconda generazione ha prodotto in tre giri consecutivi tre difetti che appartengono a una sola famiglia: campi distinti che sembrano lo stesso campo. La tabella degli eventi di seconda generazione porta due livelli e ne usavamo uno; il livello di incontro di un uovo non è quello dichiarato ma uno; la fase del giorno deve essere nulla per un dono e vera per un uovo già schiuso, cioè il contrario di come verrebbe da scriverla.

Nessuno dei tre era rilevabile dall'interno. Le prove interne verificavano che i campi fossero scritti dove la struttura li vuole, ed erano verdi mentre tutti e tre erano presenti; il difetto non stava nella scrittura ma nella scelta di quale valore scrivere, che è una domanda a cui solo il verificatore risponde perché è lui a incrociare i campi fra loro.

Si stabilisce quindi che per ogni gruppo di esemplari ricreati il criterio di conformità non è la suite interna ma il giudizio esterno su tutto il gruppo e non su un campione, e che ogni difetto trovato dal verificatore va chiuso con una funzione dedicata e una prova, invece che con una correzione in linea: una funzione si può provare, un'espressione sparsa in mezzo al codice no. Le cinque prove aggiunte in questa occasione, che portano il self-test da quindici a ventidue controlli, sono la forma che questo presidio prende.

## ADR-035: che cosa conta come forma alternativa, e perché la domanda non ha una risposta di fatto

Data: 2026-09-04. Stato: accettata. Chiude la questione che la scheda del track del Pokedex teneva aperta come indeterminatezza su 342 voci.

Il progetto ha cercato per giorni una risposta di fatto alla domanda su quali forme il deposito conti, e la risposta di fatto è arrivata il 2026-09-04 dalle schermate dell'applicazione: il Pokedex mostra una casella per specie. Alcremie compare come `No. 0869` con una sola silhouette, e non con nove caselle né con sessantatré. Il Pokedex Nazionale si ferma inoltre a 807, perché quel catalogo fu ritirato dopo la settima generazione, e tutto ciò che segue è ripartito fra i Pokedex per regione della scheda Giochi.

Ne segue che ai fini del completamento del Pokedex le forme non contano affatto, e che non esiste una singola percentuale da inseguire ma un insieme di contatori per regione. Questo però risponde a una domanda che non è la nostra, e la distinzione è il contenuto di questa decisione: l'obiettivo dichiarato del progetto è la collezione, cioè possedere gli esemplari, non accendere le caselle. Un Alcremie alla panna di fragola con la fragola sopra è un oggetto che si possiede o non si possiede, e che il catalogo non lo distingua dal suo gemello al latte non lo rende il medesimo oggetto.

La domanda su che cosa conti come forma non ha quindi una risposta di fatto, perché nessuna autorità la definisce per la collezione, e va decisa. Le definizioni candidate sono tre e portano numeri diversi.

La prima è la forma come indice del dato, cioè ciò che i giochi memorizzano nel campo della forma. Su questa base il progetto enumera 522 voci di forma e Alcremie ne porta nove, che sono le creme.

La seconda è la variante visibile, cioè ciò che un collezionatore distingue guardando. Su questa base Alcremie porta sessantatré combinazioni di crema e decorazione, e la discussione della comunità consultata il 2026-09-04 ne registra sette come aspetti cromatici distinguibili, il che dà la misura di quanto la definizione cambi il conto sulla medesima specie.

La terza è la voce ottenibile e conservabile, cioè la coppia di specie e forma che può esistere dentro una scatola. Su questa base si escludono le 170 voci di forma di sola battaglia, che nel deposito non possono esistere, e le 10 forme totemiche, che al trasferimento tornano alla forma base o non si trasferiscono affatto.

Si adotta la terza definizione, e il bersaglio dell'asse delle forme diventa quindi 342 voci: sono le 522 enumerate meno le 170 di sola battaglia e le 10 totemiche. Quelle 342 erano marcate come indeterminate proprio perché non si sapeva se il deposito le contasse; ora si sa che non le conta come caselle, e si decide che la collezione le conta come oggetti.

La decorazione di Alcremie resta fuori, e la ragione va scritta perché è il caso su cui la scelta pesa di più. Il campo che la porta non è il campo della forma: è un campo separato, come lo sono il fiocco o l'oggetto tenuto, e chiamare forma un parametro che il formato tiene altrove significherebbe cambiare la definizione per una specie sola. Alcremie contribuisce dunque con nove voci e non con sessantatré. Chi volesse le sessantatré perseguirebbe un obiettivo diverso e più grande, e la differenza su quella sola specie è di cinquantaquattro esemplari, cioè più di quanto pesino le forme di molte generazioni intere: è precisamente il genere di scelta che va fatta esplicitamente prima e non per accumulo dopo.

Resta dichiarato un limite di questa decisione. Essa non stabilisce che il deposito conservi le 342 come voci distinte nel proprio archivio, che è un fatto che nessuna schermata mostra: stabilisce che il progetto le persegue come oggetti. Se un giorno si scoprisse che il deposito le fonde, la decisione non cambierebbe, perché l'oggetto resterebbe distinto anche se il catalogo non lo mostrasse.
## ADR-036: una prova di simmetria non coglie un errore simmetrico

Data: 2026-09-04. Stato: accettata.

Il lettore dei depositi di sesta generazione decifra ciascun esemplare e ne rimette in ordine i quattro blocchi secondo una permutazione scelta dalla costante di cifratura. La direzione della permutazione era invertita: la tabella dice, per ogni posizione logica, quale blocco del dato cifrato la occupa, e il programma faceva l'opposto.

Il difetto non si è manifestato come un errore per due ragioni concorrenti, ed è la coppia a renderlo istruttivo. La prima è che la somma di controllo del formato somma parole a sedici bit ed è quindi invariante rispetto all'ordine dei blocchi: ogni struttura risultava valida e una parte di esse portava semplicemente campi presi dal blocco sbagliato, cioè numeri leciti nel posto sbagliato. La seconda è che il self-test verificava che cifrare e decifrare si annullassero, e passava: le due funzioni erano sbagliate nello stesso modo, e la loro composizione restava l'identità.

Se ne trae la regola che questa decisione registra. Una prova che verifichi la composizione di due funzioni inverse non stabilisce nulla sulla correttezza di ciascuna, perché un errore applicato in andata e disfatto al ritorno la lascia verde. Una prova di simmetria è quindi una prova di coerenza interna e non di correttezza, e va accompagnata da almeno un ancoraggio esterno: un valore atteso letto dalla fonte, un conto confrontato con quello del verificatore, un vettore noto. Nel caso presente il difetto è stato trovato soltanto confrontando il numero di esemplari letti dal nostro lettore con quello elencato dal rapporto del verificatore, cioè da fuori, ed era del dieci per cento su tutti e tre i file provati.

Ne discende una prescrizione operativa per i lettori di formato che questo progetto scrive. Ogni lettore deve avere, oltre alla prova di simmetria dove ha senso, almeno un controllo il cui valore atteso non venga dal lettore stesso: il conto delle voci confrontato con quello di una implementazione indipendente, il tetto di specie della generazione, la dimensione attesa di una tabella. È lo stesso principio per cui il progetto ha stabilito che le prove interne vanno dove il fallimento è visibile e il giudizio esterno dove non lo è, applicato al caso in cui il fallimento non è visibile nemmeno a una prova che sembra completa.

## ADR-037: i salvataggi esterni si valutano per provenienza, e i tre dei forum non sono una fonte di esemplari

Data: 2026-09-04. Stato: accettata. Precisa l'ambito di ADR-024 sull'uso dei salvataggi di terzi.

I cinque salvataggi di 3DS della raccolta sono stati sottoposti al verificatore uno per uno, con il rapporto sui box che ne dichiara la legittimità riga per riga. L'esito separa i cinque in due gruppi che coincidono esattamente con la loro provenienza, senza eccezioni.

I due che vengono dalla raccolta contribuita di Project Pokemon sono partite vere: Rubino Omega porta settecentotrentasette esemplari legali su settecentosessantanove, Y ne porta seicentoquarantasei su seicentosettantacinque con cinquecentosei specie distinte. Sono fonti utilizzabili.

I tre che vengono dai forum italiani sono costruiti: Rubino Omega B porta un esemplare legale su quattrocentosessantadue, X uno su quattrocentocinquantuno, UltraSole due su cinquecentocinquantotto, e in tutti e tre i punti allenamento superano il tetto su quasi ogni esemplare. La descrizione che il forum stesso dava di essi, cioè partite complete con valori individuali e punti allenamento al massimo, era esatta e ne descriveva la costruzione.

Su uno di quei tre la riparazione automatica è stata provata fino in fondo, correggendo punti allenamento, geolocalizzazione, data e luogo di incontro su centinaia di esemplari: il conto dei legali è passato da uno a uno. Se ne conclude che il difetto non stia nei campi che si possono riscrivere ma nel fatto che quegli esemplari non hanno una storia che stia in piedi, e che rimettergliela significherebbe rigenerarli, cioè fare per la sesta generazione ciò che il progetto fa per le prime tre. Non è una riparazione ed è un progetto a sé.

Si stabilisce quindi che i tre salvataggi dei forum restano nella raccolta come veicoli, cioè come partite avanzate su cui girare quando serva uno stato di avanzamento secondo ADR-029, e non come fonti di esemplari; e che i due di Project Pokemon sono fonti di esemplari a tutti gli effetti, con l'obbligo di verifica che ADR-024 già impone.

Si stabilisce inoltre un criterio di triage per i salvataggi futuri, che costa un solo rapporto sui box e sostituisce ore di lavoro: prima di studiare o riparare un salvataggio esterno se ne legge il rapporto e se ne conta la quota di legali. Sotto una quota bassa il file non è una fonte e nessuna riparazione lo renderà tale, quindi non vi si spende altro tempo.

## ADR-038: una struttura di dono è un modello e non un esemplare, e la differenza si misura sui valori

Data: 2026-09-04. Stato: accettata. Ritira l'affermazione che la quarta generazione fosse quasi gratis.

Il progetto aveva stabilito, guardando la forma della base dei doni di quarta generazione, che quella generazione non richiedesse alcuna ricostruzione del generatore pseudocasuale, perché la carta porta al proprio interno una struttura di esemplare completa e in chiaro. Il lotto prodotto su quella premessa è stato rifiutato dal verificatore in blocco, duecentoquarantasette voci su duecentoquarantasette.

La premessa era falsa e il modo in cui lo era va enunciato come regola, perché non riguarda soltanto quella base dati. La struttura era ben formata e insieme incompleta: somma di controllo corretta, specie nell'intervallo, livello ed esperienza coerenti, allenatore storico presente, e tuttavia i trenta bit dei valori individuali a zero su tutte e duecentoquarantasette le voci e il valore di personalità pari a uno su centodiciannove di esse, che nella convenzione della fonte non è un valore ma l'ordine di generarne uno non cromatico. Il dono non conteneva l'esemplare: conteneva la sua descrizione più il procedimento per completarla, e i bit mancanti erano 11218, forniti al momento della riscossione dalla console di chi riceveva.

Se ne trae la prescrizione che questa decisione registra. La completezza di una struttura non si stabilisce dalla sua forma ma dai suoi valori, e il controllo da fare prima di dichiarare che un dato è utilizzabile è statistico e non sintattico: si conta quante voci portino un campo interamente nullo e quante portino un valore che il formato riserva come segnale. Un campo nullo su tutte le voci non è un caso, è una dichiarazione di assenza; un valore piccolo e ricorrente in un campo che dovrebbe essere uniforme non è un valore, è un codice. Nessuna somma di controllo può dirlo, perché una somma verifica che i byte siano quelli che qualcuno ha scritto e non che siano tutti quelli che servono.

Ne discende anche la revisione di un giudizio di costo. La quarta generazione non è più economica della terza per la parte che conta, cioè la composizione dell'individuo: è la medesima classe di problema, con la differenza, reale ma di grado, che il modello fissa già specie, mosse, livello, palla, allenatore, lingua e fiocchi.

## ADR-039: la provenienza di un salvataggio è un indizio di priorità, non un criterio di qualità

Data: 2026-09-04. Stato: accettata. Restringe ADR-037, che resta valida nel proprio ambito.

ADR-037 aveva registrato che su cinque salvataggi di 3DS la provenienza predice la qualità senza eccezioni: i due della raccolta contribuita di Project Pokémon sono partite vere e legali quasi al cento per cento, i tre dei forum italiani sono costruiti e legali all'uno per mille. La regolarità era reale sul campione e la conclusione operativa, cioè leggere il rapporto sui box prima di spendere tempo su un file, resta giusta.

L'estensione della regolarità alla quarta generazione è però falsa, e il caso che la smentisce non è marginale. Dei due salvataggi di Argento SoulSilver della raccolta, quello di Project Pokémon porta novantuno esemplari, tutti legali, sessantuno specie e nessun esemplare da evento; quello del forum italiano ne porta quattrocentoquarantanove, di cui quattrocentoquarantacinque legali, trecentocinquantacinque specie distinte e diciassette esemplari da evento fatidici tutti legali con i loro allenatori storici. Il file del forum è il più ricco della raccolta ed è quello che ha fatto da testimone esterno alla correzione del generatore di quarta generazione.

Si stabilisce quindi che la provenienza non entra nel giudizio di qualità di un salvataggio. Entra al più nell'ordine con cui si esaminano i file quando sono molti, e anche là il costo di sbagliare ordine è un minuto. Il criterio resta uno solo ed è il rapporto sui box del verificatore, che va letto su ogni file prima di trarne qualsiasi conclusione, e nessuna regolarità osservata su un campione piccolo lo sostituisce.

Vale enunciare anche la ragione per cui la regolarità reggeva sul primo campione e cade sul secondo. I tre file di sesta generazione erano stati descritti dai forum stessi come partite complete con valori individuali e punti allenamento al massimo, cioè erano costruiti per uno scopo, il gioco competitivo, che impone di riscrivere ogni esemplare. Un salvataggio di quarta generazione di un forum non ha quella spinta, e può essere semplicemente la partita lunga di una persona. La variabile che predice la qualità non è dunque il sito da cui il file viene ma lo scopo per cui è stato costruito, che il sito non dichiara e il rapporto sui box invece rivela.

## ADR-040: le ventotto voci coreane di quarta generazione richiedono un veicolo coreano, e la scelta resta aperta

Data: 2026-09-07. Stato: proposta, con la decisione rinviata all'utente. Discende dal giudizio esterno del medesimo giorno sul lotto di quarta generazione.

Il lotto di quarta generazione è stato giudicato per intero: duecentodiciannove voci su duecentoquarantasette sono conformi, e le ventotto rifiutate sono tutte e sole quelle coreane, con un solo rilievo identico su ciascuna, cioè che il fiocco riservato alle distribuzioni ufficiali non può attraversare il servizio di scambio globale.

La causa è stata letta sul codice della fonte e non supposta, ed è una proprietà del sistema e non dei nostri byte. In quarta generazione i giochi coreani non potevano scambiare direttamente con quelli internazionali, per una ragione di rappresentazione: il coreano usa un blocco di glifi che le versioni internazionali non hanno in tabella. L'unico ponte fra i due mondi era il servizio di scambio globale, che nel passaggio sostituiva il nome dell'allenatore con una traslitterazione presa da un insieme chiuso di quattro nomi. Su quel medesimo ponte agiva però un filtro di contenuto, che rifiutava le uova e gli esemplari con quel fiocco. Ne segue che un esemplare da evento coreano in un salvataggio internazionale di quarta generazione è storicamente impossibile, e che la classe non è rara ma vuota.

Ne discende il punto che rende questa una decisione e non una riparazione. La condizione non è una proprietà dell'esemplare ma della coppia formata dall'esemplare e dal salvataggio che lo ospita: la regola confronta la lingua dell'allenatore attivo con quella dell'esemplare e si attiva soltanto quando le due cadono su lati opposti della barriera. Non c'è nulla da correggere nei byte, e non lo si potrebbe fare in ogni caso senza distruggere l'esemplare: togliere il fiocco lo renderebbe conforme e insieme falso, perché quel fiocco è ciò che dichiara la sua provenienza da una distribuzione ufficiale.

Le vie possibili sono tre e portano costi diversi.

La prima è rinunciare alle ventotto voci. Il costo si misura e vale cinque esemplari, non ventotto: le ventotto coprono ventitré specie e diciotto di esse hanno un gemello in un'altra lingua dentro il medesimo lotto, mentre Arcanine, Feebas, Munchlax, Rayquaza e Tangrowth compaiono fra i doni di quarta generazione soltanto in distribuzioni coreane. Le cinque specie restano ottenibili altrove nei giochi a via diretta, quindi la rinuncia non tocca l'asse del Pokedex; tocca l'asse degli eventi, che è quello sotto scadenza.

La seconda è usare un veicolo coreano di quarta generazione come stazione intermedia, caricandovi le ventotto voci e trasferendole poi in avanti. Richiede un salvataggio coreano di quarta generazione, e va verificato prima di sceglierla se il passaggio verso la quinta generazione, che è un trasferimento e non uno scambio, sia soggetto alla medesima barriera: la regola letta oggi riguarda lo scambio in quarta generazione e non dice nulla sul trasferimento in avanti, e senza quella verifica la via non è dimostrata percorribile.

La terza è cercare le cinque specie mancanti fra le distribuzioni delle generazioni successive, dove la barriera coreana non esiste più, e accettare per le altre diciotto il gemello di un'altra lingua. Costa una lettura della base dei doni di quinta generazione in avanti, che è lavoro già in programma per altre ragioni.

AGGIORNAMENTO del 2026-09-07. La verifica che questa decisione rinviava è stata fatta, e l'esito cambia il costo della seconda via. La barriera è delimitata nel sorgente da due condizioni concordi: il verificatore la applica soltanto quando il formato dell'esemplare è il quarto, e la regola restituisce falso quando la generazione dell'allenatore attivo non è la quarta. Non è quindi una proprietà dell'esemplare ma una condizione valutata su un esemplare di quarta dentro un salvataggio di quarta. Il passaggio verso la quinta è un trasferimento e non uno scambio, e una volta che l'esemplare è di quinta generazione quel controllo non viene eseguito. La seconda via è dunque percorribile e non sposta il problema di un anello: il suo costo è un salvataggio coreano di quarta generazione come stazione di passaggio, attraversata una volta sola, e non la perdita di cinque specie.

Si registra intanto il fatto e la misura, e si rinvia la scelta, perché le tre vie hanno costi che dipendono da materiale e da verifiche non ancora disponibili. Vale però fissare fin d'ora il criterio con cui si sceglierà: la seconda via si adotta soltanto se il trasferimento in avanti risulta libero dalla barriera, perché altrimenti sposterebbe il problema di un anello senza risolverlo, e la terza si adotta soltanto per le cinque specie e non per le diciotto, perché sostituire un gemello quando l'originale è disponibile impoverirebbe la collezione senza guadagno.

## ADR-041: l'asse dei cromatici è un secondo asse e non un fattore, e va misurato invece che moltiplicato

Data: 2026-09-07. Stato: accettata quanto all'ambito, aperta quanto alla misura.

L'utente ha stabilito il 2026-09-07 che la collezione comprende la versione cromatica di ciascuna voce, e che quindi la quantità globale è quasi il doppio. La decisione di ambito si registra come presa; ciò che questa decisione aggiunge è che il quasi non è una cautela di linguaggio ma la sostanza del problema, e che trattare i cromatici come un fattore due sarebbe un errore di misura e non una approssimazione.

Un cromatico non è una forma. La distinzione va enunciata perché governa dove l'informazione sta e come si conta. Una forma è un valore memorizzato in un campo della struttura, e si enumera leggendo quel campo dalle tabelle del gioco. La lucentezza non è memorizzata in alcun campo: discende da una relazione fra il valore di personalità e i due identificativi dell'allenatore, cioè dalla condizione che la somma esclusiva delle quattro parole a sedici bit sia minore di otto. Ne segue che un cromatico ha la medesima specie e la medesima forma del suo gemello ordinario, e che i due si distinguono soltanto per la loro storia di generazione. Per il catalogo sono la stessa casella; per la collezione, che ADR-035 ha stabilito contare oggetti e non caselle, sono due oggetti.

Il fattore non è due, e le ragioni per cui non lo è sono tre. La prima è che alcune specie non possono essere cromatiche per costruzione, perché il gioco lo impedisce nel codice dell'incontro: sono i blocchi che la comunità chiama shiny lock. La seconda è che il blocco non è una proprietà della specie ma dell'incontro, e la medesima specie può essere bloccata in un gioco e libera in un altro, o essere stata bloccata e poi liberata da una distribuzione successiva, come è accaduto ai quattro leggendari disgraziati e ai due di copertina della nona generazione. La terza è che dove il blocco esiste davvero e non è mai stato tolto, la voce cromatica non è difficile da ottenere: non esiste, e contarla nel bersaglio significherebbe fissare un obiettivo irraggiungibile.

Da qui la prescrizione, che è la parte vincolante di questa decisione. Il bersaglio dell'asse dei cromatici non si ottiene moltiplicando per due il bersaglio delle voci, e non si ottiene nemmeno sottraendo un elenco divulgativo. Si ottiene misurando, per ciascuna coppia di specie e forma, se esista almeno un incontro, in un qualsiasi gioco e per una qualsiasi via, la cui definizione ammetta la lucentezza. È la medesima disciplina già applicata all'ottenibilità con lo strumento che ha sostituito la presenza con l'incontro reale, e la fonte è la stessa, cioè gli archivi degli incontri del verificatore, dove ogni incontro statico e ogni dono dichiarano la propria lucentezza ammessa.

Va dichiarato per onestà che la misura non è gratuita e che il verificatore non la offre già fatta. Non esiste nel suo codice un elenco delle specie bloccate: l'informazione è distribuita su ciascun incontro, in nove generazioni di archivi con formati diversi, e ricavarla richiede uno strumento nuovo che li attraversi tutti. Finché quello strumento non esiste, l'elenco enciclopedico consegnato dall'utente vale come indicazione di dove guardare e non come bersaglio, secondo la regola generale del registro delle fonti.

Si stabilisce infine che l'asse dei cromatici non entra nella metà sotto scadenza fino a che la misura non è fatta, e la ragione è dimensionale. La metà sotto scadenza è definita da ciò che la chiusura della banca rende irrecuperabile, e un cromatico di una specie ottenibile in un gioco a via diretta non è in quella categoria; lo è invece il cromatico di un esemplare da evento, che condivide la sorte del suo gemello ordinario. L'asse va quindi partizionato con lo stesso criterio già usato per le voci ordinarie prima di entrare in qualsiasi pianificazione del tempo.

## ADR-042: la decorazione di Alcremie conta, e la definizione di forma alternativa si allarga

Data: 2026-09-07. Stato: accettata. Modifica ADR-035 sul punto che quella decisione aveva dichiarato come il più pesante.

ADR-035 aveva adottato per l'asse delle forme la definizione di voce ottenibile e conservabile, e su quella base aveva escluso la decorazione di Alcremie con un argomento preciso: il campo che porta la decorazione non è il campo della forma ma un campo separato, come lo sono il fiocco o l'oggetto tenuto, e chiamare forma un parametro che il formato tiene altrove avrebbe significato cambiare la definizione per una specie sola. Su quella base Alcremie contribuiva con nove voci, che sono le creme, e non con sessantatré.

La medesima decisione dichiarava però che la scelta pesava cinquantaquattro esemplari su una specie sola, e che era precisamente il genere di questione da decidere esplicitamente prima e non per accumulo dopo. L'utente l'ha decisa il 2026-09-07, e la decisione è per le sessantatré.

Ne segue che la definizione dell'asse cambia, ed è bene enunciarla nella forma nuova invece di lasciarla implicita in una eccezione. La voce da possedere non è più la coppia di specie e forma, cioè ciò che il formato memorizza nel campo della forma, ma la configurazione visibile e conservabile, cioè ogni combinazione di parametri che produca un esemplare distinguibile a occhio e che una scatola possa contenere. Restano fuori, come prima, le forme di sola battaglia e le forme totemiche, perché nessuna scatola le contiene; e restano fuori le megaevoluzioni e il fattore Gigantamax, per la decisione separata dell'utente del medesimo giorno, che poggia sullo stesso criterio, cioè che sono trasformazioni temporanee e non esemplari.

Va registrato che la definizione nuova è meno comoda della vecchia, e vale dire perché. La vecchia si calcolava da sola, perché bastava leggere un campo dalle tabelle del gioco; la nuova no, perché i parametri che concorrono all'aspetto stanno in campi diversi a seconda della specie e nessuna tabella li raccoglie. Ne segue che l'asse delle forme cessa di essere interamente misurabile dal dato e diventa in parte enumerabile solo da fonti di dominio, che è la ragione per cui il confronto con il foglio comunitario e la lettura di Bulbapedia sulle differenze di forma passano da controlli facoltativi a passi necessari.

Il bersaglio si sposta di conseguenza. La base resta il conto del foglio comunitario, cioè 1389 voci, che già comprende le sessantatré configurazioni di Alcremie e le centotre specie distinte nei due sessi; vi si aggiungono le voci che il foglio sottoconta e noi no, per ora le due forme originarie di Dialga e Palkia, da verificare.

## ADR-043: che cosa l'annuncio di ottobre toglie alla metà che scade, e l'istante esatto della chiusura

Data: 2026-09-07. Stato: accettata. Precisa e completa la correzione alla scadenza già registrata il 2026-08-31.

Il progetto sapeva dal 2026-08-31 che le versioni per console moderna di Rosso Fuoco e Verde Foglia si sarebbero collegate al deposito a ottobre 2026, e ne aveva tratto che per la terza generazione la chiusura della banca cessava di essere l'ultima porta. L'annuncio ufficiale è stato letto per intero il 2026-09-07, e il suo corpo porta cinque fatti che nessuna fonte secondaria riportava e che vanno registrati uno per uno.

Il primo è l'istante esatto della chiusura, che il progetto aveva finora come una data. Il servizio termina giovedì 25 febbraio 2027 alle diciannove del fuso del Pacifico, che nell'ora italiana è le quattro del mattino del 26 febbraio. La differenza non è pedanteria: il progetto scriveva 26 febbraio e lavorava implicitamente su una giornata intera che non esiste, perché di quel giorno restano quattro ore notturne. L'ultimo giorno utile pieno è quindi il 25 febbraio.

Il secondo riguarda due specie che il progetto aveva contato fra le quattro prive di qualsiasi incontro nei titoli a via diretta, insieme a Victini e Zarude. Nelle versioni per console moderna, dopo la Sala d'Onore, due biglietti vengono aggiunti automaticamente allo zaino: uno dà l'incontro con Lugia e Ho-Oh, l'altro con Deoxys. Deoxys esce quindi da quell'elenco, e vi esce anche Celebi, che il deposito regala a chi completi il catalogo dei due titoli. Le specie prive di ogni incontro passano da quattro a due.

Il terzo è che il completamento di quel catalogo non richiede di trasferire alcunché: una specie registrata nel catalogo dei due titoli risulta registrata anche nel deposito una volta stabilito il collegamento. È una via che costa gioco e non trasferimenti, e non consuma la capienza del deposito.

Il quarto è la capienza, che il progetto aveva come punto aperto e non misurato. Il piano a pagamento vale oggi seimila esemplari su duecento scatole da trenta, il piano gratuito trenta in una scatola sola, e con la versione 4.1.0 di ottobre 2026 il piano a pagamento sale a novemila senza cambiamento di prezzo. Confrontato con il bersaglio corrente, che con l'asse dei cromatici tende al doppio delle 1389 voci, il vincolo dimensionale non è stringente e non lo sarà.

Il quinto è che gli esemplari catturati con la palla della zona safari nell'applicazione per telefono diventano trasferibili per la prima volta, e che nel passaggio la loro palla diventa una palla estranea. È una via nuova che si apre e va tenuta perché tocca l'enumerazione delle palle, che è un asse che questo progetto non ha ancora aperto.

L'annuncio dichiara infine che la banca non è attualmente scaricabile, il che non è una notizia nuova ma è la conferma primaria di una condizione che il progetto aveva appreso dall'utente: le due voci che richiedono di averla scaricata prima del marzo 2023 restano fuori portata per questa via e vanno prodotte altrimenti.

Si stabilisce quindi che la partizione della lista fra ciò che scade e ciò che non scade va rifatta dopo ottobre e non prima, perché il canale nuovo cambia il denominatore, e che fino ad allora ogni conteggio di voci sotto scadenza va dichiarato provvisorio con questa ragione accanto.

## ADR-044: la completezza non si dichiara, si misura come chiusura, e ciò che manca si stima

Data: 2026-09-07. Stato: accettata. Nasce da una obiezione dell'utente che è fondata e a cui il progetto non aveva una risposta di metodo.

L'obiezione è questa: dopo settimane di ricerca continuano a comparire pezzi nuovi, e se una ricerca è completa deve essere completa. È corretta come osservazione e la risposta non è che i pezzi nuovi siano pochi: è che il progetto ha usato la parola completa in un senso che non poteva reggere, e che va sostituito con un criterio verificabile.

Ciò che il progetto aveva era la completezza rispetto a un archivio, non rispetto al mondo. La distinzione non è sottile ed è la causa strutturale di tutti i pezzi comparsi, perché le fonti che questo lavoro usa hanno coperture che non sono l'una contenuta nell'altra. La base dei doni del verificatore conosce le carte, cioè i file che una distribuzione consegnava, e non può conoscere per costruzione un evento che una carta non l'ha mai lasciata: la consegna fatta da un apparecchio che scriveva nel salvataggio, il biglietto che sbloccava un incontro invece di dare un esemplare, la ricompensa di un gioco della serie derivata. L'archivio di Serebii conosce gli eventi, cioè le cose accadute, e non sempre ne porta il dato tecnico. Il foglio della comunità conosce ciò che un collezionatore deve possedere, comprese le differenze di sesso e le varianti cromatiche che nessun campo del formato separa. Le tabelle del gioco conoscono le forme che il formato sa rappresentare, comprese molte che oggetti non sono. Quattro fonti, quattro coperture diverse, e nessuna che possa dichiarare la propria completezza dall'interno.

Da qui il criterio che questa decisione adotta, ed è verificabile invece che dichiarativo. Una enumerazione si dice chiusa quando una fonte nuova e indipendente non le aggiunge alcuna voce. Non è una proprietà dell'enumerazione ma della coppia formata dall'enumerazione e dalla fonte con cui la si prova, e si misura contando: quante voci la fonte nuova porta che noi non abbiamo, e quante ne portiamo noi che essa non ha. Finché quel primo numero è diverso da zero il lavoro non è finito, e il progetto lo dichiara invece di chiamarsi completo.

C'è però una domanda che il criterio da solo non risponde, ed è quella che l'utente sta ponendo davvero: quanto manca ancora. Anche quella si può stimare invece che temere, e lo strumento è lo stesso che l'ecologia usa per contare una popolazione che non si può censire, cioè la cattura e ricattura. Se una prima fonte porta $n_1$ voci, una seconda ne porta $n_2$, e le voci presenti in entrambe sono $m$, allora la dimensione della popolazione vera si stima come il prodotto delle due diviso per la sovrapposizione. La quantità utile non è la stima in sé ma la sua differenza dall'unione osservata, che è il numero di voci che nessuna delle due fonti ha visto.

Vanno dichiarate le tre ipotesi su cui quella stima poggia, perché due delle tre nel nostro caso non valgono e la conseguenza va conosciuta. La popolazione deve essere chiusa, cioè non deve nascere né sparire nulla mentre la si misura, e questo per noi è quasi vero perché una distribuzione avvenuta non smette di essere avvenuta, salvo le distribuzioni nuove che continuano a nascere. Le due fonti devono essere indipendenti, e questo per noi è falso: chi compila l'una legge l'altra, e le due si guardano. Ogni voce deve avere la medesima probabilità di essere vista da entrambe, e anche questo è falso, perché una distribuzione con una carta è vista dal verificatore per costruzione e una senza carta non lo è mai.

La direzione dell'errore che ne discende è però conoscibile, ed è la ragione per cui la stima resta utile. Quando le due fonti sono correlate positivamente, cioè quando ciò che una vede l'altra tende a vederlo, la sovrapposizione osservata è maggiore di quella che l'indipendenza produrrebbe, e la stima della popolazione risulta perciò minore del vero. Ne segue che il numero di voci mai viste che il metodo restituisce è un limite inferiore e non una previsione: se dice che ne mancano cinquanta, ne mancano almeno cinquanta.

Si stabilisce quindi che ogni documento di enumerazione di questo progetto dichiari in testa, accanto al proprio conto, contro quali fonti sia stato chiuso e con quale residuo, e che la parola completo non compaia senza quella dichiarazione accanto. Si stabilisce inoltre che l'aggiunta di una fonte nuova produca sempre la coppia di numeri della sovrapposizione, perché è quella coppia e non il totale a dire se il lavoro stia convergendo.

## ADR-045: una distribuzione con più allenatori vale un esemplare per allenatore, e il separatore è l'informazione

Data: 2026-09-07. Stato: accettata quanto al criterio, con un limite dichiarato quanto alla sua applicazione meccanica.

L'utente ha deciso il 2026-09-07 che una distribuzione la cui fonte dichiari più nomi di allenatore vale un esemplare per ciascun nome, e non uno solo. La decisione è coerente con il precedente già stabilito per la prima e la seconda generazione, dove le voci con più allenatori dichiarati hanno prodotto una voce ciascuno, ed è coerente con ADR-035, che conta oggetti e non caselle: due esemplari della medesima consegna con nomi di allenatore diversi sono due oggetti distinguibili guardandoli.

Prima di poterla applicare è però stato necessario correggere un difetto di lettura che l'avrebbe falsata in modo grossolano, e che vale registrare perché è la forma più pura di un errore già incontrato più volte in questo lavoro.

L'archivio separa le varianti di un nome con una interruzione di riga. Il nostro lettore, per una funzione di pulizia generale scritta molto prima e usata ovunque, trasformava ogni interruzione di riga in uno spazio prima di consegnare il testo. Il separatore veniva quindi distrutto proprio nel campo in cui portava tutta l'informazione, e il conto che ne discendeva era doppiamente sbagliato: un nome contenente uno spazio, per esempio quello del decennale scritto come due parole, risultava due allenatori; e nulla distingueva quel caso dalle quattro lettere consecutive di un negozio, che allenatori distinti lo sono davvero.

La misura prima e dopo dà l'ordine di grandezza dell'errore. Contando gli spazi, trecentosettantanove distribuzioni sembravano avere più di un allenatore e l'espansione dava tremilasettantasei esemplari; leggendo il separatore vero, quelle con più di una variante sono trecentoquattro e l'espansione ne dà duemilaottocentonovantasette. Non è una differenza marginale, ed è interamente artefatto di lettura.

Se ne trae la regola generale che questa decisione registra, e che vale oltre il caso: quando si estrae un campo da un documento marcato, si stabilisce per primo quale marcatore porti la struttura di quel campo, e lo si preserva prima di applicare qualunque normalizzazione. Una funzione di pulizia scritta per la prosa distrugge la struttura di un campo che non sia prosa, e lo fa senza errore.

Resta un limite che va dichiarato perché la regola non è meccanica e non lo diventerà. Una interruzione di riga separa varianti, ma che cosa una variante sia dipende dalla distribuzione. Quattro lettere consecutive del medesimo negozio sono quattro allenatori distinti; un nome scritto in giapponese e poi in quattro lingue europee è un allenatore solo, tradotto per il pubblico di ciascuna edizione. La regione dichiarata aiuta a distinguerli e non basta, perché esistono distribuzioni di una sola regione i cui due nomi sono manifestamente lo stesso nome in due lingue.

Si stabilisce quindi che l'espansione si applichi caso per caso e non per regola automatica, che ogni documento generato dichiari quale lettura abbia applicato a ciascuna riga, e che il numero complessivo dell'asse degli eventi resti dichiarato come intervallo finché la distinzione non sia stata fatta su tutte le trecentoquattro distribuzioni interessate. L'intervallo corrente è fra millenovecentottanta e duemilaottocentonovantasette esemplari, dove il minimo è la lettura che non espande nulla e il massimo quella che espande tutto.

## ADR-046: gli esemplari che una catena rifiuta si conservano come file e si aspetta una catena diversa

Data: 2026-09-07. Stato: accettata. Chiude in un modo nuovo la questione delle macchine nascoste, che era aperta dal 2026-09-04 sul lotto di terza generazione e si era allargata il 2026-09-07 a quello di quarta.

Il fatto. Il Trasferimento dalla quarta alla quinta generazione rifiuta gli esemplari che conoscano una macchina nascosta, e il Parco Amici dalla terza alla quarta fa lo stesso. Ne restano esclusi cinque esemplari di terza generazione e undici di quarta, cioè dieci Pikachu che conoscono Surf e un Rayquaza che conosce Volo. Per sei Manaphy che conoscono Vortice esiste una via dichiarata dalla fonte, cioè partire da Diamante, Perla o Platino dove quella mossa non è una macchina nascosta, e quei sei sono quindi salvi.

Le due soluzioni finora considerate erano entrambe perdite. Dimenticare la mossa e trasferire significa trasferire un altro esemplare, perché su un Pikachu Surfista la mossa è la ragione per cui quell'esemplare esiste. Non trasferirli significa non averli nel deposito.

La terza via, proposta dall'utente e adottata da questa decisione, è che le due cose non si escludono e che il tempo lavora a favore. Un esemplare rifiutato da una catena si conserva come file, che è una forma di possesso piena per il progetto anche se non lo è per il deposito, e si attende una catena diversa che non abbia quel vincolo. Il progetto ne sta già tracciando una: lo scambio fra hardware di terza generazione e console corrente, che il track dedicato segue dal 2026-08-31 e che il 2026-09-07 ha visto la dimostrazione pubblica di un adattatore funzionante fra una cartuccia vera e l'emulatore ufficiale.

Perché quella catena non ha il vincolo. Il vincolo delle macchine nascoste appartiene al Parco Amici e al Trasferimento, cioè a due passaggi della catena storica, e non è una regola del formato né del deposito. Una catena che porti un esemplare di terza generazione direttamente alle versioni per console corrente, e da lì al deposito attraverso il canale che apre a ottobre 2026, non attraversa né il Parco Amici né il Trasferimento e non incontra quindi quel vincolo. Va detto che questa è una previsione fondata sulla struttura della catena e non un fatto verificato, perché quell'adattatore non è ancora un prodotto e il canale di ottobre non è ancora aperto.

Ne segue la prescrizione, che vale oltre il caso delle macchine nascoste. Quando un esemplare è prodotto e verificato ma una catena lo rifiuta, non lo si degrada e non lo si altera per farlo passare: lo si conserva nella sua forma corretta, si registra quale vincolo lo blocchi e su quale passaggio, e lo si mette in una coda di attesa che venga riesaminata ogni volta che una catena nuova diventa disponibile. Alterare un esemplare per farlo passare è irreversibile; attendere non lo è.

Si stabilisce inoltre che questa coda sia un elenco tracciato e non una nota, perché il suo scopo è essere riletta fra mesi da chi non ricordi perché quelle voci fossero là, e che ogni voce dichiari il vincolo che la blocca e il passaggio su cui esso agisce, cosicché l'apertura di una catena nuova si possa confrontare con la coda invece che con la memoria.

## ADR-047: la forma di terza generazione non è un campo dell'esemplare ma una resa del gioco, e le quattro caselle di Deoxys si riempiono con quattro corpi e tre biglietti

Data: 2026-09-07. Stato: accettata.

Contesto. Studiando gli esemplari sbloccati dai biglietti è emerso che Deoxys ha una forma diversa a seconda del gioco, e la voce di lavoro del medesimo giorno ne ha tratto due conclusioni, una imprecisa e una falsa: che le forme fossero tre, e che il progetto non le contasse. L'utente ha corretto la prima osservando che sono quattro, perché le due versioni di apertura rendono la forma normale; il controllo sui nostri file ha corretto la seconda, perché la lista di spunta porta le quattro voci da quando è stata generata. Resta da fissare la formulazione esatta del fatto, perché da essa dipende quanti esemplari il progetto debba produrre e quali vincoli di origine essi debbano portare.

Il fatto, verificato sul sorgente del verificatore. In terza generazione la forma non è un campo memorizzato. Il lettore del formato la calcola sempre uguale a zero per ogni specie tranne Unown, dove discende dal valore di personalità, e il ramo di scrittura rifiuta di scriverla per ogni altra specie. Un file di terza generazione che contenga un Deoxys non porta dunque alcuna forma, e non esiste alcun campo in cui la si possa scrivere. Ciò che decide l'aspetto è il gioco che apre il file: le due versioni di apertura rendono la forma normale, la riedizione rossa quella d'attacco, la verde quella di difesa e Smeraldo quella di velocità.

Ne discendono due conseguenze che vanno tenute insieme, perché prese una alla volta portano a due conclusioni opposte ed entrambe sbagliate.

La prima è che le tabelle degli incontri registrano tre voci e non quattro, e non è una lacuna: il biglietto dell'aurora uscì per Smeraldo e per le due riedizioni e non per le due versioni di apertura, quindi non esiste alcun incontro che renda la forma normale. Chi ne concludesse che la forma normale è irraggiungibile sbaglierebbe.

La seconda è che dalla quarta generazione in avanti la forma diventa un campo memorizzato, e che questa specie appartiene all'elenco che il verificatore intitola alle specie che cambiano forma qualunque sia la loro origine. Chi ne concludesse che basta un solo esemplare sbaglierebbe altrettanto, perché il deposito conta caselle e una casella la occupa un corpo.

Decisione. Le quattro caselle di Deoxys si riempiono con quattro corpi e tre biglietti. I tre esemplari dell'isola della nascita si producono con i loro tre giochi di origine, che sono un dato dell'incontro e non una scelta; il quarto corpo si ottiene duplicando uno qualsiasi dei tre e portandolo alla forma normale dopo il trasferimento, dove la forma esiste come campo e il cambiamento è lecito qualunque sia l'origine. Non si tenta di produrre un quarto esemplare con un gioco di origine che quel biglietto non ebbe mai.

Si stabilisce inoltre, come regola generale e non come nota su questa specie, che quando una fonte attribuisce a un esemplare una proprietà che il suo formato non memorizza, quella proprietà non è un campo da riprodurre ma una funzione del contesto di lettura, e va registrata come tale nella documentazione. Confondere una resa con un campo produce due difetti opposti e simmetrici: si cerca di scrivere ciò che non si scrive, oppure si conclude che ciò che non si scrive non esiste.

## ADR-048: i lotti restano file completi, e un canale ricostruito vale come oracolo e non come sostituto

Data: 2026-09-08. Stato: accettata.

Contesto. Lo Studio 04 ha stabilito che i servizi in rete di quarta e quinta generazione, chiusi nel 2014, sono stati ricostruiti da terzi e che per quella via un gioco può ricevere doni segreti veri attraverso il proprio canale di consegna. Da quel fatto avevo tratto una conseguenza operativa e l'avevo scritta come regola: se una parte dei doni si può ricevere invece che comporre, quella parte non va composta. L'utente ha risposto che vuole comunque i lotti come file completi e tutti conformi, e ha chiesto se ricevere sia davvero più conveniente che comporre.

La risposta è che non lo è, e la regola che avevo enunciato era sbagliata nel modo peggiore, cioè plausibile. Va corretta con i suoi motivi, perché la stessa tentazione tornerà ogni volta che comparirà un canale nuovo.

Il primo motivo è la copertura. La testimonianza su cui poggia la via elenca una ventina di doni per gioco, non le duecentoquarantasette voci di quarta e le settecento di quinta che abbiamo prodotto. Una via che copre un sottoinsieme non sostituisce una che copre l'insieme.

Il secondo è la selettività, e conta più della copertura. La consegna per quel canale è casuale e produce duplicati: non si chiede una carta, si ricevono carte finché non esce quella che si voleva. Una via che non si può indirizzare non è una via di produzione, è una lotteria con un catalogo.

Il terzo è la dipendenza. Un file su disco non smette di esistere; un servizio non ufficiale sì, e questo progetto nasce esattamente dall'osservazione che un servizio ufficiale con vent'anni di storia sta per chiudere. Fondare la produzione su un secondo servizio, più fragile del primo, contraddice la ragione per cui il progetto esiste.

Il quarto è il più interessante e rovescia del tutto la premessa. Un dono di quinta generazione ricevuto oggi scrive nell'esemplare la data di oggi, e per un evento chiuso nel 2013 quella data è precisamente la firma con cui la comunità riconosce la via del nome di dominio. I nostri settecento esemplari di quinta generazione portano invece centocinquantasette date distinte fra il 2010 e il 2013, cioè quelle storiche dichiarate dalle carte, verificate sui file il 2026-09-07. Sul solo asse che un osservatore esterno guarda per primo, l'esemplare composto da noi è più fedele di quello ricevuto dal canale ricostruito. È il contrario di ciò che l'intuizione suggerisce, e nasce dal fatto che noi possiamo scrivere una data che il gioco, ricevendo oggi, non può.

Decisione. I lotti restano quello che sono, cioè file completi e conformi per ogni voce enumerata, e la loro produzione non si sospende in attesa di alcun canale. La via del canale ricostruito non entra nella produzione.

Le si assegnano invece tre impieghi distinti, in ordine di valore, e sono impieghi che la produzione per file non può avere.

Il primo è l'oracolo, ed è la ragione principale per cui vale percorrerla. Un esemplare ricevuto davvero dal gioco è verità di riferimento: confrontarlo campo per campo con il nostro gemello composto dice se il nostro modello sia giusto, e lo dice in un modo che nessun verificatore può, perché il verificatore controlla la conformità a un modello mentre questo confronto controlla il modello stesso. Basta un solo esemplare per carta per rendere il confronto informativo, e la quinta generazione è la scelta giusta per la prova perché non richiede il punto di accesso aperto.

Il secondo è il ponte per i ventotto coreani. Là non si tratta di produrre ma di trasportare, e il sistema di scambio globale è l'unico passaggio che la barriera di lingua della quarta generazione ammetta: se quello ricostruito attraversa davvero la barriera, sostituisce una stazione coreana in emulazione con un servizio già in piedi.

Il terzo riguarda ciò che non è un esemplare e che i nostri generatori non producono affatto, cioè gli oggetti chiave e le applicazioni che alcune distribuzioni consegnavano, fra cui uno mai distribuito fuori dal Giappone. Non occupano una casella nel deposito e quindi non toccano l'obiettivo, ma appartengono alla storia delle distribuzioni che il progetto documenta.

Si stabilisce infine la regola generale che questa correzione produce, perché è la parte riusabile. Un canale nuovo non si valuta su quanto sia più autentico di quello in uso, ma su quattro proprietà separate: quante voci copra, se si possa indirizzare a una voce scelta, quanto duri, e quale traccia lasci nell'esemplare. Un canale può essere più autentico e insieme peggiore su tutte e quattro, ed è precisamente questo caso.

### Revisione del 2026-09-08, dopo la misura sul codice del servizio

I passi B1 e B2 della roadmap sono stati eseguiti leggendo il codice invece delle testimonianze, e correggono due dei quattro motivi. La decisione non cambia, ma i motivi sì, e vanno riscritti perché una decisione difesa da un motivo falso cade alla prima obiezione.

Il primo fatto corregge una confusione fra due strati che STUDIO-04 aveva segnalato come da verificare e che era reale. Il servizio che fornisce il sistema di scambio globale dichiara nel proprio README, alla voce su ciò che funziona, il sistema di scambio, i video delle lotte, il vestiario, i caricamenti di scatola, le fotografie dei musical, la torre e la metropolitana, le classifiche e la piazza: i doni segreti non ci sono, e compaiono invece nel proprio documento di prospettiva fra le cose che l'autore vorrebbe avere. Non li distribuisce. Li distribuisce l'altro strato, quello dell'emulazione generale della connessione, che è un progetto diverso.

Il secondo fatto falsifica il motivo della selettività, che era il secondo dei quattro. Avevo scritto che la consegna è casuale e che una via che non si può indirizzare non è produzione ma una lotteria: è falso, e veniva dalla testimonianza di un utente invece che dalla documentazione. Il progetto che distribuisce i doni documenta il contrario: ogni gioco ha una cartella con un elenco numerato dei propri doni, e si sceglie quale ricevere impostando l'orologio della console al giorno dell'anno corrispondente al numero di riga. La via è quindi indirizzabile con precisione.

Il terzo fatto sostituisce quel motivo con uno più forte, e nasce dallo stesso meccanismo che lo ha falsificato. Per scegliere un dono si deve impostare una data arbitraria, quindi l'esemplare che ne esce non porta la data di oggi ma la data che si è dovuta impostare per ottenerlo, cioè un giorno di gennaio o febbraio scelto per il suo numero. Il quarto motivo, che era già il più forte, diventa quindi ancora più netto: non si tratta di una data recente ma di una data priva di senso.

Il quarto fatto è la misura della copertura, che era il primo motivo ed esce confermato oltre le attese. Per le cartucce italiane che il progetto possiede, il catalogo dichiara trentaquattro carte per Diamante, diciotto per Platino e sedici per Argento SoulSilver; le cartelle di Perla, Oro HeartGold e dei quattro titoli di quinta generazione in italiano non esistono affatto, e quella di Bianco esiste ma contiene trecentosettantasette voci fra musical e sfondi e nessuna carta. Ne segue che per la quinta generazione italiana il canale non distribuisce alcun Pokemon, e per la quarta ne distribuisce al più sessantotto contro le duecentoquarantasette che abbiamo prodotto.

I motivi validi restano quindi tre: la copertura, ora misurata e non stimata; la dipendenza da un servizio non ufficiale; e la traccia, che è peggiore di quanto avessi scritto. Il motivo della selettività si ritira.

Gli impieghi assegnati alla via non cambiano, e il primo si rafforza: proprio perché il dono è indirizzabile, l'oracolo diventa praticabile in modo mirato invece che per tentativi, cioè si può chiedere al canale esattamente la carta il cui gemello composto si vuole verificare.

## ADR-049: si produce un esemplare quando la sua sola via non esiste più, e il criterio non è la classe di incontro

Data: 2026-09-08. Stato: accettata dall'utente il medesimo giorno, con due aggiunte registrate in coda.

Contesto, e l'osservazione che la apre. Il generatore degli incontri sbloccati da un oggetto produce, dal punto di vista del codice, esemplari da incontro statico. L'utente ha osservato che nulla nella macchina distingue un incontro statico sbloccato da un evento da uno ordinario del gioco, e che se il criterio diventasse la classe di incontro allora il progetto dovrebbe produrre anche i vaganti e i leggendari di tutte le generazioni. L'osservazione è corretta e il confine va enunciato, perché finora era implicito nella tavola scritta a mano e non in una regola.

La misura che rende concreta la questione. Le tabelle degli incontri del verificatore portano, per le sole generazioni dalla prima alla quinta, milleduecentoquattro voci fra statici, doni e vaganti: sessantuno in prima, sessantanove in seconda, quattrocentosessantuno in terza, centocinquantacinque in quarta e quattrocentocinquantotto in quinta. Adottare la classe di incontro come criterio significherebbe quindi aggiungere circa milleduecento esemplari al perimetro per le sole prime cinque generazioni, senza contare le quattro successive.

### Il criterio sbagliato, e perché è attraente

Il criterio della classe di incontro ha un pregio evidente: è meccanico. Si legge dalla tabella, non richiede giudizio, e produce un perimetro definito senza discussione. È esattamente per questo che va rifiutato: definisce un perimetro sulla proprietà che il progetto sa misurare invece che su quella che al progetto interessa, il che è la forma più comune di scelta sbagliata in un lavoro di enumerazione.

### Il criterio proposto

Si produce un esemplare quando la sua sola via di provenienza non esiste più. Non si produce quando esiste ancora una via che il progetto possa percorrere.

Il criterio è una proprietà della via e non dell'esemplare, ed è verificabile: per ciascuna classe si può dire se il canale che la produceva sia aperto o chiuso, e la risposta non dipende da un giudizio di gusto.

Ne discende la classificazione seguente, che copre tutto ciò che il progetto ha incontrato finora.

Gli esemplari consegnati da un evento si producono, perché il canale che li consegnava è chiuso da anni e i loro esemplari esistono soltanto in mani private. Sono le duemilaseicentottantasei voci sotto scadenza.

Gli esemplari sbloccati da un oggetto distribuito si producono, per la medesima ragione applicata un passo più indietro: senza quell'oggetto il luogo non si apre, e l'oggetto non si distribuisce più. Sono diciotto voci, quattordici in terza generazione, tre in quarta e una in quinta.

Gli esemplari che venivano da un servizio o da un'applicazione dismessa si producono, e questa è la parte che il criterio aggiunge rispetto a ciò che il progetto faceva. L'esempio misurato è il sondatore dei sogni, un'applicazione a pagamento del negozio in rete della console portatile, chiuso: le sue centottantuno voci non sono ottenibili in alcun altro modo, e fra esse stanno i tre spiriti e i leggendari di quarta generazione al livello cinque, che nessuna altra via produce a quel livello.

Gli incontri ordinari dei giochi non si producono. Comprendono i leggendari, i vaganti e ogni statico che il gioco offre a chi lo giochi, e la ragione del rifiuto è doppia e va detta per intero.

### Perché gli incontri ordinari restano fuori

La prima ragione è che non hanno scadenza, ed è un fatto misurato e non una impressione: lo Studio 01 ha stabilito che zero specie e zero voci-forma dipendono dalla via indiretta, perché l'unione dei titoli a via diretta le copre tutte. Un leggendario che si cattura giocando un gioco posseduto sarà catturabile anche dopo il ventisei febbraio 2027, quindi produrlo oggi non compra tempo: consuma tempo.

La seconda ragione è di qualità e pesa più della prima. Un esemplare catturato dal giocatore con il proprio allenatore è migliore di uno composto su ogni asse che a questo progetto interessi, e produrlo significherebbe sostituire una cosa ottenibile bene con una ottenibile male. È il rovescio esatto dell'argomento che ha giustificato i lotti: là si compone perché non c'è altra via, qui ci sarebbe.

Una terza ragione, minore ma non trascurabile, è che quel perimetro non ha chiusura. Milleduecento voci per cinque generazioni sono una parte, non un totale, e un progetto che perda la proprietà di poter finire perde con essa la possibilità di misurare quanto gli manchi.

### Che cosa la decisione cambia in concreto

Se accolta, apre un lavoro nuovo e ne chiude uno mai aperto. Il lavoro nuovo sono le centottantuno voci del sondatore dei sogni, che vanno prima misurate contro le nostre enumerazioni per sapere quante caselle aggiungano davvero, e che vanno prodotte con il ramo senza correlazione della quinta generazione. Il lavoro che si chiude è la produzione dei leggendari e dei vaganti, che non si apre.

Va infine registrato che il criterio si applica anche all'indietro e potrebbe cambiare qualcosa: ogni classe già prodotta va riletta chiedendosi se la sua via sia davvero chiusa, e ogni classe scartata va riletta chiedendosi se la sua via lo sia diventata. È un controllo da rifare quando un servizio chiude o riapre, non una volta sola.

### Il caso che il criterio non decide, e va dichiarato

Restano fuori dalla classificazione i Pokemon di N, che si ottengono collegando un salvataggio di quinta generazione a uno dell'altra coppia con la funzione dei ricordi. Il canale non è chiuso, perché non è un servizio in rete ma una funzione fra due giochi, e il progetto possiede i salvataggi; ma richiede due cartucce e una procedura che il progetto non ha ancora provato. Non si producono, e la voce resta come lavoro di gioco e non di generazione.

### Le due aggiunte dell'utente, del 2026-09-08

La prima è l'accoglimento con una estensione. Il sondatore dei sogni entra nel perimetro, quindi le sue centottantuno voci vanno misurate e prodotte. Gli incontri ordinari restano fuori, come proposto.

La seconda è una politica di produzione che vale per il futuro e che va enunciata con precisione, perché applicata al caso sbagliato farebbe danno. L'utente chiede che un leggendario prodotto sia generato come se fosse stato incontrato legittimamente nella cartuccia della propria versione, e porta l'esempio di Groudon che viene da Rubino anche se potrebbe venire da altre. La richiesta è giusta e va distinta in due casi che si comportano in modo opposto.

Per un esemplare da distribuzione la versione non è una nostra scelta e non va toccata. La carta veniva consegnata a un gruppo di titoli, e l'esemplare porta il titolo di chi la riscattò: un Groudon distribuito ai tre titoli di quarta generazione e riscattato in Diamante è autentico, e riscriverlo come Rubino sarebbe falso due volte, perché Rubino non apparteneva a quel gruppo e perché quella distribuzione non esisteva là. La nostra scelta, dove il gruppo ne ammette più d'uno, è già registrata e resta: il lotto di quarta generazione porta centoquarantadue voci da Diamante e centocinque dalle riedizioni di seconda, che è il primo membro di ciascun gruppo.

Per un esemplare da incontro statico la versione è invece una nostra scelta ogni volta che la tabella ne ammette più d'una, e là la politica si applica: si sceglie la versione in cui quella specie è nativa o esclusiva. È il caso di Groudon, che si prende da Rubino e non da Smeraldo, e di Kyogre, che si prende da Zaffiro. Dove la tabella ammette una sola versione la politica non ha nulla da decidere, ed è il caso di tutti e tre gli esemplari di quarta generazione già prodotti, che esistono soltanto in Platino.

Ne segue una prescrizione per i generatori di incontri: dove la tavola porta più versioni per la medesima specie, la colonna della versione non si compila con la prima disponibile ma con quella nativa, e la scelta si dichiara nella tavola accanto alla voce. Il generatore di terza generazione lo fa già senza che fosse una regola, perché il Biglietto Eone consegna Latias in Rubino e Latios in Zaffiro, cioè in ciascun caso il leggendario che quella versione non fa vagare.

## ADR-050: una via aperta ma impercorribile entro la scadenza si tratta come chiusa, e si produce tutto

Data: 2026-09-09. Stato: accettata, su direttiva esplicita dell'utente nella medesima giornata.

Contesto. ADR-049 aveva fissato il criterio di produzione sulla proprietà della via: si produce quando la sola via di provenienza non esiste più. Le due classi enumerate il 2026-09-09, cioè gli scambi in gioco e gli incontri che una condizione sblocca, hanno mostrato il limite di quel criterio applicato alla lettera: le loro vie esistono, perché le cartucce sono possedute, ma alcune non sono percorribili nei centosettanta giorni che restano. L'Isola Miraggio compare in un giorno su decine di migliaia secondo il valore di personalità di un esemplare posseduto; le caselle del Feebas sono sei su quattrocentonovanta e si spostano a ogni cambio di quelle; la zona safari delle riedizioni di seconda generazione richiede giorni di attesa per ogni blocco disposto; e la stessa aritmetica vale per le duemilaseicentottantasei voci da distribuzione, che a sei esemplari per sessione occupano circa quattrocentoquarantotto sessioni.

La decisione. L'utente ha dichiarato che si produce tutto, e la ragione dichiarata è il tempo. Ne segue la regola: una via che esista ma non sia percorribile entro il 26 febbraio 2027 si tratta, ai fini della produzione, come una via chiusa. Il criterio di ADR-049 resta valido nella sua forma, e questa decisione ne cambia il predicato: da esiste una via a esiste una via percorribile nel tempo residuo.

Ciò che la decisione comporta, detto in numeri e non in principio, perché il perimetro cresce di un ordine di grandezza. Le voci da distribuzione sotto scadenza sono duemilaseicentottantasei sull'asse degli eventi, dentro un totale enumerato di seimiladuecentoquarantaquattro. Gli scambi in gioco sono duecentotrentotto voci di tabella e duecentotrentatre distinte, di cui centosessantaquattro nelle generazioni la cui via passa dalla banca. Gli incontri condizionati portano centotrentasette specie da un tipo di casella condizionato e quarantanove da un'area monospecie esclusiva. Gli incontri fissi, i doni e i vaganti delle sole prime cinque generazioni sono milleduecentoquattro voci, che ADR-049 aveva escluso e che questa decisione riapre per la parte non percorribile. E restano gli assi delle mosse perdute, dei fiocchi e delle sfide, che non sono esemplari ma condizioni su di essi.

Le conseguenze operative, che sono tre e vanno enunciate perché cambiano il lavoro e non solo il conto. La prima è che la coda di produzione non si ordina più per classe ma per costo unitario e per rischio di irreversibilità, perché con questo perimetro il collo di bottiglia diventa il tempo di macchina e di catena e non la conoscenza. La seconda è che il generatore va esteso alle classi che oggi non copre, cioè gli scambi in gioco, gli incontri condizionati e gli statici ordinari, e per le prime la fonte scrive il valore di personalità su quarantasei voci, che sono quindi riproducibili byte per byte senza alcuna ricerca. La terza è che la produzione su hardware reale diventa una via da valutare seriamente e non un'ipotesi, perché l'esecuzione di codice arbitrario di prima, seconda e terza generazione consegna esemplari ottenuti dentro il gioco invece che scritti in un salvataggio, ed è precisamente la distinzione fra creare e ottenere su cui poggia la trasferibilità secondo la testimonianza registrata in `poke-ace/STUDIO-03`.

Ciò che questa decisione non decide, e va tenuto distinto. Non decide che si produca ciò che è comodamente ottenibile giocando: l'argomento di ADR-049 sulla qualità superiore di un esemplare catturato dal giocatore resta valido dove il tempo lo consente, e la sua applicazione caso per caso è una scelta di priorità e non di perimetro. Non decide la questione della legittimità, che resta quella di ADR-023 e degli studi del track sull'esecuzione di codice: legale e legittimo non sono sinonimi, e il progetto persegue il secondo. E non autorizza alcuna operazione su hardware fisico, che resta soggetta alla regola del perimetro e ai suoi presidi.

## ADR-051: si producono anche gli incontri ordinari, e il criterio di ADR-049 è superato nella sua quarta classe

Data: 2026-09-09. Stato: accettata, su decisione esplicita dell'utente.

Contesto. ADR-049 aveva escluso dal perimetro gli incontri ordinari dei giochi, con due ragioni e mezzo: non hanno scadenza, un esemplare catturato dal giocatore è migliore su ogni asse che interessi al progetto, e quel perimetro non ha chiusura. ADR-050 ha poi stabilito che una via impercorribile nel tempo residuo vale come chiusa. Restava da decidere se si producano anche gli incontri che resterebbero comodamente ottenibili giocando dopo la scadenza.

La decisione, con la motivazione dell'utente. Si producono anche quelli. Le ragioni dichiarate sono tre e vanno registrate perché due di esse non erano fra quelle che il progetto aveva considerato. La prima è l'asimmetria dei tempi: comporre un esemplare costa poco una volta che il metodo è capito, mentre catturarlo costa una quantità di tempo umano che l'utente non ha. La seconda è che la produzione è istruttiva sul piano ingegneristico e alimenta la tesi, quindi ha un valore che non è soltanto quello dell'esemplare prodotto. La terza è la sicurezza, cioè produrre anche ciò che sembra ottenibile per non dipendere da una via che potrebbe rivelarsi chiusa.

Ciò che supera. La quarta classe di ADR-049, cioè gli incontri ordinari non si producono, è superata da questa decisione. Restano valide le altre tre classi di quella decisione e resta valido il suo criterio come forma, perché il criterio dice quando si deve produrre e non quando si possa: questa decisione aggiunge che si può produrre anche quando non si deve.

La conseguenza sul perimetro, misurata. Le tabelle degli incontri del verificatore portano per le sole generazioni dalla prima alla quinta milleduecentoquattro voci fra statici, doni e vaganti, e a queste si aggiungono le classi enumerate il 2026-09-09, cioè duecentotrentatre scambi in gioco distinti e le specie da incontro condizionato. Il perimetro cessa quindi di essere definito per esclusione e diventa: tutto ciò che le fonti enumerano e che il progetto sappia comporre.

Il presidio che questa decisione richiede, e che va scritto perché senza di esso la decisione produce un archivio inservibile. Ogni esemplare prodotto porta accanto la dichiarazione di che cosa sia: la classe di provenienza, la fonte che la documenta, e se la sua via fosse aperta o chiusa al momento della produzione. Un lotto in cui non si distingua più ciò che era irrecuperabile da ciò che era soltanto scomodo perde il significato che ADR-049 e ADR-050 gli danno.


## ADR-052: la coda di produzione si ordina per scadenza, sempre

Data: 2026-09-09. Stato: accettata, su decisione esplicita dell'utente.

La coda si ordina per scadenza e non per costo unitario né per irreversibilità del supporto. La formulazione dell'utente è senza eccezioni, e va conservata come tale perché il suo valore sta nell'assenza di eccezioni: una regola di ordinamento che si negozi caso per caso non ordina nulla.

Ne segue l'ordine operativo. Prima ciò che il 26 febbraio 2027 rende irraggiungibile, cioè le duemilaseicentottantasei voci da distribuzione sotto scadenza e le voci delle classi nuove che appartengono alle generazioni la cui via passa dalla banca. Poi ciò che scade per un'altra ragione ma non ha quella data, cioè le cartucce la cui pila è esaurita, che restano governate dalla loro regola di irreversibilità e non entrano in competizione con la scadenza del servizio. Infine ciò che non scade.

La ragione per cui questo ordinamento va contro l'intuizione del costo, e perché l'utente ha ragione. Ordinare per costo unitario massimizza il numero di voci prodotte nel tempo disponibile, ed è il criterio giusto quando tutte le voci restano ottenibili. Qui non è così: una voce che scade e non viene prodotta non torna, mentre una voce costosa che non scade si produce dopo. Il costo unitario resta un criterio, ma di secondo ordine, cioè si applica dentro l'insieme delle voci che condividono la medesima scadenza.


## ADR-053: la via interna al gioco si adotta sulla Console Virtuale, e sulle cartucce resta una decisione a parte

Data: 2026-09-09. Stato: accettata, su decisione esplicita dell'utente che ha seguito la raccomandazione.

L'esecuzione di codice arbitrario documentata nel terzo cluster del corpus si adotta come via di produzione sulle riedizioni per Console Virtuale di prima e seconda generazione, che vivono sulla console modificata dell'utente. Sulle cartucce fisiche non si adotta ora, e la decisione resta separata.

La ragione della separazione non è la difficoltà ma la reversibilità, ed è la stessa distinzione che governa tutto il progetto sull'hardware. Un salvataggio di Console Virtuale è un file su una scheda di memoria: si copia prima di toccarlo, si ripristina se l'allestimento va male, e un errore costa il tempo di ricominciare. Un salvataggio su cartuccia vive in una memoria alimentata da una pila saldata nel millenovecentonovantotto: non esiste copia se non quella che si estrae con un lettore che non è ancora arrivato, un errore lo cancella, e ciò che si cancella non torna. L'allestimento dell'esecuzione di codice richiede inoltre di disporre quantità precise di oggetti e una squadra precisa, cioè di modificare a fondo lo stato di gioco, e su una cartuccia il cui salvataggio ha vent'anni quello stato è esso stesso il collezionabile.

Ne segue la prescrizione operativa. Sulla Console Virtuale si procede, con la copia del salvataggio prima di ogni sessione di allestimento e la rilettura dopo, secondo la regola dei backup in doppia copia. Sulle cartucce non si esegue alcun allestimento finché non siano soddisfatte tre condizioni: il lettore arrivato, il salvataggio estratto in doppia copia su volumi distinti e verificato leggibile, e una prova dell'allestimento condotta prima su una cartuccia sacrificabile o su un salvataggio copia. La decisione di procedere allora sarà una decisione nuova e non un'estensione automatica di questa.


## ADR-054: le sessantatre configurazioni di Alcremie sono voci distinte, e il bersaglio delle forme si alza di cinquantaquattro

Data: 2026-09-09. Stato: accettata, su decisione esplicita dell'utente. Supera ADR-035 sul punto di Alcremie.

ADR-035 aveva chiuso la questione delle forme fissando il bersaglio a trecentoquarantadue voci e attribuendo ad Alcremie nove voci, cioè le nove creme che il campo della forma rappresenta, e non sessantatre. ADR-042 aveva poi stabilito che il sessantatre non è una stima ma un prodotto, cioè nove creme per sette dolcetti, e che il foglio comunitario arriva allo stesso numero per la stessa via.

L'utente ha deciso che le sessantatre configurazioni si producono come entità separate. Ne segue che il bersaglio delle forme si alza di cinquantaquattro voci e che il dolcetto, che nel formato non è un campo della forma, diventa per il progetto un asse di distinzione al pari della crema.

La conseguenza tecnica va dichiarata perché è la ragione per cui ADR-035 aveva deciso in senso opposto. Il dolcetto di Alcremie non è rappresentato dal campo della forma ma da un altro campo dell'esemplare, quindi le sessantatre configurazioni non sono sessantatre valori di forma: sono nove valori di forma per sette valori di un secondo campo. Il generatore deve quindi comporre la coppia, la lista di spunta deve portare due colonne invece di una, e il codice interno di una voce di Alcremie non è più la coppia fra numero del Dex e indice di forma.

## ADR-055: la tabella delle fonti è la fonte unica, e un file generato non si corregge mai a mano

Data: 2026-09-09. Stato: accettata, decisione dell'agente su una constatazione, esposta all'utente.

Il fatto che l'ha aperta. `tesi/bibliografia.tex` dichiara nella propria intestazione di essere generato da `tools/build-bibliography.py` a partire dalla tabella `FONTI` di `tools/build-source-map.py`, e di non doversi modificare perché una correzione fatta là sparisce alla corsa successiva. Il 2026-09-09 il confronto fra le due ha mostrato che dieci voci vivevano nella sola bibliografia: `frlg-home`, `tpc-dati-alterati`, `mankeymite-home`, `gen3-ace-builder`, `ace-archive`, `mankeymite-server`, `insidegadgets-canale`, `home-checklist`, `berichandev` e `amiibodoctor-generazione`. Sono state scritte a mano nel file generato fra il 2026-08-31 e il 2026-09-01, e i capitoli le citano.

Perché è grave e non soltanto disordinato. Quelle dieci voci erano una bomba a orologeria: la prima rigenerazione le avrebbe cancellate, e con esse sarebbero rimaste orfane dieci citazioni, cioè il controllo di copertura avrebbe segnalato dieci citazioni senza voce in un momento qualunque e apparentemente senza causa. Il difetto non produceva alcun errore visibile finché nessuno rigenerava, che è la firma della classe di difetti che questo progetto registra con più cura.

La decisione. Le dieci voci sono state riportate nella tabella `FONTI` con il loro abstract, il loro livello e i loro track, e con esse sono entrate le diciotto fonti nuove dei cluster del corpus letti fra il 7 e il 9 settembre; la mappa passa da cinquantanove a ottantasette fonti e la bibliografia da ottantotto a centosei voci, tutte citate. Da qui in avanti vale la regola in forma esplicita: quando un file dichiara di essere generato, la correzione si fa nella tabella che lo genera e mai nel file, e il presidio prima di ogni commit è che `python tools/build-source-map.py --check` e `python tools/build-bibliography.py --check` passino entrambi.

La lezione generalizzata, che è la ragione per cui questa voce esiste invece di una riga nel work log: un dato che esiste in un posto solo e non in quello che lo governa non è un dato, è una copia che sopravvive per caso. È la stessa forma del difetto delle schede senza `covers-paths`, dove un'area descritta e non dichiarata resta verde per sempre.

## ADR-056: nella tesi un documento generato si esenta per le sue righe di dati e si copre per la sua prosa

Data: 2026-09-09. Stato: accettata, decisione dell'agente sul criterio, con i suoi effetti dichiarati.

Il problema. L'invariante del progetto dice che ogni riga di ogni `.md` finisce nella tesi, e i documenti generati sono oggi la quasi totalità del peso testuale: la sola lista di spunta pesa novecentoquarantacinque kilobyte. Applicare l'invariante alla lettera significherebbe rendere in prosa accademica duecentoquarantotto tabelle di valori derivati, il che non è né possibile né utile; ignorarlo significherebbe lasciare che la copertura scenda e che l'invariante diventi decorativo. Al 2026-09-09 la copertura era al sessantotto virgola tre per cento con cinquecentoquindici sezioni scoperte, accumulate in dieci giorni.

Il criterio adottato. Di un documento generato si esentano, dichiarandone il motivo in `tesi/non-coperti.txt`, le sole sezioni che sono elenchi di righe di dati o inventari di valori derivati, e si coprono in un capitolo il titolo, la definizione, i criteri, il quadro d'insieme e le misure, che sono conoscenza. Il precedente era già nel file per il catalogo degli eventi, le schede di pedigree di terza generazione e la lista di spunta; questa decisione lo enuncia come criterio invece di ripeterlo caso per caso, e lo applica alle undici enumerazioni nuove.

Che cosa la decisione rifiuta. Rifiuta la via alternativa, cioè dichiarare in un capitolo di coprire anche le sezioni di dati senza renderle: un capitolo del progetto lo fa già, ed è una copertura contabile che soddisfa lo strumento senza soddisfare l'invariante. Fra le due, questa costa quattro capitoli nuovi e una riga di motivazione per ciascuna esenzione, e ha il vantaggio che la lista delle esenzioni è essa stessa leggibile come dichiarazione di che cosa la tesi non contiene.

La fragilità dichiarata. Alcune sezioni generate portano un conteggio nel proprio titolo, quindi il loro slug cambia quando il numero cambia e l'esenzione smette di applicarsi. Non è un difetto da correggere ma un comportamento da conoscere: la sezione riemerge come scoperta, il che è il segnale che quel conteggio si è mosso, e l'esenzione va riscritta con il numero nuovo dopo avere guardato perché si sia mosso.

## ADR-057: un rifiuto che dipende dall'istante non decide un nodo, e la diagnosi deve nominare la causa vera

Data: 2026-09-12. Stato: accettata, decisione dell'agente su un difetto misurato.

Il problema. Il lettore del corpus classificava allo stesso modo due rifiuti che non si equivalgono: il divieto scritto in `robots.txt`, che è una proprietà stabile del sito, e l'impossibilità di leggere quel file, che è una proprietà dell'istante in cui la corsa vi è passata. Entrambi producevano un nodo catalogato, cioè deciso in via definitiva, che nessuna ripresa ritenta. Sulla corsa del corpus della collezione del 2026-09-08 questo ha escluso centotrenta nodi su ventotto host, fra cui ottanta pagine di Bulbapedia, dieci di Project Pokemon e tre di Wikipedia, e il censimento generato ne riportava il motivo in una forma che sembrava definitiva. Il lotto di lettura dichiarato ne risultava leggibile per sette voci su ventiquattro.

La causa vera, misurata e non supposta. La richiesta non falliva per un codice di risposta ma nella verifica del certificato. L'archivio delle radici di sistema di questa macchina contiene nove certificati scaduti, e fra essi una copia di ISRG Root X2 scaduta il 15 settembre 2025: i siti che si appoggiano a quell'autorità servono una catena che termina in X2 controfirmata da ISRG Root X1, valida fino al 2035, e la verifica si ferma sulla radice di cui si fida invece di proseguire sul ramo controfirmato. Un browser e `curl` non se ne accorgono perché usano un archivio diverso. Il messaggio che il programma scriveva nominava quindi il sito remoto mentre il difetto stava nella macchina locale, ed è la parte che è costata di più, perché una diagnosi sbagliata chiude la ricerca invece di aprirla.

La decisione, in tre parti. Primo: un rifiuto che dipende dall'istante non decide un nodo ma lo rinvia, cioè lo mette fra i pendenti con il proprio motivo, che è lo stesso trattamento già riservato a ciò che un tetto ha escluso e per la medesima ragione, cioè che l'esclusione non è una proprietà del contenuto. Secondo: la verifica dei certificati usa un archivio di radici corrente quando ne trova uno, e quando fallisce lo dichiara come problema di certificato locale invece di chiamarlo guasto di rete. Terzo: il recupero di una corsa fatta prima della distinzione è un'operazione dello strumento, con `--riprova-transitori` e `--solo-transitori`, e non un intervento a mano sul suo stato, perché il caso tornerà e perché riparare un difetto e proseguire una frontiera sono cose diverse che vanno potute fare separatamente.

Che cosa la decisione rifiuta esplicitamente. Rifiuta di disattivare la verifica dei certificati, che era la scorciatoia disponibile e che avrebbe fatto sparire il sintomo: il difetto stava nell'elenco di chi ci si fida e non nel fatto di fidarsi, e lo strumento non espone alcuna opzione per non verificare, per la stessa ragione per cui non ne espone una per ignorare `robots.txt`. Rifiuta inoltre di trattare un archivio di radici che contenga certificati scaduti come un fatto innocuo in generale: lo è finché nessuna catena viva vi termina, e smette di esserlo appena una vi termina, quindi il collaudo dello strumento verifica quel caso per nome.

La conseguenza di metodo, che vale oltre il caso. La regola sulle fonti non recuperabili prescrive di chiedersi che cosa più tentativi falliti abbiano in comune, e di cercare la via nuova cambiando il capo invece del tragitto. Qui il capo comune non era il sito, che è ciò che il messaggio suggeriva, ma la macchina che chiedeva: il criterio si applica quindi anche un gradino più in basso, cioè agli strumenti e non soltanto alle fonti.

## ADR-058: i marchi sono un asse proprio, distinto dai fiocchi, e nessuno di essi è sotto scadenza

Data: 2026-09-12. Stato: accettata, decisione dell'agente su tre fonti convergenti.

Il problema. Il progetto aveva l'asse dei fiocchi e non quello dei marchi, e non per mancanza di fonti ma perché la rappresentazione li confonde: il formato conservato dal deposito li tiene nella stessa regione di byte, contigui e senza separatore, cosicché una lettura condotta sui byte non incontra alcun confine. Tre fonti lette il 2026-09-12 hanno reso la distinzione impossibile da ignorare, e nessuna delle tre da sola l'avrebbe imposta: i sei incontri titanici, le novantuno edizioni degli incontri a cristallo nero, e i titoli di Pokemon Champions, dove gli stessi marchi compaiono sotto un altro nome perché quel gioco non li disegna.

La decisione. I marchi sono un asse proprio della collezione e non una sottofamiglia dei fiocchi, e il criterio che li separa è il conferimento: un fiocco si conferisce per un merito, cioè per qualcosa che il giocatore ha fatto e che può rifare, mentre un marchio si conferisce per una circostanza dell'incontro, cioè per qualcosa che era vero nel momento in cui l'esemplare è stato trovato. L'enumerazione è `pokedex-home-completo/MARCHI.md`, generata da `tools/marchi.py` leggendo il formato del deposito, e conta cinquantatre marchi su otto byte in sei famiglie, di cui otto appartengono all'insieme che il verificatore della nona generazione tratta a parte.

Il risultato che governa la pianificazione, e che è negativo. Nessun marchio è sotto la scadenza del 26 febbraio 2027, e la ragione è strutturale invece che fortunata: i marchi nascono con l'ottava generazione e vivono nell'ottava e nella nona, che sono titoli per console corrente e parlano al deposito per via diretta. L'asse allarga quindi l'ampiezza della collezione e non la sua urgenza, e nell'ordine per scadenza di ADR-052 va dopo tutto ciò che scade.

Come si conta, e come non si conta. Vale qui la regola già fissata per i cromatici da ADR-041 e per le sfere: un marchio non si moltiplica per le specie, si misura. Il marchio del titano ha denominatore sei, fissato dalla fonte; quello del più forte va contato sulla pagina delle edizioni perché non tutte lo conferiscono, e dedurlo dal numero delle edizioni darebbe un valore plausibile e sbagliato.

Il vincolo di catena che ne discende, e che non riguarda l'enumerazione. La pagina dei titoli dichiara che un esemplare arrivato dal deposito ha i propri titoli disponibili al primo trasferimento, ma che se vi ottiene il titolo di rango massimo non può tornare indietro attraverso il deposito. Un titolo guadagnato là costa dunque la reversibilità del trasferimento, e la voce sta accanto alla tensione già aperta sulla rimozione permanente del timbro della banca all'uscita.

## ADR-059: un solo file di ripresa, e non si moltiplicano i documenti

Data: 2026-09-14. Stato: accettata, direttiva esplicita dell'utente.

Il problema. La ripresa di sessione viveva in due file, uno tracciato alla radice con le discipline e uno locale sotto `_notes/` con lo stato volatile, e la divisione era stata dichiarata il 2026-09-10 proprio per evitare che divergessero. L'utente ha cancellato quello alla radice dichiarando che due file gli creano confusione, e l'agente lo ha ripristinato credendolo perduto per errore: era una decisione, non un incidente.

La decisione, in due parti. La prima è che la fonte di verità della ripresa è `_notes/resume-prompt.md` e nessun'altra: il file alla radice resta cancellato e non si ricrea, e le sue due parti non duplicate, cioè le quattro discipline e i vincoli che non si negoziano, sono state fuse dentro di esso prima della rimozione. La seconda è generale e vale oltre questo caso: non si spezzettano le cose in nuovi file `.md`. Prima di creare un documento nuovo si verifica se il contenuto appartenga a uno che esiste già, e la risposta preferita è che vi appartenga; un documento nuovo si giustifica soltanto quando è generato da uno strumento e ha un `--check` che lo tiene allineato.

Che cosa la decisione costa, e va detto. Il file locale non è versionato, quindi le discipline che vi sono state fuse non arrivano a un clone: è un prezzo accettato dall'utente in cambio della chiarezza, e la mitigazione è che quelle discipline vivono comunque, in forma normativa, nelle regole sotto `.claude/rules/` e nel `CLAUDE.md`, che sono tracciati. La voce di `MAPPA-DOCUMENTI.md` sul file rimosso resta al proprio posto e dichiara la rimozione con il suo perché, perché un documento cancellato in silenzio è indistinguibile da uno dimenticato e la sessione successiva lo ricreerebbe.

## ADR-060: la nona generazione non è posseduta, quindi i suoi marchi si producono

Data: 2026-09-14. Stato: accettata, fatto dichiarato dall'utente.

Il problema. L'asse dei marchi aperto da ADR-058 era stato pianificato sul presupposto implicito che i titoli della nona generazione fossero giocabili, e da quel presupposto era nata una sezione di scadenze operative con una edizione aperta da cogliere entro tre giorni. L'utente ha dichiarato di non possedere Scarlatto e Violetto.

La decisione. I marchi di nona generazione non sono voci da cogliere ma voci da produrre, e rientrano in ADR-050 come qualunque altra via non percorribile: il marchio del più forte con le sue specie, e il marchio del titano con i suoi sei incontri. Entrano nella coda quando la coda arriverà alla nona generazione, e non prima, perché ADR-052 ordina per scadenza e questi non scadono. La sezione di `pending.md` che li elencava come finestre è stata riscritta di conseguenza.

L'errore di metodo, registrato perché è il più facile da ripetere. Il possesso di un titolo o di un pezzo di hardware non si assume: si chiede. Assumerlo ha prodotto una consegna operativa inutile, cioè istruzioni per una cattura impossibile, ed è un costo piccolo qui soltanto perché la scadenza era di tre giorni e non di tre mesi.

## ADR-061: l'aggiornamento firmware del GBxCart RW da L14 a L15 è rimandato, non necessario per cartucce genuine

Data: 2026-09-15. Stato: accettata, decisione dell'utente.

Il problema. Al primo collegamento del lettore, FlashGBX ha segnalato un aggiornamento firmware disponibile, da R42+L14 (2025-05-23) a R42+L15 (2026-06-03), e ha mostrato la procedura per installarlo. L'utente ha esitato a eseguirla subito, prima ancora di aver provato la catena su una cartuccia di prova.

La decisione. Si rimanda l'aggiornamento e si procede con L14. Verificato sul changelog ufficiale di FlashGBX (`CHANGES.md` della release 5.1): L14, introdotto in FlashGBX v4.4, risolve un problema di salvataggio specifico di un solo gioco giapponese ("Korokoro Puzzle - Happy Panecchu!", AGB-KHPJ-JPN) e aggiunge supporto a nuove cartucce; L15, introdotto in FlashGBX v5.0/5.0.1, non ha una nota propria oltre al numero di versione. Lo storico delle revisioni precedenti, da L8 a L14, mostra un pattern costante: compatibilità con cartucce flash di riproduzione e correzioni di casi singoli, mai una modifica al percorso base di lettura o scrittura di una cartuccia genuina. Nessuna fonte consultata lega L15 a un problema che riguardi cartucce Pokemon originali. DA VERIFICARE: non è stato letto il codice sorgente del firmware (repository `Lesserkuma/FlashGBX_LK_Firmware`, che non porta changelog proprio), solo il changelog dichiarato dall'autore in `FlashGBX`.

La conseguenza. Si procede con firmware R42+L14 sia sul Rubino di prova sia, quando sarà il suo turno, su Smeraldo. L'aggiornamento a L15 resta disponibile e si può eseguire in qualunque momento successivo senza perdita, perché è un'operazione sul lettore e non tocca alcun dato di gioco.

## ADR-062: l'importazione di un salvataggio esterno sul Rubino di prova segue ADR-029, non ne apre una nuova

Data: 2026-09-15. Stato: accettata, decisione dell'utente con estensione dell'agente a un caso non ancora coperto testualmente.

Il problema. L'utente ha proposto di scaricare un salvataggio italiano di Rubino più avanti nella partita e scriverlo sulla cartuccia di prova per avere accesso al PC senza giocare fino a quel punto, autorizzando esplicitamente l'operazione. `hardware-and-perimeter.md` richiede una decisione registrata come ADR prima di importare un salvataggio di terzi, e la domanda è se questo caso ne richieda una nuova o rientri in una già presa.

La decisione. Rientra in ADR-029, che il 2026-09-02 ha già distinto l'importazione di uno stato di avanzamento dall'importazione di un esemplare, per un caso allora di quarta generazione (Parco Amici) e qui esteso alla terza generazione (accesso al PC) per lo stesso principio: nessuno dei due sblocca fa entrare un Pokemon di provenienza altrui nella catena. Le tre condizioni di ADR-029 si applicano identiche: il deposito e la squadra del salvataggio scaricato vanno svuotati prima di scriverlo sulla cartuccia, cosicché nessun esemplare di terzi vi resti; il file va verificato integro e in lingua italiana prima della scrittura; e restano validi il backup in doppia copia e il read-back verificato, perché qui si scrive su una cartuccia vera e non si importa soltanto un file.

La conseguenza, e il motivo per cui questa decisione conta poco nella pratica. Il criterio di triage di ADR-037, cioè che un salvataggio costruito artificialmente non è una fonte di esemplari ma resta un veicolo utilizzabile per uno stato di avanzamento, si applica qui a favore: poiché lo svuotamento del deposito e della squadra è comunque obbligatorio, la qualità o la legittimità degli esemplari che quel salvataggio scaricato porta con sé non contano affatto, perché nessuno di essi arriverà a destinazione. Resta però un dubbio tecnico non affrontato da questa decisione, registrato perché la scrittura effettiva non è ancora avvenuta: se l'iniezione nelle scatole con `tools/carica-lotto-gen3.py`, che opera sui byte del file e non passa dal gioco, renda comunque superflua l'intera operazione, perché la struttura del deposito esiste nel salvataggio indipendentemente da quanta storia sia stata completata.

## ADR-063: Mappa Stinta e Biglietto Aurora si producono sulla cartuccia vera di Smeraldo, dichiarati come prodotti e non come storia

Data: 2026-09-17. Stato: accettata, decisione esplicita dell'utente.

Il problema. Fra le voci della tasca Oggetti Chiave che l'utente ha dettato a voce mancavano la Mappa Stinta (che l'utente chiama Mappa Stinta, per l'Isola Suprema e Mew) e il Biglietto Aurora (per l'Isola Materna e Deoxys), entrambi oggetti reali e compatibili con Smeraldo, distribuiti storicamente da Nintendo via Mystery Gift/e-Reader. Interrogato se li avesse ricevuti per davvero su questa cartuccia, l'utente ha risposto di no, e ha chiesto esplicitamente di inserirli comunque, come se l'evento fosse avvenuto.

La decisione. Si inseriscono, ma il track resta quello che corregge la corruzione dello zaino e questi due oggetti non sono corruzione da correggere: sono contenuto prodotto su richiesta, esattamente nella stessa categoria di ciò che il track `recreate-pokemon-distributions-events` fa altrove nel progetto per gli esemplari da evento, con la stessa distinzione che quel track applica da ADR-049 in avanti fra ottenere e produrre. La differenza che rende la decisione più semplice di quelle sugli esemplari: questi sono oggetti chiave locali al gioco, mai visti da Pokemon Home o Bank, quindi nessuna delle preoccupazioni sul tracciatore e sulle sanzioni online che pesano sul track degli esemplari si applica qui. Il vincolo che li accompagna è di documentazione, non tecnico: `STUDIO-01` e la scheda del sottoprogetto devono dichiarare questi due oggetti come prodotti su richiesta dell'utente il 2026-09-17, mai come restituiti o recuperati da una corruzione, così che una lettura futura di questo studio non li confonda con gli oggetti a cui questa correzione ha ridato la provenienza legittima che avevano prima del bug.

La conseguenza. I due oggetti entrano nella tasca Oggetti Chiave nel prossimo giro di correzione, verificati sul sorgente per il loro identificativo esatto prima della scrittura, con lo stesso rigore (backup doppio, diagnosi, read-back) di ogni altra scrittura su questa cartuccia. Nessuna conseguenza sulla collezione Pokemon Home del progetto, perché gli oggetti chiave non attraversano mai quella catena.

## ADR-065: i tre flag di abilitazione delle isole si accendono scrivendo sul salvataggio

Data: 2026-09-18. Stato: accettata, decisione esplicita dell'utente nella stessa conversazione in cui le alternative sono state esposte.

Il problema. Il Biglietto Eone, il Biglietto Aurora e la Mappa Stinta sono nella tasca Oggetti Chiave della cartuccia vera, ma al porto di Alghepoli nessuna isola compare. La causa è accertata sul sorgente e misurata sul salvataggio, ed è scritta per intero in `gba-save-extraction-smeraldo/STUDIO-03-doni-segreti-e-flag-delle-isole.md`: `CreateLilycoveSSTidalMultichoice` in `src/script_menu.c` di pret/pokeemerald valuta una congiunzione fra l'oggetto nello zaino e un flag di abilitazione, e quel flag lo accende soltanto lo script di consegna del Dono Segreto, che esegue `giveitem` e `setflag` nello stesso punto. Un oggetto scritto nella tasca da fuori ottiene la prima metà della consegna e non la seconda. Per il Biglietto Eone la coppia era già rotta nel dump originale mai toccato, quindi da prima di questo progetto; per gli altri due l'ha prodotta il secondo giro di correzione, autorizzato da ADR-063.

Le alternative considerate. La prima è quella scelta. La seconda era la via ufficiale, cioè iniettare la Carta Meravigliosa originale con NDSEventTool e farsela consegnare dal gioco, che avrebbe avuto il pregio di far accendere il flag al gioco stesso: è stata scartata perché su questa cartuccia richiede comunque due scritture sul salvataggio per aggirare i controlli d'ingresso dello script di consegna (`STUDIO-03` sezione 7), perché richiede un Nintendo DS con scheda di flash, e perché per Smeraldo italiano quello strumento nella versione letta copre soltanto due dei quattro biglietti. La terza era non toccare la cartuccia e procurarsi altrove gli esemplari, scartata perché l'utente vuole gli incontri sulla propria partita.

La decisione. Si accendono `FLAG_ENABLE_SHIP_SOUTHERN_ISLAND` (0x8B3), `FLAG_ENABLE_SHIP_BIRTH_ISLAND` (0x8D5) e `FLAG_ENABLE_SHIP_FARAWAY_ISLAND` (0x8D6) scrivendo sul salvataggio con uno script deterministico, `tools/emerald_event_flags_fix.py`, e si scrive il risultato sulla cartuccia con la procedura di sempre, cioè backup in doppia copia verificato, scrittura con FlashGBX e read-back confrontato per hash.

Il perimetro, che è la parte che qualifica la decisione. Non si accendono i flag `FLAG_RECEIVED_*`, che dichiarano che un dono è stato consegnato dal Dono Segreto: quella consegna non è avvenuta, accenderli scriverebbe un fatto falso, e il menu del porto non li guarda. Non si accendono i `FLAG_SHOWN_*`, che il gioco accende da sé. Non si accende `FLAG_ENABLE_SHIP_NAVEL_ROCK`, perché il Biglietto Magico non è nella tasca e un flag senza il suo oggetto ricostruirebbe la coppia rotta al contrario; lo strumento porta una precondizione che lo impedisce anche per errore. E si registra che cosa la decisione produce davvero: non fabbrica alcun esemplare e non scrive nulla nel deposito, ma rende raggiungibili tre luoghi dove gli incontri avverranno poi normalmente. Gli esemplari saranno quindi ottenuti giocando, e l'unica cosa prodotta da fuori resta il permesso di salire sulla nave.

La conseguenza sulla provenienza, coerente con ADR-063 e con la distinzione fra legale e legittimo che il track `poke-ace` ha fissato. Il permesso di accesso alle tre isole è contenuto prodotto e va dichiarato come tale ovunque se ne parli, mai presentato come storia della partita.

## ADR-064: convenzione di nome fissa per i file di salvataggio di Smeraldo

Data: 2026-09-17. Stato: accettata, direttiva esplicita dell'utente.

Il problema. Nel secondo giro di correzione i file intermedi sono stati nominati con comodo (`round2.sav`, `round2-b.sav`, `round2-CORRETTO.sav`), abbandonando senza dichiararlo la convenzione già in uso nel primo giro, che codifica allenatore, ID allenatore e tempo di gioco. L'utente ha richiamato la convenzione originale e ha chiesto di non discostarsene mai più.

La decisione. Ogni file di salvataggio di questo sottoprogetto si chiama sempre `Pokemon - Versione <Gioco> (Italy) - <ALLENATORE>-<ID allenatore>-<tempo di gioco>hXXm-<data>`, con `-CORRETTO` e `-READBACK` come soli suffissi ammessi per le varianti dello stesso dump. Il tempo di gioco nel nome è quello letto davvero dal file (`SaveBlock2`, offset 0x0E ore e 0x10 minuti, già noto da `verifica-salvataggi.py`), mai copiato da un giro precedente: due dump dello stesso giorno possono avere tempi di gioco diversi, come è successo qui (788h36m al primo giro, 788h44m al secondo, perché l'utente ha continuato a giocare fra l'uno e l'altro). Una copia di verifica ridondante (una seconda lettura fatta solo per confrontarne l'hash con la prima) non prende un nome proprio e non resta su disco oltre il controllo: o è identica, e allora è superflua, o non lo è, e allora il backup non è verificato e si rilegge da capo.

La conseguenza. I file del secondo giro sono stati rinominati secondo questa convenzione su entrambi i dischi, e ogni riferimento nei documenti tracciati (`STUDIO-01`, `pending.md`, la scheda del sottoprogetto) è stato aggiornato di conseguenza nello stesso giro in cui il rinomino è avvenuto, per `chat-non-e-memoria.md`. Le due copie di verifica ridondanti del secondo giro sono state cancellate.

## ADR-066: gli eventi delle quattro isole si riaprono per intero sulla cartuccia vera di Smeraldo

Data: 2026-09-18, a sera. Stato: accettata, decisione esplicita e riaffermata dell'utente dopo che l'obiezione era stata esposta una volta.

Il problema. Il terzo giro (ADR-065) ha acceso i flag di abilitazione e il porto di Alghepoli offre adesso le tre isole, ma sbarcando due su tre sono vuote: sull'Isola Materna manca il triangolo del rompicapo e sull'Isola Suprema manca Mew, mentre sull'Isola Remota Latios c'è. La causa è una seconda famiglia di flag, indipendente da quella dei biglietti, che ogni mappa di destinazione consulta nel proprio script di transizione per decidere se scoprire l'esemplare, e che su questa partita dichiara già avvenuti gli incontri di Deoxys, Mew, Lugia e Ho-Oh. Il Monte Cordone, in più, non compare affatto perché il Biglietto Magico non è nella tasca. Tutto in `gba-save-extraction-smeraldo/STUDIO-03-doni-segreti-e-flag-delle-isole.md` dalla sezione 14.

Il fatto che qualifica la decisione, e che non era disponibile quando ADR-065 fu presa. Che quei flag non siano stati accesi giocando questa partita non è più un'ipotesi ma una dimostrazione, e sta nella sezione 16 dello stesso studio. Nessuno script di pret/pokeemerald esegue mai un `clearflag` su un `FLAG_ENABLE_SHIP_*`, quindi quei flag sono monotoni; misurati spenti nel dump originale mai toccato non erano mai stati accesi; senza di essi il menu del porto non offre quelle isole e le loro mappe sono irraggiungibili; quindi i flag che vi si accendono non possono essersi accesi per gioco. E in aggiunta `FLAG_CAUGHT_MEW` acceso insieme a `FLAG_ARRIVED_ON_FARAWAY_ISLAND` spento è una coppia che il gioco non può produrre, perché l'unico ingresso alla mappa dove Mew si cattura passa da una mappa la cui transizione accende quel secondo flag senza condizioni.

La decisione. Si riaprono tutti e quattro gli eventi, non due, e si completa anche il Monte Cordone. L'utente lo ha chiesto in modo esplicito e ha respinto l'obiezione implicita nella proposta di limitarsi a Deoxys e Mew, dichiarando che il possedere già Lugia e Ho-Oh altrove non è la questione e che ciò che vuole è poter rigiocare l'evento completo su questa cartuccia. L'obiezione era stata esposta una volta con i suoi termini reali, la riaffermazione è registrata qui, e non va ripetuta ai passi successivi.

Le tre operazioni, nel loro ordine obbligato. Prima si aggiunge il Biglietto Magico (id 370) alla tasca Oggetti Chiave con `tools/emerald_key_item_add.py`, che scrive la quantità mascherata con la chiave di sicurezza come il gioco si aspetta. Poi si accende `FLAG_ENABLE_SHIP_NAVEL_ROCK` (0x8E0) con `tools/emerald_event_flags_fix.py`, il cui piano è stato esteso alla quarta riga proprio in virtù di questa decisione: al terzo giro quella riga non c'era perché la precondizione dello strumento, che pretende l'oggetto in tasca, l'avrebbe fermata, ed è la ragione per cui l'ordine conta. Infine si spengono i flag di testa dei quattro incontri con `tools/emerald_encounter_flags_fix.py --tutti`, cioè `FLAG_BATTLED_DEOXYS` (0x1AD), `FLAG_CAUGHT_MEW` (0x1CA), `FLAG_CAUGHT_LUGIA` (0x091) e `FLAG_CAUGHT_HO_OH` (0x092), insieme ai quattro `FLAG_DEFEATED_*` corrispondenti che sono già spenti e che lo strumento riferisce come tali.

Il perimetro, che è la parte che qualifica la decisione come le due che la precedono. Non si toccano i `FLAG_HIDE_*`, perché li gestisce da sé lo script di transizione della mappa quando trova il flag di testa spento: toccarli sarebbe scrivere più del necessario. Non si tocca il Pokedex, che è un'altra struttura del salvataggio e che questi flag di evento non governano: nessuna specie viene tolta e la percentuale di completamento non cambia. Non si tocca nulla di zaino, squadra, denaro e deposito oltre alla singola voce nuova nella tasca Oggetti Chiave, e la verifica lo conferma con una diagnosi identica riga per riga tranne quella voce. E non si accendono i `FLAG_RECEIVED_*` né i `FLAG_SHOWN_*`, per le stesse ragioni di ADR-065.

La conseguenza sulla provenienza. Il Biglietto Magico è contenuto prodotto e va dichiarato come tale ovunque se ne parli, esattamente come il Biglietto Aurora e la Mappa Stinta per ADR-063, e il permesso di accesso alle isole resta contenuto prodotto per ADR-065. Gli esemplari no: quelli li genera il gioco durante l'incontro, e vale registrare il meccanismo perché è ciò che rende la distinzione verificabile e non dichiarativa. Il comando di script `seteventmon`, che tutte e quattro le mappe eseguono prima della lotta, porta a `CreateEnemyEventMon` e quindi a `CreateEventMon`, che in `src/pokemon.c` di pret/pokeemerald imposta `MON_DATA_MODERN_FATEFUL_ENCOUNTER` a vero. Deoxys, Mew, Lugia e Ho-Oh catturati su quelle isole porteranno quindi il contrassegno di incontro fatidico che un verificatore si aspetta di trovare su un esemplare di quella provenienza: non somiglieranno a esemplari legittimi, lo saranno, perché a costruirli è il gioco.

La conseguenza sull'altro track. `pokedex-home-completo` guadagna una porta che non passa da un lotto composto, ed è la prima di questo genere: Deoxys e Mew, che nel deposito di questa cartuccia non ci sono e che l'ADR-032 conta fra le specie prive di incontro nei titoli a via diretta, diventano ottenibili giocando sulla propria cartuccia. Lugia e Ho-Oh ci sono già dalla distribuzione italiana "10ANNI" su Rubino, quindi per loro la porta è un di più.

La conseguenza sull'esecuzione. Questa scrittura non si fa da sola: per direttiva dell'utente si unisce al giro che mette insieme la Grotta Mutevole con il Succodibacca e la pulizia del deposito PC, perché ogni scrittura sulla cartuccia è un rischio che non conviene ripetere. Restano da scegliere, e sono le sole cose che mancano al giro, il valore di `VAR_ALTERING_CAVE_WILD_SET` e gli oggetti rari con cui sostituire i sette comuni del deposito. Valgono come sempre il backup in doppia copia verificato, il dump di controllo prima di scrivere e il read-back confrontato per hash.

## ADR-067: la squadra del Parco Lotta si genera in una pipeline sintetica e in più si scrive nei box della cartuccia vera

Data: 2026-09-21. Stato: accettata.

Il problema. Il 2026-09-21, aprendo il track Battle Frontier, si era posta la stessa domanda già decisa da `poke-ace` per la collezione verso Home: fabbricare esemplari per via di codice invece che giocarli è legittimo solo dove nessuna via legittima esiste. Per la squadra del Parco Lotta la risposta era diversa da quella dell'Altering Cave, perché quegli esemplari non attraverseranno mai Home: il rischio che `poke-ace` descrive (Home traccia la provenienza a parte, sanzione la sospensione dell'account) non si applica a un box che resta locale alla cartuccia. Restava però aperta una seconda domanda, distinta dalla prima: dove vivono gli esemplari fabbricati, cioè se in una pipeline di sintesi separata dal salvataggio fisico o direttamente nei box della cartuccia vera di Alex. Le due risposte dell'utente su questo punto erano state in apparente contraddizione: la domanda strutturata aveva scelto la pipeline separata, un passaggio successivo parlava di "box dedicati" e di riorganizzare quelli esistenti.

La decisione, chiesta di nuovo esplicitamente. Entrambe le cose, non l'una o l'altra. La pipeline sintetica, che riusa la sintesi software già in uso per il ponte gen3-gen4 e per il Parco Amici (`pokebridge/gen3.py`, `parco_amici.py`), genera e valida gli esemplari: moveset in stile Smogon con i PP di ogni mossa massimizzati come se fosse stato usato PP Max su ciascuna, statistiche e natura coerenti con un allenamento reale, marcatura di provenienza sintetica dichiarata e non nascosta. Una selezione da quella pipeline si scrive poi anche nei box della cartuccia vera, perché è lì che si gioca davvero il Parco Lotta: è un passo distinto, successivo, con la stessa disciplina di backup doppio, dump di controllo e read-back di ogni altra scrittura su questa cartuccia.

La conseguenza. Il generatore da costruire non è uno strumento solo ma due fasi collegate: la sintesi, che produce e valida, e l'iniezione nei box, che è un tipo di scrittura mai fatto finora su questo salvataggio (le correzioni precedenti hanno sempre toccato zaino, flag e checksum, mai la struttura di un esemplare nei box). La seconda fase richiede quindi una verifica byte per byte nuova, non il riuso diretto degli strumenti già scritti. Resta fuori, e lo è per costruzione, qualunque esemplare fabbricato destinato a Home: quella via resta quella di `poke-ace`, non toccata da questa decisione.
## ADR-068: una squadra per edificio, e alla Piramide una per giro

Data: 2026-09-21. Stato: accettata. Supera la domanda aperta lasciata da ADR-067 e dalla sezione 6 di `STUDIO-04`.

Nota di correzione, aggiunta lo stesso giorno dopo il commit `cdefd98`. La prima stesura di questa voce nominava gli edifici con nomi tradotti dall'inglese invece che verificati sul gioco italiano, e quattro su sette erano sbagliati: Fabbrica per Azienda Lotta, Torneo per Cupola Lotta, Arena per Dojo Lotta, Piccozza per Serpe Lotta. I nomi sono stati corretti in questa voce benché il registro sia append-only, perché un nome proprio sbagliato non è una decisione da superare con una voce nuova ma un fatto errato che renderebbe la voce inutilizzabile davanti al gioco; la decisione non è cambiata di una virgola. La fonte dei nomi corretti è `wiki.pokemoncentral.it`, ed è registrata in `SOURCES.md` e nella sezione 3 di `STUDIO-04`.

Il problema. `STUDIO-04` aveva misurato che i sette edifici del Parco Lotta non sono sette gradini della stessa scala e che una squadra sola non li copre: al Palazzo Lotta le mosse le sceglie la natura, e lo Slaking Allegro della squadra già indicata dall'utente vi sceglie l'attacco il trentacinque per cento delle volte sia sopra sia sotto la metà dei punti salute. Ne discendeva una domanda che era dell'utente e non dell'agente, perché decide quanto lavoro di generazione il progetto si assume: una squadra sola per i sette edifici, che i numeri dicono impraticabile, oppure una per gruppo di edifici.

La decisione. L'unità di progettazione è la coppia edificio-squadra, e dove un edificio cambia bestiario da una serie all'altra l'unità scende ancora, alla coppia giro-squadra. In concreto: una squadra dedicata per ciascuno dei sei edifici in cui si porta una squadra, cioè Torre, Cupola Lotta, Arena, Palazzo, Serpe Lotta e Piramide; nessuna squadra per l'Azienda Lotta, dove si combatte con esemplari in prestito; e alla Piramide Lotta una squadra per giro, perché il gioco sostituisce l'intero bestiario selvatico ogni sette piani secondo un ciclo di venti giri, verificato sul sorgente in `src/data/battle_frontier/battle_pyramid_level_50_wild_mons.h` e nel calcolo `(serie / 7) % 20` di `src/battle_pyramid.c`. Per il solo simbolo d'oro della Piramide, che arriva a settanta piani, i giri da coprire sono i primi dieci più l'undicesimo in cui compare Brandon.

La conseguenza sul lavoro. Il fabbisogno di esemplari non è più una squadra di sei ma un catalogo: cinque squadre di tre per gli altri edifici più fino a undici squadre di tre per la Piramide, ciascuna in doppia copia per lo scambio già concordato con una terza persona. Il vincolo di iscrizione che vieta due esemplari della stessa specie o due volte lo stesso strumento vale dentro una squadra e non fra squadre diverse, quindi lo stesso esemplare può essere riusato in più edifici quando serve; alla Piramide, dove nessun esemplare può tenere uno strumento, il vincolo sugli strumenti non si applica affatto. Ne discende che la pipeline sintetica di ADR-067 non produce un lotto ma una famiglia di lotti parametrata sull'edificio e, per la Piramide, sul giro, e che la riorganizzazione dei box della cartuccia vera va dimensionata su questo numero e non su sei esemplari.

L'alternativa scartata, e perché. Una squadra sola, o due squadre per gruppi di edifici, sarebbe stata più economica da generare e da tenere nei box, ed è la forma in cui quasi tutte le squadre pubblicate sui forum esistono, perché sono pensate per la Torre. È stata scartata sui numeri e non per gusto: al Palazzo la stessa squadra rifiuta di attaccare, alla Piramide non può tenere strumenti e affronta un bestiario che cambia per intero ogni sette piani, e alla Serpe Lotta il criterio di sopravvivenza non è la potenza ma l'immunità a cinque alterazioni di stato con probabilità dichiarate. Tre edifici su sette invalidano quindi il presupposto dell'ipotesi economica.
## ADR-069: la discussione Smogon 2246 si abbandona, e il debito di lettura del Parco Lotta si dichiara chiuso

Data: 2026-09-21. Stato: accettata.

Il problema. La lettura integrale delle fonti del Parco Lotta ha lasciato fuori una sola voce su circa quaranta: la discussione Smogon numero 2246, che risponde 403 anche con uno user agent da browser perché sta in un forum archiviato del sito. Non è un muro di credenziali, quindi le vie che `web-sources-not-fetchable.md` elenca dopo il recupero locale non si applicano nel modo consueto: l'archivio pubblico di terzi non copre quel dominio, `claude-in-chrome` aprirebbe una scheda su una pagina che rifiuta anche a un browser a meno che l'utente non abbia accesso a quell'archivio, e la consegna manuale richiederebbe che l'utente possa aprirla, che è precisamente ciò che non si sa.

La decisione, dell'utente. Si abbandona. La voce resta nel registro delle fonti etichettata come non letta con il proprio motivo, secondo la prescrizione che vieta di degradare in silenzio una fonte a nota a margine, e non si tenta alcuna via ulteriore. Il debito di lettura del fronte Parco Lotta si dichiara quindi chiuso con questa sola eccezione dichiarata, e nessuna sessione futura deve riaprirlo credendo che qualcosa sia stato dimenticato.

La ragione per cui l'abbandono è accettabile qui, e non lo sarebbe altrove. Quella discussione è del 2005 ed è una richiesta di valutazione di squadra, cioè la categoria di contenuto che le sei discussioni lette rappresentano in misura mille volte maggiore e più recente: 2427 messaggi, 268 con una squadra dichiarata e 111 con la serie di vittorie accanto. Il rischio che quella singola pagina porti un fatto che le altre non portano è quindi basso, e la decisione si fonda su questo e non sulla sola difficoltà di ottenerla. Se in futuro un documento la citasse per un fatto specifico, quel fatto andrebbe verificato altrove invece di dare per buona la citazione.

## ADR-114: il Kyogre porta l'allenatore blisy, le voci solo di Switch escono dai lotti, la mappa di Smeraldo passa a LuaLaTeX

Data: 2026-11-04. Stato: accettata, decisa dal proprietario.

Il Kyogre. Il proprietario ha deciso che il Kyogre cromatico con 6 IV perfetti del video di blisy entri nei lotti con l'allenatore blisy, in omaggio all'autore della manipolazione, e con l'ID segreto 13181. È un'eccezione dichiarata ad ADR-099 per questo solo esemplare: l'allenatore non è quello del progetto, quindi la regola dell'ID segreto unico non lo riguarda. Il Kyogre è di Zaffiro inglese, come la partita di blisy, PID `F9426F72`, natura Modesta, ID 42317, ed è conforme nel contesto di Rubino Omega nella copia `per-home/oras-giro-4-fin3`, box 30.

Le voci che esistono solo su Switch. 17 voci degli assi chiedono una specie oltre la 809, Meltan o Melmetal, o un'evoluzione che il foglio stesso colloca in un gioco per Switch. Per ADR-110 non vanno nei lotti di Bank: nei lotti c'è la pre-evoluzione con l'origine giusta, e l'evoluzione si fa su Switch. `tools/elenco-produzione.py` le tiene in una sezione a sé.

Che cosa resta, e perché è chiuso così. Delle voci dei lotti di Bank ne restano 19 che il generatore non sa costruire, ciascuna con il motivo in `ELENCO-PRODUZIONE.md`: 14 livelli minimi di orde e incontri particolari, Gastrodon di Hayley del Ranch, Ash-Greninja della demo di Sole e Luna, Giratina di Sinjoh, e Mew in Cura Ball, che non esiste. Il proprietario ha a disposizione anche la cartuccia fisica di Zaffiro, ma ciò che entra nei lotti passa da Bank attraverso Rubino Omega e Ultraluna, quindi si produce adesso e non sulla cartuccia dopo Bank.

La mappa dei box di Smeraldo. La copia da stampare si compone ora con LuaLaTeX e il design system della collezione, con la stessa impaginazione fissata il 2026-09-23 e il testo nero; Word resta con `--word`. Rigenerandola senza `--rubino` è emerso che la rilettura della cartuccia di prova del Rubino non coincide più con il complemento alla posizione 15: il complemento è stato rigenerato dopo la scrittura, e la verifica va rifatta.

Copie finali della produzione. `oras-giro-4-fin3` (903), `ultraluna-giro-2-fin2` (607) e `luna-giappone-2-fin2` (19), tutte conformi e rilette senza differenze; caselle 936 su 936, sfide 47 su 47.

## ADR-113: due fonti dimenticate, le fonti RNG nel track ACE, il Kyogre del dipinto, la sorveglianza su tutte le fonti vive, l'elenco finito

Data: 2026-11-04. Stato: accettata, decisa dal proprietario, salvo il punto sul Kyogre, che attende la sua scelta.

Contesto. Il proprietario ha chiesto di dimenticare due fonti come se non fossero mai esistite, di leggere le fonti della descrizione del video di blisy sul Kyogre e l'archivio CoTool che aveva scaricato, di generare quel Kyogre e metterlo nei lotti, di assicurarsi che la sorveglianza degli aggiornamenti copra tutte le fonti necessarie, di finire tutte le voci in sospeso dell'agente, e ha chiarito che con la pulizia intendeva anche i file sparsi da accorpare.

Le due fonti dimenticate. Tolte da ogni file tracciato e dal rapporto locale delle sotto-fonti; restano solo nell'elenco locale `_notes/fonti/corpus-residuo/dimenticati.json`, fuori da Git, che il controllo dei collegamenti legge proprio per non riproporle. Non si nominano più, né qui né altrove.

Le fonti RNG. Il video è una diretta del 2023-04-01: in Zaffiro su GBA, con la pila tampone scarica il seme del generatore è sempre `0x5A0`, e guardare un dipinto del museo lo riseme dal contatore dei fotogrammi, così si arriva al Kyogre voluto. La descrizione porta PokéFinder, RNGReporter, FlowTimer, EonTimer, 3DSRNGTool, i convertitori di blisy, due fogli di semi iniziali e tre playlist; con CoTool e il blog del suo autore sono tutte lette e registrate in `SOURCES.md`, nel track ACE, perché documentano la generazione per manipolazione del generatore e la sua legittimità, materia della tesi e di `STUDIO-08`. Non appartengono al filone dei lotti, tranne il Kyogre. L'archivio CoTool è cancellato dai Download dopo la lettura, senza avviarne l'eseguibile.

Il Kyogre. `tools/pkhex-produci-elenco --kyogre` risale con `LCRNGReversal` dai 6 IV perfetti ai semi del Metodo 1: sono 6, cioè tre PID con due nature. Nessuno è cromatico per l'allenatore del progetto, ID 42317 e ID segreto 58164, che ADR-099 fissa come unica coppia. Lo diventano con gli ID segreti 56500, 5682 o 13181, tutti ammessi da MethodH con l'ID 42317; il 13181 è il numero che compare nella diretta. Il Kyogre con ID segreto 13181, PID `F9426F72`, natura Modesta, è prodotto e conforme in `_notes/lotti/lotto-kyogre-rng/`, ma non entra nelle copie finché il proprietario non decide se ammettere per questo solo esemplare un secondo ID segreto, cioè un'altra partita di Zaffiro dello stesso allenatore. L'alternativa che ADR-099 ammette senza eccezioni è un Kyogre con 6 IV perfetti non cromatico.

La sorveglianza. `tools/controlla-fonti-vive.py` sorveglia ora 42 fonti, oltre alle 5 degli eventi: le pagine di Bulbapedia usate dagli strumenti, comprese le 9 del Parco Lotta lette a settembre, i cloni dei disassemblati e degli altri repository, i fogli comunitari e dei semi, i post di Reddit che hanno guidato le decisioni, ribbons.guide, Serebii, Athis e gli strumenti RNG; i repository si leggono con `git ls-remote`, senza il limite dell'API. Al primo giro ha trovato cambiamenti veri, tutti riletti: la pagina di Battle Palace, sei cloni portati avanti, e il dataset di pokepc passato al modello v8, che ha tolto i nomi italiani delle forme e che `tools/lista-completa.py` ora legge dalla versione 7. Il controllo dei collegamenti ha mostrato tre fonti usate senza riga nel registro, ora registrate. PKHeX resta fermato alla release, sorvegliata dal controllo degli eventi.

La produzione. Con le correzioni al generatore (sesso del modello, forma femminile di Meowstic, impronta dei Pokémon di Game Boy, allenatore fisso per i doni, sfera di HeartGold e SoulSilver) le caselle fino alla settima generazione sono 936 su 936 e le sfide 47 su 47. Le copie finali, rifatte in un solo passaggio da tutti i lotti, sono `per-home/oras-giro-4-fin` (877), `per-home/ultraluna-giro-2-fin` (602) e `per-home/luna-giappone-2-fin` (16), tutte conformi, rilette senza differenze, con il pedigree. Restano 62 voci degli assi che il generatore non riconduce a un incontro della libreria, una coppia del foglio che non esiste, e 50 mosse che su 3DS non si imparano, tutte con il motivo in `ELENCO-PRODUZIONE.md`.

L'allineamento dal template. Applicato dallo stato committato del template, `444190a`, con zero conflitti: lo strumento legge il template da `HEAD`, quindi il lavoro in corso nell'albero del template non entra. La versione nuova dello strumento, quando il template la committerà, arriverà con l'allineamento successivo.

Che cosa resta. La stampa della mappa dei box dello Smeraldo sul design system, che richiede di portare su LuaLaTeX l'impaginazione oggi fatta da Word, perché Word incorpora solo i caratteri installati nel sistema. L'accorpamento dei file sparsi, con l'elenco in `pending.md`. La tesi, alla fine.

## ADR-112: l'elenco unico è prodotto in tre copie nuove, le fonti si leggono tutte prima di proseguire, il superato si cancella

Data: 2026-11-04. Stato: accettata, decisa dal proprietario.

Contesto. Il proprietario ha chiesto, nello stesso messaggio, di produrre le 1867 voci e le 184 mosse dell'elenco unico, di cancellare i file superati invece di accumularli, di leggere e assorbire prima di proseguire tutte le fonti che aveva fotografato o scaricato, e ha ribadito che ogni fonte deve avere un controllo che dica se si è aggiornata. Ha chiesto di cancellare il materiale scaricato appena assorbito, senza chiederglielo.

La produzione. `tools/pkhex-produci-elenco`, nuovo, legge l'elenco di `tools/elenco-produzione.py` e per ogni esemplare cerca nella libreria un incontro che soddisfi tutti i vincoli delle voci che chiude, lo costruisce con l'allenatore del progetto di `allenatore.json` e lo accetta solo se `LegalityAnalysis` lo giudica conforme; per la prima e la seconda generazione pretende anche che resti conforme dopo il passaggio di Poké Transporter verso una console europea, o giapponese per le voci che il foglio vuole giapponesi. Le voci che non si fondono si producono in un secondo e in un terzo giro, una per esemplare. Il Fiocco Maestro è il Ralts Ombra di XD con i fiocchi fino alla settima generazione che `RibbonVerifier` accetta; i 213 esemplari conformi della cartuccia di Smeraldo si estraggono dal salvataggio in sola lettura, impronta uguale prima e dopo; le mosse si raccolgono fino a quattro per esemplare. Le copie finali sono tre, scritte da `tools/pkhex-scrivi-salvataggio` con la rilettura byte per byte e il rigiudizio nel contesto: `per-home/oras-giro-4b` (Rubino Omega, 825), `per-home/ultraluna-giro-2c` (Ultraluna, 570) e `per-home/luna-giappone-2b` (console giapponese, 16), tutte conformi. Le copie fatte diventano 4818 esemplari, e con il tetto degli statici il caso peggiore è 7397 posti su 9000.

Che cosa resta, con il motivo. Sei caselle: Wormadam nelle tre forme, Froslass, Meowstic femmina e Lycanroc Crepuscolo, che il generatore non costruisce ancora. Una coppia del foglio, Mew in Cura Ball da Rosso Fuoco e Verde Foglia, che non esiste perché la terza generazione non ha la Cura Ball. 151 voci degli assi, quasi tutte scambi e stelle che il foglio descrive a parole e il generatore non sa ricondurre a un incontro preciso. 50 mosse che su 3DS non si imparano: mosse Z, Struggle, Light of Ruin, le mosse di Let's Go e Double Iron Bash. L'elenco e i rapporti dicono per ciascuna il motivo.

Una correzione alla catena. Un esemplare di Game Boy arriva in settima generazione da Poké Transporter, che gli scrive la regione della console su cui gira; la conversione della libreria gli lasciava la regione di riserva, le Americhe, e il verificatore rifiutava una lingua europea. `tools/pkhex-scrivi-salvataggio` con `--regione-dal-salvataggio` o `--regione-del-ricevente` gli dà ora la regione del salvataggio prima del giudizio, come fa Transporter.

Fonti. Tutte le fonti fotografate e scaricate sono lette e registrate in `SOURCES.md`: PokéOS (due pagine), IGN, la wiki di r/pokemonribbons, il file e le due cartelle di Drive (le mappe degli incontri di Scarlatto e Violetto, assorbite in `_notes/fonti/raccolte/mappe-incontri-sv-2026-11-04/` e cancellate dai Download), i due tweet, i due video trascritti in locale, le pagine di Athis e i due post di r/BankBallExchange. Resta senza lettura il video `xxyQFPqltiM`, una diretta di due ore e mezza. Il controllo degli aggiornamenti copre le 5 fonti degli eventi con `tools/controlla-eventi-nuovi.py` e 16 fonti vive dei lotti con `tools/controlla-fonti-vive.py`, entrambi all'apertura della sessione; le fonti che non cambiano o non si leggono da qui sono elencate nel registro con il motivo.

Pulizia. Sono cancellati il catalogo superato `_notes/stampa/collezione.pdf` con il suo sorgente e i dati, quattro esiti superati dello strumento che legge le copie, i file ausiliari di LaTeX e le immagini di prova, e il codice del catalogo vecchio in `tools/stampa-collezione.py`. Le copie intermedie dei salvataggi superate, 28 cartelle, le toglie `_notes/pulizia-2026-11-04.ps1`, che il proprietario lancia una volta, perché il permesso della sessione ha negato all'agente la cancellazione dei salvataggi; restano i lotti, da cui si rifanno.

Conseguenze. L'ordine della console resta quello della roadmap: passo 2 con `RUNBOOK-PASSO-2.md`, poi il passo 3 con Luna e Ultraluna, poi le tre copie nuove, ciascuna con la stessa procedura e il suo controllo a vista. La banca tiene 3000 esemplari, quindi ogni giro passa in HOME prima del successivo.

## ADR-111: entrano i sei assi da collezionista del foglio «Bank Closing», se i posti di HOME bastano, e ogni esemplare ha un pedigree nella documentazione e nella stampa

Data: 2026-11-04. Stato: accettata, decisa dal proprietario.

Contesto. ADR-110 aveva lasciato al proprietario la scelta sugli assi del foglio comunitario «Bank Closing all possible things checklist V0.5» che il progetto non aveva. Il 2026-11-04 il proprietario ha risposto: «se mi bastano gli slot per home perché no? va bene», e ha aggiunto che ogni singolo esemplare deve avere un pedigree nella documentazione e nella documentazione stampabile.

Che cosa sono gli assi. Le sei schede del foglio sono estratte in CSV in `_notes/fonti/raccolte/fogli-sfide-bank-2026-11-03/assi/`, e le righe si contano su quelle che portano un numero di Pokédex, il 2026-11-04. L'asse dell'origine, scheda «Standard Living origin», ha 479 righe: un esemplare per specie il cui gioco d'origine è quello della sua regione, cioè Johto da Oro, Argento, Cristallo o HeartGold e SoulSilver, Hoenn da Rubino, Zaffiro, Smeraldo o Rubino Omega e Zaffiro Alpha, Unima da Nero e Bianco o dai seguiti, Alola dai quattro giochi di Alola. Kanto, Sinnoh e Kalos il foglio li esclude, perché la loro origine si ottiene su Switch con Let's Go, Rosso Fuoco e Verde Foglia per Switch, Diamante Lucente e Perla Splendente e Leggende Z-A. L'asse del sesso e della forma per origine, scheda «Origin Gender Form Variants», ha 187 righe su 80 specie: le varianti maschio e femmina e le forme regionali e stagionali con la stessa regola d'origine. L'asse degli scambi, scheda «Living Trade other OT Dex», ha 345 righe su 212 specie: i Pokémon degli scambi in gioco, con il soprannome e l'allenatore originale che il gioco assegna, dalla prima alla settima generazione e da Colosseum, XD, My Pokémon Ranch e Battle Revolution. L'asse degli altri esemplari unici, scheda «Other Unique Pokemon», ha 202 righe: doni, premi del Casinò, fossili, incontri fissi, Dream Radar, Ranger e Pokémon Box. L'asse delle stelle, scheda «Mdex Challenge Stars», ha 237 righe su 163 specie: gli esemplari difficili della sfida comunitaria Master Dex, ciascuno con il suo grado. L'asse dei livelli minimi, scheda «Most Underleveled Pokemon», ha 101 righe su 100 specie: il livello più basso a cui una specie si ottiene legalmente, dalla guida di u/Pikmin34. Tutte le righe vengono da giochi fino al 3DS, quindi tutte rientrano nella regola di ADR-110.

Il conto dei posti, nel caso peggiore, cioè senza togliere nessun doppione. Le copie già fatte sono 3407 (`COPIE-PER-HOME.md`), il tetto degli statici di ADR-106 è 2371, le aggiunte di ADR-108, ADR-109 e ADR-110 sono 907 (374 caselle, 24 sfide, 12 mosse, 5 cromatici, 81 coppie di sfera, 11 coppie precise, un Fiocco Maestro, 2 abilità, 184 mosse contate un esemplare ciascuna, 213 esemplari dello Smeraldo), gli assi sono 1551. Il totale è 8236 su 9000, con un margine di 764. Il numero vero è più basso, perché gli assi si sovrappongono fra loro e con il resto: gli altri esemplari unici sono quasi tutti fra gli statici di ADR-106, 174 scambi sono già prodotti, l'asse dell'origine è in parte già nelle copie, e una specie mancante prodotta con l'origine giusta chiude insieme la casella e l'asse.

La decisione. Gli assi entrano nell'elenco di produzione con la condizione posta dal proprietario. Il controllo si fa sull'elenco senza doppioni: se il totale superasse i 9000 posti meno quelli che servono al lavoro su Switch dopo Bank, ci si ferma e si chiede al proprietario quale asse tagliare, invece di tagliare in silenzio. Ogni esemplare, quelli già in HOME, quelli nelle copie e quelli da produrre, ha un pedigree: specie, forma, sesso, cromatico, livello, sfera, gioco d'origine, luogo e data d'incontro, evento o incontro con la sua fonte, allenatore originale e numero identificativo, natura, abilità, mosse, fiocchi, oggetto tenuto, giudizio della libreria con la versione, impronta del file, copia, box e giro da cui parte, e stato (in copia, in Bank, in HOME). Il pedigree sta nella documentazione generata e nel PDF stampabile, prodotti dallo stesso strumento, così che non divergano.

Anonimizzazione. Il repository è pubblico. Gli esemplari da evento portano l'allenatore dell'evento, che è pubblico. Gli esemplari delle copie portano l'allenatore dell'evento oppure quello del progetto, dichiarato in `recreate-pokemon-distributions-events/allenatore.json`, che è già tracciato: si scrivono come sono. Gli esemplari delle cartucce vere del proprietario, come i 213 dello Smeraldo, portano nel documento tracciato un segnaposto, e il valore reale solo nel PDF stampabile, che vive in `_notes/stampa/` e non entra in Git.

Conseguenze. Il quarto passo della fila di ADR-110, la rigenerazione dei PDF, diventa il pedigree di ogni esemplare, e lo strumento `tools/stampa-collezione.py` si estende di conseguenza, con il design system di progetto del secondo passo. L'elenco di produzione del terzo passo porta per ogni voce l'asse o gli assi che chiude, così che un esemplare valga per più assi e il conto dei doppioni si misuri. L'allineamento dal template, primo passo della fila, è rimandato: con lo strumento del template come è committato, `444190a`, la prova a vuoto dà zero conflitti, ma il template ha in lavorazione una versione nuova dello stesso strumento che ne trova otto, e allineare adesso vorrebbe dire rifarlo appena quella versione arriva.

## ADR-110: il Pokédex si completa tutto; i lotti di Bank coprono ciò che esiste fino al 3DS, e vi entrano sfere, fiocchi, abilità, mosse e gli esemplari della cartuccia

Data: 2026-11-04. Stato: accettata, decisa dal proprietario.

Contesto. Il proprietario ha ribadito la regola, dicendo di non volerla ripetere più. I lotti coprono tutto ciò che deve passare con Bank, cioè ciò che esiste fino ai giochi per 3DS. Ciò che esiste solo su Switch si genera dopo, iniettandolo con una Switch modificata se si trova la via, altrimenti attraverso il collegamento con HOME, che resta vivo. Il Pokédex deve comunque essere completo. Ha poi chiesto altre quattro cose. La prima è una ricerca sulle combinazioni di specie e sfera che dopo la chiusura non si ottengono più. La seconda è il set minimo di esemplari che porta tutti i fiocchi, e l'esemplare che ne porta di più. La terza è portare per affetto, se lo spazio basta, gli esemplari legittimi delle sue cartucce vecchie. La quarta è un design system proprio di questo progetto, in stile retrò ispirato alla grafica di Ken Sugimori, per i documenti della collezione e per i PDF stampabili, prodotti con la suite ArtCraft in locale. Ha confermato da giocatore di Leggende Z-A che le tosature di Furfrou sono varianti, ottenibili tutte da quel gioco.

Decisione e misure. La regola vale come il proprietario la enuncia. Le tosature di Furfrou in sesta generazione tornano Naturali al deposito, in settima al passaggio da Bank: lo dice il sorgente della libreria, `FormArgumentVerifier.CheckFurfrou`. Non passano quindi da Bank e vanno nel lavoro su Switch; la copertura dei lotti scende così a 936 caselle, 562 coperte e 374 mancanti. Le sfere si misurano con `tools/pkhex-sfere-prima-di-bank`: 82 coppie di specie e sfera si perdono, su 19 specie e forme, e una sola è nelle copie. Le 14 coppie precise del foglio comunitario sono tre nelle copie. I fiocchi si misurano su Bulbapedia e sulla libreria (`tools/pkhex-fiocchi-prima-di-bank`): 63 fiocchi si ottengono giocando solo fino alla settima generazione. Un solo esemplare li può portare tutti, se è un Ombra di Colosseum o di XD di una delle 18 specie che arrivano in tutti i giochi per Switch con fiocchi. Le carte evento con fiocchi dono si coprono con 9 carte, e le copie portano già tutti e 9 quei fiocchi. Dalle sotto-fonti del post `1voa411` vengono due abilità registrabili solo da Bank e assenti dalle copie, Galvanize e Power of Alchemy. Delle 901 mosse del Pokédex delle mosse di HOME, le copie ne conoscono 535; delle mancanti, 184 esistono fino alla settima generazione, e 36 di queste sono mosse Z. Il salvataggio originale della cartuccia di Smeraldo ha 253 esemplari nei box, 213 conformi per la libreria. Tutto sta in `SFERE-PRIMA-DI-BANK.md`, `FIOCCHI-PRIMA-DI-BANK.md` e `DA-PORTARE-PRIMA-DI-BANK.md`.

Conseguenze. L'elenco unico di produzione ha nuove voci: le 81 coppie di sfera mancanti e le 11 coppie precise del foglio, un Fiocco Maestro di Colosseum o di XD con tutti i fiocchi fino alla settima generazione e i due Ricordo, Geodude di Alola con Galvanize e Grimer di Alola con Power of Alchemy, e le mosse fino alla settima generazione che nessuna copia conosce, dopo aver verificato come HOME registra le mosse Z. Si aggiungono anche i 213 esemplari conformi della cartuccia di Smeraldo, convertiti con la libreria lungo la catena delle generazioni, mentre i 40 non conformi si valutano uno per uno. Lo spazio basta, perché il conto resta lontano da 9000. Le forme che non passano da Bank restano nel Pokédex da completare e vanno nell'elenco di Switch. Il design system di progetto è un'eccezione voluta dal proprietario al design system di account; nessuna illustrazione ufficiale e nessun logo vengono copiati, e le immagini degli esemplari restano i PNG locali di ADR-107. Il proprietario ha chiesto di andare un passo alla volta: ricerche e fonti prima, poi l'allineamento dal template, il design system, la produzione e i PDF.

## ADR-109: i lotti coprono ogni casella che esiste fino alla settima generazione, e oggi ne mancano 383

Data: 2026-11-03. Stato: accettata; ribadisce una regola del proprietario e misura quanto i lotti ne siano lontani.

Contesto. Il proprietario ha chiesto se i lotti siano completi e ha ribadito la regola: tutto ciò che esiste nei giochi fino al 3DS va nei lotti prima della chiusura di Bank, e la Switch serve solo per ciò che lì non esiste. I lotti erano stati prodotti per le sole voci «sotto scadenza». Le specie e le forme «a via diretta» erano rimaste fuori, e 370 forme della checklist erano «indeterminate», senza una fonte su quali HOME conti.

Decisione e misura. La regola vale così come il proprietario la enuncia. La questione delle forme è chiusa da una fonte di primo livello, l'articolo di Bulbapedia «Pokédex (HOME)», revisione 4643615. Le forme da sola battaglia, da oggetto tenuto e fuse si registrano senza un esemplare dedicato, e lo stesso vale per le differenze di sesso; le forme tecniche, il Pikachu Cosplay e il Pichu Spunzorecchio non si registrano. Con queste regole, `tools/copertura-lotti.py` conta 945 caselle che chiedono un esemplare e che esistono fino alla settima generazione. Le copie per HOME ne coprono 562 e ne mancano 383, cioè 298 specie intere e 85 forme: l'elenco è in `pokedex-home-completo/COPERTURA-LOTTI.md`. Lo spazio basta, circa 6200 esemplari su 9000 con tutto il lavoro aperto.

Conseguenze. Le 383 caselle si producono nei giri successivi, insieme alle voci di ADR-108 e agli statici di ADR-106. Si sceglie per ciascuna un'origine che soddisfi più bisogni insieme: per esempio un Turtwig da Diamante, Perla o Platino copre la casella della specie e la sfida degli starter di Sinnoh. Le tosature di Furfrou restano da verificare. La checklist va riallineata a queste regole, perché le sue forme «indeterminate» non lo sono più.

## ADR-108: ciò che le copie in HOME non coprono e che Bank porta con sé si genera apposta nei giri successivi

Data: 2026-11-03. Stato: accettata, decisa dal proprietario.

Contesto. Il controllo del 2026-11-03, scritto in `pokedex-home-completo/DA-PORTARE-PRIMA-DI-BANK.md`, ha confrontato le copie per HOME con quattro fonti sulle cose che diventano impossibili con la chiusura di Bank. Ne sono uscite 24 sfide di HOME, 12 mosse del Pokédex delle mosse e 5 cromatici bloccati che le copie non coprono. Il giro 1 era già in HOME.

Decisione. Per ogni voce non coperta si genera un esemplare dedicato, legale e giudicato dalla libreria, e lo si aggiunge ai lotti dei giri successivi. Il giro 1 non si rifà. Le voci che hanno una via dopo Bank, come le 7 specie presenti in Leggende Z-A, non richiedono esemplari dedicati.

Conseguenze. La produzione dedicata è la prima parte di quella di ADR-106 e va in una copia nuova, dopo i giri 2 e 3 di Rubino Omega. Lo stato si tiene in `DA-PORTARE-PRIMA-DI-BANK.md` e in `SFIDE-BANK.md`, che si rigenera con `tools/sfide-bank.py --scrivi`, e lo si aggiorna a ogni giro.

## ADR-107: tutte le sfide di HOME, e un catalogo stampabile della collezione completa in HOME

Data: 2026-11-03. Stato: accettata, decisa dal proprietario.

Contesto. La scheda del Pokédex lasciava al proprietario l'ambito delle sfide del deposito, cioè quali sfide della lista di HOME il progetto dovesse completare. Il progetto ha già un catalogo stampabile, `_notes/stampa/collezione.pdf`, composto da `tools/pkhex-elenco-copie` e `tools/stampa-collezione.py` sulle copie dei salvataggi, cioè sulla collezione come sta nelle cartucce e nei giochi.

Decisione. Si completano tutte le sfide di HOME. Alla fine di tutto il lavoro, cioè dopo l'ultimo giro e il lavoro su Switch, si prepara un secondo catalogo stampabile, della collezione completa come sta in HOME, sul modello di quello delle copie.

Conseguenze. Per enumerare le sfide servono ancora le schermate delle due schede della lista che non sono mai state fotografate, «Scambi» e «Altro»; la scheda «Pokémon» è già in `foglio-sfide-deposito.csv`. Il catalogo di HOME non si può comporre leggendo un salvataggio, perché HOME non ne espone uno. Va deciso quando ci si arriva da quale fonte comporlo: il registro delle copie trasferite, le schermate dell'app, o un'esportazione se HOME ne offrirà una. Aggiunta del 2026-11-03, dal proprietario: si compone come quello delle cartucce, cioè dai dati degli esemplari stessi, con le immagini in `.png` prese in locale; i dati sono quelli delle copie trasferite, letti con `tools/pkhex-elenco-copie`, più quelli degli esemplari che arriveranno in HOME da Switch.

## ADR-106: gli statici tipici con doni, vaganti, premi e uova entrano, ogni strumento è ripristinabile, le fonti degli eventi sono cinque

Data: 2026-11-03. Stato: accettata, decisa dal proprietario.

Contesto. Il confronto con HeartGold decompilato ha mostrato che il profilo di collezione di ADR-096 vuole come caselle a sé gli incontri statici tipici di ogni titolo, e che il progetto non li ha prodotti, salvo 12 statici di Ohana e tre esemplari di Platino. Il proprietario ha chiesto se il perimetro dovesse comprendere anche doni, vaganti, premi del Casinò e uova. Ha chiesto poi che ogni strumento del progetto sia ripristinabile su questa macchina e su qualunque macchina Windows, e che il controllo automatico degli eventi sorvegli tutte le fonti necessarie alla completezza, non due.

Decisione sugli statici. Entrano tutti, statici, doni, vaganti, premi e uova, dalla prima alla settima generazione, a condizione che bastino i posti di HOME. La condizione è verificata con una misura e non con una stima. `tools/pkhex-conta-incontri`, sulla libreria 26.10.18, conta 2718 modelli d'incontro non selvatici e non da dono segreto in quelle generazioni. Tolti i 174 scambi in gioco, già prodotti, e le 173 Ombre, che hanno il loro lotto, ne restano 2371. È un tetto, perché non toglie i doppioni fra versioni sorelle né le voci già prodotte come eventi. Il caso peggiore dà 3407 esemplari di oggi più 2371, cioè 5778 su 9000 posti, e lascia più di 3200 posti al lavoro su Switch. La produzione si fa con la libreria, come per gli scambi, e le voci vanno in giri aggiuntivi: le copie già scritte non cambiano.

Decisione sulla ripristinabilità. Ogni strumento si ricostruisce da Git con `tools/ripristina-ambiente.ps1`. Le versioni sono fissate in `tools/requirements.txt` e `tools/pkhex-versione.txt`, e lo stato del controllo degli eventi sta in un file tracciato, `pokedex-home-completo/data/controllo-eventi.json`. Restano fuori da Git, per ADR-005, solo i dati privati di `_notes/`, che tornano dal backup. Il progetto di stato della macchina, `E:\windows-status`, registra come chiamare lo script (sezione 8 del suo documento 09, passo 14 della sequenza del PC nuovo) senza tenerne una seconda copia.

Decisione sulle fonti. Il controllo di apertura ne sorveglia cinque, per i tre stati di un evento. Per gli annunciati, i titoli delle notizie di Serebii, filtrati sui giochi della collezione, e i doni di HOME di Serebii. Per i registrati, le 103 liste di distribuzioni di Bulbapedia. Per i conservati, EventsGallery e l'ultima release di PKHeX.

Conseguenze. Il prossimo lavoro sotto scadenza è l'enumerazione per titolo dei 2371 modelli, con i doppioni e le voci già prodotte tolti, poi la produzione, il giudizio e la scrittura in copie aggiuntive. La prova pilota del passo 1 non ne dipende. Ogni strumento nuovo si aggiunge a `ripristina-ambiente.ps1` se ha bisogno di qualcosa che lo script non installa.

## ADR-105: prima tutto ciò che scade con la banca, la tesi si riscrive alla fine, la storia si ripulisce subito

Data: 2026-11-03. Stato: accettata, decisa dal proprietario.

Contesto. Il 2026-11-03 il proprietario ha confermato che nessun esemplare è ancora passato alla banca o al deposito e che ha con sé il 3DS. Ha consegnato fonti nuove: un video, quindici schermate di HOME e di r/LegendsZA, tre collegamenti di Reddit e due esportazioni di chat. Ha nominato insieme lavori di ordine diverso: i Pokémelle e i blocchi più potenti su Smeraldo, il tracciamento delle ricompense dei giochi per Switch (gli Alfa di Leggende Z-A e i doni di HOME), la decompilazione di un gioco di quarta generazione, la tabella di connettività aggiornata e il Vivillon Motivo Poké Ball da Leggende Z-A.

Decisione. Prima si chiude tutto ciò che passa dalla banca e quindi scade il 26 febbraio 2027: i giri della roadmap del 2026-10-05 con i lotti già scritti. Nessun lavoro su Switch, sui Pokémelle di Smeraldo o sul Vivillon toglie tempo a quei giri. Il trasferimento comincia solo quando tutte le fonti sono lette e non resta alcun dubbio sulla completezza del Pokédex legittimo che si porta a HOME, con ogni passaggio scritto. La tesi resta aggiornata secondo ADR-101, ma il proprietario la giudica di qualità insufficiente e la si riscriverà per intero alla fine del progetto: il lavoro sulla tesi si limita a non accumulare ritardo. La storia pubblica, che dal commit `a5ad612` (oggi `53e8930`, ripulito) portava l'identificativo Discord e l'impronta dell'avatar di un membro della comunità, si riscrive subito con la procedura di ADR-087. Il push forzato resta del proprietario.

Conseguenze. I lavori nominati e non urgenti stanno in `pending.md`, ciascuno con la sua condizione di avvio. La decompilazione di quarta generazione entra nel lavoro sotto scadenza solo se serve a verificare la completezza o la precisione della generazione. Il Vivillon Motivo Poké Ball non passa dalla banca: l'obiettivo comunitario di 660.000 punti risulta raggiunto secondo r/LegendsZA, e la sua distribuzione verrà annunciata a parte. Aggiunta dello stesso giorno, dal proprietario. Il progetto tiene traccia di tutti gli esemplari da evento, non più ottenibili o speciali da quando il marchio esiste. Quelli dei giochi fino alla settima generazione sono il lavoro sotto scadenza; quelli nuovi e quelli dei giochi per Switch, come l'Hydreigon con il Marchio del Più Forte di Scarlatto e Violetto, che il proprietario non possiede, entrano nel lavoro su Switch dopo la fine di Bank, con la fonte letta e la via della comunità dove serve.

## ADR-104: gli export Discord si conservano compressi, e la prova che non sono cambiati sta nel progetto

Data: 2026-10-14. Stato: accettata, decisa dal proprietario.

La misura che ha aperto la questione. Gli export di DiscordChatExporter sotto `_notes/fonti/discord/dce/` occupavano 2,58 GB in 49 file. Contando i byte per chiave su `pret-pokered.json`, 294 MB e 278.289 messaggi, il campo `content`, cioè il testo delle conversazioni, è il 9,8% del file; il solo `avatarUrl`, l'indirizzo dell'immagine del profilo riscritto per esteso sotto ogni messaggio, è il 13,5%; le cinque liste sempre vuote valgono l'11%. Il formato riserializza la scheda completa dell'autore dentro ogni messaggio invece di rimandare a una tabella, quindi un messaggio di due parole costa circa settecento byte.

La decisione. Gli export si conservano compressi con gzip al livello 9, sotto il nome originale con il suffisso `.gz`, e restano in chiaro i file sotto il megabyte, che sono ventidue e valgono in tutto 2,7 MB, perché su di loro il guadagno è nullo e la comodità di un `grep` diretto no. Esito misurato: da 2,5 GB a 181 MB sul disco, con rapporti per file fra 11,5x e 27,6x.

La prima alternativa scartata, zstd. Comprime nettamente meglio, 119 MB contro 186, cioè oltre il cinquanta per cento in meno. È stata scartata perché Python 3.13, l'interprete di questa macchina, non sa leggerlo: `zstandard` è un pacchetto da installare e `compression.zstd` entra nella libreria standard solo con Python 3.14. Servirebbe il binario esterno `zstd` nel PATH per riaprire una fonte che la norma del progetto dichiara non recuperabile, cioè una dipendenza fuori dal repository messa fra chi clona e una fonte che non si può riscaricare. I 67 MB di differenza non valgono quel vincolo.

La seconda alternativa scartata, per ora. Riscrivere gli export in forma snella, con gli autori deduplicati in una tabella e i campi inutili rimossi, dà 8,6x senza comprimere e 28x comprimendo, e risolverebbe anche il costo di memoria di `json.load` sui file grandi. Non è stata fatta in questo giro perché cambia il contenuto della fonte, e una fonte non recuperabile non si riscrive nello stesso intervento in cui la si comprime: la reversibilità bit per bit vale più dei megabyte. Resta una strada aperta, da decidere a parte e con una prova di equivalenza sulle uscite dello strumento di lettura invece che sulle impronte dei file.

La conseguenza operativa, che è la parte vincolante. Nasce `tools/verifica-integrita-export.py` con tre modi da eseguire in ordine: `manifesto` registra l'impronta SHA-256 del contenuto non compresso di ogni export in `MANIFEST-integrita.txt`, `comprimi` scrive i `.gz` e rilegge ciascuno decomprimendolo per confrontarlo, `verifica` ricontrolla l'intera cartella e, solo se il verde è totale e solo se invocato con `--elimina-originali`, cancella gli originali. Il manifesto non è tracciato perché vive sotto `_notes/`, ma lo strumento che lo rigenera e lo verifica sì, e la verifica si rilancia in qualunque momento per dimostrare che la cartella contiene ancora bit per bit ciò che conteneva il 2026-10-14. Da questo giro, qualunque operazione irreversibile su materiale non riproducibile sotto `_notes/` segue lo stesso schema: impronta prima, mutazione non distruttiva, verifica indipendente, distruzione solo a verde totale.

La conseguenza sullo strumento di lettura. `tools/read-chat-export.py`, nelle due copie di `tools/` e del pacchetto in `.claude/templates/community-sources/tools/`, riconosce ora un export compresso dai due byte iniziali `1f 8b` e non dall'estensione, coerentemente con la regola che già usava per distinguere Discord da Telegram, e lo decomprime al volo. Chi lo invoca non passa opzioni nuove e non deve sapere se il file sia compresso. Le righe di `SOURCES.md` che citano i percorsi degli export sono state aggiornate al nuovo nome.

## ADR-103: il Pokédex nazionale del Rubino resta bloccato, e il Manaphy di Ranger va nel giro 3

Data: 2026-10-07. Stato: accettata, decisa dal proprietario.

Pokédex. Il giro sulla cartuccia del Rubino non sblocca il Pokédex nazionale: registra come viste e catturate le specie presenti, e il proprietario vedrà quelle del Pokédex di Hoenn subito e le altre quando sbloccherà il nazionale giocando. È ciò che `tools/pkhex-allinea-gen3` fa già. Va saputo, e il proprietario è stato avvisato lo stesso giorno, che il Pokédex di Hoenn del Rubino non risulterà completo: le specie di Hoenn presenti sul Rubino sono 134 su 202, misurate sulla prova a secco del 2026-10-07, perché le altre 68 la collezione le tiene su Smeraldo per ADR-080. ADR-089 accende le specie presenti e non le altre, e accenderne di assenti sarebbe una registrazione falsa; resta aperta la domanda al proprietario se voglia completare il Pokédex di Hoenn del Rubino in un altro modo.

Manaphy. Il proprietario ha lasciato la scelta all'agente, che ha scelto `oras-giro-3-fin2`: è Rubino Omega come il giro 1, che ADR-099 indicava ed è pieno, 930 su 930, e aveva 16 posti liberi. Scritto il 2026-10-07 nella copia nuova `oras-giro-3-fin3`, box 31 posto 15, riletto e conforme; il resto della copia è identico byte per byte alla `-fin2`. Il gruppo per HOME conta 3272 esemplari.

## ADR-102: il recupero della tesi si alterna ai blocchi di ADR-099

Data: 2026-10-07. Stato: accettata, decisa dal proprietario.

Fra le tre forme proposte dall'agente per il debito della tesi misurato in ADR-101, cioè prima ADR-099, prima la tesi, oppure alternate, il proprietario ha scelto di procedere insieme su ADR-099 e sul capitolo 24, che è la forma alternata. Ogni blocco di ADR-099 si chiude con il proprio commit, e accanto a ciascuno si recupera una parte della tesi, cominciando da `24-strumenti.tex`. Il capitolo non si timbra finché non copre per intero `docs/22-strumenti.md`; fino ad allora i progressi si contano in `pending.md` per sezione scritta.

## ADR-101: ogni giro di lavoro si traccia fino alla tesi, con le fonti e con il livello didattico

Data: 2026-10-07. Stato: accettata, direttiva del proprietario.

La direttiva. Tutto ciò che si fa nel progetto va tracciato, perché ne deve uscire una tesi completa con le fonti e, sotto, la documentazione tecnica e didattica, fino a ogni virgola. Non è una preferenza di stile: la tesi è un prodotto del progetto al pari dei lotti per HOME.

Che cosa diventa obbligatorio in ogni giro sostanziale, oltre a ciò che già chiede `rules/chat-non-e-memoria.md`. Primo, la documentazione tecnica del cambiamento nel documento che gli compete sotto `docs/` o nella cartella del sottoprogetto, nello stesso giro. Secondo, una voce di `context/studio-didattico-master.md` con la sua scheda `refactor-NN` per ogni difetto trovato o scelta non ovvia, compresi i difetti degli strumenti di controllo; la riga `**Didattica:**` del work log dice «nessuna» solo per un giro meccanico, e lo motiva. Terzo, la tesi: il capitolo che reclama il documento cambiato si aggiorna nello stesso giro, oppure il giro scrive in `pending.md` quale capitolo resta indietro e di quanto, così che il ritardo sia una voce misurata e non un silenzio. Quarto, ogni fonte usata entra in `SOURCES.md` e, quando il capitolo la usa, nella bibliografia della tesi.

Il debito che la direttiva trova, misurato il 2026-10-07 con `tools/check-thesis-coverage.py` a HEAD `0f82fcb`. Su 39 capitoli, 10 sono in drift rispetto al proprio timbro e 19 dichiarano coperture senza timbro; lo strumento, fino a questo giorno, non segnalava questi ultimi, perché il drift si misura dal timbro e il ciclo li saltava. Le sezioni dei documenti non reclamate da nessun capitolo sono 367, per 4341 righe. Il caso più grande è `tesi/capitoli/24-strumenti.tex`, che reclama `docs/22-strumenti.md` per intero: di 53 sezioni del documento, 50 nominano uno strumento che il capitolo non cita mai, misura approssimata sul nome dello strumento nel titolo, e il capitolo ha circa 5200 parole contro le circa 19000 del documento. Tutta la famiglia `pkhex-*`, il registro dei giudizi e gli strumenti dal 2026-09-25 in poi mancano dalla tesi.

La correzione dello strumento. Da questo giorno `check-thesis-coverage.py` elenca come errore ogni capitolo che dichiara coperture senza timbro. Un timbro si mette solo dopo aver riletto il capitolo contro il documento che reclama, mai per far tacere il controllo: un timbro messo senza rilettura trasforma il punto cieco in una dichiarazione falsa.

## ADR-100: il codice si potenzia su tutte le fonti tecniche, e la regola sui documenti personali è sempre attiva nel template

Data: 2026-10-07. Stato: accettata, decisa dal proprietario.

Codice. Il proprietario conferma che fra le fonti c'erano fonti tecniche e con codice non ancora usate per il codice del progetto; ora che sono tutte lette, il codice di sviluppo si potenzia al massimo su quelle fonti, documentando tutto. Il perimetro di partenza è quello proposto dall'agente il 2026-10-06: i sette strumenti interattivi della voce da ricordare sempre di `pending.md`, la documentazione di Checkpoint per il 3DS, e le fonti tecniche e con codice di `SOURCES.md`, comprese le 54 lette il 2026-10-06, da censire per che cosa possono aggiungere agli strumenti in `tools/`. Ogni potenziamento entra in `docs/22-strumenti.md`, in `docs/strumenti-dal-web.md` e nella tesi.

Template. La regola `documenti-personali` del template riguarda i dati privati del proprietario, come i dati bancari, e va dichiarata sempre attiva (scelta b), non proposta da un gate. Il proprietario chiede molta attenzione alla sua robustezza: va verificato che la regola sia caricata in ogni sessione, che i controlli che la attuano coprano le forme reali di quei dati, e che una prova lo dimostri.

## ADR-099: un solo identificativo segreto per l'allenatore del progetto, anche sulla cartuccia del Rubino

Data: 2026-10-06. Stato: accettata, decisa dal proprietario.

L'allenatore del progetto, Alessio 42317, ha un solo identificativo segreto, 58164, quello di `recreate-pokemon-distributions-events/allenatore.json`; i programmi lo leggono da lì invece di scriverlo a mano. Si rigenerano i 201 esemplari a 5147 (`lotto-periferiche`, `lotto-periferiche-secondo-tempo`, `lotto-statici-gen7`, `lotto-oggetti-gen5`) e si rifanno le quattro copie per HOME che li contengono. I 101 esemplari di origine Smeraldo del complemento del Rubino, oggi a 0, passano a 58164 anche sulla cartuccia, con un giro di scrittura nuovo secondo `rules/hardware-and-perimeter.md`: è l'eccezione che ADR-082 prevede, un difetto misurato su esemplari precisi. Il giro sulla cartuccia del Rubino si fa insieme all'allineamento del Pokédex di ADR-089, da un'estrazione nuova, così che la cartuccia si scriva una volta sola. Il Manaphy di Ranger entra nella copia rifatta del giro 1 di Rubino Omega. Misura dell'indagine: il cambio verso 58164 non cambia lo stato cromatico di nessuno dei 302 esemplari, mentre ogni esemplare va comunque rigenerato o rigiudicato, perché in alcune generazioni il codice interno dipende dall'identificativo segreto. La cartuccia di Smeraldo non si tocca: i suoi 53 esemplari dell'allenatore del progetto hanno già 58164.

## ADR-098: Phanpy giapponese protetto, i 61 delle incursioni nella collezione, lacune corrette, strumento dei link nel template

Data: 2026-10-06. Stato: accettata, decisa dal proprietario.

Phanpy `EVT-2-0146`: il file giapponese su disco è quello giusto, e `tools/genera-evento-gb.py` non deve più produrre né descrivere la versione inglese; si tratta come i doni della libreria, con impronta ed esito dal registro. Incursioni di evento di Spada e Scudo: i 61 generati entrano nella collezione insieme ai 701 eventi Switch; il proprietario si procurerà senza fretta una Switch di prima generazione modificabile, cioè la prima via di `STRATEGIA-SWITCH.md`, e sulle altre due vie ha chiesto una spiegazione prima di decidere. Le 13 lacune trovate leggendo le fonti mai registrate si correggono nei documenti. Lo strumento dei link si porta nel template come pacchetto generico, si documenta e si racconta nella tesi. Le voci di lavoro dell'agente in sospeso (identificativo segreto, indice unico delle fonti, chiavi del registro, Bulbasaur e Squirtle, fonte del Manaphy di Ranger) sono approvate in blocco. Resta senza risposta la scrittura del Manaphy di Ranger in una copia per HOME.

Nota di metodo, su richiesta del proprietario: quando una decisione gli spetta, l'agente spiega in chat il problema per intero, con che cosa è, perché è un problema e che cosa cambia con ciascuna risposta, prima di chiedere un sì o un no.

## ADR-097: la storia pubblicata si riscrive per gli identificativi della SD, e le incursioni di evento di Spada e Scudo entrano nella collezione

Data: 2026-10-06. Stato: accettata, decisa dal proprietario.

Identificativi. ID0 e ID1 della scheda SD e il numero di serie del volume stavano in `3ds-related/DOVE SI TROVA IL SALVATAGGIO REALE E DIFFERENZA CON CHECKPOINT.txt` dal primo commit, e sono stati mascherati nel file il 2026-10-05 (ID) e il 2026-10-06 (numero di serie, che il primo mascheramento non aveva riconosciuto per il formato). Il proprietario ha deciso di toglierli anche dalla storia. Metodo, come ADR-087: `git-filter-repo --replace-text` su un clone fresco, con l'elenco delle sostituzioni fuori dal progetto; prova eseguita il 2026-10-06 su un clone nello scratchpad, 224 commit riscritti, zero occorrenze residue dei tre valori. Ordine: prima un commit dello stato corrente, poi la riscrittura su un clone di quello stato, il push forzato dal clone fatto dal proprietario, l'allineamento del repository di lavoro, e il riancoraggio degli hash citati nella memoria con la mappa dei commit che lo strumento scrive.

Incursioni. Gli esemplari delle incursioni di evento di Spada e Scudo (cromatici e Gigantamax delle Wild Area News) contano come esemplari da distribuzione. Non scadono con la banca, perché Spada e Scudo parlano con HOME direttamente; si censiscono dalla libreria e si generano per la via di `STRATEGIA-SWITCH.md`.

## ADR-096: le risposte del proprietario del 2026-10-05 su fonti, scambi in gioco, copie e profilo di collezione

Data: 2026-10-05. Stato: accettata, decisa dal proprietario; il profilo di collezione è confermato il 2026-10-05.

Fonti. Gli indirizzi del residuo del corpus che non sono fonti o che non si possono più leggere si dimenticano: 1751, tolti dal CSV, dai conteggi e dai registri, e conservati con il motivo solo in `_notes/fonti/corpus-residuo/dimenticati.json`, fuori da git, perché un censimento rigenerato non li riporti dentro (`tools/stato-residuo-corpus.py`). Restano aperti due irrecuperabili che il proprietario può procurare, un video con verifica dell'età e un foglio Drive privato, e i 14 indirizzi di applicazioni interattive, che non si leggono ma si studiano per potenziare gli strumenti di generazione e di comprensione dei dati e per ampliare tesi e documentazione. Discord resta fuori per ora. Gli indirizzi di rete privati non stanno in nessun file tracciato; quello di una macchina del progetto e quelli dei testi di terzi in `_notes/` sono sostituiti da segnaposto.

Scambi in gioco di sesta e settima generazione, passo 3b: si generano, perché è la via più completa e veloce. Fatto lo stesso giorno, 26 conformi, nella copia `per-home/ultraluna-giro-1-scambi/main`.

Copia di Luna sulla console: sostituzione approvata. Copia di Luna con regione giapponese per i 13 esemplari giapponesi: da preparare, affidata lo stesso giorno a un agente.

Voci coreane di quarta generazione (ADR-040): il proprietario chiedeva di cercare una via con un gioco coreano. La verifica sulle copie mostra che non serve: con la scrittura diretta di ADR-092 la barriera, che il verificatore applica solo a un esemplare di quarta in un salvataggio di quarta, non scatta, e 27 delle 28 voci sono già nelle copie per HOME; la ventottesima, Rayquaza `EVT-4-0235`, è esclusa solo per una macchina nascosta e sta con la decisione finale. ADR-040 è chiusa da questa verifica.

Server di replica dei doni di quinta generazione: legittimo se HOME e Nintendo lo considerano legittimo. Nintendo non riconosce i server non ufficiali, quindi con quel criterio non si usa; non serve comunque, perché il Victini del Passo Libertà è già generato con la libreria (`_notes/lotti/lotto-oggetti-gen5/`).

Profilo di collezione, CONFERMATO dal proprietario il 2026-10-05: una casella per specie e forma, e in più, come caselle a sé, gli esemplari peculiari di un titolo, cioè gli incontri statici tipici di quel gioco e gli scambi in gioco.

## ADR-095: il recap di fine giro a campi fissi, nella regola e nel template

Data: 2026-10-05. Stato: accettata, decisa dal proprietario.

Il proprietario ha detto che di questo progetto gli piace che a ogni giro di chat sia spiegato che cosa è in sospeso, che cosa spetta a lui e che cosa è stato fatto, e ha chiesto che sia così a ogni giro e che il template `E:/template-claude-developing` lo faccia ereditare ai progetti che genera o allinea. Il controllo ha trovato che il template non lo prevedeva: il presidio di `chat-non-e-memoria.md` chiedeva solo la riga dei file scritti, e in questo progetto il recap stava soltanto in `_notes/resume-prompt.md`, non versionato. Decisione: una sezione nuova «Il recap di fine giro» in `chat-non-e-memoria.md`, identica nel template e qui, con cinque campi fissi (Fatto, Spetta a te, In sospeso, Prossimo passo, File scritti) e campi di dominio dichiarati nel `CLAUDE.md` di ciascun progetto. Qui i campi di dominio sono quattro: lotti per HOME, decisione finale, giapponesi, eventi per Switch.

## ADR-094: le fonti su Discord restano escluse, e la pulizia del registro dai collegamenti che non sono fonti

Data: 2026-10-05. Stato: accettata, decisa dal proprietario. Completa ADR-093.

Il proprietario, alla domanda se tutte le fonti del progetto fossero lette, ha risposto «Discord mi bannano, fermati». Ne segue che i quattro server non esportati (insideGadgets, Pokemon Multiplayer Research, Open Source Cartridge Reader, Azahar) e il server di GBLink non si leggono con nessuna via finché il proprietario non riapre la questione: né con il token personale, già escluso da ADR-093, né a mano nel client. Nel registro restano come «fuori perimetro per decisione del proprietario», che è uno stato finale e non una lettura mancata, così che la domanda «sono lette tutte le fonti» abbia una risposta verificabile.

Lo stesso giorno il proprietario ha chiesto di «pulire tutta l'immondizia delle fonti non necessarie». `tools/stato-residuo-corpus.py` classifica ora come «scartato» i 1662 collegamenti del residuo del corpus che non sono fonti, cioè 814 promemoria del bot RemindMe, 763 calcoli di WolframAlpha, profili, inviti, indirizzi locali, segnaposto e pagine fuori tema o fuori perimetro, e con `--registro` li toglie dalle tabelle di `SOURCES.md` e del censimento, lasciando una nota con il conto in testa a ciascuno; restano con il motivo in `pokedex-home-completo/data/residuo-corpus.csv`, perché il presidio `--check` deve sapere che hanno uno stato finale. I quattro archivi Mega, collegamenti senza la chiave di decrittazione, passano a irrecuperabili.

Conseguenza: se si rigenera il censimento con `tools/censimento-fonti-reddit.py`, le righe scartate tornano, e si tolgono rilanciando `python tools/stato-residuo-corpus.py --registro`, che è idempotente.

## ADR-093: l'esportazione di Discord con il token personale si abbandona, dopo una violazione sull'account

Data: 2026-10-02. Stato: accettata dall'agente per prudenza, su un fatto avvenuto; il proprietario può rovesciarla. Supera ADR-019.

Il 2026-10-01 alle 16:52, mentre DiscordChatExporter esportava con il token personale il canale `flashcarts` di insideGadgets, Discord ha disattivato l'account del proprietario per attività sospetta, gli ha chiesto di cambiare la password, cambiata alle 19:15, e gli ha registrato una violazione attiva delle linee guida per «platform manipulation»; la pagina dello stato dell'account lo colloca al livello «a rischio», con l'avviso che la prossima violazione porta alla sospensione permanente. È la sanzione che ADR-019 aveva descritto come possibile, e la pagina di supporto di Discord sugli account utente automatizzati la dichiara per qualunque automazione di un account personale.

ADR-019 aveva poggiato l'accettazione del rischio su una condizione dichiarata dal proprietario, la cadenza rara, poche esportazioni all'anno, perché è il fattore che abbassa la probabilità di rilevamento. In un mese le esportazioni sono state quattro, il 2026-08-31, il 2026-09-14, il 2026-09-30 e il 2026-10-01, l'ultima con server interi in coda. La condizione era venuta meno, e l'agente non lo ha fatto presente prima di consegnare i comandi, applicando la prescrizione di non ripetere l'obiezione dopo la riaffermazione: quella prescrizione vale finché valgono i termini della decisione, e quando una condizione su cui la decisione poggia cambia, il fatto va esposto di nuovo prima di procedere. È la correzione che questo ADR porta alla regola.

Un secondo fatto, dalla schermata della violazione consegnata il 2026-10-02: l'account è sospeso fino al 2026-10-02, e la violazione pesa sullo stato dell'account fino al 2028-10-01, quindi per due anni una seconda violazione porta alla sospensione permanente. La schermata offre una richiesta di revisione («Did we make a mistake? Let us know»). Il proprietario ha deciso il 2026-10-02 di fermare per ora ogni lavoro su Discord.

Decisione. Il token personale non si usa più: `tools/export-discord.py` si arresta prima di chiederlo. Le vie restano due. La prima è un account bot ufficiale aggiunto da chi amministra il server, con `tools/fetch-discord.py`, che verifica di parlare con un bot prima di leggere; è la via che un conoscente del proprietario gli ha indicato il 2026-10-02 (un account bot fatto controllare da un agente in un canale riservato), e vale soltanto sui server dove l'invito è concesso. La seconda è la lettura a mano nel client, con la ricerca interna ai canali, consegnata come schermate. Gli archivi già esportati restano usabili e locali. I quattro server mai esportati, insideGadgets per i canali `faq` e `flashcarts`, Azahar, Pokemon Multiplayer Research e Open Source Cartridge Reader, passano allo stato «non esportabili lecitamente senza il consenso degli amministratori»: non sono fonti non lette per debito, ma fonti la cui sola via automatica è vietata.

## ADR-092: il trasferimento passa per la scrittura diretta nei salvataggi di sesta e settima generazione, e il Parco Amici esce dalla catena

Data: 2026-09-30. Stato: accettata. Decisione del proprietario, verificata dall'agente sulla libreria nello stesso giro.

Contesto. La roadmap del 2026-09-29 pianificava il trasferimento per catene di console: la quinta generazione a scatole intere, la quarta con una sessione di Trasferimento ogni sei esemplari, la terza con due sessioni, Parco Amici e Trasferimento, e chiedeva al proprietario il cronometraggio di una sessione del Parco Amici e la conferma del Pokédex nazionale sui salvataggi di quinta generazione. Il proprietario ha obiettato che questa catena non serve: i salvataggi di Rubino Omega presi dalla rete partono sulla sua console, registrato il 2026-09-04 nel work log; la prova Rubino Omega, banca, deposito è riuscita, registrata lo stesso periodo; e i salvataggi di terzi si impiegano per ADR-024. L'agente aveva perso questa memoria nel pianificare, perché `CATENA-DI-TRASFERIMENTO.md` e la roadmap ragionavano ancora per catene di console. Non c'è invece nel progetto una prova registrata di un esemplare di terza generazione scritto in sesta, e la verifica è stata fatta nel giro stesso.

Decisione. Gli esemplari di terza, quarta e quinta generazione si convertono con la libreria nel formato di sesta, `EntityConverter.ConvertToType` seguito da `SaveFile.AdaptToSaveFile`, che li rende propri del salvataggio come li renderebbe il gioco, e si scrivono nei box di un salvataggio di Rubino Omega; quelli di prima e seconda generazione si convertono nel formato di settima e si scrivono in un salvataggio di Ultrasole. Da lì il proprietario li porta nella banca e nel deposito, come nella prova già riuscita. Il Parco Amici, il Trasferimento e le loro sessioni escono dalla catena, e con essi le due misure che la roadmap chiedeva.

La verifica, sulla libreria al commit `e15d246`, con due programmi di prova in `_notes/prove/conversione-verso-sesta/` e `_notes/prove/conversione-verso-settima/`. Nel contesto del salvataggio di Rubino Omega `main(6)`: 1598 esemplari su 1598 conformi, cioè tutti quelli dei lotti di eventi di terza, quarta e quinta generazione, del complemento del Rubino, delle periferiche, degli scambi e degli incontri. Nel contesto del salvataggio di Ultrasole `main (2)`, con l'epoca delle cartucce perché gli eventi da cartuccia la libreria li ammette solo lì: 177 su 190 del lotto di Game Boy e dei doni di Game Boy; dei 13 contestati, 12 sono in lingua giapponese scritti in un salvataggio di console americana, cioè il blocco di regione del Trasferitore, e uno è il Mew `EVT-2-0006`, contestato per cromaticità. Il Mew GF internazionale è conforme in quel contesto, quello giapponese cade per la regione.

Conseguenze.
- **La capienza diventa il solo vincolo di calendario:** un salvataggio di Rubino Omega ha 31 box da 30, cioè 930 posti, quindi 1598 esemplari chiedono almeno due giri di scrittura e svuotamento; la banca ne tiene 3000.
- **Resta aperta la barriera di regione:** gli esemplari in lingua giapponese di prima e seconda generazione chiedono un salvataggio di settima generazione di una console giapponese, ed è una decisione del proprietario.
- **Resta aperta la macchina nascosta:** le sei voci di ADR-046 erano bloccate dal Trasferimento, che con questa via non si attraversa; se scriverle direttamente sia legittimo è una domanda nuova, da verificare sul verificatore e da decidere, non una conseguenza automatica.
- **La scrittura sulla console segue `rules/hardware-and-perimeter.md`:** copia di riserva del salvataggio prima di ogni scrittura e rilettura byte per byte dopo, come fa già `tools/pkhex-dono --copia-salvataggio`.

## ADR-091: il gate dei pacchetti eseguito per intero, e la norma di anonimizzazione caricata su richiesta

Data: 2026-09-29. Decisioni del proprietario al gate della skill `gate-pacchetti`, nell'allineamento al template `065d0b5`. È la prima esecuzione completa: in memoria non c'era alcuna decisione registrata sui pacchetti.

Contesto. Il catalogo ha dieci settori. Il riconoscimento, confermato dal proprietario, ne ha presi cinque: fondamenta e igiene, scrittura e tipografia, fonti e corpus, voce e trascrizione, orchestrazione ed economia del contesto. Esclusi i domini scientifici, la comprensione di una codebase, lo sviluppo e la qualità del codice e l'apprendimento guidato, perché il progetto non è ricerca accademica, il codice serve ai track e non è il prodotto, e l'obiettivo non è imparare un argomento da una base di conoscenza. Già istanziati prima del gate: `md-unwrap`, `fix-typography` e `community-sources`.

Decisione. Adottati sette pacchetti. `anonymization`, con `tools/Test-Anonymization.py`, il file dei pattern `_notes/.anonymization-patterns.json` costruito dai termini di ADR-087 e la mappa `_notes/.anonymization-map.md`, entrambi ignorati. `memoria-di-progetto`, con `tools/lint-memoria.py` adattato a `pending.md` e ai percorsi del codice. `anti-slop`, con il solo `tools/lint-prosa.py` e la guida in `docs/anti-slop/`. `documentazione-didattica`, con i tre strumenti e il racconto `.claude/context/studio-didattico-master.md`, che chiude la domanda aperta dal 2026-09-09. `latex`, con `scripts/`, `tex-packages.txt` adattato al preambolo, `.latexmkrc` e la skill `latex-build`, perché il proprietario usa LaTeX nel progetto. `knowledge-wiki`, con `knowledge/` e la skill `wiki-digest`. `humanizer`, skill esterna copiata dal commit `225a6f3` di `blader/humanizer`, letta per intero prima dell'installazione. La norma di `anonymization` sta come `RIFERIMENTO.md` della skill `anonimizzazione` e non in `rules/`, per il criterio della sezione 24: vale dove il pacchetto è adottato, e in `rules/` avrebbe portato il carico degli instruction file a 99.481 caratteri contro una soglia di 100.000. Sul server MCP `code-context` il proprietario ha risposto di no.

Rinviati, cioè «non ora»: `alignment`, `roadmap`, `timeline-progetto`, `hooks-starter`, `doc-ingest`, `notebooklm-bridge` e `lavoro-a-lotti`. Rifiutati con la ragione: `operations-log`, che duplicherebbe `_notes/salvataggi/cartucce/LEGGIMI.md` e `progress.md`; `readme-sync`, perché `tools/aggiorna-readme.py` copre il terreno; `voicestudio`, perché le trascrizioni passano da `E:\local-audio-transcriptor`; `agenti-terminale`, già coperto a livello di macchina; `ccusage`, che si lancia con `npx` quando serve e non lascia file.

Conseguenze. I controlli nuovi `lint-memoria.py`, `lint-didattica.py` e `Test-Anonymization.py` sono entrati in `tools/chiudi-sessione.ps1` e nell'elenco del `CLAUDE.md` da eseguire prima dei comandi git; `lint-prosa.py` segnala senza bloccare. Due punti di `humanizer` confliggono con le regole del progetto, e vincono le regole: il §19 contro le etichette in grassetto dei documenti a record fissi, ammesse da `interaction-style.md`, e il §25 contro la spiegazione del perché. Il passo di pre-commit di `anti-slop` e `instruction-budget` non hanno dove installarsi finché non esiste `.githooks/`. Un pacchetto rinviato torna proponibile quando cambia il suo presupposto: `doc-ingest` quando arrivano PDF o documenti Office fra le fonti, `lavoro-a-lotti` se la produzione delle 40 voci da periferiche non sta in una sessione.

## ADR-090: modello di separazione fra test e produzione, R0, P1 degenere, D3, L1

Data: 2026-09-29. Decisione del proprietario al gate della skill `separazione-ambienti`, nell'allineamento al template `065d0b5`.

Contesto. Il progetto non ha servizi in esercizio: gli strumenti girano sulla macchina di sviluppo e producono file locali. La produzione vera sono le cartucce e le console possedute, dove una scrittura sbagliata non si annulla. Lavora una persona sola, su una macchina sola, senza pipeline né rilasci; per provare servono spesso i dati reali, cioè i salvataggi estratti dalle cartucce.

Decisione. R0, con il backup in doppia copia prima di ogni scrittura e la rilettura byte per byte dopo, secondo `rules/hardware-and-perimeter.md`. Forma degenere di P1, con la sola branch `main` e il commit manuale del proprietario. D3, con le prove sui dati reali sempre su una copia estratta e su richiesta esplicita. L1, un albero solo. Nessun ambiente in esercizio né previsto.

Alternative considerate. R1 e R2 presuppongono codice proprio da far girare come servizio, e qui non c'è. D2 richiederebbe uno strumento che renda innocua una copia, ma un salvataggio non contiene dati di terzi da neutralizzare, e le copie di lavoro sono già separate dall'originale. L2 non serve, perché non girano mai due stati del codice insieme. Le spiegazioni stanno in `docs/separazione-ambienti/GUIDA.md`.

Conseguenze. Il difetto tipico di R0, cioè il backup rimasto un proposito, è presidiato dal registro `_notes/salvataggi/cartucce/LEGGIMI.md` con le impronte di ogni scrittura. Nessuno dei cinque rischi trasversali della norma si applica, perché non c'è un servizio esposto, un fornitore di identità, uno staging o un artefatto per ambiente. Se il ponte fra generazioni producesse un artefatto distribuibile, il gate si riapre. La sezione «Modello di separazione» di `context/deployment.md` riporta l'esito.

Fonti. C8 per R0 e C4 per D3, nel registro `docs/separazione-ambienti/FONTI.md`.

## ADR-089: il Pokédex di una cartuccia si allinea alle specie che contiene

Data: 2026-09-28. Decisione del proprietario.

Contesto. La scrittura diretta nel deposito non tocca il Pokédex della cartuccia. Sul Rubino, con la partita all'inizio, i 376 esemplari del complemento non risultano catturati: 280 specie presenti non sono registrate. Su Smeraldo il problema non si vedeva perché il Pokédex era già completo.

Decisione. Il Pokédex di una cartuccia deve registrare come viste e catturate tutte le specie presenti nella squadra e nei box. Ogni scrittura futura di esemplari su una cartuccia accende anche i loro contrassegni, e il Rubino si allinea con una scrittura dedicata.

Conseguenze. Serve uno strumento che scriva i contrassegni con le copie che il gioco confronta, verificate sul sorgente di ciascun gioco. Lo sblocco del Pokédex nazionale sul Rubino cambia la progressione della partita, quindi resta una scelta a parte del proprietario. Piano in `pending.md`.

## ADR-088: il carico di prova sul Rubino lascia il posto al complemento

Data: 2026-09-28. Proposta dall'agente sui fatti misurati, eseguita dal proprietario con la scrittura.

Contesto. ADR-080 presupponeva il deposito del Rubino vuoto, e invece portava nei box 1-7 il carico di prova scritto il 2026-09-15, 205 esemplari. Il confronto con la rilettura di Smeraldo del giro12 li ha trovati tutti copie byte per byte di esemplari che Smeraldo porta dal 2026-09-23, senza alcun esemplare unico.

Decisione. Il complemento occupa i box 1-13 al posto del carico di prova. Lo strumento `rubino_complemento.py` toglie un esemplare solo se la copia è dimostrata sulla posizione, e rifiuta la composizione se anche una posizione occupata non lo è.

Conseguenze. Nessun esemplare sta su due cartucce, e la collezione di terza generazione è chiusa: Smeraldo con le catture vere e i lotti, il Rubino con il complemento, 386 specie. Il carico di prova resta nelle estrazioni del 2026-09-15 e del 2026-09-28, che non si cancellano.

## ADR-087: il Jirachi di Pokémon Channel resta sul Rubino, e la cronologia pubblicata si riscrive

Data: 2026-09-28. Decisione del proprietario.

Contesto. Il 2026-09-24 il proprietario aveva chiesto che il Jirachi di Pokémon Channel stesse su Smeraldo con gli altri eventi, da scrivere insieme alla prossima scrittura su Smeraldo fatta per un'altra ragione. Il 2026-09-28 ha chiesto di farne un'iniezione sola sul Rubino, che ha con sé. Il file era già nel complemento del Rubino, box 16, ed è un incontro `EncounterGift3` di origine Rubino, quindi entra su quella cartuccia senza alcun lavoro in più. Lo stesso giorno ha deciso che la cronologia del remoto pubblico, che contiene identificativi reali dell'autore e di un terzo nei commit precedenti alla bonifica del 2026-09-24, va riscritta.

Decisione. Il Jirachi di Channel resta nel complemento del Rubino e si scrive con esso, in una scrittura sola; la voce che lo rimandava a Smeraldo è chiusa. Le mappe e la copia da stampare `MAPPA-BOX-COLLEZIONE.pdf` lo mostrano già sul Rubino e si rigenerano dalla cartuccia scritta dopo la rilettura. La cronologia si riscrive con `git-filter-repo` sostituendo i termini identificanti in tutti i commit, con nome e identificativo dell'allenatore nei dati di gioco esclusi dalla sostituzione come già deciso. Il piano si conferma con il proprietario prima dell'esecuzione, e il push forzato resta suo.

Conseguenze. Tutti gli hash cambiano, quindi gli ancoraggi `last-verified-commit` delle schede, lo snapshot `index.md`, l'impronta di ripresa e ogni hash citato nella prosa vanno riancorati dopo la riscrittura. GitHub conserva i commit orfani raggiungibili per hash fino alla propria garbage collection, e fork o cache di terzi non si riscrivono: è lo stesso residuo dichiarato per ADR-014.

## ADR-086: allineamento bidirezionale, chiudere con chiudi, e il debito tipografico che lo blocca

Data: 2026-09-25. Stato: accettata. Richiesta del proprietario.

Contesto. Il proprietario ha chiesto quali fossero gli otto file rimasti diversi dal template dopo ADR-085, e di portare nel template ciò che lo migliora. Ha chiesto anche perché la chiusura non passasse da `chiudi` in PowerShell. La verifica ha trovato che la prima fusione aveva perso contenuto nuovo del template in `git-commands-format.md`, `gate-pacchetti` e `riprendi`. Il confronto finale aveva contato quelle perdite come personalizzazioni.

Decisione, verso il progetto. I file personalizzati sono stati ricostruiti come versione del template più le sole aggiunte del progetto:
- **`chat-non-e-memoria.md`:** il paragrafo sulla riscrittura del file di ripresa a ogni giro;
- **`git-commands-format.md`:** la frase sulla cartella e sul ramo di riferimento;
- **`interaction-style.md`:** il paragrafo sulle tabelle;
- **`riprendi`:** il nome `_notes/resume-prompt.md`;
- **`web-sources-not-fetchable.md`:** conserva i casi dettagliati di Reddit e Discord, di cui il template ha la versione generalizzata;
- **`tools/dashes-exclude.txt` e `tools/test-tipografia.py`:** restano specifici del progetto;
- **`gate-pacchetti`:** è ora identica al template.

Il progetto adotta dal template `tools/verifica-ripresa.py`, che scrive l'impronta dentro il file di ripresa e sostituisce la versione che la scriveva in un file JSON a parte, e `tools/chiudi-sessione.ps1`. La funzione `chiudi` era già nel profilo PowerShell del proprietario.

Decisione, verso il template. Sono state scritte nell'albero di lavoro del template, senza commit, cinque migliorie nate qui:
- **Tabelle:** il paragrafo sulle tabelle in `interaction-style.md`, con lo strumento `lint-md-tables.py` sotto `.claude/templates/tools/` e la sua voce nel README degli strumenti.
- **File di ripresa:** la seconda parte del presidio in `chat-non-e-memoria.md`, in forma generale.
- **Wayback Machine:** la tecnica di recupero dalla Wayback Machine in `web-sources-not-fetchable.md`, portata anche nella regola del progetto.
- **Riconoscimento del template:** una correzione di `chiudi-sessione.ps1` e `.sh`, che si riconoscevano come template per la sola presenza di `.claude/templates/PACKAGES.md`. La procedura di allineamento importa quella cartella in ogni progetto, quindi ogni progetto allineato veniva preso per il template, con controlli e opzioni che su un progetto falliscono. Ora il template si riconosce anche da `.claude/PROMPT-nuovo-progetto.md`, che non si importa mai.
- **Ricerca dei controlli:** fuori dal template i controlli si cercano solo in `tools/`.

I controlli propri del template passano. `lint-doc-references` conta un riferimento in più, della stessa forma di quelli già presenti nella stessa regola.

Conseguenza, il blocco che resta. Con la correzione, `chiudi -SoloControlli` sul progetto passa `md-unwrap` e `lint-md-commands` ma si ferma sui tre correttori tipografici. Il debito è preesistente, cioè accenti scritti con l'apostrofo in circa cinquanta file, per lo più in `docs/` e in `pokedex-home-completo/`, e in parte in documenti generati da strumenti che scrivono l'apostrofo. Va sanato insieme ai generatori, altrimenti la rigenerazione lo riporta. Finché non è sanato, `chiudi` non committa e la chiusura usa i comandi scritti per esteso. È il primo passo della sessione successiva, in `pending.md`.

## ADR-085: allineamento al template al commit f67d5d9, e la memoria che si aggiorna da sola

Data: 2026-09-25. Stato: accettata. Richiesta del proprietario; la scelta sulla memoria è sua.

Contesto. L'ultimo allineamento a `E:\template-claude-developing` risaliva al 2026-09-16 e non aveva registrato il commit del template di riferimento. Da allora il template era avanzato di molte tornate. Il confronto file per file fra ciò che il template distribuisce e il progetto ha dato 176 file uguali, 58 diversi e 94 assenti nel progetto.

Il metodo. Per ciascun file diverso si è cercata nella storia del template la versione da cui era partita la copia del progetto. I 44 file che coincidevano con una vecchia versione del template non erano mai stati personalizzati, e sono stati aggiornati alla versione nuova senza perdite. Per i file personalizzati si è fatta una fusione a tre vie, con base l'ultima versione del template anteriore alla modifica del progetto, oppure la prima versione del template quando la regola era nata qui e vi era stata portata dopo. Una prima tornata aveva scelto la base per somiglianza, e su `chat-non-e-memoria.md` aveva tenuto il testo del progetto perdendo la modifica del template del 2026-09-24; il criterio per data l'ha ripresa. Si è usata sempre la versione committata del template e mai il suo albero di lavoro, che aveva lavoro in corso non committato.

Esito.
- **Aggiornati o fusi:** 58 file.
- **Importati dal template:** 89 file, cioè le regole `alberi-di-lavoro.md`, `prove-che-misurano.md` e `separazione-ambienti.md`, la skill `separazione-ambienti` e i modelli nuovi sotto `.claude/templates/`.
- **Non importati:** la skill `sync-readme`, che appartiene al pacchetto opzionale `readme-sync` e si adotta dal gate dei pacchetti. Quattro file di `academic-researcher`, non tracciati durante la prima tornata, sono entrati dopo il commit `f67d5d9` del template, che ha integrato OpenAlex, PaperQA2 e Feynman nel gate di ricerca; con lo stesso commit sono stati aggiornati la skill `init-project-system`, il catalogo, il README dei modelli e la skill `gate-pacchetti`, quest'ultima con una fusione a tre vie sulla base `b023ed6`.
- **Invariato:** `.claude/settings.json`, perché nel template quel file non è un modello distribuito.

I conflitti sono stati risolti così:
- **Modelli sotto `.claude/templates/`:** prendono la versione del template, perché le differenze erano derive e non personalizzazioni.
- **`tools/test-tipografia.py`:** è quello del template, con la sola cartella temporanea del progetto, `_notes/lavoro/tmp`. Lo stesso vale per `tools/fix-missing-accents.py`, a cui la fusione aveva tolto la correzione delle forme composte con apostrofo che la prova nuova misura.
- **`tools/dashes-exclude.txt`:** unisce le esclusioni dei due lati.
- **La skill `riprendi`:** segue il template con i percorsi del progetto.

Le prove tipografiche passano tutte, e i fine riga dei file modificati sono quelli del commit precedente.

La decisione sulla memoria. Il template dal 2026-09-24 prescrive che `memory/` e `context/` si aggiornino da soli a ogni giro sostanziale, con il controllo umano spostato sul diff e sul commit. Il progetto diceva che li aggiornava l'agente solo su richiesta, anche se dal 2026-09-09 valeva un'autorizzazione generale. Il proprietario ha scelto la versione del template, e la regola, la skill `riprendi` e il vincolo di team in `CLAUDE.md` sono stati aggiornati di conseguenza.

Conseguenze e cose non fatte in questa tornata.
- **Gate rimandati:** la procedura di allineamento prevede anche la riesecuzione completa di `gate-pacchetti`, il gate `separazione-ambienti` con l'esito in `context/deployment.md`, la domanda sul server MCP, il controllo di igiene dell'account e `sync-context` sulle schede. Non sono stati eseguiti e stanno in `pending.md`.
- **Nessun effetto immediato di due novità:** la regola `git-commands-format.md` descrive ora la consegna dei commit con lo strumento `chiudi-sessione` e l'hook `commit-msg` che rifiuta le attribuzioni. Nel progetto nessuno dei due è istanziato, quindi la consegna resta quella dei comandi scritti per esteso.
- **Prossimo allineamento:** il commit del template di riferimento è `f67d5d9`, e il prossimo parte da lì con `git diff f67d5d9 HEAD` nel template. A quel commit, rispetto al template, restano diversi soltanto gli otto file con personalizzazioni del progetto fuse di proposito: `chat-non-e-memoria.md`, `git-commands-format.md`, `interaction-style.md`, `web-sources-not-fetchable.md`, le skill `gate-pacchetti` e `riprendi`, `tools/dashes-exclude.txt` e `tools/test-tipografia.py`.

## ADR-084: pulizia dei salvataggi di terzi, con il motivo di ogni scarto

Data: 2026-09-24. Stato: accettata. Decisione del proprietario sulla proposta dell'agente.

Contesto. Il proprietario ha chiesto quali file di `_notes/salvataggi/terzi/` servano ancora al progetto, leggendo la sua `lista.txt`, e ha deciso di scartare tutti quelli indicati come scartabili, tenendo traccia del motivo. Le categorie sono tre. Ci sono le copie esatte, verificate con SHA-256, e i derivati che si rigenerano. Ci sono poi i file che servivano alla terza generazione, chiusa da ADR-082. Infine i file che i loro stessi autori dichiarano modificati. La tabella conserva, per ciascun file, i primi sedici caratteri dell'impronta, la dimensione e la provenienza, così che un file scartato si possa riconoscere o riscaricare. Le provenienze sono quelle di `lista.txt`.

| File scartato | Impronta | Byte | Provenienza | Motivo |
|---|---|---|---|---|
| `pronti-ds/nero2-A-Nate-762/POKEMON B2.sav` | `c999ca7da7922549` | 524288 | copia di `Pok_mon_Nero_2.sav`, che resta | duplicato esatto |
| `pronti-ds/nero2-B-KRA-138/POKEMON B2.sav` | `e47b2ee9835edf24` | 524288 | copia di `nero2 sav.sav` | duplicato esatto di un file scartato anch'esso |
| `pronti-ds/nero2-B-KRA-138/Box Data Dump nero2-B-KRA-138-round1.csv` | `fee5de10ac2a567c` | 45220 | esportazione di PKHeX dal file precedente | derivato, e il suo salvataggio è scartato |
| `pronti-ds/nero2-C-Jack-1216/POKEMON B2.sav` | `c563a52fbf531661` | 524288 | copia di `Pokemon Nero 2 Fix.sav`, che resta | duplicato esatto |
| `pronti-ds/nero2-C-Jack-1216/Box Data Dump nero2-C-Jack-1216-round1.csv` | `19f6508b907ec70f` | 395341 | esportazione di PKHeX da `Pokemon Nero 2 Fix.sav` | derivato, si rigenera |
| `pronti-ds/soulsilver-italiano-A-projectpokemon/POKEMON SS.sav` | `e143c7f8f344a15e` | 524288 | copia di `POKEMON SS.0.sav`, che resta | duplicato esatto |
| `pronti-ds/soulsilver-italiano-B-forumcommunity/POKEMON SS.sav` | `9f0c34b55ff0b9ae` | 524288 | copia di `POKEMON SS(2).sav`, che resta | duplicato esatto |
| `pronti-3ds/omega-ruby-A-projectpokemon/main` | `6a82dd48a52483c2` | 483328 | copia di `main(6)`, che resta | duplicato esatto |
| `pronti-3ds/omega-ruby-B-forumcommunity/main` | `7b32d069bc6ff030` | 483328 | copia di `main (1)`, che resta | duplicato esatto |
| `pronti-3ds/ultrasole-forumcommunity/main` | `08789ebf8394767f` | 445440 | copia di `main (2)`, che resta | duplicato esatto |
| `pronti-3ds/x-forumcommunity/main` | `bb6803aded00c71d` | 415232 | copia di `main`, che resta | duplicato esatto |
| `pronti-3ds/y-projectpokemon/main` | `b792af2c7a732ebc` | 415232 | copia di `main(7)`, che resta | duplicato esatto |
| `pronti-3ds/omega-ruby-A-riparato/main` | `cfebd28edff5197d` | 483328 | `tools/ripara-deposito-gen6.py` su `main(6)` | derivato, si rigenera |
| `pronti-3ds/omega-ruby-B-riparato/main` | `05504643d2a8c64e` | 483328 | `tools/ripara-deposito-gen6.py` su `main (1)` | derivato, si rigenera |
| `Shiny Dex Gen 1-3.zip` | `fbb6376de40a523f` | 129706 | https://projectpokemon.org/home/files/file/5954-shiny-gen-3-1-3-dex/ | collezione cromatica di terza generazione ottenuta con manipolazione in emulatore; la terza generazione è chiusa |
| `Unown.zip` | `25933b044d239a7e` | 8572 | https://projectpokemon.org/home/files/file/5954-shiny-gen-3-1-3-dex/ | Unown cromatici; le 28 forme del progetto sono generate e verificate |
| `Pocket Monsters - Emerald (Japan).sav` | `d6e1c5fa14c379e8` | 131072 | https://projectpokemon.org/home/files/file/5954-shiny-gen-3-1-3-dex/ | stessa collezione cromatica, terza generazione chiusa |
| `Pokemon - LeafGreen.sav` | `db6a6348d5ff6a61` | 131072 | https://projectpokemon.org/home/files/file/5954-shiny-gen-3-1-3-dex/ | stessa collezione cromatica, terza generazione chiusa |
| `Pokemon - Sapphire.sav` | `7bf4fe5587730ac4` | 131072 | https://projectpokemon.org/home/files/file/5954-shiny-gen-3-1-3-dex/ | stessa collezione cromatica, terza generazione chiusa |
| `ROCKS Metang x426 Emerald.sav` | `a3f91835f295d036` | 131072 | https://projectpokemon.org/home/files/file/4216-426-unique-rocks-metang-emerald-save-file/ | serviva al doppio controllo dell'evento di terza generazione, chiuso |
| `172 - PICHU - 0377DA486937.pk3` | `31d90bfbdd097920` | 100 | https://projectpokemon.org/home/files/file/5895-surf-pichu-modest-6ivs-31-gen-iii-event/ | serviva al confronto del Pichu del 2026-09-02, fatto |
| `Pokemon - Versione Smeraldo (Italy) - Copia.sav` | `1a305ee9ad19f5b7` | 131088 | https://projectpokemon.org/home/files/file/5599-pok%C3%A9mon-emerald-five-star-save-file-italian/ | Smeraldo completo di terzi; la terza generazione è chiusa e il nostro Smeraldo è scritto |
| `Pok_mon_Rosso_Fuoco.sav` | `9b358f42cc5848cb` | 131072 | https://pokemon.forumcommunity.net/?t=63088833 | l'autore dichiara IV ed EV al massimo su tutto: non legittimo |
| `Pok_mon_Smeraldo.sav` | `eb98b8667fe1ee22` | 131072 | https://pokemon.forumcommunity.net/?t=63088833 | stessa dichiarazione: non legittimo |
| `POKEMON_FIRE_BPRI00.SAV` | `8be52eb73159ae5d` | 131072 | https://pokemonchat.forumcommunity.net/?t=56987893 | l'autore dichiara un Latias modificato e trucchi |
| `nero2 sav.sav` | `e47b2ee9835edf24` | 524288 | https://pokeworldwifi.forumfree.it/?t=64753881 | l'autore dichiara trucchi di cattura e di moltiplicazione |

Decisione. I file della tabella si eliminano dal disco. Restano in `_notes/salvataggi/terzi/`:
- **Contesti per la generazione di sesta e settima generazione:** `main(7)` (Y italiano) e `main (2)` (UltraSole), e come alternative `main` (X), `main (1)` e `main(6)` (Rubino Omega).
- **Confronto di completezza:** `01-GPXP-pokemon_rs_memory_box.gci`, per il confronto di terza generazione che `lista.txt` chiede. Per ADR-082 quel confronto può solo aggiungere voci, non riaprire la collezione.
- **Quarta e quinta generazione:** `POKEMON SS.0.sav`, `POKEMON SS(2).sav`, `Pok_mon_Argento_SoulSilver.sav`, `Pok_mon_Platino.sav`, `Save Pokemon Diamante.sav`, `Pokemon - Versione Perla.sav`, `Pok_mon_Nero_2.sav` e `Pokemon Nero 2 Fix.sav`.
- **Piano personale del proprietario:** i quattro salvataggi giapponesi di prima generazione.

Resta anche `lista.txt`, che porta in coda il rimando a questo ADR.

Conseguenze.
- **Riferimenti:** si aggiornano quelli dei file attivi che citavano `pronti-3ds/`, cioè `pending.md`, `docs/22-strumenti.md` e `tools/leggi-deposito-gen6.py`. I registri storici conservano i nomi dell'epoca.
- **Documenti rigenerati:** `CENSIMENTO-SALVATAGGI.md` e la checklist, la cui colonna «salvataggio esterno» è informativa e cambia di conseguenza.

## ADR-083: gli incontri di Mew e Deoxys su Smeraldo restano giocabili, e non si catturano

Data: 2026-09-24. Stato: accettata. Decisione del proprietario.

Contesto. L'ordine proposto del 2026-09-23 chiedeva al proprietario di catturare Mew all'Isola Suprema e Deoxys all'Isola Materna sulla cartuccia di Smeraldo, dove quegli incontri sono attivi dal 2026-09-21. La richiesta non aveva uno scopo di verifica. Mew e Deoxys di Smeraldo esistono già generati e conformi, in `_notes/lotti/lotto-incontri-gen3/mew-e.pk3` e `deoxys-e.pk3`, e la collezione di terza generazione è chiusa per ADR-082.

Decisione. Non si catturano. Il salvataggio di Smeraldo resta com'è, con gli incontri da evento ancora da giocare, e il proprietario lo conserva così a tempo indeterminato. La possibilità di azzerare gli incontri non cambia la decisione, perché non c'è nulla da misurare che una cattura aggiungerebbe.

Conseguenze. La voce dell'ordine proposto che chiedeva le due catture è superata. Nessuna sessione futura propone di catturare Mew, Deoxys o gli altri esemplari degli incontri da evento su quella cartuccia, né di spegnere i contrassegni che li rendono giocabili. L'esemplare da portare verso HOME è quello generato.

## ADR-082: il Parco Amici si genera con la libreria, e la collezione di terza generazione non si riapre

Data: 2026-09-24. Stato: accettata. Proposta dell'agente, approvata dal proprietario, che ha aggiunto il vincolo sulla collezione.

Contesto. Il 2026-09-24 `tools/pkhex-giudica` ha dato il primo giudizio al lotto `_notes/lotti/lotto-parco-amici-gen4/`, prodotto il 2026-09-16 dalla sintesi di `pokebridge/parco_amici.py`: 148 esemplari contestati su 203. Gli stessi 203 esemplari di terza generazione, convertiti con `PK3.ConvertToPK4()` di PKHeX.Core, erano 203 conformi su 203, e nessun file coincideva byte per byte con quello della sintesi.

Decisione. Il lotto del Parco Amici si genera con la libreria, tramite `tools/pkhex-parco-amici`, come ADR-081 aveva già deciso per la generazione. Lo strumento legge in sola lettura i tre lotti di terza generazione già conformi. Esclude le sei voci con macchina nascosta, che restano una decisione del proprietario. Fa schiudere le uova in terza generazione prima del passaggio, giudica ogni file e rifiuta di scrivere su un lotto esistente. Il lotto rigenerato ha 203 esemplari conformi su 203, con gli stessi nomi, le stesse 53 uova e le stesse sei esclusioni, confermati da una rilettura indipendente con `pkhex-giudica`. Il lotto della sintesi è conservato in `_notes/archivio/lotto-parco-amici-gen4-sintesi-2026-09-16/`, e `tools/costruisci-lotto-parco-amici.py` scrive ormai solo in una cartella di prova.

Il vincolo, del proprietario. La collezione di terza generazione di ADR-080 non si rimette in discussione. Ne fanno parte Smeraldo scritto e verificato, il complemento del Rubino con i suoi 376 esemplari e i lotti di terza generazione da cui dipende. È la base che sarà portata anche su HOME. Nessuna sessione futura la riapre per ragioni di metodo, a meno che non emerga un difetto concreto e misurato su un esemplare preciso; e anche in quel caso si corregge quell'esemplare, non la collezione. Il 2026-09-24 il giudizio con la libreria conferma 376 conformi su 376 per il complemento e 176, 14 e 19 per i lotti di eventi, incontri e scambi. Il Parco Amici è a valle di quei lotti, li legge e non li modifica.

Conseguenze.
- **Il modulo della sintesi:** `pokebridge/parco_amici.py` resta nel pacchetto con la sua suite, come descrizione della trasformazione; non produce più lotti. Se correggerlo o dichiararlo superato è una decisione aperta in `pending.md`, e non blocca nulla.
- **Stesso metodo per gli altri lotti contestati:** gli scambi in gioco di quarta e quinta generazione, contestati per intero, si rigenerano dalle voci di scambio della libreria.

## ADR-081: la libreria del verificatore diventa il generatore del progetto, anche per l'obiettivo primario

Data: 2026-09-23. Stato: accettata. Proposta del proprietario, che ha chiesto di documentarla per intero.

Contesto. Per la terza generazione il progetto ha scritto in Python un generatore per ciascuna classe d'incontro, e ogni giro di giudizio di PKHeX ha rivelato qualcosa che quei generatori ignoravano. Il 2026-09-23 `tools/pkhex-genera` ha generato con `PKHeX.Core`, compilato dal clone del sorgente, 355 esemplari legali su 355 richieste per il complemento di ADR-080, compresi gli Ombra di XD e il Jirachi di Pokémon Channel.

Decisione. `tools/pkhex-genera` è il generatore del progetto: le richieste le decide uno strumento Python deterministico dai dati del progetto, la libreria costruisce e giudica. Si usa anche per l'obiettivo primario, cioè per generare esemplari legali per i giochi di quarta, quinta, sesta e settima generazione, i salvataggi da cui la catena porta al deposito. I generatori Python esistenti restano come referenza e come controllo indipendente, non si cancellano.

Conseguenze.
- **Controllo indipendente:** ogni lotto si rilegge con la libreria del progetto dopo il giudizio, perché il caso dei formati CK3 e XK3 di Colosseum e XD, raccontato in `pokedex-home-completo/STUDIO-10-la-libreria-del-verificatore-come-generatore.md`, ha mostrato che un giudizio positivo riguarda l'oggetto giudicato e non quello scritto.
- **Riproducibilità:** è affidata ai file e alle loro impronte, perché la libreria usa un generatore casuale che non si può fissare.
- **Perimetro:** resta intatto. L'installazione e l'uso di Pokémon Bank e Pokémon Transporter su questa console restano fuori dall'assistenza, per `rules/hardware-and-perimeter.md` e la nota locale `_notes/perimetro-bank-transporter.md`: il progetto prepara esemplari e salvataggi, e quel tratto resta del proprietario.

## ADR-080: la collezione completa di terza generazione, generata, su due cartucce e con i fiocchi

Data: 2026-09-23. Stato: accettata, da attuare. Estende ADR-076 oltre la capienza di una cartuccia.

Contesto. La verifica profonda di `pokedex-home-completo/VERIFICA-TERZA-GENERAZIONE.md` ha mostrato che cosa manca al deposito di Smeraldo. Nessuna specie è vincolata dalla chiusura, ma mancano:
- fiocchi;
- nove mosse perdute;
- tre sfide del deposito;
- Colosseum e XD;
- il Mew in una sfera diversa dalla Poké Ball;
- 36 incontri statici e doni;
- 184 specie che nessuna voce speciale copre.

La collezione completa conta almeno 626 esemplari, 658 con il lotto del Parco Lotta, e una cartuccia ne tiene 420.

Decisione del proprietario. Si produce la collezione completa di terza generazione, generata e non giocata, su due cartucce, e con i fiocchi. Le due cartucce sono Smeraldo e una seconda. L'agente ha esposto una volta i due fatti che la decisione accetta:
- **Fiocchi:** quelli di gara, Winning, Victory e Artist, su esemplari generati, sono legali per il verificatore ma non guadagnati; Paese, Mondo e i tre di campionato non si possono avere perché nessun evento della tabella li porta.
- **Trasferimento:** il viaggio verso HOME passa dal Parco Amici a sei esemplari per spettacolo di cattura, quindi circa 110 spettacoli prima del 26 febbraio 2027.

Da decidere prima di produrre:
- quale sia la seconda cartuccia;
- con quale allenatore, e con quale identificativo per gioco, nascano le catture generate;
- dove stiano le 176 catture vere del proprietario.

Decise il 2026-09-23 subito dopo:
- **Seconda cartuccia:** il Rubino di prova. I suoi 205 esemplari di oggi, doppioni del lotto eventi, lasciano il posto al complemento.
- **Smeraldo:** resta com'è, con le catture vere; il Rubino riceve soltanto ciò che Smeraldo non ha, circa 320 esemplari, cioè Colosseum e XD 140, doni di Colosseum 3, il Jirachi di Channel, 36 statici e doni con le tre sfide, 112 specie scoperte e le 28 forme di Unown, con le mosse perdute e i fiocchi portati da questi stessi esemplari.
- **Allenatore:** Alessio, con un identificativo diverso per ciascun gioco d'origine.
- **Partita del Rubino:** resta all'inizio con la squadra legittima di inizio partita che ha già, non toccata; nessun salvataggio di terzi e nessuna squadra generata. Precisato dal proprietario il 2026-09-23.

## ADR-079: un Wynaut dell'Isola Miraggio al posto del Sentret, e il formato di stampa della mappa

Data: 2026-09-23. Stato: accettata, attuazione in corso. Modifica ADR-077 per un solo esemplare e fissa il formato della mappa di ADR-078.

Decisione del proprietario, in due parti. Nel deposito entra un Wynaut catturato legittimamente all'Isola Miraggio, sacrificando un esemplare qualunque della collezione; l'agente ha scelto il Sentret di livello 10, che era rientrato soltanto come sostituto del Seedot in ADR-077. La mappa stampabile ha, per ogni box, una pagina orizzontale con la figura e una con la tabella, mai di più; testo sempre nero, caratteri non quelli predefiniti di matplotlib, legenda una volta sola prima del riepilogo, nessun titolo né preambolo, nessuna colonna di legalità; la categoria dei giganti si chiama «Seedot e Lotad più grandi possibili»; le righe degli eventi portano la storia completa della distribuzione.

Attuazione. Il Wynaut è un selvatico di Smeraldo del Percorso 130, dove l'isola compare, riquadro 0, livello 30, Ultra Ball, allenatore ALEX, personalità `ABAB9E37`, prodotto da `emerald_selvatico_gigante.py --isola-miraggio`, con le mosse nell'ordine della tabella di apprendimento del gioco. Il file è `giro12/…-CORRETTO.sav`, SHA-256 `88a3d5760709164fa70f6ae3d1745e72157d7ac7a01af34299fa546cc0bb22e6`. La stampa è `MAPPA-BOX-SMERALDO.docx` e `.pdf`, 29 pagine, impaginata da Word e verificata pagina per pagina.

Conseguenze. Il Wynaut è l'unico record non ancora giudicato da PKHeX: serve il dump `round 6` del file di `giro12` prima di scrivere. Il file di `giro11` è superato.

## ADR-078: il lotto del Parco Lotta chiude il deposito, e ogni posizione ha una mappa stampabile

Data: 2026-09-23. Stato: accettata, attuazione in corso. Supera ADR-074 per la sola collocazione del lotto, e ADR-075 per lo sfondo del box 12.

Contesto. Nel file di `giro10` il lotto in copia unica restava nelle posizioni di ADR-074 dei box 12, 13 e 14, e le posizioni liberate dalle copie di scambio si riempivano di eventi, quindi nel box 14, finito il lotto, ricominciavano gli eventi. Il proprietario, guardando il dump `round 4`, non riusciva a capire come fossero organizzati i box.

Decisione del proprietario. Tutti gli eventi e le altre aggiunte vengono prima, e il lotto finisce esattamente nell'ultima posizione del box 14. Serve una lista stampabile di ogni posizione, con le illustrazioni di Sugimori della sua raccolta locale, e la documentazione che dice dove stanno gli esemplari va aggiornata tutta.

Attuazione. La funzione `disposizione` di `parco_lotta_percorso_oro.py` mette i primi trenta del lotto, cioè gli otto titolari e le ventidue riserve più usate, nel box 14 dalla posizione 1 alla 30, e le due riserve meno usate, Marowak e Regirock, nelle posizioni 29 e 30 del box 13; la disposizione di ADR-074 resta con `storica=True`. Il box 12, che contiene ora soltanto eventi e incontri da biglietto, prende lo sfondo Sky invece di Amici. Il file è `giro11/…-CORRETTO.sav`, SHA-256 `7bdb71b912c84f51f6c3267e041e1237445f2cc9661b1726ddadcf1fffbc5d99`, e contiene gli stessi 420 record di `giro10` in altro ordine, quindi il giudizio di PKHeX del dump `round 4`, 420 legali su 420, vale anche per esso. La mappa è `gba-save-extraction-smeraldo/MAPPA-BOX-SMERALDO.md`, generata da `emerald_mappa_box.py` con quattordici figure e una copia `.docx`.

Conseguenze. Ogni squadra si preleva dal solo box 14. Il file di `giro10` è superato. La guida, le sue figure, STUDIO-05 sezione 17 e il capitolo 14 della tesi descrivono la disposizione nuova.

## ADR-077: ventisette catture vere rientrano al posto delle copie di scambio del Parco Lotta

Data: 2026-09-23. Stato: accettata, attuazione in corso. Modifica ADR-076 sulla selezione dei doppioni e sulle copie di scambio.

Contesto. ADR-076 teneva per ogni specie la sola cattura più vecchia e toglieva 64 doppioni. Riletti sul dump `round 3`, 31 di quei 64 sono cloni, cioè hanno la personalità di un esemplare che resta nel deposito, e 33 sono catture distinte. Il deposito del file di `giro9` è pieno, 420 su 420, quindi ogni cattura che rientra chiede un posto liberato altrove.

Decisione del proprietario. Lo spazio si ricava dalle copie di scambio del Parco Lotta, tutte e 27 quelle rimaste, e rientrano 27 catture distinte; restano fuori le sei di livello più basso. Nell'attuazione l'agente ha sostituito il Seedot B2-13 con il Sentret L10, perché quel Seedot ha la stessa personalità del Delcatty B6-16 già tenuto, e farlo rientrare avrebbe riscritto la personalità di una cattura vera. Restano quindi fuori Lotad L4, Jigglypuff L3 e L9, Rattata L3, Magikarp L5 e Seedot L25.

Conseguenze. Il lotto del Parco Lotta scende a 32 esemplari in copia unica, senza seconde copie di scambio; i file delle copie 2 restano su disco. La guida del Parco Lotta va riscritta sulle posizioni nuove. Il file è `giro10/…-CORRETTO.sav`, SHA-256 `de5ba7cb5799d7a6ce362f4aac2f38cad2f9b1b7dc8dd4d0ccc115b3ca5cdf3d`, e il file di `giro9` è superato.

## ADR-076: la cartuccia di Smeraldo come collezione completa di terza generazione

Data: 2026-09-23. Stato: accettata, attuazione in corso. Supera ADR-075 sui cromatici forzati, che non si risanano più ma si cancellano, e lo estende.

Contesto. Il proprietario vuole che questa cartuccia porti tutti gli esemplari di terza generazione che il progetto ha generato, come era stato fatto sul Rubino di prova, restando legittima. I lotti contano 209 esemplari, cioè 176 eventi in tutte le lingue, 19 scambi in gioco e 14 incontri da biglietto, più il Lotad e il Seedot più grandi possibili, per 211 posti; il deposito ne ha 420, di cui 64 al lotto del Parco Lotta e 241 alla collezione dopo ADR-075.

Decisione del proprietario. I 27 cromatici del codice Action Replay si cancellano, perché non li ha catturati né lui né <AMICO>; le catture vere restano. Delle catture vere si tiene per ogni specie la più vecchia, cioè la prima nel deposito, e si tolgono le 64 copie in più. Gli eventi restano tutti, in tutte le lingue, perché averli da varie parti del mondo è parte del valore della collezione. Gli incontri da biglietto entrano come catturati da allenatori diversi da ALEX, ciascuno con la propria partita, e scambiati: è la storia di un amico che gioca l'evento sulla propria cartuccia, e un allenatore diverso per ogni esemplare, perché ogni partita usa il biglietto una volta sola. I 5 posti che ancora mancano si prendono dalla copia 2, quella per lo scambio, delle cinque riserve meno usate nei thread, cioè Marowak, Regirock, Steelix, Dusclops e Scizor, le cui copie restano come file.

Conseguenze. Il deposito arriva a 420 esemplari su 420, cioè pieno: per catturare Mew e Deoxys in gioco serve posto in squadra. Esemplari di prima e seconda generazione non entrano, perché non possono salire alla terza per alcuna via del gioco, e lo stesso vale in discesa per la quarta e la quinta. Diciotto specie presenti soltanto fra i cromatici forzati escono dalla collezione con loro. Il verificatore giudica l'intero deposito prima della scrittura.

## ADR-075: come si risanano i 40 irregolari di Smeraldo, e gli sfondi dei box

Data: 2026-09-23. Stato: accettata, attuazione in corso. Riapre, su richiesta del proprietario di chiudere Smeraldo per intero prima di tornare a HOME, il risanamento che ADR-074 prevedeva e che era stato rimandato a dopo HOME.

Contesto. Nel deposito, dopo il riordino di ADR-074, restano 40 esemplari che PKHeX giudica irregolari: 11 copie livello 100 del noleggio dell'Azienda Lotta nel box 1, 26 cromatici prodotti dal codice Action Replay fra box 2 e box 8, un Seedot e un Wurmple con la Safari Ball su un incontro fuori dalla Zona Safari. I cromatici del codice portano una personalità che il gioco non può produrre accanto ai loro valori individuali, e un identificativo segreto alterato, come registrato in STUDIO-02 sezione 3.

Decisione del proprietario, in quattro parti. I 26 cromatici restano cromatici: ciascuno si rigenera con un seme reale del primo metodo che sia cromatico per l'identificativo e il segreto veri dell'allenatore, conservando specie, livello, luogo e livello d'incontro, sfera, mosse, esperienza, punti base, strumento e natura, mentre personalità e valori individuali diventano quelli del seme. Le 11 copie del noleggio si cancellano, perché il gioco non le consegna mai. Seedot e Wurmple ricevono una Poke Ball, che è il loro unico campo sbagliato. Gli sfondi si scrivono nello stesso giro: nove sfondi ordinari diversi sui box 1-9, Plain sul 10 e sull'11, lo sfondo Amici sul 12, 13 e 14; lo sfondo Amici già sbloccato nella partita, motivo Legendary con icona Bolt, si conserva.

Conseguenze. La scrittura è una sola e porta insieme il risanamento, gli sfondi e l'ottavo giro del lotto, che corregge l'amicizia degli esemplari con Ritorno. Dopo la cancellazione il deposito si ricompatta, così che il box 1 non resti con undici buchi. Ogni esemplare risanato passa dal giudizio di PKHeX sul file lavorato prima di andare sulla cartuccia, sotto la disciplina intera di `hardware-and-perimeter.md`.

## ADR-074: il deposito si riordina per intero, gli esemplari irregolari si risanano, e il lotto va negli ultimi tre box

Data: 2026-09-23. Stato: accettata, attuazione da fare. Supera, per la sola collocazione, la scelta del box 5 e del box 10 registrata in STUDIO-05 sezione 8 a supporto di ADR-067.

Contesto. Il lotto del Parco Lotta è cresciuto da quindici a trentadue esemplari in doppia copia, cioè sessantaquattro posizioni, e non entra più nei due box previsti. Il deposito della cartuccia ha 252 esemplari sparsi in quattordici box con nomi eterogenei, e nel dump del 2026-09-17 quarantadue esemplari portavano il triangolo rosso: undici copie del noleggio dell'Azienda nei box PARKLOTT, ventisette cromatici del codice Action Replay nel box SHINY, due con la Safari Ball su un incontro ordinario, e Doduo e Paras di AXEL, cancellati in seguito.

Decisione del proprietario, in cinque parti. Le copie restano due per esemplare, e il lotto occupa un terzo box. Gli esemplari già presenti si compattano nei primi box, i sessantaquattro del lotto vanno nei box 12, 13 e 14, prima gli otto titolari delle squadre e poi le ventiquattro riserve, con le due copie di ciascun esemplare affiancate. I quattordici box prendono il nome predefinito del gioco, da BOX 1 a BOX 14. Gli esemplari irregolari li risana l'agente, rigenerandoli legali, con le scelte che toccano l'identità di un esemplare, come la cromaticità di quelli del codice, mostrate al proprietario caso per caso prima di scriverle. Gli sfondi dei box si personalizzano, compreso quello speciale della categoria Amici.

Conseguenze. La scrittura sulla cartuccia diventa una sola operazione più larga invece di due piccole, e resta sotto la disciplina intera di `hardware-and-perimeter.md`: estrazione nuova della cartuccia, backup in doppia copia, lavoro sul salvataggio in un file separato, verifica in PKHeX di tutto il deposito prima della scrittura, rilettura byte per byte dopo. Sugli sfondi il sorgente fissa un limite che va detto prima di progettarli: il salvataggio conserva un solo sfondo Amici, `struct WaldaPhrase` in `SaveBlock1`, quindi più box possono usarlo ma mostrano tutti lo stesso disegno, e gli altri sedici sono gli sfondi ordinari del gioco. Lo sfondo Amici si ottiene in gioco a Ferrugipoli, `RustboroCity_Flat1_2F`, con una frase di quindici lettere che dipende dall'identificativo dell'allenatore, e l'algoritmo che la valida sta in `src/walda_phrase.c`: la frase si può quindi calcolare qui invece che su un generatore esterno, e inserirla in gioco resta la via che non scrive nulla sulla cartuccia.

## ADR-073: Suicune e Raikou vengono da Colosseum, e il generatore imparerà la correlazione di Colosseum e XD

Data: 2026-09-22. Stato: accettata, implementazione da fare.

Contesto. Suicune e Raikou erano dichiarati come vaganti di Rosso Fuoco, e quella provenienza porta due difetti indipendenti che il verificatore rifiuta. Il primo è il livello di incontro pari al tetto del Parco Lotta, ed è rientrato da solo con la correzione sull'esperienza registrata lo stesso giorno. Il secondo no: i valori individuali di un vagante sono conservati su otto soli bit in tutti i giochi tranne Smeraldo, cioè cinque per la salute e tre per l'attacco e zero per tutto il resto, e il verificatore lo pretende invece di ignorarlo. Un Suicune vagante legittimo ha quindi difesa, attacco speciale, difesa speciale e velocità a zero, che al Parco Lotta non regge.

Le vie erano tre e sono state esposte al proprietario con i rispettivi costi: accettare il vagante com'è, insegnare al generatore la provenienza di Colosseum, oppure lasciare i due fuori dal lotto del livello cinquanta e tenerli per il livello aperto.

Decisione. Si insegna al generatore la provenienza di Colosseum. L'esemplare Ombra si incontra a livello quaranta, quindi ha dieci livelli di esperienza per l'allenamento, e non ha valori individuali troncati.

Conseguenze. La lettura del sorgente ha ridotto molto il costo previsto, e vale scriverlo perché la stima iniziale era pessimistica per una ragione che si poteva verificare prima di stimare. Gli esemplari Ombra di Colosseum e XD portano in generale un vincolo sul valore di personalità legato alla squadra dell'avversario da cui li si sottrae, che si verifica con una ricerca in profondità all'indietro sui fotogrammi del generatore: è l'algoritmo che rendeva la via cara. Suicune e Raikou, però, usano la squadra dichiarata vuota nelle tabelle del verificatore, e il controllo dei vincoli esce subito con esito positivo quando la squadra è vuota. Il loro unico requisito è quindi la correlazione propria di Colosseum e XD, cioè un generatore lineare con moltiplicatore e incremento diversi da quello delle cartucce, che dal seme produce nell'ordine la prima parola dei valori individuali, la seconda, la metà alta della personalità e la metà bassa. È la stessa struttura di ricerca rovesciata che il progetto ha già per il primo metodo, con costanti diverse e un ordine di chiamate diverso.

Il lavoro non serve solo a questi due esemplari, ed è la seconda ragione della decisione: tutto ciò che arriverà da Colosseum e da XD nei lotti per il deposito passerà di qui. Il proprietario ha inoltre aperto una verifica connessa da fare quando si tornerà all'obiettivo principale, cioè se esistano specie ottenibili o trasferibili soltanto da quei due titoli, che è una domanda di completezza sull'enumerazione e non su questo lotto.

## ADR-072: il sorgente di un oracolo libero si legge prima di chiedere una schermata

Data: 2026-09-22. Stato: accettata.

Contesto. Il lotto del Parco Lotta era fermo da due giri su sei esemplari conformi su sessantaquattro, con due famiglie respinte, cioè le uova e le statiche di livello cinquanta, e nessuna causa leggibile in alcuna delle ottantatre colonne del dump dei box. La conclusione registrata al terzo giro era che la motivazione andasse chiesta al verificatore nella forma in cui lui la espone, cioè il referto per singolo esemplare, e quindi al proprietario sotto forma di schermata. Quella conclusione era giusta a metà. PKHeX è un programma libero e il suo sorgente è pubblico: le regole che applica non stanno soltanto nella sua interfaccia, stanno nel suo codice, e leggerle costa due richieste di rete e non costa niente a nessuno.

Decisione. Quando un oracolo esterno è un programma libero, la sua fonte precede la sua interfaccia. Si legge il codice della regola prima di chiedere a una persona di riprodurre il verdetto su uno schermo. La richiesta di una schermata resta la via corretta quando l'oracolo è chiuso, quando il codice non è raggiungibile, oppure quando la lettura del codice non ha prodotto una spiegazione che regga.

Conseguenze. Le due cause sono state trovate in una sessione, senza attendere nulla, e sono risultate di natura diversa fra loro: le uova cadevano per una correlazione fra personalità e valori individuali che per un esemplare allevato non deve esistere, e le statiche per un vincolo sui punti base che discende dall'assenza di esperienza guadagnata. La seconda ha corretto anche una convinzione del progetto, cioè che un esemplare consegnato dal gioco al livello di gioco fosse la provenienza più pulita: è invece la più vincolata, perché chi nasce al tetto non può allenarsi. La regola generale che ne discende, ed è la ragione per cui questo ADR esiste, è che la stessa gerarchia delle fonti che il progetto applica alla conoscenza di gioco, cioè il sorgente prima dell'enciclopedia, si applica anche agli strumenti che giudicano il lavoro.

## ADR-071: la cartella dei report di milestone si rimuove, e il suo contenuto resta nella tesi

Data: 2026-09-22. Stato: accettata ed eseguita dall'utente.

Contesto. La cartella `reports/` era nata il 2026-08-25 per ospitare un report in LaTeX per ogni traguardo chiuso, con taglio da ingegneria delle telecomunicazioni, e ne ha ospitato uno solo, quello sulla milestone dei formati e del lato Game Boy. Nel frattempo la tesi ha assorbito quella materia e l'ha estesa: il confronto fra l'inserimento di byte in banda e la correzione fuori banda, il calcolo del tempo di trasferimento del blocco e la parentela fra il checksum di sezione della terza generazione e quello di Internet stanno oggi nel capitolo sul cavo link e nell'appendice sui codici, con una trattazione più ampia di quella del report. La cartella teneva quattro file tracciati e una dozzina di derivati di compilazione non tracciati.

Decisione. La cartella si rimuove per intero invece di essere reindirizzata o svuotata con un rimando. Il contenuto resta dove è già: `tesi/capitoli/10-cavo-link.tex` e `tesi/capitoli/A5-appendice-codici.tex`.

Conseguenze e motivazioni. La sola dipendenza dichiarata altrove era il commento in testa a `tesi/preambolo.tex`, che dice di derivare da `reports/preamble.tex`: quella derivazione è avvenuta una volta ed è storica, non viva, quindi il commento si riscrive per dire che il vincolo sulla TinyTeX minimale resta, senza puntare a un file che non c'è più. L'indice dei satelliti nel `CLAUDE.md` perde la propria riga. La forma dei report di milestone non viene abbandonata come idea: se un traguardo futuro meriterà un documento a sé, lo si scriverà, ma dentro la tesi come capitolo o appendice invece che in una cartella parallela, perché due luoghi per la stessa materia sono il modo in cui una delle due copie invecchia senza che nessuno se ne accorga. La storia del repository conserva comunque il report, quindi nulla è perduto.

## ADR-070: le quattro scelte che chiudono la composizione delle squadre del Parco Lotta

Data: 2026-09-21. Stato: accettata. Emenda ADR-068 sul solo punto della Piramide Lotta e chiude una pendenza aperta dal 2026-09-17.

Il problema. `STUDIO-05` aveva composto le sei squadre e lasciato aperte quattro domande che non erano dell'agente: due decidevano quanto lavoro di generazione il progetto si assume, una riguardava una specie scelta contro il materiale dell'utente, e una era rimasta in sospeso da settembre. Sono state poste in forma esplicita, con le alternative e il loro costo accanto, perché una prima esposizione non le aveva rese riconoscibili come domande.

La prima decisione, sulla Piramide Lotta. Una squadra sola che gioca tutti i giri cambiando l'ordine di conduzione, e non una squadra per giro come ADR-068 prescriveva alla lettera. L'utente ha aggiunto una condizione che allarga l'ambito invece di restringerlo: dove esistano informazioni anche per i giri oltre il decimo, cioè quelli che servono a una serie da record e non al solo simbolo d'oro, si coprono anche quelli. I giri sono venti e la guida ne copre dieci, quindi i restanti dieci sono stati calcolati e non dedotti a occhio, con lo strumento `parco_lotta_piramide_ordine.py`.

Il presidio su quel calcolo va registrato perché è la ragione per cui il risultato è utilizzabile e insieme il limite entro cui lo è. Lo strumento calcola anche i dieci giri di cui la guida parla e confronta: indica un esemplare che la guida impiega davvero in quel giro in sette casi su dieci, e indovina quale dei due conduca in quattro su dieci. Il secondo numero dice che l'ordine fra i due membri impiegati resta materia di campo; il primo basta all'uso che se ne fa. Una prima versione dello strumento confrontava i soli tipi e ricostruiva la guida in due casi su dieci: è stata sostituita da un calcolo di danno, perché il criterio che la guida dichiara è abbattere in un colpo, e un colpo efficace ma debole non abbatte.

La seconda decisione, sulla legittimità a livello 50, che era aperta dal 2026-09-17. Il criterio è l'ottenibilità in terza generazione e non su questa sola cartuccia: sono ammessi gli scambi da Rosso Fuoco, Verde Foglia, Colosseum e XD, quindi anche mosse e provenienze che Smeraldo da solo non offre. Resta escluso tutto ciò che un verificatore giudicherebbe illegale, e resta fuori dall'ambito qualunque esemplare destinato a Pokemon Home, che ADR-067 aveva già separato.

La terza decisione, su Blissey alla Serpe Lotta. Confermata, benché fosse la sola specie del catalogo a non venire dal materiale dell'utente. La ragione è che compare nelle due serie più lunghe dichiarate per quell'edificio, cinquecentosessanta e quattrocentoventi sale, e che lì non si vince infliggendo danno ma sopravvivendo.

La quarta decisione, sui sette esemplari fuori dalle sei squadre. Milotic, Starmie, Gengar, Salamence, Suicune, Snorlax e Heracross si generano subito insieme agli altri otto invece di restare una riserva sulla carta. La ragione è operativa: quando una squadra si rompe sul campo la correzione è la sostituzione di un esemplare, e averla già nella cartuccia significa riprovare la sera stessa invece di aprire una corsa di generazione. Il loro insieme di mosse resta dichiarato provvisorio, perché è stato deciso senza sapere contro che cosa serviranno.

La conseguenza sui numeri, che è il punto in cui questa voce diventa operativa. Quindici esemplari distinti invece di otto, trenta slot invece di sedici con la doppia copia, cioè esattamente un box su quattordici. Contro i novantasei che ADR-068 applicata alla lettera avrebbe richiesto. Il catalogo è `gba-save-extraction-smeraldo/squadre-parco-lotta.json`, la verifica la fa `parco_lotta_valida_squadre.py`, e il solo rilievo aperto è che Heracross richiede un livello reale di almeno cinquantatre perché conosca Megahorn, che il Parco ricalcola comunque a cinquanta.

## ADR-115: i Pokémon specifici della comunità RNG, gli eventi di Serebii che mancavano, il Giratina di Sinjoh, gli obiettivi oltre HOME

Data: 2026-11-04. Stato: accettata per la produzione, che il proprietario ha chiesto; la scelta dell'allenatore dei candidati RNG è dell'agente e resta da confermare.

La comunità RNG. Il proprietario ha chiesto una cernita completa dei Pokémon specifici che la comunità RNG ottiene con combinazioni precise, come il Kyogre di blisy, da produrre prima che Bank chiuda. Il censimento (`_notes/lavoro/rng-comunita-2026-11-04.md`: 1117 video del canale di blisy, 27 descrizioni lette, 411 post di r/pokemonrng da Arctic Shift, retailrng.com e PokeFinder) ha dato 22 righe di candidati. Ne sono stati prodotti 11, quelli che la libreria sa costruire come incontri fissi del Metodo 1 con la specifica dichiarata dalla fonte: Mewtwo di Verde Foglia rifatto dal seme C93C e trovato al fotogramma 10635, uno prima del 10636 del titolo per la diversa convenzione di conteggio; Latias di Smeraldo, Articuno, Zapdos con Introforza Erba 68 e Lapras, tutti con l'allenatore blisy perché vengono dai suoi video; e sei cromatici dai post Reddit, Lugia, Groudon, Deoxys, Eevee, Mew e il Giratina di Platino, con l'allenatore del progetto. La specifica e la storia di ciascuno stanno nel file tracciato `pokedex-home-completo/rng-comunita.json`, la produzione in `tools/pkhex-produci-elenco --comunita`. Un cromatico con IV fissati è possibile solo con l'ID segreto che lo rende tale, quindi i sei cromatici con l'allenatore del progetto portano un ID segreto diverso da 58164, come il Kyogre: è una seconda eccezione ad ADR-099, che l'agente ha scelto per non rinunciare alla cromaticità della fonte e che il proprietario può rovesciare, perché la rigenerazione è deterministica e richiede pochi secondi. L'Eevee e il Mew, Timidi con sei IV perfetti, escono con l'ID segreto 13181 come il Kyogre di blisy: i loro PID differiscono da quello del Kyogre solo nel bit alto di ciascuna metà, e lo XOR che decide la cromaticità resta uguale. Restano fuori i Pokémon di Colosseum e XD, il Jirachi di Channel e del disco bonus, il Celebi di Ageto, il Rayquaza di Pokémon Box e gli esemplari di quarta e settima generazione da incontri selvatici o SOS, che chiedono metodi di generazione diversi; e il Deoxys e il Jirachi ottenuti con l'esecuzione di codice, da valutare contro `hardware-and-perimeter.md`.

Gli eventi di Serebii. Il confronto con l'Eventdex (809 pagine, 1797 eventi, 1591 fino alla settima generazione) ha trovato 464 eventi che le copie non hanno, 119 con allenatore e ID noti. Per quei 119 `tools/pkhex-produci-elenco --serebii` chiede alla libreria se conosce una carta della stessa specie con lo stesso ID: ne conosce 73, tutti prodotti e conformi e scritti nella copia nuova `oras-giro-5-serebii` (HOME8), fra cui i doni giapponesi «Gotta Catch 'Em All» del 2005 e 2006, Charizard e Pikachu cromatici di Mega Tokyo, i sei WCS 2014 coreani e Mew, Celebi e Jirachi del PokéPark. Gli altri 46 e i 345 senza ID numerico non hanno una carta trovata nella libreria con questo confronto: esistono nella storia delle distribuzioni, e per ciascuno va detto se il verificatore li contesterebbe o se il confronto per ID li ha mancati.

Il Giratina di Sinjoh. In HeartGold e SoulSilver arriva in forma Origine con la Grigiosfera; la libreria non copia gli strumenti tenuti passando alla sesta generazione, e il Giratina giudicato in Rubino Omega senza Grigiosfera è contestato in forma Origine. `tools/pkhex-scrivi-salvataggio` lo porta ora in forma Alterata con Pressione; il Giratina è nella copia `oras-giro-4-fin7`, box 31 posto 15, conforme. L'Ash-Greninja risulta coperto da HOME5, carta 2046, ora che l'asse degli scambi accetta lo stesso allenatore con lo stesso ID.

Gli obiettivi oltre HOME, dichiarati dal proprietario il 2026-11-04. Diventare l'allenatore più completo del web; un sito e una comunità; e per ogni Pokémon generato una parte di tesi sull'ingegneria delle telecomunicazioni che c'è dietro, cioè il generatore casuale, la cifratura del formato, il trasferimento e la sua verifica. Sono registrati in `pending.md` come lavori successivi alla chiusura di Bank.

Copie dopo questo giro, tutte conformi e rilette senza differenze: `oras-giro-4-fin7` (915), `oras-giro-5-serebii` (73), `ultraluna-giro-2-fin2` (607), `luna-giappone-2-fin2` (19). In HOME ci sono i giri 1 e 2, 1685 esemplari.

## ADR-116: tutti gli eventi della libreria, le pre-evoluzioni doppie, i livelli del Flauto Bianco, la comunità RNG fino alla settima generazione

Data: 2026-11-05. Stato: accettata, sulle richieste del proprietario dello stesso giorno.

Decisioni del proprietario. I sei cromatici della comunità RNG con il suo nome tengono un ID segreto diverso da 58164, come il Kyogre (conferma di ADR-115). Per ogni voce che si chiude evolvendo su Switch un Pokémon nato prima di Bank si porta un esemplare in più della pre-evoluzione, così che uno resti com'è e l'altro si evolva. Prima della chiusura di Bank devono esserci tutti gli eventi mai esistiti, e i Pokémon specifici della comunità RNG che dopo Bank non si potranno più trasferire, cioè tutti quelli nati fino alla settima generazione. La posizione esatta di ogni esemplare nei box di HOME, che sull'app per Switch appaiono in un ordine diverso da quello delle copie, si affronta alla fine, con il PDF della collezione completa.

Tutti gli eventi. La misura nuova, `tools/pkhex-produci-elenco --carte`, confronta ogni carta e ogni dono che la libreria conosce fino alla settima generazione (2801 voci, 1606 gruppi per carta e specie) con l'incontro che la libreria riconosce in ciascun esemplare conforme delle copie. Prima di questo giro i gruppi scoperti erano 299. Ne sono stati prodotti 187 e scritti 181 in `oras-giro-5-carte-mn`. I 35 doni del Pokémon Center di New York erano scoperti davvero; i 146 di quinta e sesta generazione e i 2 PCJP la libreria li attribuisce, una volta prodotti, a una carta già coperta con dati identici, come le quattro carte dell'uovo dell'anno del Drago: restano nella copia perché sono distribuzioni distinte, ma la copertura degli eventi riconoscibili era già completa. Restano fuori 117 doni dell'epoca del Game Boy, che esistono solo su cartuccia e che il Trasportatore non può ricevere, come i 121 della decisione finale, e l'uovo di Skitty del PokéPark, che lo schiudimento automatico rende contestato.

Il Flauto Bianco. In Rubino Omega e Zaffiro Alpha il Flauto Bianco abbassa fino a 4 il livello dei selvatici (`EncounterSlot6AO.GetDownleveledMin`), e da lì vengono 9 delle 14 voci di livello minimo: Silcoon e Cascoon 2, Lombre e Ludicolo 12, Masquerain 21, Loudred 16, Medicham 34, Darmanitan e Cofagrigus 32. Il generatore scartava quegli incontri e ora li costruisce. Il Raticate 17 di Ultrasole e Ultraluna è di Alola; il Nuzleaf e lo Shiftry di livello 7 vengono dai Rolling Fields di Spada, e il foglio li ha trascritti come Rubino Omega: sono voci per Switch. Electivire 15 e Magmortar 14 di DPPt restano aperte, perché nessun Electabuzz o Magmar di quarta generazione arriva a quei livelli nella libreria.

Le pre-evoluzioni doppie. Quattordici esemplari dedicati, nella copia `ultraluna-giro-2-fin5`: Primeape di Curtis e Bisharp di Punky dagli scambi, Scyther e Primeape di Giallo, Stantler, Ursaring, Girafarig e due Dunsparce di Cristallo, Mime Jr. di Platino, Bisharp di Bianco 2, Golbat di livello 10 di Platino, Magnemite di livello 5 e Ursaring di livello 25 di Cristallo. Meltan e Melmetal nascono solo da GO e non hanno una pre-evoluzione dell'epoca di Bank.

La comunità RNG fino alla settima generazione. Dieci esemplari in più con `--comunita` sulla via dei criteri: Celebi di Ageto, Eevee cromatico di XD, Mewtwo di Y con Attacco a 1, Uxie con Velocità a 0, Zapdos cromatico della Console Virtuale, Phantump e Taillow cromatici da uovo, Salandit, Cobalion e Thundurus cromatici. Restano da costruire i Pokémon ombra di Colosseum (Suicune, Raikou, Entei, Hitmontop, Skarmory, Miltank, Croconaw), perché il loro generatore non è il Metodo 1 e la libreria non rispetta gli IV chiesti; il Jirachi di Channel e il WISHMKR cromatici; il Metang cromatico della Zona Safari.

Il Mew in Cura Ball. Non esiste una via legittima nota: i Pokémon della prima e della seconda generazione arrivano dal Trasportatore sempre in Poké Ball, in terza generazione la Cura Ball non esiste, in quarta l'unico Mew è un dono in Pregio Ball, e GO, Let's Go e Diamante Lucente danno Poké, Mega, Ultra o Premier Ball. Le fonti consegnate dal proprietario non lo contraddicono. La conclusione poggia sul codice di PKHeX; Bulbapedia ha risposto 403.

Le mosse dei compagni di Let's Go le impara solo il Pikachu o l'Eevee compagno, che non può andare in HOME; Doppio Pugno d'Acciaio lo impara Melmetal salendo di livello in Let's Go o in Spada e Scudo, e Melmetal viene da GO: nessuna delle due chiede qualcosa da preparare prima di Bank.

## ADR-117: il lotto del Game Boy per le cartucce, gli eventi senza carta, il Mew del Ranch, i semi gemelli in tesi, il lavoro dopo Bank

Data: 2026-11-05. Stato: accettata, sulle richieste del proprietario dello stesso giorno.

Le 146 carte di quinta e sesta generazione di ADR-116 sono distribuzioni che la libreria conserva come carte distinte ma con dati identici a carte già coperte: lo stesso uovo del Drago di quinta generazione distribuito con quattro numeri di carta, le carte di compleanno giapponesi del Pokémon Center ripetute per ogni evoluzione di Eevee, le varianti per lingua o per periodo dello stesso dono. Dato un esemplare, il verificatore non sa dire da quale delle carte gemelle venga, e lo attribuisce alla prima; restano nella copia, una per carta, perché storicamente sono consegne diverse.

I doni del Game Boy. I 117 doni dell'epoca delle cartucce (10 di prima generazione, i doni di Stadium; 107 di seconda, le uova e i doni dei Pokémon Center giapponesi, di Stadium 2 e del sistema mobile) non arrivano in HOME, perché il Trasportatore legge solo la Console Virtuale. Il proprietario ha deciso di iniettarli nelle cartucce di Rosso e di Argento dopo la sostituzione della pila, o in un'altra cartuccia che cambierà. Sono prodotti e giudicati conformi nell'epoca delle cartucce (`ParseSettings.AllowEraCartGB`, `tools/pkhex-produci-elenco --carte --epoca-cartucce`) nel lotto locale `_notes/lotti/lotto-gb-epoca-cartucce/`, 10 file `.pk1` e 107 `.pk2`, con rapporto.

Il limite del verificatore. 46 eventi dell'Eventdex con allenatore e ID noti non hanno una carta della stessa specie con lo stesso ID nella libreria, l'elenco è in `_notes/lavoro/serebii-senza-carta-2026-11-05.txt`: i Toys 'R' Us di Rosso Fuoco e Verde Foglia del 2004, i Magikarp, il Jirachi, lo Starly e il Bidoof del Daisuki Club giapponese, Pikachu, Mew e Phione del Ranch americano e giapponese, i Jirachi del Tanabata di Tohoku del 2016 e del 2018, il Tapu Fini dei campionati giapponesi del 2019, alcuni doni coreani, il Latios tedesco del decimo anniversario e pochi altri. Una parte può essere un difetto del confronto, perché i doni del Ranch la libreria li tiene come incontri fissi e non come carte: va verificata voce per voce prima di dichiararla impossibile.

Il Mew in Pregio Ball del Ranch. Il Mew che il Ranch regala con 999 Pokémon importati è nella copia del giro 3, HOME3, box 26 posto 5: allenatore GIULIA, ID 01000, Pregio Ball, italiano, conforme. La voce del Mew in Cura Ball viene dalla scheda «Unique Ball Matching» del foglio «Bank Closing all possible things checklist V0.5», che la segna come «Type Match», cioè come abbinamento estetico fra sfera e Pokémon e non come incontro documentato, e la attribuisce a Rosso Fuoco e Verde Foglia giapponesi, dove la Cura Ball non esiste. Resta impossibile.

I semi gemelli. La coincidenza dell'ID segreto 13181 fra il Kyogre di blisy e l'Eevee e il Mew perfetti è dimostrata in `docs/40-appendice-matematica.md`, sezione 8.14, e nella tesi locale, appendice A8.16: due stati del generatore che differiscono nel bit 31 restano diversi solo in quel bit per sempre, perché il moltiplicatore è dispari; il bit 31 è il bit 15 della parola letta, che i valori individuali non usano e che nel PID compare in entrambe le metà, dove si annulla nel calcolo della cromaticità; la natura invece si sposta di 5, 9, 16 o 20 modulo 25.

Il lavoro dopo Bank, registrato in `pending.md` in una sezione a sé: consolidare tutto ciò che appartiene alle prime tre generazioni nelle cartucce di Smeraldo e di Rubino, e se serve nei box della cartuccia di Zaffiro; iniettare il lotto del Game Boy nelle cartucce di Rosso e di Argento; e su Switch le 19 voci, le evoluzioni delle 14 pre-evoluzioni dedicate, Melmetal con Doppio Pugno d'Acciaio, la conferma che il compagno di Let's Go non va in HOME, la sfida della Scuro Ball, e la posizione di ogni esemplare nei box di HOME.

La ricerca del seme, nello strumento nuovo `tools/pkhex-rng-gc` (un subagent, rapporto in `_notes/lotti/lotto-rng-comunita-3/`): prodotti 8 su 10, tutti conformi. Suicune cromatico Modesto, Raikou ed Entei cromatici Timidi, tutti 31/10/30/31/31/31; Hitmontop, Skarmory e Miltank 31/31/31/0/31/31; Croconaw cromatico Deciso 31/31/31/10/31/31; tutti ombra di Colosseum con l'allenatore blisy, l'ID 42317 e, per i cromatici, l'ID segreto che li rende tali, accettato da `MethodCXD`; e il Metang cromatico Deciso 29/30/31/9/24/29 in Safari Ball della Zona Safari di HeartGold, dal Metodo K. Non esistono con la specifica: il Jirachi di Channel 31/19/30/31/30/31, che ha tre semi possibili e nessuno cromatico; il WISHMKR cromatico Allegro con PS, Attacco e Velocità a 31, perché dei 65536 semi del disco solo 9 danno un cromatico e quello Allegro ha IV 11/8/6/14/5/20.

I doni del Ranch nelle altre lingue. Il Ranch regala Mew, Phione e Pikachu con un allenatore che cambia con la lingua: nelle copie c'era il Mew italiano di GIULIA. Sono prodotti e scritti anche quelli americani di Hayley e giapponesi, sei esemplari, e il Gastrodon Est dallo Shellos del Ranch (`EncounterTrade4RanchGift`), che chiude la voce del Gastrodon di Hayley.

Copie dopo il giro: HOME6 `oras-giro-4-fin9` (929), HOME7 `ultraluna-giro-2-fin6` (642), HOME8 `oras-giro-5-carte-mn2` (256); pedigree 5253 impronte su 5253 nei PDF, 1543 righe con storia; elenco 1792 voci, 1788 coperte; sfide 47 su 47.

## ADR-118: la consegna del 2026-11-06 sui 46 eventi senza carta, le varianti, le fonti da leggere per intero, le copie per HOME prima di tutto

Data: 2026-11-06. Stato: accettata, sulla consegna scritta del proprietario e sui suoi messaggi dello stesso giorno.

Il proprietario ha compilato a mano, evento per evento, i 46 eventi di Serebii che il 2026-11-05 risultavano senza carta (ADR-117), con le fonti di ciascuno, e ha chiesto che il file venisse assorbito per intero e poi cancellato. È assorbito in `pokedex-home-completo/CONSEGNA-2026-11-06-EVENTI.md`, con la copia integrale nel livello privato e le fonti in `SOURCES.md`. Le schede del file sono in gran parte sintesi automatiche di un motore di ricerca, che si contraddicono in undici punti: valgono come traccia, e ogni campo si riscontra sulla pagina che cita.

Il confronto del 2026-11-05 per specie e ID era il punto debole. Rifatto per specie e allenatore sui pedigree, dice che 20 delle 46 righe sono già nelle copie (dieci con un ID diverso da quello di Serebii, tre Jirachi con l'ID della prima scheda), 22 mancano con certezza e 4 dipendono da un ID da confermare. Le sei controparti del WCS 2014 coreano, i Latios e Latias del decimo anniversario tedeschi e italiani e le due varianti del Tanabata del 2016 ci sono.

Le decisioni. Le varianti che differiscono per allenatore o per ID si tengono tutte quando i posti bastano, comprese le due del Jirachi del Daisuki Club, 07077 e 07078. L'obiettivo sono gli esemplari originali distribuiti e tutti i Pokémon mai esistiti, non sostituti potenziati: un Jirachi WISHMKR iperallenato o con una menta non sostituisce una distribuzione. Le fonti consegnate si leggono tutte, e Pokémon Historian, l'archivio dei file di Project Pokémon, l'elenco degli eventi di PocketMonsters.net e le liste di Bulbapedia per generazione e per regione si esplorano per intero, con la logica del verificatore: ogni pagina che porti a un Pokémon come dato di gioco in una cartuccia. Le varianti cromatiche di tutti gli eventi si controllano dopo la chiusura di Bank. Lo spazio di HOME si sorveglia a ogni giro. La priorità del lavoro dell'agente è che il proprietario abbia tutte le copie per HOME disponibili, nell'ordine dei giri, mentre fa a mano i giri prima di Bank; la roadmap del fuoco corrente si allinea senza «da fare» rimasti; ogni riga del pedigree deve avere la storia.

## ADR-119: tutti i lotti per HOME prima di Bank, chiusi in un giro: statici, eventi senza carta, varianti, storia di ogni esemplare

Data: 2026-11-07. Stato: accettata, sulla richiesta del proprietario del 2026-11-06 di fare tutto in un giro solo e di avere tutte le copie per HOME prima della chiusura di Bank.

Gli statici di ADR-106, decisi il 2026-11-03 e mai prodotti, erano la parte mancante: i «più di 7000» del proprietario erano la stima di `tools/elenco-produzione.py`, che contava 2371 modelli della libreria sopra le copie. La modalità nuova `--statici` di `tools/pkhex-produci-elenco` li raggruppa fra versioni sorelle (1460 gruppi), toglie quelli che un esemplare conforme delle copie ha come incontro riconosciuto (534) e produce il resto con l'allenatore del progetto: 814 conformi; i 112 non prodotti sono tutti doni dell'epoca Game Boy, che vanno sulle cartucce (ADR-117). Di quegli 814, 21 sono di Let's Go e vanno in HOME da Switch, uno è il Pichu dalle orecchie a punta, che non si trasferisce, 4 sono premi del Blu giapponese, rifatti in giapponese per la copia a profilo giapponese.

Gli eventi senza carta si riproducono come incontri normali quando lo erano: i 12 di JEREMY del 2004 sugli esemplari documentati da Bulbapedia (natura, luogo e livello d'incontro, mosse, ID e, per dieci, i valori individuali), evoluti come li riceveva chi li prendeva (Machamp e Gengar); 29 esemplari dello staff del Daisuki Club e del GTS di quarta generazione con allenatore e ID delle fonti. Non si riproduce ciò che la fonte non documenta abbastanza: ID mancante o parziale, o un'evoluzione che il verificatore non accetta (il Milotic di ナナ). Le varianti per lingua si tengono tutte: 104 doni del Ranch in cinque lingue. Si correggono i refusi di Serebii con il dato della carta: Latios 06227, Tanabata 2016 08076, Tanabata 2018 180801, Pachirisu 05165, Garchomp 07226. Il Jirachi di Channel del video di blisy è prodotto dal suo seme, ed è non cromatico, perché nessun seme cromatico dà quei valori.

Tre difetti dei generatori sono corretti nello stesso giro. Il nome dell'allenatore «PKHeX» della cache della libreria entrava negli uovi di terza generazione schiusi dalla conversione (Skitty di HOME8). La modalità a criteri accettava una specie diversa da quella chiesta: ora evolve la pre-evoluzione nella specie chiesta e lascia decidere al verificatore. Il raggruppamento delle carte fondeva le varianti di New York per livello e mosse.

Ogni riga del pedigree ha una storia: dalla fonte dell'evento quando c'è, legando anche per specie e allenatore se l'ID di Serebii differisce, e altrimenti composta dai dati dell'esemplare, con la libreria come fonte. Gli allenatori delle cartucce vere restano segnaposto anche nella storia. Il controllo generale delle varianti cromatiche resta dopo Bank, per la sola fase Switch; il Magikarp di Hiroshima, che è per HOME, è prodotto cromatico perché la carta 95 ha la cromaticità casuale.

## ADR-120: il marchio Game Boy prima di Bank, la geolocalizzazione dei trasferiti dalla Console Virtuale, il giro 4

Data: 2026-11-09. Stato: accettata, sulla richiesta del proprietario dello stesso giorno di controllare se serva avere Pokémon con il marchio Game Boy prima della chiusura di Bank, e di fare subito il giro 4.

Il marchio Game Boy si ottiene soltanto portando in settima generazione con Poké Transporter un esemplare della Console Virtuale di prima o seconda generazione, e da lì in HOME attraverso Bank: chiusa Bank, nessun esemplare nuovo con quel marchio entra più in HOME. La lista di r/PokemonHome `1vwg1gd`, letta per intero con i 9 commenti e con le cinque immagini della galleria dagli screenshot del proprietario, elenca le specie della Console Virtuale con evoluzioni nate dopo, quelle da far evolvere fra prima e seconda generazione e le dodici che prendono il Gigamax con la Zuppa Max di Spada e Scudo. Il confronto con il giudizio dopo ADR-119 trova presenti con il marchio quasi tutte le specie e le loro evoluzioni, in HOME7 e in HOME10, e cinque assenze: Raichu, Exeggutor e Marowak di Alola, che nascono soltanto evolvendo nei giochi di Alola e quindi solo prima di Bank (la libreria lo scrive in `Legality/Evolutions/EvolutionGroup/EvolutionGroupHOME.cs`, righe 81-87: queste forme non si raggiungono in nessun gioco dall'ottava generazione in poi), e Meowth e Butterfree, che servono al Gigamax. Si aggiunge un Dunsparce con la costante di cifratura multipla di 100, che su Scarlatto e Violetto diventa il Dudunsparce a tre segmenti: i due Dunsparce di HOME7 danno quello a due. Il lotto `lotto-marchio-game-boy` ha 6 conformi su 6 e va nella copia nuova di HOME10, `ultraluna-giro-3-statici-gb`, 261 conformi. Le evoluzioni che si fanno su Switch (Annihilape, Weezing di Galar, Kleavor, Typhlosion di Hisui, Ursaluna, Wyrdeer, Farigiraf, i due Dudunsparce, i dodici Gigamax) restano alla fase Switch, perché il marchio resta all'esemplare dopo l'evoluzione.

Gli esemplari della Console Virtuale che il lotto porta già nel formato della settima generazione, perché evoluti in una forma di Alola o in una specie nata dopo, avevano la geolocalizzazione californiana dell'allenatore di riserva della libreria, mentre Transporter scrive quella della console su cui gira. Erano conformi anche così, ma non erano ciò che la catena reale produce. `tools/pkhex-scrivi-salvataggio` ora dà loro la regione del salvataggio con `--regione-dal-salvataggio` come già faceva per i file di Game Boy, e con `--sostituisci --solo-stesso-formato` riscrive nello stesso posto soltanto i file già in formato del salvataggio: rifare la conversione di un `.pk1` o `.pk2` darebbe PID, costante e valori individuali nuovi, cioè un altro esemplare, come ha mostrato una prima corsa senza l'opzione (101 posti cambiati invece di 28, scartata). HOME7 diventa `ultraluna-giro-2-fin7`, con 28 posti cambiati soltanto nei byte della geolocalizzazione e nel checksum, 642 conformi su 642.

Il dump di Luma3DS del giro 3 è letto: interruzione per accesso ai dati in scrittura (DFSR 0x80F, errore di permesso) all'indirizzo 0x0810DF00, nel processo `mint`, titolo 000400300000D602, che nell'elenco dei titoli di 3dbrew è l'applet eShop europeo usato dalle applicazioni per accedere al negozio. È un difetto dell'applet di sistema, non dei dati delle copie: la rilettura era identica e il passaggio riuscito dopo il riavvio. Se si ripete, si spegne e si riparte.

Il proprietario non ha Scarlatto né Violetto: il Goodra con il Marchio del Più Forte si cerca dalla comunità nella fase Switch, dopo Bank. Ha riscattato in Leggende Z-A, che possiede con la DLC, il Vivillon Motivo Poké Ball e tutti i doni segreti disponibili, quindi non sono più in sospeso. L'evento di Pokémon GO dal 9 al 15 novembre 2026 (Meltan e Gimmighoul cromatici, Gimmighoul forma Ambulante al grado 79 del GO Pass) e il Meltan cromatico di HOME per il Pokédex di Kanto sono della fase Switch; il Sacchetto di monete si ottiene collegando GO a Scarlatto o Violetto, che il proprietario non ha.

## ADR-121: i 117 di FINALE in HOME senza la mossa d'evento, e completi nelle cartucce dopo Bank

Data: 2026-11-09. Stato: accettata, sulla decisione del proprietario dello stesso giorno.

Il gruppo FINALE contava 121 doni di evento dell'epoca Game Boy, ricostruiti dai dati delle distribuzioni, che la libreria non giudica conformi nel contesto della Console Virtuale, l'unica via verso Bank. La comunità aveva risposto il 2026-10-06 che passa ciò che non ha mosse speciali, e con una mossa speciale solo cancellandola. Lo strumento nuovo `tools/pkhex-mosse-evento` li divide: 117 hanno una sola mossa d'evento (uno ne ha due) e senza quella sono conformi, confermato da `tools/pkhex-giudica`; 103 sono doni del Pokémon Center di New York con allenatore PCNYa, che conservano allenatore e ID dell'evento, e 14 sono uova d'evento schiuse dall'allenatore del progetto, il cui unico segno dell'evento era la mossa. Restano fuori quattro: due Farfetch'd di Stadium 2, contestati anche senza la mossa per livello e ora d'incontro, e il Mew YOSHIRA e il Celebi PCNYa, che non hanno mosse speciali ma non possono esistere in un gioco della Console Virtuale, dove gli unici Mew e Celebi sono quelli dei suoi eventi.

Il proprietario sceglie di portare in HOME i 117 senza la mossa d'evento, nella copia del giro 10, che diventa `ultraluna-giro-3-statici-gb-finale117` con 378 conformi (i 261 di prima invariati, i 117 dal box 9 posto 22 al box 13 posto 18, lotto `lotto-finale-117`). I due Farfetch'd sono tolti anche se la libreria li accetta dopo la conversione, perché nella forma di partenza non sono validi. Le versioni complete, con la mossa d'evento, si iniettano nelle cartucce di prima e seconda generazione con la pila tampone, nel lavoro di ripristino dopo la chiusura di Bank, in parallelo alla fase Switch. La storia di ciascuno dei 117 nel pedigree dice quale mossa è stata tolta e dove andrà la versione completa.

## ADR-122: i 4 di FINALE che non vanno in HOME, nelle cartucce; due di loro bonificabili

Data: 2026-11-09. Stato: accettata per la prima parte, sulla risposta del proprietario dello stesso giorno; la seconda parte aspetta la sua conferma.

Dei 121 di FINALE, ADR-121 lascia fuori da HOME quattro esemplari. Il proprietario decide che vanno anch'essi nelle cartucce di prima e seconda generazione dopo la chiusura di Bank, completi, insieme ai 117. Alla sua domanda se si possano bonificare per HOME, la prova con la libreria in contesto di Console Virtuale dà due esiti. I due Farfetch'd di Stadium 2 diventano conformi togliendo, oltre alla mossa d'evento Staffetta, i due byte dei dati d'incontro di Cristallo (livello, ora e luogo, `CaughtData` 0x057F portato a 0): la libreria li legge allora come nati da un uovo in un gioco senza quei dati, e conservano allenatore e ID di Stadium (`_notes/lotti/lotto-finale-bonifica-prova/`). Il Mew YOSHIRA e il Celebi PCNYa restano contestati anche così, perché nei giochi della Console Virtuale gli unici Mew e Celebi sono quelli dei loro eventi: renderli conformi vorrebbe dire cambiarne allenatore e ID, cioè farne altri esemplari. Se il proprietario conferma, i due Farfetch'd bonificati entrano nella copia del giro 10, che passa a 380.

## ADR-123: i due Farfetch'd bonificati in HOME con il giro 10, e le copie superate fuori dal progetto

Data: 2026-11-09. Stato: accettata, sulla risposta del proprietario dello stesso giorno («ti dico di sì a tutto»), che chiude la seconda parte di ADR-122.

I due Farfetch'd di Stadium 2 bonificati, senza Staffetta e senza i dati d'incontro di Cristallo, entrano in HOME con il giro 10. La copia diventa `ultraluna-giro-3-statici-gb-finale119`, 380 conformi: le 378 della `-finale117` con impronte invariate, più i due nel box 13, posti 19 e 20, allenatori Stadium ID 2000 e Stadio ID 2001, lotto `_notes/lotti/lotto-finale-farfetchd-bonificati/` con le storie in `storie.json`. Le versioni complete restano per le cartucce dopo Bank, come vuole ADR-122. Il Mew YOSHIRA e il Celebi PCNYa vanno solo nelle cartucce.

Con lo stesso sì il proprietario chiude la pulizia delle copie superate, che lo script del 2026-11-04 doveva fare e che non era mai stato lanciato. Le 25 cartelle di copie superate (52 file) sono copiate in `J:/backup-sd-3ds/copie-superate-20261109/`, con lo SHA-256 di ogni file uguale all'originale, e poi tolte da `_notes/salvataggi/prove/per-home/`, che passa da 24 a 7,3 MB e tiene solo le 12 copie dei gruppi in uso. Lo script è cancellato. Si sceglie lo spostamento e non la cancellazione perché le copie non si rifanno identiche byte per byte, e la riserva costa poco.

## ADR-124: la copia HOME5, costruita su un salvataggio di terzi, si inietta in Ultraluna

Data: 2026-11-10. Stato: accettata, sull'autorizzazione esplicita del proprietario dello stesso giorno («ti autorizzo io, andiamo avanti»).

Contesto. La regola `hardware-and-perimeter.md` esclude l'importazione sulla console di salvataggi scaricati da internet, salvo una decisione esplicita registrata come ADR. La copia del giro 8, HOME5 `ultraluna-giro-1-scambi-fin2`, parte da `_notes/salvataggi/terzi/main-ultraluna`, il salvataggio di Ultraluna di console europea trovato in rete che il proprietario ha fornito il 2026-09-30 (445440 byte, come la copia): è già il salvataggio di terzi modificato, con i 613 esemplari nei box. Il gioco del proprietario è all'inizio e non ha ancora un salvataggio, quindi Checkpoint non lo elenca e non ha dove ripristinare la copia.

Decisione. Si inietta HOME5 così com'è; non si scarica né si modifica un altro salvataggio, perché non risolverebbe niente: qualunque salvataggio si voglia ripristinare, Checkpoint chiede che il gioco ne abbia già uno. Il proprietario avvia una partita nuova di Ultraluna e la gioca fino al primo momento in cui il menu offre Salva, salva una volta, e da lì segue il giro 8 dal punto 1 (punto 0 nel runbook). La partita nuova non ha valore da conservare, ma la riserva `20261109-prima8` si fa comunque, perché è quella che crea la cartella di Checkpoint. Il rischio che la regola nomina, cioè l'uso del salvataggio di terzi con Bank e online, è una scelta del proprietario, e l'assistenza su Bank resta esclusa.

## ADR-125: GIAPPONE2 in un giro solo, il Kommo-o dalla comunità, gli esemplari da GO con il loro pedigree

Data: 2026-11-13. Stato: accettata, sulle risposte del proprietario dello stesso giorno.

Giro 11. Il passo 4 della roadmap, scritto il 2026-09-29, chiedeva di provare la copia di Luna con regione giapponese prima con un solo esemplare. Il proprietario chiede di passare i 23 insieme, ed è la scelta che costa meno: undici giri hanno mostrato che un esemplare che la banca non prende resta nei box della partita, al suo posto, e si riconosce dal giudizio della copia. GIAPPONE2 `luna-giappone-3` va quindi in un giro solo, il giro 11 di `RUNBOOK-PASSO-2.md`. La partita normale di Luna del proprietario non può portarli: è di una console europea, e un dono giapponese della Console Virtuale si trasferisce solo da una console giapponese, regola che la libreria applica agli esemplari in lingua giapponese; per questo la copia porta la regione giapponese.

Kommo-o con il Marchio dell'Imbattibilità del raid di Scarlatto e Violetto, dal 2026-11-13 al 2026-11-19: il proprietario non ha Scarlatto né Violetto, quindi entra nelle pendenze della fase Switch, da prendere dalla comunità, come il Goodra della stessa serie.

Esemplari da Pokémon GO. Il 2026-11-13 il proprietario ha mandato un Cyndaquil da GO a HOME e ha ricevuto il dono di HOME per il primo collegamento, un Melmetal capace di Gigamax; HOME è passato da 6198 a 6200. Poi ha catturato Meltan con la Scatola Misteriosa finché aveva sfere. Ogni esemplare che arriva da GO ha il suo pedigree, in `pokedex-home-completo/ESEMPLARI-DA-GO.md`, scritto dalle foto delle schede di HOME perché non esiste una copia da cui generarlo; i Meltan che non servono alla collezione si liberano in GO, che li converte in caramelle, prima di portarli a HOME.

## ADR-126: le date di incontro dei doni da carta dentro la finestra dell'evento, con due giri di sostituzione

Data: 2026-11-16. Stato: accettata, sulle risposte del proprietario dello stesso giorno.

Contesto. Il proprietario ha visto nel calendario delle catture di HOME un Pumpkaboo dell'evento di Halloween 2014 datato 2003-10-19. La data di incontro di un dono da carta la sceglie PKHeX dalla carta (`WC6.cs` riga 388, `WC7.cs` riga 463): le carte complete del server prendono il giorno di produzione, quelle estratte dai giocatori la data di chi le ha ricevute, e quattro di queste hanno l'orologio sbagliato. Il giudizio della libreria non confronta la data con l'uscita del gioco né con la finestra della distribuzione. Le liste di distribuzione di Bulbapedia salvate il 2026-11-07 dicono che in quinta e sesta generazione la data è quella di ricezione della carta, in settima quella del ritiro dal fattorino. In HOME la terza e la quarta generazione mostrano per forza la data di Poké Transfer, dal 2010-09-18.

Decisione. Ogni dono da carta di quinta, sesta e settima generazione deve avere una data dentro la finestra dell'evento, con un giorno diverso per ciascun esemplare; per un dono in forma d'uovo vale la data dell'uovo. Una data uguale alla data di ricezione reale di una copia della stessa distribuzione, estratta da un giocatore, è autentica e resta. Si rigenera tutto ciò che è rigenerabile cambiando solo la data, e il gioco d'origine soltanto per i quattro esemplari che portano una carta di X e Y finita prima dell'uscita di Rubino Omega. I sostituti entrano in HOME con il minor numero di giri, prima che i vecchi si liberino. Il Magearna Colore Originale va dopo la chiusura di Bank, perché è un dono di HOME; il Jirachi cromatico di terza generazione entra nel giro di Rubino Omega se la libreria lo ammette, e con lui la cartuccia di Verde Foglia, che dopo i giri è la sola cosa che resta da portare in HOME.

Esito misurato. `tools/piano-ridata.py` e `tools/pkhex-ridata` su 2284 doni da carta: 996 riscritti, tutti conformi e con la stessa carta riconosciuta, 1282 già dentro la finestra o con una data autentica, 6 Pikachu di Ash senza finestra e con una data possibile, lasciati. Copie RIDATA1 `oras-ridata-1` (Rubino Omega, 429) e RIDATA2 `ultraluna-ridata-1` (Ultraluna, 567), giudicate 996 conformi su 996; i 36 che vengono da HOME4, cioè da Luna, nella copia di Ultraluna prendono l'allenatore di Ultraluna come detentore. Elenco da liberare in `pokedex-home-completo/DA-LIBERARE-IN-HOME.md`.

Conseguenze. Due giri, prima Ultraluna e poi Rubino Omega con Verde Foglia e il Jirachi; HOME sale a 7219 e poi torna a 6223 dopo la liberazione, più Verde Foglia. I pedigree dei 996 vecchi passano allo stato «da liberare in HOME» e quelli nuovi stanno nei gruppi RIDATA1 e RIDATA2.

## ADR-127: lo stampabile da collezione segue sempre lo stato del progetto

Data: 2026-11-16. Stato: accettata, su richiesta del proprietario dello stesso giorno.

Contesto. Il proprietario stampa la collezione e vuole un documento solo, sul modello di `gba-save-extraction-smeraldo/MAPPA-BOX-COLLEZIONE.pdf`: copertina in stile Sugimori, legenda, per ogni box una pagina di schede illustrate e una di dettaglio, e per ogni esemplare tutto ciò che lo descrive, compreso l'evento raccontato in italiano e il posto in cui sta. I pedigree per gruppo non bastano, perché il titolo della carta resta spesso in un'altra lingua e la descrizione è sparsa fra più file.

Decisione. Lo stampabile da collezione è un documento generato dai dati del progetto, mai scritto a mano, e si rigenera nello stesso giro di lavoro in cui cambia lo stato della collezione: un giro passato a HOME, una sostituzione, una liberazione, un esemplare nuovo. Quando lo strumento che lo genera esiste, il suo controllo di allineamento entra in `tools/controlli-progetto.txt`, così che `chiudi` si fermi se lo stampabile non segue lo stato. Gli elenchi operativi da stampare e buttare, come quello delle liberazioni, si producono invece solo a richiesta e non si tengono.

Conseguenze. Fino a quando lo strumento non esiste, la regola sta fra le voci da ricordare sempre di `pending.md`. Il posto di ogni esemplare in HOME si scrive come etichetta «Bank N»: misurata il 2026-11-16, l'etichetta è il box N della copia da cui l'esemplare è passato, e i conteggi di dieci etichette su undici coincidono esattamente con quelli dei giri.

## ADR-128: i Pokémon di terza e quarta generazione portano in HOME un giorno di Poké Transfer fra il 2011-03-04 e il 2013-12-31

Data: 2026-11-17. Stato: accettata, decisa dal proprietario lo stesso giorno; attuazione nei giri successivi.

Contesto. Il proprietario voleva date vere del 2003-2005 per i Pokémon delle vecchie generazioni. La terza generazione non salva una data di incontro e la riceve al Pal Park; Poké Transfer sostituisce quella della quarta con il giorno del trasferimento, che poi resta invariata fino a HOME (`SOURCES.md`, riga di Poké Transfer, e ADR-126). Una data del 2003-2005 in HOME non è quindi possibile. Misurato il 2026-11-17 sui pedigree: i 1964 esemplari in HOME con gioco d'origine di terza o quarta generazione portano tutti una data del 2026, il giorno in cui la libreria li ha convertiti. Nel clone di PKHeX `bfe89c7`, `PK4.ConvertToPK5` (`PKHeX.Core/PKM/PK4.cs` riga 326) chiama `EncounterDate.GetDateNDS()` senza assegnarne il risultato: la conversione verso la quinta generazione conserva quindi la data della quarta invece di sostituirla come fa il gioco, e per la terza generazione la data è quella scritta da `PK3.ConvertToPK4` al passaggio per il Pal Park.

Decisione. Gli esemplari di terza e quarta generazione prodotti da qui in avanti, cioè le squadre delle cartucce, Verde Foglia, Diamante e gli esclusivi di versione, ricevono come data di incontro un giorno di Poké Transfer, come se il proprietario li avesse trasferiti allora. Il giorno sta fra il 2011-03-04, uscita europea di Bianco e Nero (Bulbanews, conferma dell'uscita europea), e il 2013-12-31; il proprietario aveva indicato il 2010-2013, ma il 2010 è anteriore all'uscita europea e una cartuccia italiana non poteva usare Poké Transfer prima. Il giorno si sceglie in modo deterministico dall'impronta dell'esemplare, come in ADR-126, così che gli esemplari non si ammucchino sullo stesso giorno. Vale anche per gli esemplari veri di quarta generazione catturati sulla cartuccia di Diamante, la cui data originale Poké Transfer avrebbe comunque sostituito.

Conseguenze. Lo strumento di scrittura delle copie, o un passo prima di esso, imposta la data dopo la conversione e rigiudica l'esemplare. Resta DA DECIDERE dal proprietario se ridatare anche i 1964 esemplari già in HOME: richiederebbe un altro ciclo di sostituzione e liberazione delle stesse dimensioni.

## ADR-129: le estrazioni di Verde Foglia e Diamante si fanno con gli strumenti già provati, senza aggiornamenti

Data: 2026-11-17. Stato: accettata, con il proprietario lo stesso giorno.

Contesto. Il proprietario deve estrarre i salvataggi originali di Verde Foglia, con il GBxCart RW e FlashGBX, e di Diamante del 2007, con Checkpoint sul 3DS, e teme di danneggiare la cartuccia di Verde Foglia. Ha chiesto se installare FlashGBX 5.2.1, uscita il 2026-11-01, e all'avvio della 5.1 ha rifiutato l'aggiornamento proposto. Il lettore riporta il firmware R42+L14.

Decisione. Le due estrazioni sono di sola lettura e seguono passo per passo `pokedex-home-completo/RUNBOOK-ESTRAZIONI.md`, con due letture confrontate sui byte e la copia su un secondo disco. Si usano FlashGBX 5.1 e il firmware L14 già sul lettore, che hanno letto e scritto Smeraldo e Rubino con riletture identiche; ogni proposta di aggiornamento del programma o del firmware si rifiuta fino a estrazione verificata. La 5.2.1 porta il firmware L16 e cambia la temporizzazione di lettura delle cartucce Game Boy Advance e la scrittura dei salvataggi flash, e la 5.2 era stata ritirata dopo un giorno (note di rilascio, API di GitHub). Diamante si legge con Checkpoint, che salva il salvataggio di una cartuccia DS (Project Pokémon e ConsoleMods, `SOURCES.md`): il GBxCart non legge cartucce DS. In nessuna delle due si usano «Write Save Data», «Write ROM», le voci di ripristino e cancellazione di FlashGBX o «Restore» di Checkpoint, e il lettore non va mai in modalità Game Boy con una cartuccia Game Boy Advance inserita.

Conseguenze. Un aggiornamento di FlashGBX si valuta di nuovo soltanto prima di una scrittura su cartuccia, provandolo su una cartuccia sacrificabile. Gli esemplari estratti vanno nel giro di Verde Foglia con le squadre delle cartucce, con la data di ADR-128.

## ADR-130: dalla cartuccia di Diamante entrano in HOME tutti gli esemplari che PKHeX giudica conformi

Data: 2026-11-17. Stato: accettata, decisa dal proprietario lo stesso giorno.

Contesto. Il salvataggio di Diamante estratto con Checkpoint ha 476 esemplari fra deposito e squadra. Da ragazzo il proprietario usava dei codici per incontrare Pokémon cromatici nell'erba, e quegli esemplari non vanno in HOME. Al giudizio della libreria 288 sono conformi e 188 no; dei 195 cromatici, 176 sono fra i non conformi (incontro, tipo d'incontro e correlazione del PID che non tornano) e 19 fra i conformi. Fra i conformi ci sono anche esemplari delle cartucce di terza generazione del proprietario, portati in Diamante con il Parco Amici all'epoca: 31 hanno lo stesso PID, lo stesso allenatore e lo stesso ID di esemplari della cartuccia di Smeraldo già in HOME con il lotto di quella cartuccia, e 2 coincidono con scambi in gioco già prodotti, che hanno PID fisso.

Decisione. Il criterio è il giudizio di PKHeX: entrano tutti i 288 conformi, cromatici compresi, e restano fuori i non conformi, che comprendono quelli dei codici. Entrano anche i 33 che hanno la stessa identità di esemplari già in HOME («tutti i legali sono buoni»). Gli esemplari con macchine nascoste entrano come nei giri 2, 5 e 6 (`--includi-mn`). La data di incontro è quella di Poké Transfer di ADR-128.

Conseguenze. Il lotto è `_notes/lotti/lotto-diamante/` (deposito e squadra), con l'elenco dei 33 in `identita-gia-in-home.json`, e va nel giro 14 di Rubino Omega insieme alle squadre di Smeraldo e Rubino. Due Floatzel restano fuori perché dopo la conversione la loro prima mossa è vuota. Non risulta una fonte che dica come HOME tratti due esemplari con la stessa identità.

## ADR-131: dal lotto di Diamante restano fuori i cloni dell'epoca e i Floatzel, e i pedigree portano la data vera del lotto

Data: 2026-11-17. Stato: accettata, decisa dal proprietario lo stesso giorno; corregge ADR-130 sui gemelli.

Contesto. Dopo ADR-130 la copia del giro 14 aveva 296 esemplari. Confrontando l'identità completa (PID, EC, ID, SID, allenatore e IV) con tutte le copie: 41 esemplari erano gemelli di esemplari della cartuccia di Smeraldo già in HOME (gruppo HOME6), e poiché il Parco Amici sposta l'esemplare e non lo lascia sulla cartuccia, sono cloni fatti all'epoca; dieci cromatici di Smeraldo di dieci specie diverse avevano lo stesso PID, `007EB2C1`, e tutti gli IV a zero, che in gioco non può nascere perché ogni incontro genera un PID nuovo. I due Floatzel esclusi dalla conversione conoscono solo quattro macchine nascoste. Il proprietario vede in HOME la data di Poké Transfer, e vuole che pedigree e stampa riportino anche la data vera.

Decisione. Restano fuori i 41 cloni e i dieci del PID `007EB2C1`, conservati in `_notes/lotti/lotto-diamante/cloni-esclusi/` con il motivo di ciascuno in `cloni-esclusi.json`. Restano dentro Ninjask e Shedinja, che nascono con lo stesso PID per regola del gioco, e i due scambi in gioco a PID fisso, Tangrowth e Chatot. I due Floatzel restano fuori: per il proprietario erano «HM slave» e non servono, anche se la soluzione delle mosse del Ricordamosse andava bene. Ogni pedigree, di ogni copia, ha il campo «data nel lotto»: la data del file del lotto prima della conversione, letta da `tools/pkhex-elenco-copie` solo se il file esiste ancora e ha lo stesso PID, che per i Pokémon veri è il giorno della cattura o del Parco Amici.

Conseguenze. La copia del giro 14 ha 245 esemplari. Le copie già in HOME non cambiano: il campo nuovo è solo nei documenti.

## ADR-132: tolto il limite di assistenza su Pokémon Bank e Pokémon Transporter

Data: 2026-11-17. Stato: accettata, decisa dal proprietario lo stesso giorno; supera il limite operativo di `rules/hardware-and-perimeter.md` e delle schede che lo ripetevano.

Contesto. Dal 2026-08-25 l'assistenza tecnica non copriva installazione e uso di Bank e Transporter su questa console, per una circostanza personale registrata solo nel livello privato. Il 2026-11-17 la banca ha dato errore più volte nel passaggio del giro 14 (DIAMANTE1, 245 esemplari) e il giro è l'unico filone fermo per una causa che l'agente non poteva guardare, con la chiusura della banca il 2027-02-26.

Decisione. Il proprietario toglie il limite: l'agente diagnostica gli errori di Bank e Transporter e assiste nel loro uso, con le regole di `rules/hardware-and-perimeter.md` (sola lettura prima di scrivere, riserve, rilettura) e senza toccare i salvataggi di terzi senza un ADR.

Conseguenze. La regola è riscritta; le schede `design-and-security.md`, `sub-3ds-modding.md`, `sub-distributions-events.md` e il README di `3ds-related/` portano un rimando a questo ADR; i runbook dei giri restano validi, ma il passo della banca non è più escluso dall'assistenza. La nota privata resta per la storia.

## ADR-133: sottoprogetto switch-modding, e i lotti della fase Switch si sommano alla collezione

Data: 2026-11-17. Stato: accettata, decisa dal proprietario lo stesso giorno.

Contesto. Con la banca ferma nel pomeriggio del 2026-11-17 il proprietario ha chiesto che cosa potesse avanzare in parallelo, e una Switch modificabile per portare avanti i lotti della fase Switch. Lo studio su fonti lette dice che senza saldare si modificano solo le Switch del primo modello con numero di serie anteriore alla correzione.

Decisione. Si apre il sottoprogetto `switch-modding/`, con la scheda `context/sub-switch-modding.md`, che è l'undicesimo track. Gli esemplari prodotti per i giochi della Switch si aggiungono alla collezione come esemplari in più: non sostituiscono quelli già in HOME e i loro conteggi si sommano ai totali.

Conseguenze. Le schede trasversali coprono la cartella nuova; la memoria interna della console resta pulita per HOME e il lavoro modificato vive sull'emuMMC; le regole di `rules/hardware-and-perimeter.md` valgono anche qui. Primo passo: modello e numero di serie della Switch che il proprietario ha già.

## ADR-134: Smeraldo si chiude come lo Smeraldo più completo che un giocatore italiano potesse avere

Data: 2026-11-18. Stato: accettata, decisa dal proprietario lo stesso giorno; scrittura sulla cartuccia da fare.

Contesto. Il 2026-11-18 Smeraldo è tornato nel lettore come cartuccia di riferimento per il guasto di Verde Foglia, e il proprietario ha chiesto di chiudere per sempre le scritture rimaste in sospeso da settembre, con la documentazione e la stampa aggiornate. Misurate sull'estrazione dello stesso giorno (808 ore e 5 minuti, 14 salvataggi dopo il 2026-09-23, zaino, deposito PC e 420 esemplari identici alla rilettura del giro12): il Pokédex registra già 386 specie viste e catturate, con le tre copie dei visti uguali, quindi ADR-089 non chiede niente su Smeraldo; la Roccia di Re è ancora doppia; i box 10 e 11 hanno gli sfondi predefiniti invece di Plain, perché la scrittura del 2026-09-23 non ha portato gli sfondi di ADR-075; delle 120 decorazioni del gioco la cartuccia ne ha 116. Il deposito PC non ha più gli oggetti da battaglia del quarto giro: il sesto giro li ha sostituiti con le rarità.

Decisione. Il criterio è lo Smeraldo più completo che un giocatore italiano potesse avere giocando, con gli eventi distribuiti in Italia. Ne seguono tre punti. La Grotta Mutevole resta com'è, con il solo Zubat: l'evento che cambiava la specie non è mai stato distribuito in nessun paese, quindi nessun giocatore italiano ha mai potuto avere altro; la voce del Succodibacca si chiude per la stessa ragione. Le decorazioni si completano con le quattro mancanti, tutte ottenibili in uno Smeraldo italiano: Sedia Vetro dal Laboratorio del Vetro, Sedia Mattoni e Sedia Roccia dal negozio di Forestopoli, Cuscino Bacio dal Parco Lotta (fonti: `src/data/decoration/header.h` e gli script delle mappe di pokeemerald, e la lista di Bulbapedia «List of decorations in Generation III» letta il 2026-11-18). Con la stessa scrittura si toglie la Roccia di Re della tasca Oggetti (decisione del 2026-09-21) e i box 10 e 11 prendono lo sfondo Plain (ADR-075).

Conseguenze. Il file è prodotto da `gba-save-extraction-smeraldo/tools/emerald_ultimo_giro.py`, cambia soltanto le sezioni 1, 3 e 13 dello slot attivo, e la libreria di PKHeX trova identici tutti i 420 posti dei box. La bambola Seedot e le tre bambole dei Regi sono già sulla cartuccia dalla partita del proprietario, anche se in uno Smeraldo italiano non si ottengono (la Seedot è di Rubino, quelle dei Regi vengono da una carta e-Reader giapponese): restano, perché il criterio completa e non toglie ciò che la partita ha. L'orologio interno resta fuori, perché dipende dalla pila tampone e non dal salvataggio. Dopo la scrittura e la rilettura si rigenerano la mappa dei box e la sua stampa, che riportano gli sfondi.

Modifica dello stesso giorno, del proprietario. La Grotta Mutevole non resta com'è: le sue otto specie si vogliono possedere su Smeraldo, ma non devono mai arrivare in HOME, perché nessun giocatore ha mai potuto trasferire esemplari di quella grotta dalla terza generazione e il loro arrivo in HOME sarebbe un segnale verso il servizio, con un rischio che da qui non si misura. Ne segue un vincolo permanente: ogni strumento o giro che porta esemplari da Smeraldo verso HOME esclude quelli incontrati nella Grotta Mutevole, e il pedigree li segna come esclusi. Seconda modifica, dello stesso giorno: la grotta resta con il solo Zubat, perché tiene una specie alla volta, e le otto specie entrano nei box di Smeraldo come incontri della grotta, uno per specie, generati come li produrrebbe il gioco con la tabella e gli strumenti tenuti della grotta (`src/data/wild_encounters.json` e `sAlteringCaveWildMonHeldItems` di `src/pokemon.c`). Gli otto posti si liberano spostando otto esemplari sulla cartuccia di Rubino, così che non escano dalla collezione; l'elenco lo propone l'agente e lo approva il proprietario. Finché i due punti non sono chiusi, il file dell'ultimo giro non si scrive, così che la cartuccia si scriva una volta sola.

Terza modifica, dello stesso giorno, dopo una misura. PKHeX contesta tutti e otto gli incontri della grotta («Unable to match an encounter from origin game», e per il Succodibacca di Shuckle e Aipom «Held item is unreleased»), mentre il Wynaut prodotto con lo stesso metodo è conforme: la libreria non ha le tabelle della grotta attiva, coerente con un evento mai distribuito. Il proprietario ha deciso che gli otto vanno sulla cartuccia di Rubino, che ha 44 posti liberi, nella scrittura del Rubino già in sospeso: nessun esemplare esce da Smeraldo, lo spostamento degli otto del box 13 non serve più, e Smeraldo resta tutta conforme. Su Rubino gli otto restano contestati da PKHeX e mai in HOME, e la mappa li segnerà così. Il file dell'ultimo giro di Smeraldo si scrive com'era stato prodotto e verificato.

## ADR-135: sul Rubino il Pokédex registra come catturato ciò che è nei box, e il Biglietto Eone rende giocabile il suo evento

Data: 2026-11-20. Stato: accettata, richiesta esplicita del proprietario con il Rubino in mano.

Il problema. La partita del Rubino è all'inizio dell'avventura, 6 ore e 24 minuti, nessuna medaglia, ma il deposito porta 377 esemplari, 376 del complemento di ADR-080 e un Seedot catturato giocando. Un Pokédex che ne registra 6 mentre i box ne tengono 286 specie è uno stato che il gioco non può produrre, perché ogni esemplare ricevuto per scambio si registra come visto e catturato. Il proprietario vuole inoltre poter giocare sul Rubino gli eventi come su Smeraldo (ADR-063, ADR-065, ADR-066).

La decisione. Il Pokédex si allinea come vuole ADR-089, con `tools/pkhex-allinea-gen3`: ogni specie presente fra squadra e box è registrata come vista nelle tre copie che il Rubino confronta e come catturata, comprese le specie fuori da Hoenn, che il proprietario vedrà con la sfera quando sbloccherà il nazionale giocando; il nazionale non si sblocca (ADR-103). Sul Rubino l'unico evento a biglietto è il Biglietto Eone: si scrivono l'oggetto 275 nella tasca Oggetti Chiave e `FLAG_SYS_HAS_EON_TICKET` (0x853), cioè esattamente le due cose che fa il gioco quando riceve il biglietto con il mescolamento dei record (`ReceiveGiftItem`, `src/record_mixing.c` di pret/pokeruby). Il traghetto per l'Isola Remota parte solo dopo la Lega (`FLAG_SYS_GAME_CLEAR`, `data/maps/LilycoveCity_Harbor/scripts.inc`), quindi l'evento si gioca quando la partita ci arriva, e Latias lo genera il gioco. `FLAG_ENCOUNTERED_LATIAS_OR_LATIOS` è spento sulla cartuccia e non si tocca; `FLAG_HIDE_LATIOS_OR_LATIAS_STATIONARY` è acceso dalla nuova partita come in ogni Rubino e non si tocca, perché `addobject` (`show_sprite`) non lo consulta.

Il perimetro. Nella stessa scrittura entrano il SID 58164 di ADR-099 e gli otto della Grotta Mutevole di ADR-134 nel box 13, posti 17-24, che sono liberi; nessun risultato che si ottiene solo giocando (medaglie, Lega, nazionale, decorazioni dei negozi) si scrive. Il biglietto e il suo contrassegno sono contenuto prodotto e si dichiarano come tali, come per Smeraldo. La strada verso HOME, `tools/pkhex-scrivi-salvataggio`, porta da oggi la guardia che esclude gli incontri della Grotta Mutevole (Smeraldo, luogo 210) prima di ogni conversione.

## ADR-136: i 10ANNI veri di Verde Foglia sostituiscono uno per uno solo i 10ANNI generati italiani identici, e il totale non cambia

Data: 2026-11-23. Stato: accettata, risposta del proprietario alla decisione aperta del 2026-11-18 (voce «AL 2026-11-18, Verde Foglia» di `pending.md`).

Il problema. La partita di Verde Foglia del proprietario contiene esemplari 10ANNI ricevuti di persona alla distribuzione Top 10 del decimo anniversario, al Pokémon Day del parco di Mirabilandia, vicino a Ravenna, dal 23 al 25 giugno 2006 (allenatore 10ANNI, ID 06227, lingua italiana). In HOME ci sono già 30 righe 10ANNI generate nel pedigree `pokedex-home-completo/pedigree/HOME1.md`, dieci specie in più lingue. Bisognava decidere se e come i veri prendano il posto dei generati.

La decisione. Un 10ANNI vero di Verde Foglia sostituisce in HOME soltanto il 10ANNI generato identico, cioè della stessa specie e della stessa distribuzione italiana di Mirabilandia del 2006, uno per uno: entra il vero, si libera il generato corrispondente. I 10ANNI generati in altre lingue restano. Il totale degli esemplari in HOME non cambia per effetto di questa sostituzione. Quali e quanti siano i veri si legge con PKHeX dopo l'estrazione, che oggi non è ancora riuscita: la decisione vale da quel momento, e l'elenco delle coppie vero-generato si produce con l'elenco da liberare (`tools/elenco-da-liberare.py`).

## ADR-137: gli handoff dei track 3DS, Smeraldo e scambio GBA-Switch vanno in archivio dopo il travaso nelle schede

Data: 2026-11-23. Stato: accettata. Attua il riordino approvato dal proprietario il 2026-11-20, voce «gli handoff da leggere, integrare nelle schede ciò che è ancora vero e archiviare», e il «fai, immediatamente» del 2026-11-23. Supera ADR-003 nella parte che teneva gli handoff nelle cartelle dei sottoprogetti come runbook di procedure irreversibili.

Il fatto. Un subagente ha confrontato riga per riga i cinque file con le schede e con il resto del repository. Il 3DS ha tre file e 40 affermazioni: 17 già altrove, 14 da travasare, 2 superate, 7 dubbie. Smeraldo ne ha 27: 12, 3, 11 e 1. Lo scambio LDN ne ha 36: 19, 6, 6 e 5. La parte ancora operativa è stata travasata: il perché di MSET9, le procedure di dump DS e 3DS, il seed e l'errore della SD in `sub-3ds-modding.md` e in `dev-testing.md`, la toolchain in `STACK.md`, la scelta del lettore in `sub-smeraldo-save-fix.md`, la procedura del proof of concept e i rimedi dopo un crash in `sub-gba-switch-trading.md`. Lo stesso confronto ha chiuso la discrepanza sulle date di Rosso Fuoco e Verde Foglia: febbraio 2026 è l'arrivo su Switch, ottobre 2026 il collegamento con HOME.

La decisione. I cinque file sono spostati identici, con lo SHA-256 verificato prima e dopo, in `archivio/handoff/<cartella del sottoprogetto>/`. Le cartelle `handoff/` dei sottoprogetti non esistono più. I rimandi vivi sono aggiornati: i tre README, le due schede, `MAPPA-DOCUMENTI.md`, `CLAUDE.md` e `tools/check-thesis-coverage.py`. I rimandi nei registri append-only (`decisions.md`, `progress.md`) e nell'archivio restano come erano, perché descrivono lo stato di quel giorno. Le voci dubbie restano domande al proprietario, in `sub-3ds-modding.md`: se qualche cartuccia DS è stata dumpata e se il trasferimento dalla SD al PC è completo.

## ADR-138: lo stampabile da collezione è il catalogo vivente di tutto HOME, si stampa per aggiunte, e la copertina non si fora

Data: 2026-11-23. Stato: accettata, precisazione del proprietario di ADR-127.

La decisione. Lo stampabile da collezione di ADR-127 è il documento di tutto ciò che sta in HOME, come catalogo vivente, prodotto dai lotti. `gba-save-extraction-smeraldo/MAPPA-BOX-COLLEZIONE.pdf` ne è soltanto un sottoinsieme, i box delle cartucce di terza generazione. Il documento si aggiorna per aggiunta: le pagine nuove si accodano a quelle già stampate, così che il quaderno non vada ristampato. La copertina, cioè la pagina 1, si incolla sopra il quaderno, quindi non si fora e non ha margine di rilegatura; i fori a quattro con passo di 80 mm valgono dalla pagina 2 in poi. Attuato il 2026-11-23 in `gba-save-extraction-smeraldo/tools/emerald_mappa_box.py`. Lo strumento del documento completo non esiste ancora: è la voce della riga 61 dell'archivio del registro.

## ADR-139: il catalogo vivente di HOME è in inglese e in ordine cronologico, e supera la stampa per aggiunte di ADR-138

Data: 2026-11-23. Stato: accettata, richiesta del proprietario.

La decisione. Il catalogo, `_notes/stampa/collezione/HOME-COLLECTION.pdf` di `tools/stampa-collezione.py --collezione`, è in inglese, perché è internazionale e condivisibile. Ogni esemplare sta nel giorno in cui il suo evento è stato distribuito o in cui è stato catturato davvero. La data viene da Serebii, con lo stesso allenatore, in `pokedex-home-completo/data/date-eventi.json`; altrimenti dalla carta della quarta generazione e oltre, o dalla prima data storica della sua storia, mai dal giorno del Poké Transfer né dalla data di produzione del 2026. Gli esemplari prodotti dal progetto senza un evento, cioè uova e catture, stanno in un'appendice in ordine di Pokédex. Chiude il documento una sezione per chi è in HOME senza venire dai lotti: i due arrivati da GO e i 34 che HOME conteneva prima del giro 1, mai letti dal progetto. Un lotto nuovo può quindi inserire pagine in mezzo, e la stampa per aggiunte di ADR-138 non vale più: il documento si stampa intero quando lo stato è fermo. Restano valide le altre parti di ADR-138, cioè il catalogo di tutto HOME e la copertina senza fori.

Il metodo, che regge da solo il costo. I racconti delle 1113 carte e le traduzioni delle 1066 storie libere sono scritti da agenti economici, ma non entrano senza un controllo deterministico di `tools/racconti-eventi.py`. Un racconto deve avere ogni nome proprio, mese, anno e numero nei dati della sua carta, altrimenti diventa la frase composta dai campi (421 su 1113). Una traduzione deve portare gli stessi numeri dell'originale. Una riga di Serebii vale solo con lo stesso allenatore.

## ADR-140: gli esemplari di Verde Foglia identici a uno già in HOME non si rimandano, si segnano

Data: 2026-11-24. Stato: accettata, risposta del proprietario dopo l'estrazione di Verde Foglia.

Il problema. L'estrazione del 2026-11-24 contiene 387 Pokémon, e 23 di quelli nei box hanno lo stesso PID di un esemplare già nelle copie per HOME (giudizio `_notes/lavoro/giudizi-copie/dopo-20261120-date-vc.json`). Rimandarli metterebbe in HOME due copie dello stesso Pokémon.

La decisione. Un esemplare di Verde Foglia identico a uno già in HOME non entra nel lotto: si registra soltanto. Identico vuol dire uguale in PID, ID, SID, allenatore, IV, natura, sesso, cromatico, gioco d'origine e sfera; luogo e livello d'incontro non contano, perché li riscrive Poké Transfer. Sono 21, elencati in `_notes/lavoro/verde-foglia/gia-in-home-20261124.json`: 16 coincidono con esemplari di `lotto-smeraldo-cartuccia` e 3 di `lotto-diamante`, cioè sono gli stessi Pokémon passati in HOME dalle altre cartucce, compresi i quattro 10ANNI di Mirabilandia (Entei, Suicune, Lugia, Ho-Oh), che quindi sono già in HOME come veri; 2 sono scambi interni di Rosso Fuoco e Verde Foglia a dati fissi (Nidoking di TURNER, Lickitung di HADEN), uguali a quelli generati in `lotto-scambi-gen3`. Non sono identici, e quindi entrano, il Mr. Mime di REYLEY (in HOME c'è quello di Rosso Fuoco, questo è di Verde Foglia), il Noctowl di ALEX (in HOME lo stesso PID è un Wailord con altri IV) e il Farfetch'd di ELYSSA in squadra (in HOME quello di Rosso Fuoco).

Conseguenze. ADR-136 resta valida ma cambia oggetto: i quattro 10ANNI veri sono già in HOME da HOME6, quindi nessun 10ANNI di Verde Foglia entra; resta da decidere se liberare i 10ANNI generati italiani identici di HOME1. Lo stesso vale per i due scambi interni generati. Il lotto di Verde Foglia esclude anche i 7 contestati da PKHeX, che sono di Smeraldo (allenatore ALEX 45761) e mostrano segni di dati alterati (Mew dell'Isola Remota non giapponese, Meganium da uovo in Master Ball, starter di Johto e Celebi e Jirachi senza un incontro possibile, uno Zigzagoon con una mossa fuori dalla tabella).
## ADR-141: il Training Ribbon si produce sullo Sceptile di Zaffiro, e da Smeraldo entrano solo le catture speciali

Data: 2026-11-25. Stato: accettata, risposte del proprietario all'estrazione di Zaffiro.

Il problema. Dei 63 fiocchi che dopo la chiusura di Bank non si ottengono più giocando, il Training Ribbon di sesta generazione è il solo che nessun esemplare in HOME porta (misura del 2026-11-24). Le due vie erano giocarlo con il Super Allenamento in Rubino Omega oppure produrlo. In parallelo restavano tre esemplari della cartuccia di Smeraldo mai andati in HOME, il Lotad e il Seedot del box 13 posti 26-27 e il Wynaut del box 13 posto 28, oltre al Seedot del box 1 posto 17 e al Wurmple del box 5 posto 15 già proposti.

La decisione. Il proprietario sceglie la produzione, nel giro di Zaffiro. Il fiocco va sullo Sceptile della squadra di Zaffiro, il suo starter, perché in Rubino Omega e Zaffiro Alpha il fiocco si dà al primo della squadra e uno starter allenato è la storia più naturale: `tools/pkhex-fiocco-allenamento` scrive tutte le medaglie dei regimi normali e segreti, i due indicatori del Super Allenamento segreto, punti base a 510 (6 PS, 252 Attacco Speciale, 252 Velocità) e il fiocco, e accetta l'esemplare solo se LegalityAnalysis lo giudica conforme; la regola del verificatore è `RibbonRules.IsRibbonValidSuperTraining`. Dei tre del box 13 il proprietario vuole solo quelli speciali: entra il Wynaut, preso sul Percorso 130, cioè sull'Isola Miraggio, che compare di rado; restano fuori il Lotad del Percorso 114 e il Seedot del Percorso 120, catture comuni. Entrano anche il Seedot del box 1 posto 17, che viene da uno sciame del Percorso 117, e il Wurmple del box 5 posto 15.

Conseguenze. Il giro 16 porta 67 esemplari in HOME, fra cui il primo con il Training Ribbon; il fiocco mancante si chiude quando il giro 16 è in HOME. Il Tropius di Zaffiro, che conosce solo Forza, Spaccaroccia, Taglio e Volo, è escluso dalla conversione come i Floatzel di ADR-131 e resta sulla cartuccia. Se il proprietario preferisce il fiocco su un altro esemplare, basta rilanciare lo strumento sulla copia senza fiocco, `oras-zaffiro-1/main-senza-fiocco`, prima del punto 4 del giro.

## ADR-142: il controllo prima di Bank, il giro 17 di chiusura, gli eventi di Scarlatto e Violetto dalla comunità e lo stampabile che si chiude

Data: 2026-11-25. Stato: accettata, sulle richieste del proprietario dello stesso giorno.

Contesto. Con il giro 16 in HOME (7892, foto del proprietario) tutte le cartucce fisiche sono passate da Bank. Il proprietario ha chiesto un controllo completo di tutto ciò che va ancora chiuso come lotto prima della chiusura di Bank, il 2027-02-26, ha mandato le schermate della scheda Pokémon delle sfide dell'app di HOME «da confrontare per farle tutte», e ha detto che gli eventi di Scarlatto e Violetto, che non ha, si recuperano scambiando con la comunità dopo la chiusura di Bank. Ha chiesto anche di chiudere lo stampabile della collezione e di aggiungere in coda, come pagine stampabili, ciò che verrà dalla fase Switch.

La misura. `tools/controllo-prima-di-bank.py` rifà tutte le misure sullo stesso giudizio, `dopo-20261125-zaffiro.json`, contando i soli esemplari passati a HOME (`tools/in_home.py`, 7856 in 16 gruppi), e scrive `pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK.md`. Complete: caselle di specie e forma 936 su 936, sfide di Bank 47 su 47, fiocchi persi con Bank 63 su 63, coppie di sfera perse 82 su 82; eventi della libreria fino alla settima generazione tutti in HOME salvo i 148 doni dell'epoca Game Boy (ADR-117), con 155 gruppi in HOME sotto una carta gemella e lo Skitty del PokéPark attribuito a una voce gemella; Eventdex di Serebii, 1591 eventi dell'epoca di Bank, tutti in HOME, 33 con una differenza di trascrizione verificata. Due mancanze vere. Le varianti d'allenatore dei doni di terza generazione dei Pokémon Center giapponesi e di New York: la libreria conosce 424 combinazioni di dono e nome valido e le copie ne avevano 112, perché la libreria genera questi doni con un nome solo; ADR-118 le vuole tutte, e ne mancano 310. Le sfide dell'app che si chiudono con Pokémon dei giochi del 3DS: i contatori delle sfere coincidono con gli esemplari delle copie in HOME nella stessa sfera, quindi l'app conta anche i Pokémon arrivati da Bank; per il livello d'oro servono 352 esemplari in 18 sfere, 40 con una condizione di gara al massimo e 23 Ditto, in tutto 415.

La decisione. Prima della chiusura di Bank passa un giro 17 con le 310 varianti e i 415 esemplari delle sfide, per la regola che ciò che esiste nei giochi fino al 3DS passa da Bank e la Switch serve solo per ciò che lì non esiste. Le sfide della sola Switch (43 righe delle schermate) restano alla fase Switch. Gli eventi di Scarlatto e Violetto si recuperano scambiando con la comunità dopo la chiusura di Bank, a cominciare dal Dragapult con il marchio dell'Imbattibile del raid chiuso il 2026-11-26, che il proprietario non può prendere. Lo stampabile della collezione si chiude quando il giro 17 è in HOME; da lì ciò che arriva dalla fase Switch si aggiunge in coda come pagine stampabili.

Conseguenze. `tools/in_home.py` diventa il solo punto che dice quali gruppi ed esemplari sono in HOME, letto da `STATO_GRUPPO` di `stampa-collezione.py`; `copertura-lotti.py`, `sfide-bank.py` e `fiocchi-e-sfere-prima-di-bank.py`, che contavano i soli gruppi «HOME» su un giudizio del 2026-11-04, ora lo usano. `pkhex-produci-elenco --varianti-gen3` misura e, con `--produci`, produce le varianti. Resta del proprietario, e va presa prima del giro 17, la decisione di ADR-128 sui 1964 esemplari di terza e quarta generazione già in HOME con la data del 2026: se sì, entrano nella stessa produzione, ma HOME non li contiene tutti insieme ai vecchi (6896 dopo la liberazione dei 996, più 725, più 1964, fa 9585 su 9000), quindi andrebbero portati e liberati a scaglioni.

## ADR-143: il giro 17 si fa con sovrapposizioni misurate, la ridatazione dei 1964 si rimanda, i doni di HOME e la segnalazione a Serebii

Data: 2026-11-26. Stato: accettata, sulle risposte del proprietario dello stesso giorno.

Contesto. Il proprietario ha risposto alle domande di ADR-142: la ridatazione dei 1964 esemplari di terza e quarta generazione già in HOME si fa «alla fine, se avanza tempo, prima tutto il resto, perché comunque sono legit», anche perché deve ancora liberare i 996; la sfida della lucentezza massima è ancora aperta; vuole allinearsi a tutti gli eventi e i doni di HOME, dopo tre schermate delle notizie dell'app (campagna di Pokémon Champions con GO dall'8 al 18 dicembre 2026, Chikorita, Tepig e Totodile Alfa al primo deposito da Leggende Z-A); vuole segnalare a Serebii le 33 differenze di trascrizione dell'Eventdex trovate da ADR-142; e chiede di andare avanti con i lotti.

La decisione sul giro 17. Le sfide si contano per esemplare e non per sfida: un Pokémon in una Rapid Ball che è un Ditto conta per due sfide, uno con le cinque condizioni e la lucentezza a 255 conta per sei. Lo strumento nuovo `tools/pkhex-sfide-app` mette quindi i 23 Ditto e i 10 esemplari di gara dentro le sfere che hanno ancora un bisogno, e il giro scende da 735 mancanze (725 di ADR-142 più le 10 della lucentezza) a 662 Pokémon: 310 varianti d'allenatore e 352 per le sfide. Le origini le sceglie la libreria: la lucentezza si accumula solo con i Pokémelle di terza generazione e i Poffin di quarta (`ContestStatInfo.GetContestStatRestriction`), quindi i dieci di gara sono catture di Smeraldo; la Gara Ball non è una sfera selvatica di settima generazione (`BallUseLegality.cs`), quindi i suoi 28 sono catture della Gara Pigliamosche di HeartGold, con una data di cattura fra il 2010-03-26 e il 2011-03-03 perché il Poké Transfer di ADR-128 venga dopo; il resto sono catture di Ultraluna, e di Ultrasole per le sue esclusive, una specie diversa finché ce ne sono (270 specie). Tutto entra in una sola copia di Ultraluna, sulla copia del giro 12 svuotata. I quattro Salamence di New York che conoscono una mossa MN entrano con `--includi-mn`, come nei giri 2, 5 e 6. Il contatore della lucentezza non è nelle schermate e si prende a zero, il caso peggiore.

La decisione sulla ridatazione. Resta da fare prima della chiusura di Bank, ma dopo il giro 17 e dopo la liberazione dei 996; `CONTROLLO-PRIMA-DI-BANK.md` la dichiara rimandata e non più aperta.

I doni di HOME. Non passano da Bank e non scadono con Bank: si ricevono nell'app. `pokedex-home-completo/DONI-HOME.md` li elenca dalla pagina di Serebii, con la fase di ciascuno; il controllo di apertura già sorveglia quella pagina. La lista di Bulbapedia non si è potuta leggere (403) e resta da confrontare.

La segnalazione a Serebii. Si manda solo ciò che una carta vera dimostra: 25 errori di nome o ID, più il Darkrai da ricontrollare, con la carta della libreria accanto a ogni riga; le altre sette differenze restano fuori. La manda il proprietario dalla sua posta, perché è sua la voce del lettore di lunga data e perché l'agente non pubblica a terzi.

Conseguenze. `controllo-prima-di-bank.py` conta gli esemplari del lotto delle sfide quando c'è, invece delle mancanze; `sfide-home-app-20261125.json` porta la riga della lucentezza e il conto dei Ditto nelle copie. Il giro 17 è il passo che chiude Bank; dopo restano la liberazione dei 996, la ridatazione se avanza tempo e la fase Switch.

## ADR-144: i tre Pokémon di ウッツ si rifanno nel giro 17, la segnalazione a Serebii è di 26 voci, le Alfa di Z-A dopo Bank

Data: 2026-11-26. Stato: accettata, sulla risposta del proprietario dello stesso giorno.

Contesto. Alla bozza per Serebii di ADR-143, che lasciava fuori sette differenze perché non dimostrabili, il proprietario ha chiesto che cosa avessimo messo in HOME per quelle sette, di ricontrollare il Darkrai e di cercare un contatto di Serebii in rete; e ha detto che le Alfa di Leggende Z-A si prendono quando Bank è finita.

Le sette, rifatte contro HOME e contro le carte. Il Tapu Fini del Japan Championships 2019 è in HOME con la carta giapponese, allenatore ポニ, ID 190419: la sonda di ADR-142 l'aveva mancato perché confrontava «Poni» in lettere latine, ed entra nella segnalazione. Gengar e Scizor di クリスマス sono, sulla carta di sesta generazione, Haunter e Scyther, e quelli sono in HOME. I Machoke e Haunter di JEREMY sono in HOME come li dà Bulbapedia, Verde Foglia con ID 13579, evoluti per scambio; Serebii dice Rosso Fuoco con ID 24680, e senza una carta nessuna delle due si dimostra sbagliata. Il Magikarp di ルイルイ porta ♥ come Pokémon Historian. Il Magikarp di ウッツ invece ha mostrato un difetto nostro: le fonti scrivono «ウッツ－» con il trattino largo U+FF0D, che la tabella dei caratteri di quarta generazione non contiene, e la libreria l'ha scritto «?» nei tre Pokémon di quello staff passati a HOME il 2026-11-07. Nella stessa tabella il posto del meno largo, fra «＋» e «×», è il carattere che la libreria rappresenta «ー» (`StringConverter4Util.cs` riga 172): è quello il trattino che le fonti hanno visto.

Il Darkrai. Serebii ha due voci per la distribuzione americana del 2008, con ID 05318 e 06281; l'archivio EventsGallery ha una sola carta nordamericana, «007 DP - Movie Darkrai (NA)», ed è 05318, in HOME. La voce con 06281 è una doppia con l'ID sbagliato, e va nella segnalazione come nota.

Decisione. Magikarp, Heracross e Cherubi di ウッツー si rifanno con `pkhex-produci-elenco --comunita` da `daisuki-club.json` corretto, con la data di cattura e, per i due nati da uova, la data dell'uovo uguali a quelle degli scambi GTS dello staff (2006-12-21, 2007-01-18, 2007-02-14), così che il Poké Transfer di ADR-128 venga dopo; entrano in fondo al giro 17, che passa a 665. I tre vecchi si liberano dopo, con i 996. La segnalazione a Serebii ha 26 voci e due note e va per prima nel thread del forum «Mistakes on Serebii.net v2», che è il canale fatto per gli errori del sito. Il primo deposito da Z-A, con le tre Alfa, si fa dopo Bank.

Conseguenze. Il controllo dei 7856 in HOME non trova altri allenatori prodotti con un «?»: c'è solo il Groudon vero della cartuccia di Diamante, «???????», che resta com'è. Ogni nome giapponese di quarta generazione che una fonte trascrive con un segno a larghezza piena si confronta con la tabella della libreria prima di produrre.

## ADR-145: le misure prima di Bank contano anche per allenatore e ID, l'elenco del foglio entra nel controllo, le sfide degli scambi si misurano

Data: 2026-11-26. Stato: accettata per le misure; il giro degli scambi attende una verifica dell'app.

Contesto. Con il giro 17 in HOME (8557, foto del proprietario) il proprietario ha chiesto quanto manchi davvero a completare tutti i lotti, dopo che il 2026-11-25 erano emerse 310 varianti di terza generazione che ogni misura precedente non vedeva, perché contava per carta e la libreria genera quei doni con un nome solo. Ha aggiunto che vanno fatte anche le sfide della scheda «Trades» dell'app: ciò che si può generare per scambiarlo si fa prima di Bank, il resto passa alla fase Switch.

La misura rifatta sul giudizio `dopo-20261126-giro17.json`. Tre difetti di misura trovati e corretti nello stesso giro. Primo: `pkhex-produci-elenco --carte` raggruppa le carte dalla quarta alla settima generazione per numero di carta, specie e forma, quindi una carta uscita con nomi o ID diversi per lingua era coperta da una sola versione; la modalità nuova `--varianti-carte` conta per allenatore e ID come vogliono ADR-045 e ADR-118: 1528 varianti su 1135 carte, tutte in HOME, e su una sola copia ne trova 1498 mancanti, quindi distingue. La frase del controllo che attribuiva ad ADR-045 la regola «un nome tradotto è un allenatore solo» era sbagliata ed è tolta. Secondo: `--varianti-gen3` confrontava le quattro mosse esatte del dono, e i Salamence di New York, che perdono Volo prima di Poké Transfer, risultavano mancanti pur essendo nel giro 17; ora le MN si ignorano su entrambi i lati, e le varianti sono 422 presenti su 424, con 2 doni gemelli indistinguibili. Terzo: `elenco-produzione.py`, le 1792 voci del foglio «Bank Closing», non era nel controllo e leggeva un elenco fisso di copie, tre delle quali sostituite: le saltava in silenzio e dava 232 voci da produrre invece di 4. Ora legge le copie in HOME del giudizio corrente, si ferma se un rapporto manca, e il controllo lo include: restano le 4 voci e le 50 mosse già spiegate da ADR-114 e ADR-116.

Le sfide dell'app. Nelle foto del 2026-11-26 tutte le sfide della scheda Pokémon raggiungibili dal 3DS sono d'oro. La scheda «Trades» non era mai stata misurata: 51 sfide di coppia e 6 contatori (`pokedex-home-completo/data/sfide-home-scambi-20261126.json`); 20 coppie hanno entrambe le metà nei giochi del 3DS, 24 una sola, 7 sono della sola Switch. Come si completa una «Trade X and Y!» non lo dicono né Bulbapedia né Serebii.

Decisione. Il controllo prima di Bank conta per allenatore e ID e comprende l'elenco del foglio; il suo verdetto si calcola dai numeri e dichiara ciò che resta fuori dalle misure. Per le sfide degli scambi, d'accordo con il proprietario, gli esemplari che esistono nei giochi del 3DS e servono solo per essere scambiati passano da Bank prima della chiusura, in un giro 18; la sua composizione si decide dopo che il proprietario ha aperto nell'app il dettaglio di una sfida di coppia e i contatori di GTS e Scatola Magica. Gli esemplari per gli scambi sono copie in più, non quelli della collezione, perché uno scambio li dà via per sempre.

Conseguenze. Una misura vede solo ciò per cui è scritta: ogni misura del controllo dichiara il proprio perimetro, e uno strumento che legge un file assente si ferma invece di saltarlo.

## ADR-146: ogni obbligo delle decisioni ha la sua misura nel controllo, e oltre alle sfide degli scambi non c'è altro da generare per Bank

Data: 2026-11-26. Stato: accettata, sulla richiesta del proprietario dello stesso giorno di controllare una volta per tutte che, a parte le sfide di HOME, non ci sia altro da generare prima di Bank.

La ricognizione. Le decisioni da ADR-106 ad ADR-145 che chiedono di produrre qualcosa prima di Bank sono quindici gruppi, e il controllo prima di Bank ne misurava una parte. Si sono rifatte sul giudizio `dopo-20261126-giro17.json`, sugli esemplari in HOME, anche quelle che nessuno strumento rifaceva: gli statici, doni e uova di ADR-106 e ADR-119 con `pkhex-produci-elenco --statici` (1460 gruppi: 1193 riconosciuti, 133 in HOME con la stessa specie, gioco e livello sotto un incontro gemello, 112 doni dell'epoca Game Boy che vanno sulle cartucce, 22 esclusi da ADR-119, cioè 21 di Let's Go e il Pichu dalle orecchie a punta; residuo 0); le mosse di ADR-108 (delle 184 del 2026-11-03 ne mancano 50, tutte mosse Z o che sul 3DS non si imparano); le abilità Galvanize e Power of Alchemy; gli undici cromatici bloccati; il Kyogre di blisy; il marchio Game Boy di ADR-120 (Raichu, Exeggutor e Marowak di Alola, Meowth, Butterfree e il Dunsparce con la costante multipla di 100). Tutto presente. Il controllo le misura ora a ogni corsa, e porta la tabella «Gli obblighi delle decisioni» con la misura di ciascuna.

Decisione. Prima di Bank non resta da generare niente per la collezione. Restano le sfide degli scambi dell'app: il dettaglio della sfida nell'app non dice come si completa una sfida di coppia, quindi il giro 18 porta entrambe le metà di ogni coppia del 3DS, che bastano in entrambe le letture; i contatori sono 29/50 nel GTS e 30/50 nella Scatola Magica. Stima: 91 esemplari conformi, copie solo per gli scambi. Resta anche la ridatazione dei 1964 (ADR-128), rimandata dal proprietario. I doni dell'epoca Game Boy, le metà delle coppie e le mosse della sola Switch sono della fase dopo Bank.

Conseguenze. Una decisione nuova che chiede di produrre qualcosa prima di Bank aggiunge nello stesso giro la sua riga alla tabella degli obblighi di `tools/controllo-prima-di-bank.py`, con la misura che la verifica.

## ADR-147: Electivire 15 e Magmortar 14 vengono da HeartGold e SoulSilver e si producono, la voce di Batikopoli non lascia traccia in HOME

Data: 2026-11-26. Stato: accettata, sulla domanda del proprietario dello stesso giorno («da dove viene questa esigenza?») dopo ADR-146. Corregge ADR-116 e la frase di ADR-146 «prima di Bank non resta da generare niente per la collezione».

L'origine delle voci. Electivire al livello 15 e Magmortar al 14 vengono dalla scheda dei livelli minimi del foglio comunitario «Bank Closing all possible things checklist V0.5» (`asse-livelli-minimi.csv`, righe 100 e 101, colonna Games «DPPt», metodo «Trade evolve an Electabuzz holding an electirizer»), che riprende la guida degli esemplari sottolivellati di U/Pikmin34. Il Mew in Cura Ball viene dalla scheda «Unique Ball Matching» dello stesso foglio, che lo segna «Type Match», cioè un abbinamento estetico fra sfera e Pokémon e non un incontro. La voce di Batikopoli viene dalla scheda degli altri esemplari unici: in X e Y un anziano tiene un Pokémon e lo restituisce dopo la Lega con l'affetto al massimo.

L'errore. ADR-116 aveva dichiarato aperte le due voci perché nelle tabelle di Diamante, Perla e Platino nessun Electabuzz o Magmar arriva a quei livelli. La misura aveva letto i soli giochi che il foglio nomina. Interrogando la libreria su tutti i giochi che portano alla quarta generazione (`EncounterMovesetGenerator` per le specie 466 e 467, sonda nello scratchpad della sessione), l'Electabuzz è selvatico al livello 15 in HeartGold e SoulSilver nel luogo 158 della libreria (Percorso 10) e il Magmar al livello 14 nel luogo 206: sono esattamente i livelli del foglio, che scrive DPPt perché l'evoluzione per scambio è di quarta generazione. Il livello 10 della guida sono i doni dei Pokémon Center giapponesi di Rubino, che in HOME ci sono già come Electabuzz e Magmar.

Decisione. `tools/elenco-produzione.py` ammette HeartGold e SoulSilver per le due voci; `pkhex-produci-elenco` le ha prodotte conformi da HeartGold, Electivire livello 15 e Magmortar livello 14, in `_notes/lotti/lotto-livelli-minimi-hgss` (impronte a9892800… e 728f5f66…), registrato fra i rapporti di produzione. Entrano nel giro 18 con gli esemplari degli scambi. Il Mew in Cura Ball resta impossibile: il generatore non trova nessun incontro di Mew in Cura Ball in nessun gioco fino alla settima generazione. La voce di Batikopoli non si può portare: il formato di HOME nella libreria (`PKM/HOME`) non ha il campo dell'affetto, quindi in HOME niente distingue quel Pokémon da un altro di X e Y.

Conseguenze. Un'impossibilità si misura su tutti i giochi che portano alla specie, non su quelli che la fonte nomina. Per Bank restano il giro 18, con questi due e le copie per gli scambi, e la ridatazione dei 1964 rimandata.

## ADR-148: il nome negli strumenti resta, il giro 18 è pronto, Verde Foglia al 100% preparata in un file da approvare

Data: 2026-11-27. Stato: accettata per il nome e il giro 18; per Verde Foglia è una proposta dell'agente che il proprietario approva prima della scrittura sulla cartuccia.

Il nome. Alla voce delle pendenze sui sette strumenti che scrivono in chiaro il nome dell'allenatore del progetto, il proprietario ha risposto il 2026-11-27 che non è un problema. Gli strumenti restano come sono; la voce si chiude.

Il giro 18. Il proprietario ha chiesto di fare intanto tutte le voci dell'agente. Il giro 18 porta 91 copie per le sfide degli scambi dell'app, prodotte da `pkhex-produci-elenco` sull'elenco `_notes/lotti/lotto-scambi-giro18/elenco-giro18.json`: le due metà delle 20 coppie del 3DS una accanto all'altra, le 24 metà del 3DS delle coppie con Switch e 27 specie comuni per i contatori, tutte non cromatiche, con l'allenatore del progetto. Due scelte di questo giro. Il livello massimo è 60, perché il generatore porta ogni evoluzione al livello massimo dell'elenco e la prima prova, senza tetto, aveva dato evoluzioni al livello 100; 60 basta a ogni evoluzione dell'elenco, la più alta è Braviary al 54. Latias e Latios si chiedono come incontri fissi di Ultrasole, Ultraluna o Rubino Omega e Zaffiro Alpha, perché la libreria trovava per primo un Latias dono evento, che non è il caso di dare via. In fondo al giro, box 4 posti 2 e 3, Electivire 15 e Magmortar 14 di HeartGold della collezione (ADR-147). Copia `ultraluna-giro-18` sulla copia del giro 17 svuotata, 93 conformi, SHA-256 `f8acd026…`. Prima di dare via le coppie si prova la prima: se l'icona della sfida resta grigia, la lettura delle sfide di coppia di ADR-146 è sbagliata e il resto si ripensa.

Verde Foglia al 100%. Misura del 2026-11-27 sulla lettura del 2026-11-24 (`pkhex-elenco-copie`): 381 Pokémon nei box, 7 contestati (Mew, Meganium, Typhlosion, Feraligatr, Celebi, Zigzagoon e Jirachi di ALEX), 39 posti vuoti, 27 specie assenti dai box. Il codice del gioco (`pret/pokefirered`, `src/trainer_card.c` e `src/pokedex.c`, clonato il 2026-11-27 a `ce6406d`) dà quattro stelle alla scheda allenatore: Sala d'Onore, Pokédex di Kanto senza Mew, Pokédex nazionale senza Mew, Lugia, Ho-Oh, Celebi, Jirachi e Deoxys, e 200 bacche nel Raccoglibacche Dodrio con 200 salti di fila nel Salto Pokémon. La partita ha le prime tre; per la quarta segna 0 bacche e 35 salti, e i due giochi chiedono l'Adattatore Wireless e altri giocatori. Il Pokédex è già 386 visti e 386 presi. Proposta, in un file e non sulla cartuccia: le 30 specie che si schiudono, o si prendono in Verde Foglia, nate da uova di Verde Foglia con l'allenatore della cartuccia, ALESSIO 23324; Latios vagante di Smeraldo preso da ALEX 45761, la Smeraldo del proprietario; per i tre eventi, Mew «Aura» 20078 dell'evento italiano del 2007, Jirachi «CHANNEL» del Pokémon Channel europeo, e Celebi «10 ANIV», l'unico Celebi di terza generazione della libreria distribuito fuori dal Giappone, americano e in inglese. I 7 contestati si sostituiscono nello stesso posto, le 27 specie nei posti vuoti. Il file risultante ha 408 Pokémon conformi su 408, 386 specie su 386 fra box e squadra, e cambia rispetto alla lettura solo le sezioni dei box della metà attiva del salvataggio. DA DECIDERE dal proprietario prima di scrivere: se sostituire i 7 contestati, che sono Pokémon suoi dell'epoca, e quale Celebi; poi la scrittura con le regole dell'hardware.

Conseguenze. La quarta stella resta al proprietario, in gioco con un altro giocatore. Gli oggetti della borsa non sono stati misurati: la sonda di PKHeX scritta per leggerli dava nomi incoerenti, e la lettura è da rifare prima di dire che cosa manca.

## ADR-149: a Smeraldo manca il Salvadanaio dalla ricostruzione di settembre, le Safari Ball si tolgono, la Grotta Mutevole chiede una scelta

Data: 2026-11-27. Stato: accettata per il Salvadanaio e le Safari Ball, su indicazione del proprietario dello stesso giorno; la Grotta Mutevole resta da decidere.

Il difetto. Al passo 23 il proprietario ha visto che nella tasca degli strumenti chiave di Smeraldo manca il Salvadanaio. Nel salvataggio `FLAG_RECEIVED_COIN_CASE` (0x102 in `include/constants/flags.h` di pokeemerald) è acceso, quindi il gioco l'ha dato. Nella lettura originale del 2026-09-17 la tasca era già rovinata dal codice Action Replay, con dodici voci di sfere al posto di una parte degli strumenti, e la ricostruzione di settembre l'ha rifatta senza il Salvadanaio: è un errore dell'agente di allora, che non ha confrontato la tasca con i contrassegni degli strumenti ricevuti. Il confronto fatto oggi sugli script di pokeemerald, cioè gli strumenti chiave che il gioco dà e non riprende, contro la tasca del file sulla cartuccia (`90f80b6a…`), trova che manca solo il Salvadanaio; le Sfere Rossa e Blu, la Merce Devon e gli altri strumenti consegnati non ci devono essere.

Decisione. Il file `_notes/salvataggi/cartucce/smeraldo/09-20261127-salvadanaio/` aggiunge il Salvadanaio dopo la Bici Corsa e toglie le 88 Safari Ball, come chiesto dal proprietario. È fatto sul file della cartuccia e cambia 63 byte del solo settore 22, la sezione 1 della metà attiva: la scrittura di PKHeX aggiungeva anche un'intestazione nel settore 31 della lotta registrata, che si è tenuto identico all'originale. SHA-256 `e3eeef26…`, 420 Pokémon conformi su 420. Si scrive solo se due letture nuove della cartuccia danno ancora `90f80b6a…`; altrimenti si rifà sulla lettura nuova.

Le decorazioni. Non serve trovare la base segreta: il PC della camera ad Albanova ha la voce Decorazione (`sPlayerPCMenuActions`, `src/player_pc.c`), che mostra tutte le decorazioni possedute. La base del salvataggio è l'albero `SECRET_BASE_TREE4_2` del Percorso 114 (`data/maps/Route114/map.json`, x 12, y 27): sul lato sinistro della mappa, fra la casa del Fossilmaniaco in alto e la casa di Lanette, nove passi più a nord di quest'ultima.

La Grotta Mutevole. Gli otto della grotta sono di Smeraldo, presi da ALEX 45761, e stanno sul Rubino dal 2026-11-20 (ADR-134, terza modifica), dove il gioco li mostra come ottenuti con uno scambio. Il proprietario è indeciso se riportarli su Smeraldo e mandare sul Rubino altri otto. Proposta dell'agente: lo scambio conviene, perché gli otto approvati il 2026-11-18 per lasciare Smeraldo sono i tre scambi in gioco del Rubino, il Latios di Zaffiro e quattro di Verde Foglia, e sul Rubino tornerebbero dove sono nati o dove uno scambio è plausibile; il costo è che Smeraldo non sarebbe più tutta conforme per PKHeX, che non ha le tabelle della grotta attiva, e che il Rubino va scritto una volta in più. Se il proprietario accetta, la scrittura di Smeraldo porta insieme Salvadanaio, Safari Ball e scambio, così che la cartuccia si scriva una volta sola.

## ADR-150: la Grotta Mutevole torna su Smeraldo, il foglio Emerald Frontier si corregge in 13 punti, il Celebi con la Baccamiracolo aspetta una fonte

Data: 2026-11-27. Stato: accettata, sulle risposte del proprietario dello stesso giorno («Grotta Mutevole: scambio sì»; Smeraldo non salvata dopo il 2026-11-20).

Lo scambio. Gli otto della Grotta Mutevole (Mareep, Pineco, Houndour, Teddiursa, Aipom, Shuckle, Stantler, Smeargle, presi da ALEX 45761 nel luogo 210 di Smeraldo) tornano sul box 13 di Smeraldo, posti 2, 5 e 20-25; gli otto che stavano lì (Latios e Lugia dell'allenatore del progetto, Nidoran maschio, Nidorino e Lickitung degli scambi di Verde Foglia, Corsola, Makuhita e Skitty degli scambi in gioco del Rubino) vanno sul Rubino, box 13 posti 17-24. Il Pokédex di chi riceve registra visto e preso, come uno scambio: sul Rubino si accendono Latios, Nidoran maschio, Nidorino, Corsola e Skitty, su Smeraldo erano già accesi. I file: Smeraldo `_notes/salvataggi/cartucce/smeraldo/10-20261127-salvadanaio-e-grotta/` (SHA-256 `cc39f78c…`, con Salvadanaio e senza Safari Ball di ADR-149; cambiano solo il settore 19, sezione 12 del box 13, e il 22, sezione 1 della borsa; 412 conformi e gli 8 della grotta contestati da PKHeX, che non ha le tabelle della grotta attiva); Rubino `_notes/salvataggi/cartucce/rubino/04-20261127-scambio-grotta/` (SHA-256 `1a3dd3a6…`, cambiano il box 13 e le tre copie del Pokédex, 385 conformi su 385). Dei settori 28-31 si tengono i byte originali, perché PKHeX vi aggiunge un'intestazione che la cartuccia non ha. Il file di Smeraldo della mattina, `09-20261127-salvadanaio`, è rinominato SUPERATO. Ogni scrittura parte da due letture nuove identiche a `90f80b6a…` per Smeraldo e a `77667946…` per il Rubino; altrimenti i file si rifanno sulla lettura nuova. Gli otto della grotta restano esclusi da HOME (ADR-134).

Il foglio. La colonna Set del foglio Emerald Frontier scrive il set 10 di Dragonite e Tyranitar «X», in numero romano: non è un errore, e `parco_lotta_confronta_lrxc.py` ora lo legge così. Gli errori veri sono 13, in 16 celle perché alcune righe sono ripetute in più schede: 3 tipi (Eevee, Mawile, Nosepass in «50s Rd 1»), lo stile di Machamp 8 nelle tre schede «Pokémon», 9 velocità, una delle quali, Raticate 1, sta sia in «50s Rd 1» sia in «50s Rd 2». La copia corretta `Emerald-Frontier-corretto-2026-11-27.xlsx`, con le 16 celle in giallo, dà 771 set su 771 identici al gioco e nessuna velocità sbagliata; il messaggio in inglese per il canale è accanto. Li manda il proprietario.

Il Celebi. Il proprietario dice che il Celebi dei lotti di Argento deve tenere la Baccamiracolo. Il lotto dell'epoca Game Boy ha un solo Celebi, il dono generico della libreria senza strumento (`lotto-gb-epoca-cartucce`, `0161-Celebi.pk2`); la lista giapponese della seconda generazione di Bulbapedia (revisione 4231463, dall'API) ha tre Celebi, Space World 2000, Shogakukan e World Hobby Fair, senza strumento indicato, e nessuna fonte su disco nomina la Baccamiracolo per un Celebi. Non si cambia finché il proprietario non indica dove l'ha letto.

`chiudi` fermato. La passata di allineamento del template delle 16:19 ha consegnato 40 file che aspettano `chiudi-allineamento`; nessuno coincide con i file di questi giri. Il proprietario lancia prima `chiudi-allineamento.ps1 -Solo retrogame-mod-pok-dev -Applica` dal template, che committa e spinge solo quei 40, poi `chiudi`.

## ADR-151: il Celebi della GS Ball tiene la Baccamiracolo nel 2% dei casi, ma solo nella Console Virtuale, e in HOME non arriva; Verde Foglia si sostituisce; i messaggi alle comunità in inglese

Data: 2026-11-27. Stato: accettata, sulle risposte del proprietario dello stesso giorno.

La fonte. Il proprietario ha indicato il video «13 Obscure Pokemon Facts You DONT Know» di BlueBoyPhin (YouTube `GEAKkJa5_bo`, 2026-11-26), letto dai sottotitoli automatici inglesi con `yt-dlp` (`_notes/fonti/consegne/2026-11-27-video-celebi/`): nell'evento della GS Ball di Cristallo il Celebi selvatico del Bosco di Lecciaia tiene la Baccamiracolo con probabilità 1 su 50. Il sorgente lo conferma: `data/pokemon/base_stats/celebi.asm` di pokecrystal ha `NO_ITEM, MIRACLEBERRY`, `maps/IlexForest.asm` avvia una lotta selvatica normale (`loadwildmon CELEBI, 30`), e `engine/battle/core.asm` dà nelle lotte selvatiche il 75% senza strumento, il 23% lo strumento 1 e il 2% lo strumento 2.

Che cosa ne segue, misurato sulla libreria. PKHeX ammette quel Celebi solo come incontro della Console Virtuale del 3DS (`Encounters2.CelebiVC`, offerto solo con `AllowGBVirtualConsole3DS`), non sulle cartucce dell'epoca: sulle cartucce europee e americane l'evento non è mai stato attivato. Il Celebi del lotto delle cartucce (`lotto-gb-epoca-cartucce/0161-Celebi.pk2`) è un altro, il dono «PCNYa» di livello 5, conforme con l'epoca delle cartucce, che come dono non tira lo strumento selvatico. Il Poké Transporter non porta lo strumento tenuto: `PK2.ConvertToPK7` non lo copia. Quindi la Baccamiracolo esiste solo su un Celebi preso giocando l'evento nella Cristallo della Console Virtuale e tenuto lì; nei lotti e in HOME non si può mettere. DA DIRE dal proprietario: se ha Cristallo per 3DS e vuole farlo in gioco, con il ripristino fino al 2%.

Verde Foglia. Il proprietario sceglie di sostituire i 7 contestati; il Celebi resta quello proposto, «10 ANIV», salvo sua indicazione diversa. Si scrive lunedì 2026-11-30 con il disco J: collegato, insieme al giro 18, a Smeraldo e al Rubino.

Le comunità. Le spiegazioni e i messaggi per le comunità esterne si scrivono in inglese: il foglio corretto dell'Azienda Lotta ha ora una prima scheda «Corrections» in inglese con il perché di ogni cella, e il messaggio la cita. Al prossimo giro l'agente ricorda al proprietario di mandarli.

## ADR-152: il Celebi del lotto per le cartucce Game Boy Color tiene la Baccamiracolo

Data: 2026-11-27. Stato: accettata, su richiesta del proprietario dello stesso giorno, che intendeva il Celebi dei lotti pronti per le cartucce e non quello della GS Ball. Corregge ADR-151, che diceva che la bacca nei lotti delle cartucce non si poteva mettere.

Il fatto. Sulle cartucce la Baccamiracolo si ottiene dal Dono Segreto di Oro, Argento e Cristallo (`data/items/mystery_gift_items.asm` di pokecrystal), e il giocatore può darla da tenere a qualunque Pokémon. ADR-151 aveva cercato la bacca solo come strumento selvatico del Celebi della GS Ball, e aveva escluso il resto senza misurarlo.

Decisione. Il Celebi «PCNYa» 65 di livello 5 di `_notes/lotti/lotto-gb-epoca-cartucce/0161-Celebi.pk2`, il lotto dei doni da iniettare nelle cartucce di Rosso e Argento (ADR-117), tiene la Baccamiracolo, strumento 109 di seconda generazione. Cambia il solo byte dello strumento, all'offset 4 del file a lista di 73 byte; PKHeX lo giudica conforme nell'epoca delle cartucce. SHA-256 da `5a3c99a4…` a `1b866cef…`, rapporto del lotto aggiornato, originale in `sostituiti-20261127/`. Il Celebi «PCNYa» 1000 del lotto di settembre `lotto-gb`, che ha schede e giudizi generati da `tools/genera-evento-gb.py`, non si tocca: le cartucce ricevono il lotto di ADR-117.

Conseguenze. Prima di scrivere un file di esemplare se ne verifica il formato su disco: un primo tentativo aveva sovrascritto il file con i soli 48 byte della struttura, ed è stato ripristinato dalla copia fatta un momento prima.

## ADR-153: il cervello del progetto, una cartella di note collegate al posto di un vault di soli documenti

Data: 2026-11-30. Stato: accettata, su richiesta del proprietario dello stesso giorno, che aprendo il vault Obsidian ha trovato un grafo illeggibile e ha chiesto una pulizia della cartella in pochi file essenziali e un vault che sia un cervello su cui l'agente ragiona.

Il fatto. Il vault `_vault/` collegava soltanto memoria, schede e `docs/`, e i documenti si citano fra loro con percorsi fra apici inversi, che Obsidian non legge come collegamenti: il grafo era fatto della mappa delle fonti generata, di un secondo mucchio intorno a `docs/` e di un anello di note orfane senza nome. L'inventario del 2026-11-30 conta 752 file Markdown tracciati, di cui 194 fuori dai modelli, dalle skill, dalle regole e dalla mappa delle fonti: 124 autorati, 58 generati e 12 d'archivio; 68 di questi sono nominati per percorso dentro gli strumenti, il generatore del README cerca i sottoprogetti alla radice, e la tesi e `SOURCES.md` citano i percorsi delle cartelle.

Decisione. Nasce la cartella tracciata `cervello/`, con l'ingresso `cervello/INIZIO.md`, quattro note di oggetti (`hardware`, `cartucce-e-giochi`, `servizi-nintendo`, `riserve-dei-salvataggi`) e sei di concetti (`catena-verso-home`, `formati-e-cifratura`, `provenienza-ed-eventi`, `collezione-e-sfide`, `tecniche-di-trasferimento`, `metodo`), collegate con le doppie quadre di Obsidian; la pagina di ciascun track è la nota di cartella `<cartella>/<cartella>.md`, che ha assorbito la nota scritta per il cervello, e il progetto ha un solo `README.md`, alla radice, che è la pagina pubblica su GitHub e porta a tutto il resto (richiesta del proprietario dello stesso giorno: più README confondono, su GitHub come nel grafo, dove undici nodi si chiamavano tutti README); e nei sei track piccoli (`switch-modding`, `cart-battery-restoration`, `generation-from-switch`, `poke-automation-study`, `gba-switch-pokemon-trading`, `poke-ace`) anche gli `STUDIO-NN`, così che ciascuno sia un documento solo; `docs/strumenti-dal-web.md` e `docs/strumenti-interattivi.md` sono diventati `docs/strumenti-esterni.md`. Ogni fusione conserva i paragrafi identici, verificato riga per riga, e cambia soltanto titoli, ordine e bersagli dei collegamenti. Il vault esclude dal grafo la mappa delle fonti generata e i pedigree, che restano nel repository. Misura del grafo con `python tools/cervello.py misura`: da 381 nodi, 1262 archi e 70 orfani a 171 nodi, 472 archi e 84 orfani, che Obsidian non mostra; tre note si generano dai registri con `tools/cervello.py` (giri verso HOME, indice degli ADR, strumenti), che con `--check` controlla anche che ogni collegamento porti a una nota e che `chiudi` esegue. Le note del cervello non tengono lo stato che cambia ogni giorno, che resta nella memoria. `python tools/cervello.py vault` aggiunge al vault il cervello e le cartelle dei sottoprogetti con il loro nome di repository, colora il grafo per area e ne toglie gli archivi. Le cartelle dei sottoprogetti NON si spostano: il guadagno sarebbe solo d'ordine alla radice, e il costo è cambiare strumenti, generatore del README, schede, tesi e registro delle fonti. Il riordino della cartella si fa invece togliendo dai documenti vivi le sezioni superate, conservate identiche in `archivio/`, e correggendo gli stati invecchiati di schede e README.

Conseguenze. Una nota nuova del cervello si aggiunge a `cervello/INIZIO.md`; un ADR nuovo, un giro nuovo o uno strumento nuovo si riflettono con `python tools/cervello.py genera`. Lo strumento del template `vault-progetto.py` collega solo tre cartelle fisse, e la differenza è registrata come lezione per il template.

## ADR-154: il cervello dell'agente si chiama `brain/` ed è locale, non versionato

Data: 2026-11-30. Stato: accettata, su richiesta del proprietario dello stesso giorno. Supera la parte di ADR-153 che faceva di `cervello/` una cartella tracciata.

Il principio, del proprietario: si versiona ciò che serve davvero, cioè il codice, la riproducibilità del progetto e la sua documentazione in forma anonimizzata; il cervello di un agente su un progetto è suo e non ha motivo di stare nella storia del repository.

Decisione. `cervello/` diventa `brain/` e `tools/cervello.py` diventa `tools/brain.py`; `brain/` sta nel `.gitignore`. Il README della radice non vi rimanda più, perché un collegamento pubblico a una cartella che il clone non ha è un collegamento rotto; `CLAUDE.md` e `MAPPA-DOCUMENTI.md` la descrivono come locale. Le pagine dei sottoprogetti, le note di cartella, restano versionate, perché sono documentazione del progetto; i loro collegamenti verso le note di `brain/` valgono solo nel vault locale. In un clone `python tools/brain.py --check` non trova la cartella e non ha niente da controllare, quindi `chiudi` non si ferma. Le note generate si ricreano con `python tools/brain.py genera`; quelle scritte a mano (ingresso, oggetti, concetti) esistono solo su questa macchina, e chi lavora altrove le ricostruisce dai documenti versionati. La nota `strumenti.md` porta ora anche i pacchetti del template presenti, con lo stato adottato o non deciso, e le skill, rilette a ogni rigenerazione: dopo una passata del template il cervello sa che cosa c'è di nuovo.

Conseguenze. Il commit che porta questa decisione toglie `cervello/` dall'indice di git come cancellazione; `brain/` non vi entra. La lezione L-019 per il template porterà anche questa regola: il livello di navigazione dell'agente è locale, la documentazione del progetto è versionata.

## ADR-155: Rattata e Raticate di Alola cromatici dei giochi del 3DS nel giro 19, e i cromatici misurati su tutto lo spazio dentro il controllo prima di Bank

Data: 2026-12-01. Stato: accettata, su risposta del proprietario dello stesso giorno («sì»), con l'indicazione che i lotti si chiudono prima della chiusura di Bank e non a giri successivi.

Contesto. Il video di Methodical del 2026-11-15 sui cromatici che diventano impossibili nomina il Rattata di Alola. La misura del 2026-11-30 (`tools/pkhex-cromatici-solo-3ds`) dice che come cromatico resta ottenibile dopo la chiusura, ma solo da Pokémon GO o dallo scambio con un personaggio di Let's Go, e che la collezione non ne ha nessuno.

Decisione. Il giro 19 porta in HOME un Rattata e un Raticate di Alola cromatici, nati da uova in Ultrasole con l'allenatore del progetto, conformi. La misura dei cromatici entra in `tools/controllo-prima-di-bank.py`, che la conta sugli esemplari in HOME a ogni rigenerazione: i cromatici che si hanno solo dal 3DS, 28, tutti in HOME, e quelli che dopo la chiusura restano solo da GO o dallo scambio di Let's Go, cioè mai catturati né nati in un gioco della serie principale, che sono esattamente Rattata e Raticate di Alola. Meltan e Melmetal escono solo da GO e non sono mai passati dal 3DS, quindi Bank non li riguarda.

Conseguenze. Il verdetto del controllo prima di Bank dice che deve passare il giro 19; dopo il suo punto 18 deve dire tutte le misure complete. Il totale finale dell'elenco da liberare cresce di 2 se il giro 19 si fa prima della liberazione.

## ADR-156: la ridatazione dei 1964 non si fa per ora e non entra nel giro 19

Data: 2026-12-01. Stato: accettata, su risposta del proprietario dello stesso giorno («per ora no, e non credo di poter fare in tempo prima che Bank chiuda, ricordamelo»).

Contesto. I 1964 esemplari di terza e quarta generazione già in HOME portano la data del 2026 e non quella di un trasferimento con Poké Transfer fra il 2011 e il 2013 (ADR-128); ADR-143 aveva rimandato la ridatazione alla fine. Il controllo finale del 2026-12-01 l'ha riproposta come decisione da prendere prima del giro 19, perché dopo la chiusura di Bank non si può più fare e conviene metterla nello stesso giro.

Decisione. Il giro 19 porta soltanto Rattata e Raticate di Alola cromatici (ADR-155). La ridatazione resta non fatta e non decisa in negativo: il proprietario dubita di avere il tempo prima del 2027-02-26 e chiede che gli si ricordi.

Conseguenze. La voce resta in `pending.md` come da ricordare a ogni giro, con la scadenza del 2027-02-26, fino a un sì o a un no definitivo. Se diventa un sì, va fatta a scaglioni perché il deposito tiene 9000 posti, e il conto dei posti si rifà allora. Il verdetto del controllo prima di Bank non la conta come mancanza, perché la data non è un asse adottato del controllo.

## ADR-157: il lotto finale porta tutti i Pokémon delle sfide di HOME che devono passare da Bank, e oggi sono Cranidos e Shieldon (giro 20)

Data: 2026-12-02. Stato: accettata, su direttiva del proprietario dello stesso giorno («tutti i Pokémon che servono per chiudere le sfide di HOME che devono essere trasferiti prima che Bank chiude devono costituire il lotto finale»).

Contesto. Le prove degli scambi del 2026-12-01 e del 2026-12-02 hanno mostrato come si chiude una sfida di coppia: con un solo scambio che dà una metà e riceve l'altra («Trade Electivire and Magmortar!» e «Trade the same Pokémon!» completate nel GTS). Le due metà di Cranidos e Shieldon del giro 18 erano andate nella Scatola Magica nella prova precedente, quindi in HOME non resta nessuna metà da dare per «Trade Cranidos and Shieldon!». Il controllo prima di Bank misura le copie trasferite e non sottrae ciò che è stato scambiato via: per questo continuava a dire tutto completo.

Misura, fatta il 2026-12-02 sull'elenco di Bulbapedia («Challenge (HOME)», 57 sfide di scambio e 15 altre, copia locale della revisione 4673325) e sul registro `data/sfide-home-scambi-20261126.json`. Scheda «Pokémon»: tutte d'oro dal 2026-11-26. Scheda «Other»: l'unica che dipende da Bank è «Move Pokémon from Bank!», fatta; le altre non chiedono Pokémon del 3DS. Scheda «Trades», 51 sfide di coppia: 2 completate; 17 del 3DS con entrambe le metà ancora in HOME dal giro 18, ne basta una; Cranidos e Shieldon senza metà; 24 con una metà del 3DS in HOME dal giro 18 e l'altra su Switch; 7 della sola Switch. I contatori del GTS, della Scatola Magica e degli scambi in stanza contano qualsiasi Pokémon scambiato, compresi quelli ricevuti, quindi non chiedono niente da Bank.

Decisione. Il giro 20 è il lotto finale e porta Cranidos e Shieldon, entrambi, così che il GTS funzioni nei due versi: elenco `_notes/lotti/lotto-giro20/elenco-giro20.json`, 2 su 2 prodotti da `pkhex-produci-elenco`, copia `_notes/salvataggi/prove/per-home/ultraluna-giro-20/main` sulla copia del giro 19 svuotata, 2 conformi (`_notes/lavoro/giudizi-copie/giro20-20261202.json`). Passi nella sezione «Giro 20» di `RUNBOOK-PASSO-2.md`.

Conseguenze. Un Pokémon dato via in uno scambio esce da HOME anche se il controllo prima di Bank lo conta ancora: ogni scambio di un esemplare dei giri si registra nel registro delle sfide, e prima del giro 20 non se ne fanno altri con metà del 3DS se non quelli del foglio `coppie-gts`. Se la prova delle 24 coppie con l'altra metà su Switch dicesse che serve qualcosa dal 3DS, entra nel giro 20 prima del passaggio a Bank. La ridatazione dei 1964 (ADR-156) è l'unica altra voce che dopo il 2027-02-26 non si potrà più fare: se diventa un sì, va decisa prima che il giro 20 passi da Bank.

## ADR-158: le sfide di scambio si chiudono tutte nel GTS, e nessuna sfida né il living dex chiedono più un lotto da Bank

Data: 2026-12-02. Stato: accettata, su direttiva del proprietario dello stesso giorno («esatto e facciamo quella, così per tutte le sfide di trading di HOME»). Supera la decisione di ADR-157 sul giro 20 come lotto finale, che resta solo come riserva.

Contesto. ADR-157 aveva preparato il giro 20 con Cranidos e Shieldon. Il proprietario ha obiettato che un giro intero per due Pokémon è sproporzionato. Nel GTS c'è una via che non passa dal 3DS: si riceve una metà dando un Pokémon in più, e la si dà per l'altra. Il proprietario ha poi chiesto due verifiche: se una sfida di HOME chieda ancora in modo strettamente necessario un lotto, e se lo chieda il living dex prima della chiusura di Bank.

Verifica delle sfide, fatta il 2026-12-02 sulla copia locale della pagina di Bulbapedia «Challenge (HOME)», revisione 4673325, con 217 sfide della scheda «Pokémon», 57 di «Trades» e 15 di «Other».

- «Trades»: con la via del GTS nessuna sfida chiede un lotto. Le 51 coppie si chiudono dando una metà e ricevendo l'altra, anche con una metà ricevuta prima da un altro giocatore. I contatori contano qualsiasi scambio. Resta da provare con Cranidos e Shieldon che una metà ricevuta conti: solo se non contasse servirebbe il giro 20.
- «Other»: l'unica che dipende da Bank è «Move Pokémon from Bank!», fatta il 2026-11-03.
- «Pokémon»: le schermate del 2026-11-26 mostrano la scheda tutta d'oro. Le 47 sfide legate a Bank del registro sono coperte (`SFIDE-BANK.md`). Le sfide che chiedono un gioco d'origine del 3DS o del GBA sono state rimisurate sugli 8525 esemplari in HOME del giudizio corrente:
  - Charizard e Venusaur di Rosso Fuoco e Verde Foglia ci sono;
  - Dialga, Palkia e Giratina di Diamante, Perla e Platino ci sono;
  - Reshiram di Nero e Bianco c'è;
  - Cosmog, Cosmoem, Solgaleo, Lunala e Necrozma dei giochi di Alola ci sono;
  - ci sono 5 Metagross cromatici, Meloetta e Shaymin;
  - ci sono 28 forme di Unown, 20 di Vivillon, 4 di Oricorio, 7 colori di Minior, 6 forme di Rotom e le quattro stagioni di Deerling e Sawsbuck.
- Le altre sfide della scheda, cioè nature, tipi, mosse, sfere, Pokédex dei giochi per Switch e marchi, non dipendono da Bank.

Verifica del living dex, con `tools/controllo-prima-di-bank.py`: tutte le misure sono complete.
- Le misure con zero mancanti sono:
  - 936 caselle di specie e forma su 936;
  - 47 sfide di Bank;
  - le varianti d'allenatore;
  - statici, doni e uova, con residuo 0;
  - i cromatici che Bank toglie.
- Le due voci che `elenco-produzione.py` dà ancora da produrre non sono producibili:
  - il Mew in Cura Ball non esiste (ADR-116);
  - la voce dell'anziano di Batikopoli non lascia traccia in HOME (ADR-147).
- Le 50 mosse rimaste non si imparano sul 3DS.
- I doni dell'epoca Game Boy non passano da Bank per costruzione (ADR-117).
- `ELENCO-PRODUZIONE.md` era fermo a 4 voci da produrre, perché non era stato rigenerato dopo il giro 18: rigenerato, dice 2.

Le copie del giro 18 fatte per gli scambi sono già escluse dal conto in HOME (`da_scambiare` in `tools/in_home.py`). Darle via non toglie quindi niente a nessuna misura.

Decisione. Tutte le sfide di scambio si chiudono nel GTS, con le metà già in HOME o con metà ricevute da altri giocatori. Nessun lotto si genera per le sfide né per il living dex. Il giro 20 resta pronto come riserva, solo per il caso in cui la prova di Cranidos e Shieldon dicesse che una metà ricevuta non conta.

Conseguenze.
- La riga del giro 20 nella ROADMAP e la sua sezione nel RUNBOOK dicono «riserva».
- Il proprietario prova per prima Cranidos e Shieldon nel GTS.
- La ridatazione dei 1964 (ADR-156) resta l'unica cosa che dopo il 2027-02-26 non si potrà più fare. Non riguarda né le sfide né il living dex, ma la data registrata sugli esemplari.

## ADR-159: correzione di ADR-158, il living dex chiede ancora un lotto per gli incontri condizionati di quarta e quinta generazione; le sfide non da Bank su una Switch 1 modificata

Data: 2026-12-02. Stato: accettata. La parte sulla Switch è una decisione del proprietario dello stesso giorno («le altre sfide di HOME vorrei farle da Nintendo Switch 1 moddata che vorrei comprare»); la correzione è una misura dell'agente.

Contesto. ADR-158 ha risposto «no» alla domanda se il living dex chieda ancora un lotto prima della chiusura di Bank, fidandosi del verdetto di `CONTROLLO-PRIMA-DI-BANK.md`. Quel verdetto misura soltanto gli obblighi delle decisioni da ADR-106 in avanti. ADR-050 (2026-09-09, «si produce tutto») mette nel perimetro anche gli incontri che una condizione sblocca, e per la quarta e la quinta generazione nessuno strumento li misurava.

Misura. `tools/condizionati-in-home.py`, nuovo, uscita `pokedex-home-completo/data/condizionati-in-home.json`, sul giudizio `dopo-20261202-giro19.json`.
- Le voci distinte sono 177; coperte 17, mancanti 160.
- Delle 160, 116 sono di tipo di casella: zona safari, sciame, grotta nascosta, gara di scarabei, albero del miele, colpo di testa, spaccaroccia.
- Le altre 44 sono di area monospecie o di luogo dedicato.
- Vale quanto l'etichetta d'incontro che la libreria assegna.

Verifica delle decisioni da ADR-001 ad ADR-105, fatta lo stesso giorno da un subagente in sola lettura e controllata dall'agente sui punti che non avevano una misura.
- Dream Radar: 26 specie in HOME su 26.
- Deoxys: le quattro forme sono in HOME.
- Le 28 voci coreane di ADR-040 rientrano nella misura degli eventi della libreria.
- Le 63 Alcremie di ADR-042 e ADR-054 sono della sola Switch e non dipendono da Bank.
- Le altre decisioni che chiedono una produzione risultano fatte.
- L'unico obbligo aperto è quello di ADR-050 per i condizionati.

Decisione.
- I 160 incontri condizionati si producono e vanno nel giro 20 insieme a Cranidos e Shieldon. Il giro 20 smette così di essere una riserva per due Pokémon.
- Prima l'agente estende `pkhex-produci-elenco` alla classe d'incontro con tipo di casella e luogo.
- La misura entra in `controllo-prima-di-bank.py`, e la tabella degli obblighi si estende alle decisioni da ADR-001 ad ADR-105, così che il verdetto non possa più dire «complete» con un obbligo non misurato.
- Le sfide di HOME che non dipendono da Bank si faranno da una Switch 1 modificata che il proprietario vuole comprare (`switch-modding/`); le sfide di scambio restano nel GTS (ADR-158).
- La prova di Cranidos e Shieldon nel GTS resta la priorità del proprietario.

Conseguenze. Il verdetto di `CONTROLLO-PRIMA-DI-BANK.md` va letto come incompleto finché la misura dei condizionati non è dentro il controllo e a zero.

## ADR-160: anche la sesta e la settima generazione, 153 incontri condizionati mancanti; il giro 20 porta 315 Pokémon e la liberazione viene prima

Data: 2026-12-02. Stato: accettata. Nasce dall'obiezione del proprietario dello stesso giorno: ADR-159 parlava fino alla quinta generazione e chiudeva con «non c'è nient'altro di aperto», senza la sesta e la settima.

Contesto. `tools/censimento-condizionati.py` si fermava alla quinta generazione e dichiarava nel commento che dalla sesta «la questione della scadenza non si pone». È falso: X, Y, Rubino Omega, Zaffiro Alpha, Sole, Luna, Ultrasole e Ultraluna passano da Bank come i giochi del DS. Il commento è corretto con la data. La lezione è registrata come L-022.

Misura.
- Lo strumento nuovo `tools/pkhex-condizionati-67` usa la libreria del verificatore su 8 giochi e 8140 specie e forme. Trova 207 voci che allo stato selvatico vengono solo da una condizione: Safari Amici 109, richiamo d'aiuto 65, orda 28, spaccaroccia 5.
- `tools/condizionati-in-home.py` le confronta con HOME: coperte 54, mancanti 153 (Safari Amici 103, orda 28, richiamo d'aiuto 17, spaccaroccia 5).
- Insieme alla quarta e alla quinta generazione le voci mancanti sono 313.
- La misura è dentro `controllo-prima-di-bank.py`, il cui verdetto ora dice che deve passare da Bank un giro con almeno 313 esemplari.
- La tabella degli obblighi copre anche le decisioni da ADR-031 ad ADR-099.

Le altre casistiche, controllate lo stesso giorno sui tipi d'incontro della libreria fino alla settima generazione.
- Gli incontri fissi, i doni e le uova sono nella misura degli statici fino alla settima generazione, con residuo 0. Comprendono Island Scan e Ultravarchi, Pokéwalker, Foresta Intreccio e Dream World.
- Gli eventi, le varianti d'allenatore, gli scambi in gioco, il Dream Radar (26 specie su 26), i fiocchi, le sfere, le mosse, le abilità, i cromatici e il marchio Game Boy hanno ciascuno la sua misura.
- Non si misurano, e lo si dichiara: il Poké Radar di X e Y e il DexNav di Rubino Omega e Zaffiro Alpha, che nella libreria non sono tipi di slot e non lasciano una traccia distinguibile. Nemmeno le condizioni di prima e seconda generazione, che il trasferimento della Virtual Console cancella dal dato.

Decisione.
- Il giro 20 porta i 313 incontri condizionati più Cranidos e Shieldon, cioè 315 Pokémon.
- HOME oggi è a 8649: con 315 arriverebbe a 8964, a 36 posti dai 9000. Per questo la liberazione delle 996 voci va fatta prima del giro 20.
- Prima della produzione, l'agente estende `pkhex-produci-elenco` alla classe d'incontro con tipo di slot e luogo.

Regole del proprietario dello stesso giorno, per il recap.
- La lista delle pendenze si dà completa a ogni giro, in ordine di priorità.
- Contiene solo ciò che serve alla collezione: per esempio non la campagna Champions e GO, che non dà Pokémon.
- Ogni voce dice dove e come, senza sigle.

## ADR-161: la prova chiesta dal proprietario con fonti indipendenti; il giro 20 sale a 540 Pokémon, e i simboli d'origine sono da decidere

Data: 2026-12-02. Stato: accettata per le misure; per i simboli d'origine si attende la decisione del proprietario.

Contesto. Il proprietario ha chiesto di dimostrare con le decompilazioni e con tutte le fonti che gli ultimi giri sono davvero gli ultimi, e ha indicato il post di r/PokemonHome `1ya8lld`. Ogni livello della prova usa una fonte diversa, e ogni misura ha il suo strumento e il suo file.

Le misure.
1. Specie e forme, dal dataset pokepc, indipendente dalla libreria: una sola specie o forma depositabile in HOME si ottiene solo prima di Bank, il Pikachu con il berretto Compagno, che è in HOME. Spinda il dataset lo dà ottenibile in Diamante Lucente, Perla Splendente e GO, ma da lì non si deposita: è in HOME, 36 esemplari di cui 5 cromatici.
2. Incontri selvatici con traccia unica dalla terza alla settima generazione. Lo strumento è `tools/pkhex-condizionati`, che legge per riflessione le tabelle degli incontri della libreria e usa i tre criteri del censimento. Il controllo incrociato con `CENSIMENTO-CONDIZIONATI.md` torna gioco per gioco per la terza, la quarta e la quinta generazione. Il confronto è di `tools/condizionati-in-home.py`.
   - Le voci sono 539; ne mancano 430: terza 2, quarta 88, quinta 109, sesta 218, settima 13.
   - Altre 31 non sono rappresentabili in HOME: il Parco Amici e il Pokétrasferitore riscrivono il luogo della terza e quarta generazione, e nel giudizio quei Pokémon hanno tutti lo stesso luogo.
   - Il numero di ADR-160 (313) è sostituito: quella misura chiedeva il tipo d'incontro senza il luogo e copriva solo dalla quarta.
3. Doni, incontri fissi, uova e scambi in gioco per gioco esatto, dagli script delle decompilazioni. Le fonti sono pokeruby, pokeemerald, pokefirered, pokeplatinum e pokeheartgold, queste ultime due clonate il 2026-12-02; lo strumento è `tools/verifica-decompilati.py`.
   - Le voci sono 126; ne mancano 21.
   - Terza generazione: Beldum, Lileep e Anorith regalati in Rubino e Zaffiro e in Smeraldo, dove in HOME ci sono solo esemplari nati da uova; l'uovo di Wynaut di Rubino e Zaffiro; Rayquaza di Smeraldo; l'uovo di Togepi di Rosso Fuoco e Verde Foglia.
   - Platino: i sette fossili, Azelf, Spiritomb, Arceus, le uova di Riolu e di Togepi.
   - La misura degli statici del controllo prima di Bank non li vedeva: considera gemelli i giochi della stessa famiglia e si fida dell'incontro che la libreria sceglie dopo il trasferimento.
   - Arceus di Platino è da verificare: il Flauto Azzurro non è mai stato distribuito.
4. La pagina «Bank-Exclusive Entities», misurata con `tools/confronta-bank-exclusives.py`.
   - Mosse: tutte presenti.
   - Combinazioni di specie e sfera: ne mancano 84, quasi tutte con le Ball Ghicocca, più l'Alolan Meowth in Master Ball e il Rattata di Alola in Premier Ball.
   - Mitici e casi speciali: ne mancano 3. Pikachu con il berretto Compagno cromatico, che la pagina dice possibile per un difetto del codice QR di Ultrasole e Ultraluna e la libreria dà bloccato, quindi da verificare. Deoxys in Cura Ball e in Velox Ball.
   - Fuori dai dati di un esemplare: le voci cromatiche del Pokédex di HOME registrate con lo scanner QR (Victini, Greninja di Ash, Floette Fiore Eterno, Hoopa vincolato e libero) e i nomi di soli spazi della Virtual Console.

Decisione.
- Il giro 20 porta i 430 incontri con traccia unica, i 21 delle decompilazioni, le 84 combinazioni di sfera, Deoxys nelle due sfere, Cranidos e Shieldon: 539 Pokémon, 540 se il Pikachu cromatico risulta legale. Si fa dopo la liberazione delle 996 voci: 7653 più 540 fa 8193.
- La misura degli statici diventa per gioco esatto e non più per famiglia; dove mancano le decompilazioni si fa sulla libreria.
- I simboli d'origine per specie mancano in gran numero: 6 senza simbolo, 487 con il simbolo di Kalos, 274 con quello di Alola, 77 con il simbolo Game Boy, in tutto 844. Non sono mai stati un asse del progetto e da soli porterebbero HOME oltre i 9000 posti (8193 più 844 fa 9037). Li decide il proprietario.
- Le voci cromatiche del Pokédex con lo scanner QR le decide il proprietario, perché si fanno in Sole, Luna, Ultrasole o Ultraluna con codici QR che non sono distribuzioni ufficiali.

Non ancora fatto, e dichiarato.
- Il confronto riga per riga del foglio di greenpangolin17 (scambi, doni, interagibili con allenatore e ID) con HOME.
- La misura per gioco esatto di doni, incontri fissi, uova e scambi della quinta, sesta e settima generazione, che non hanno decompilazioni.
- Diamante e Perla, che non hanno una decompilazione completa.

## ADR-162: la prova completa con tutte le fonti, l'elenco unico del giro 20 (562 per famiglia di giochi), il controllo che non lascia decisioni senza misura, e le indicazioni del proprietario sulla fase Switch

Data: 2026-12-02. Stato: accettata per le misure e per i presidi; restano tre decisioni del proprietario.

Contesto. Il proprietario ha chiesto di fare le verifiche rimaste aperte con ADR-161, di ripercorrere tutte le fonti e di correggere ciò che rende il progetto inaffidabile, perché teme di scoprire il 27 febbraio una mancanza che da Bank non si potrà più portare.

Le verifiche fatte. Ciascuna ha il suo strumento e il suo file, rigenerati da `tools/controllo-prima-di-bank.py --scrivi`.
1. Foglio di greenpangolin17, 591 righe confrontate riga per riga con HOME (`tools/confronta-foglio-greenpangolin.py`).
   - Mancano 30 righe per famiglia di giochi e 76 per gioco esatto.
   - Per famiglia mancano: 8 scambi delle Virtual Console di prima generazione; fossili e Beldum di Rubino, Zaffiro e Smeraldo; l'uovo di Togepi di HeartGold; Rotom di Lillian, Minccino e i 9 scambi di Curtis in Nero 2 e Bianco 2; gli scambi di Sill in Sole e Luna e in Ultrasole e Ultraluna.
   - Le uova regalate PKHeX le classifica come incontri fissi; gli allenatori degli scambi hanno il nome tradotto. Il confronto tiene conto di entrambe le cose.
2. Incontri fissi, doni, uova e scambi di Diamante, Perla, Platino e della quinta-settima generazione, gioco per gioco, dalle tabelle di PKHeX (`tools/pkhex-statici-per-gioco`, `tools/statici-per-gioco.py`). Le voci sono 917: ne mancano 21 per famiglia e 50 per gioco esatto. Fra quelle per famiglia ci sono i 9 fossili e il Magikarp di Nero e Bianco e 7 Pokémon del Dream World di Nero e Bianco.
3. Arceus di Platino: PKHeX non ha un incontro legale, perché il Flauto Azzurro non è mai stato distribuito; esce dall'elenco.
4. Pikachu con il berretto Compagno cromatico: la carta dono di Ultrasole e Ultraluna nella libreria ammette il cromatico (`--pikachu-compagno`); manca in HOME e va nel giro.
5. Su 112 specie e forme senza via cromatica dopo Bank, le carte dono dalla terza alla settima generazione danno un cromatico mancante in HOME solo per quel Pikachu (`tools/cromatici-da-doni.py`).
6. Riesame delle 114 voci del controllo finale del 2026-12-01: riaperte la 8 (Pikachu cromatico), la 63 (Munchlax dell'albero del miele e gli altri condizionati), la 108 (scambi con soprannome di Giallo) e la 113 (zona safari di HeartGold); riesaminate la 33, la 94, la 101 e la 102 (sfere). Il riesame è scritto nel file, campo `riesame_20261202`.
7. Taglie. I formati da Rubino e Zaffiro a Ultrasole e Ultraluna non hanno dati di taglia: nel clone di PKHeX il campo c'è solo da Let's Go in poi. La taglia la assegna HOME all'arrivo, e il convertitore analogo di PKHeX dice che HOME genera valori nuovi. Nessun lotto da Bank può avere una taglia scelta: le taglie (Alfa XL, XXL, XXS, marchi Jumbo e Mini) sono della fase Switch.

L'elenco unico. `tools/elenco-giro20.py` fonde le misure senza doppioni, con la fonte di ogni voce, in `pokedex-home-completo/data/giro20-elenco.json`.
- Per famiglia di giochi: 562 esemplari.
  - 430 incontri con traccia unica;
  - 86 dalla pagina «Bank-Exclusive Entities»: 84 combinazioni di sfera, Deoxys in due sfere;
  - il Pikachu cromatico;
  - 43 fra doni, incontri fissi, uova e scambi;
  - Cranidos e Shieldon.
- Per gioco esatto se ne aggiungono 67.
- Con la liberazione fatta prima, HOME va da 7653 a 8215, oppure a 8282 con il gioco esatto.

I presidi, perché non si ripeta.
- `controllo-prima-di-bank.py --check-obblighi` si ferma se una decisione del registro non ha una riga negli obblighi e non è classificata come senza produzione. Tutte le 161 sono classificate. Il controllo è in `tools/controlli-progetto.txt`, quindi `chiudi` non lascia passare una decisione nuova senza misura.
- `controllo-prima-di-bank.py --scrivi` rilancia da sé tutte le misure di ADR-161 e di questa decisione, così il verdetto non legge mai un file vecchio.
- Il verdetto dà il numero senza doppioni.
- La lezione per il template è L-022.

Indicazioni del proprietario dello stesso giorno, per la fase Switch.
- Possiede Leggende Pokémon Z-A con il DLC. Nella collezione completa entrano gli Alfa di taglia XL, di cui ha già molti, giocati legittimamente. Serve la lista completa delle specie Alfa di Z-A e del DLC, da confrontare con i suoi.
- I giochi per Switch li comprerà originali, anche quando la Switch 1 sarà modificata: interessano i dati e i salvataggi.

Decisioni del proprietario ancora aperte.
- Famiglia di giochi o gioco esatto: 67 Pokémon in più.
- I simboli d'origine per specie: 844 Pokémon, che porterebbero HOME oltre i 9000 posti.
- Le voci cromatiche del Pokédex con lo scanner QR.

## ADR-163: il gioco esatto per il giro 20 (629), la misura per singola cartuccia (2488, decisione aperta), le taglie nella fase Switch e la forma della risposta

Data: 2026-12-03. Stato: accettata per il giro 20 da 629; aperta la decisione sulla singola cartuccia.

Il proprietario ha risposto «sì» ai 67 esemplari in più per gioco esatto, con la ragione: «ognuno ha il suo posto specifico come pedigree». Il giro 20 è quindi di 629 esemplari: 562 per famiglia di giochi e 67 per versione del gioco. Ogni esemplare porta il suo gioco d'origine, e i box del giro hanno il nome del gioco, così che in HOME ogni pedigree si riconosca.

Correzione di un'affermazione del 2026-12-02. Il «gioco esatto» delle misure di ADR-161 e ADR-162 non è la cartuccia. È il gruppo di giochi della voce, come la fonte la scrive:
- Platino è distinto da Diamante e Perla, Smeraldo da Rubino e Zaffiro, Ultrasole e Ultraluna da Sole e Luna, Nero 2 e Bianco 2 da Nero e Bianco;
- ma Rubino e Zaffiro restano un gioco solo, e così Diamante e Perla, X e Y, e per gli incontri con traccia unica tutti i giochi della stessa generazione.

Portata alla singola cartuccia, la stessa regola è misurata da `tools/elenco-giro20.py`, con il campo `cartucce_mancanti` aggiunto alle quattro misure di origine (`condizionati-in-home.py`, `verifica-decompilati.py`, `statici-per-gioco.py`, `confronta-foglio-greenpangolin.py`; i titoli di gruppo della libreria «XY», «RSE» e «XD» sono espansi). Risultato: 2488 esemplari, cioè 985 tracce, 1207 fra doni e incontri fissi, 207 scambi e 89 voci senza gioco. Il dettaglio per gioco è in `giro20-elenco.json`, campo `per_cartuccia_per_gioco`.

Con la liberazione delle 996 voci fatta prima, HOME arriva a 8282 con il giro da 629, oppure a 10141 con la regola per cartuccia. Sono 1141 sopra i 9000 posti, quindi servirebbe liberare altri 1141 esemplari o aprire un secondo account HOME. La scelta resta al proprietario; finché non decide, si produce il giro da 629, che serve in entrambi i casi.

Fase Switch. Le taglie (Alfa XL, XXL, XXS, marchi Jumbo e Mini) appartengono tutte alla fase Switch: un esemplare da Bank arriva senza dato di taglia, che esiste solo da Let's Go in poi, e HOME gliene assegna una a caso. Sono scritte nella scheda `sub-switch-modding.md`, insieme alla lista degli Alfa XL di Z-A con il DLC e ai giochi comprati originali.

Forma della risposta. Alla riapertura e a ogni giro la risposta porta, nell'ordine:
- che cosa è stato corretto nel progetto;
- la lista completa delle pendenze in ordine di priorità, per gruppi da A a I;
- che cosa spetta all'agente e che cosa spetta al proprietario;
- il recap a campi fissi.

La regola sta in `CLAUDE.local.md` e nel file di ripresa.

Lezione per il template: L-023.

## ADR-164: sì alla singola cartuccia, ai simboli d'origine per specie e alle voci cromatiche con lo scanner QR; i posti di HOME diventano il vincolo

Data: 2026-12-09. Stato: accettata per le tre scelte; il modo di trovare i posti è deciso in ADR-165.

Il proprietario, dopo il resoconto della campagna di organizzazione, ha risposto alle tre decisioni aperte di ADR-162 e ADR-163: per la singola cartuccia «si li vorrei», chiedendo come fare se i posti non bastano, perché «non possiamo tenere tutto nel pokèdex»; per i simboli d'origine per specie ha chiesto quali Pokémon siano e li vuole; per le voci cromatiche del Pokédex con lo scanner QR «li vorrei pure questi».

Misura del 2026-12-09, presa su `pokedex-home-completo/data/giro20-elenco.json`, campo `per_cartuccia` (2464 voci), e su `pokedex-home-completo/data/confronto-bank-exclusives.json`, campo `mancanti`. I simboli d'origine mancanti sono 844 voci di specie: 6 senza simbolo, cioè senza un esemplare dalla terza alla quinta generazione (Grotle, Monferno, Prinplup, Luxio, Gabite, Porygon-Z); 487 con il simbolo di Kalos, da X, Y, Rubino Omega o Zaffiro Alpha; 274 con il simbolo di Alola, da Sole, Luna, Ultrasole o Ultraluna; 77 con il simbolo Game Boy, dalle Virtual Console di prima e seconda generazione. Le voci per cartuccia di X, Y, Rubino Omega e Zaffiro Alpha coprono già 162 delle specie senza simbolo di Kalos, quelle di Sole, Luna, Ultrasole e Ultraluna una sola di Alola, nessuna quelle Game Boy; il confronto è per nome di specie, con l'indice della specie della chiave tradotto con la tabella inglese della libreria, ed è una stima: non tiene conto delle voci per cartuccia già nel giro 20. Ne segue un ordine di grandezza di circa 1845 esemplari per cartuccia oltre il giro 20 e circa 680 per i simboli, cioè circa 2500, contro i 705 posti che restano dopo i giri 20 e 21 (8295 su 9000). Le voci cromatiche con lo scanner QR non occupano posti: sono registrazioni del Pokédex, non esemplari.

Conseguenze. Liberare non è una via, perché qui il valore è l'esemplare con il suo pedigree e non la voce del Pokédex. Le vie da misurare sono due. La prima: ciò che deve avvenire prima del 2027-02-26 è il passaggio da Bank, non la permanenza in HOME; dopo l'arrivo un esemplare si può spostare nei box di un gioco per Switch che accetta la specie e ritornare in HOME quando serve, e il proprietario compra i giochi originali. L'agente misura quali specie entrano in quali giochi e quanti posti hanno i loro box, da fonte letta. La seconda: un secondo account HOME; se Bank si possa collegare a più di un account HOME non è verificato, e l'agente lo verifica su una fonte ufficiale prima di proporlo. Le voci con lo scanner QR si fanno in Sole, Luna, Ultrasole o Ultraluna con codici che non sono distribuzioni ufficiali (ADR-161); il modo in cui la registrazione arriva al Pokédex di HOME è quello della pagina «Bank-Exclusive Entities» e va riletto prima di scrivere la procedura. La lingua delle carte evento (847 esemplari) resta una decisione aperta e si somma agli stessi posti.

Seguito dello stesso giorno. Il proprietario: per la singola cartuccia «dobbiamo trovare un modo per farli vivere», i simboli d'origine «necessario averli senza doppioni», le voci QR «finisci di studiare è necessario averli», e la via del parcheggio nei giochi per Switch «va assolutamente bene». Misure, in `pokedex-home-completo/PARCHEGGIO-SWITCH.md`: unione senza doppioni sopra HOME dopo il giro 20, 2523 esemplari (1845 per cartuccia, 679 simboli, un doppione), contro 705 posti dopo il giro 21, quindi 1818 posti da trovare; la stima di 162 doppioni scritta sopra era sbagliata (gioco letto nella posizione errata della chiave per doni e scambi). Parcheggio: Diamante Lucente e Perla Splendente, 1200 posti ciascuno, accettano 6377 degli esemplari giudicati in HOME; Scarlatto e Violetto 960 ciascuno, 5861; Spada e Scudo esclusi perché nel modello di HOME della libreria scrivono il lato dei dati d'origine degli esemplari fino al 3DS. Voci QR: il contenuto dei cinque codici è scritto e verificato da `tools/pkhex-qr-pokedex`; l'immagine richiede la libreria QRCoder, il cui scaricamento è stato negato dai permessi della sessione e resta una decisione del proprietario. Strumenti nuovi: `tools/pkhex-qr-pokedex`, `tools/pkhex-parcheggio-switch`.

## ADR-165: niente secondo account di HOME, parcheggio nei giochi per Switch e liberazione delle copie doppie

Data: 2026-12-10, scritta il 2026-12-22. Stato: accettata; chiude la parte aperta di ADR-164.

Contesto. ADR-164 lasciava aperto come trovare i posti per i giri 23 e 24, con due vie: il parcheggio nei box di un gioco per Switch e un secondo account di HOME. Le scelte del proprietario del 2026-12-10 stavano solo nel work log (voci del 2026-12-10 in `progress.md`), e il controllo profondo del 2026-12-22 le ha trovate senza ADR.

Decisione. Il secondo account di HOME non si usa: il proprietario lo ha escluso e ha ripetuto «LASCIA PERDERE IL SECONDO ACCOUNT HOME». I posti si trovano con il parcheggio in Scarlatto o Violetto, con le copie meno importanti, e liberando le 279 copie doppie (foglio «Copie doppie da liberare», HOME 7374 dopo la liberazione delle 996). Dal 2026-12-20 il proprietario ha Violetto, che gioca sulla Switch 2, e il parcheggio si fa lì. Resta al proprietario la decisione se fare davvero i giri 23 e 24 con il parcheggio, voce (6) del registro.

Conseguenze. Misura del 2026-12-22 con `tools/pkhex-parcheggio-switch` sugli esemplari di `_notes/lavoro/giudizi-copie/sim-giri20-24-senza-doppioni.json`: dei giri 23 e 24 (1787 Pokémon) Violetto ne accetta al massimo 1165, contro 1426 posti da trovare, quindi almeno 261 posti si liberano parcheggiando Pokémon dei giri 20 e 22, di cui Violetto ne accetta 814. Il primo parcheggio prende Pokémon già in HOME, perché dopo il giro 22 restano 361 posti. Un Pokémon parcheggiato non ha copia di riserva, perché nessun gioco Pokémon per Switch ha la copia nel cloud.

## ADR-166: la fase Switch dopo Bank, cioè iniezione, sfide con metà da Switch e raid dalla comunità; i tre Alfa di Z-A ritirati prima

Data: 2026-12-21 e 2026-12-22, scritta il 2026-12-22. Stato: accettata. Supera, per i tre Alfa di Z-A, la frase di ADR-144 «Il primo deposito da Z-A, con le tre Alfa, si fa dopo Bank».

Contesto. Fra il 2026-12-20 e il 2026-12-22 il proprietario ha comprato Violetto, ha collegato Leggende Z-A a HOME e ha deciso più cose sulla fase Switch; stavano nelle voci 12, 24b e 24d del registro e nel work log, senza ADR.

Decisione. L'iniezione su Switch serve ed è approvata per dopo la chiusura di Bank, con lo schema dello studio 02 di `switch-modding/switch-modding.md`: una cartuccia di Scarlatto, che il proprietario cerca, per il salvataggio d'iniezione; la console modificata, ancora originale e senza microSD, scarica la versione 4.0.0 di Scarlatto prima che si crei la copia del sistema, che la eredita; i server restano bloccati; i Pokémon passano al Violetto della Switch 2 con lo Scambio link in locale. Fino alla chiusura di Bank non si portano Pokémon da Violetto in HOME, perché quei posti servono ai giri (risposta del 2026-12-22). Le 31 sfide di scambio con una metà da un gioco per Switch vanno dopo Bank (voce 24b). Iron Leaves e Walking Wake si prendono dalla comunità dopo Bank, perché il proprietario non avanza abbastanza in Violetto entro il 7 gennaio (voce 12). I tre starter Alfa di Z-A, che ADR-144 metteva dopo Bank, il proprietario li ha ritirati il 2026-12-22 (foto HOME 8644).

Conseguenze. Le voci 12, 24b e 24d del registro citano questa ADR; il ritiro anticipato dei tre Alfa ha portato la catena a 7653, 7374, 7984, 8001 e 8639 (`tools/elenco-da-liberare.py`, `REGALI_ZA`).

## ADR-167: il porta-pila con pile nude per le cartucce Game Boy, e le cartucce DS oltre Diamante da ignorare

Data: 2026-09-01 e 2026-11-30, scritta il 2026-12-22. Stato: accettata.

Contesto. Due decisioni del proprietario stavano solo nel work log, nelle voci «2026-09-01 Il porta-pila deciso» e del 2026-11-30 in `progress.md`, e nella scheda `sub-cart-battery.md`.

Decisione. Per il cambio della pila tampone di Rosso e Argento si monta un porta-pila con pile nude, scelto perché guiderà anche le cartucce future; la variante con linguette da saldare non serve più per loro. Resta aperto se la saldatura del porta-pila la faccia il proprietario o un servizio della comunità. Il 2026-11-30 il proprietario ha detto che le cartucce DS oltre Diamante non contengono niente e vanno ignorate.

Conseguenze. La voce (24) del registro dice al proprietario il porta-pila e la decisione aperta sulla saldatura; le pile CR1616 a linguette restano buone per le cartucce GBA come Smeraldo.

## ADR-168: correzioni del controllo profondo ad ADR precedenti, e il criterio del lotto scelto per Switch

Data: 2026-12-23. Stato: accettata per le correzioni; il criterio del lotto è una scelta dell'agente che attua ADR-118, e il proprietario può cambiarla.

Correzione ad ADR-082. La frase secondo cui `parco_amici.py` resta nel pacchetto del ponte con la sua suite è smentita dalla misura: in `pokemon-gen12-gen3-bridge-original-hardware/tests/` nessuna prova lo esercita, e nella storia del repository non esiste un file di prova per quel modulo. La decisione se correggerlo o dichiararlo superato è nel registro, sezione dei track minori.

Correzione alla frase di una ADR di settembre secondo cui «La riga di eccezione per tracciarlo esiste già, commentata, nel `.gitignore`»: la riga non esiste. Il commento sopra `*.pdf` spiega che servono due mosse, riportare il PDF dentro l'albero di progetto e aggiungere `!<percorso>`; finché il file sta sotto `_notes/media/` nessuna eccezione lo recupera. La decisione se versionarlo resta al proprietario.

Il lotto scelto per Switch. Il criterio «un esemplare per carta», scelto dall'agente il 2026-10-01 e mai deciso dal proprietario, lasciava fuori 34 combinazioni di carta, specie, forma e cromatico. Dal 2026-12-23 il criterio è un esemplare per carta, specie, forma e cromatico per le carte di dono, e uno per tipo di distribuzione, specie e forma per le distribuzioni senza carta, come vuole ADR-118 (tutte le varianti, cromatici compresi). Lo attua `tools/scegli-eventi-switch.py`: lotto scelto da 707 a 741, confronto con Bulbapedia 220 su 234 con 0 da esaminare. Il lavoro è della fase Switch e non toglie posti ai giri.

## ADR-169: il vault di Obsidian è il second brain; le note di `brain/` si spostano dentro il vault

Data: 2026-12-23. Stato: accettata. Precisa ADR-153 e ADR-154 sul posto delle note.

Contesto. Dal 2026-11-30 le note dell'agente stavano in `brain/` alla radice, e il vault `_vaultretrogame-mod-pok-dev/`, fatto di collegamenti, la mostrava come una cartella fra le altre. Il proprietario, il 2026-12-23: le due cartelle «SONO RIDONDANTI, PERCHÈ il vault funge da brain».

Decisione. Le quindici note sono spostate dentro il vault, in `_vaultretrogame-mod-pok-dev/brain/`, come cartella vera e non come collegamento; nella radice resta solo il vault. `tools/brain.py` scrive e controlla lì (costanti `VAULT` e `CERVELLO`), e `vault` non crea più il collegamento `brain`. Restano locali e fuori da git, come prescrive ADR-154; una copia di prima dello spostamento è stata fatta nello scratchpad della sessione.

Conseguenze. `CLAUDE.md`, `MAPPA-DOCUMENTI.md` e `.gitignore` nominano il percorso nuovo. `vault-progetto.py togli` si ferma davanti alla cartella vera, che è la protezione voluta: il vault non è più soltanto una vista ricreabile, perché contiene le note. Il template chiama oggi i vault `_vault-<nome>` con il trattino; questo progetto tiene il nome vecchio, che lo strumento accetta finché è il solo vault, per non toccare la configurazione di Obsidian.
