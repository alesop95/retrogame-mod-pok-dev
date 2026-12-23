# Il giorno della Switch: dalla console originale alla copia del sistema con la 4.0.0, e al primo scambio in locale

> Documento autorato, scritto il 2026-12-23 nella forma di `pokedex-home-completo/RUNBOOK-PASSO-2.md`, per la fase Switch, che viene dopo la chiusura di Bank (registro, voce 24d). Applica `rules/hardware-and-perimeter.md`: prima di ogni scrittura una copia di riserva in due copie su due percorsi distinti, verificata leggibile, e dopo ogni scrittura una rilettura confrontata sui byte. Il perché della sequenza sta nello Studio 02 di `switch-modding.md`, sezione sulla versione 4.0.0. I passi della guida NH Switch Guide sono letti il 2026-12-23 dal suo sorgente pubblico su GitHub, `nh-server/switch-guide`, commit `6207e3f` del 2026-12-13, perché il sito non risponde alla lettura automatica. Ciò che nessuna fonte letta descrive è marcato «da leggere quel giorno». Il giorno in cui la console arriva tutto il documento si rilegge sulla guida corrente, perché le versioni e i nomi dei menu cambiano.

## Che cosa resta fuori dai file tracciati

La riserva della memoria interna contiene file unici della console che non si rigenerano: la FAQ della pagina «Making Essential Backups» dice che senza riserva, nel caso migliore, la console non si collega più ai servizi di Nintendo. È materiale della stessa categoria delle chiavi console-unica. Riserva e copie vivono solo in `_notes/salvataggi/switch/<data>/`, che il `.gitignore` esclude, e su un secondo disco. In questo documento e in ogni file tracciato stanno solo segnaposto e nomi dei file, mai impronte, numeri di serie o identificatori derivati dalla console. Le impronte SHA-256 delle riserve si scrivono nel livello privato, accanto alle riserve. Questo runbook non estrae le `prod.keys`, che servono solo al track dello scambio fra GBA e Switch: se un giorno si estraggono, valgono le stesse regole, e non si incollano né si leggono in chat.

## Prima del giorno

1. Proprietario: la console è una Switch del primo modello, sigla HAC-001 senza suffisso, e l'agente ha confrontato il suo numero di serie con la tabella dello Studio 01 prima dell'acquisto (registro, gruppo G, voce 21). Solo «non corretta» va bene.
2. Proprietario, decisione: l'account della console nuova, cioè un utente locale senza account Nintendo, un account diverso da quello della Switch 2 o lo stesso (registro, voce 21c). Va presa prima del punto B1, perché l'utente creato quel giorno passa nella copia del sistema. Se l'account è lo stesso della Switch 2, la console nuova non si imposta come principale, contro il consiglio generico della guida, perché la principale deve restare la Switch 2. Che un utente senza account basti per scaricare l'aggiornamento di sistema e la 4.0.0 è da verificare su una fonte di Nintendo prima di sceglierlo.
3. Proprietario: il materiale, comprato in negozio e non su un sito di aste (Studio 01): un jig RCM per la guida del Joy-Con destro, un cavo USB-C che porta i dati, una microSD da 128 GB, la cartuccia di Scarlatto (voce 24d).
4. Agente: il giorno prima scarico sul PC le versioni correnti di hekate (il pacchetto `hekate_ctcaer_<versione>_Nyx_<versione>.zip`), di Atmosphère, di JKSV, il file `emummc.txt` indicato dalla pagina «microSD Card preparations» e un programma per inviare il payload da Windows, OmniRCM o TegraRcmGUI, come elenca la pagina «Sending a Payload». Rileggo la pagina «Keeping your system up-to-date» e annoto quale firmware è supportato.

## A. Prima che la console vada in rete: la prima riserva della memoria interna

La scelta del momento. La riserva si fa prima del passo 1 della procedura dello Studio 02, a console mai andata in rete, e non soltanto al passo 3. Il passo 1 scrive nella memoria interna l'aggiornamento di sistema, e il firmware non torna indietro: per la regola dell'hardware la riserva viene prima di ogni scrittura, e quella è la prima. Hekate si avvia in RCM, e le due voci di riserva leggono la memoria interna e scrivono soltanto sulla microSD (inferito dalla pagina «Making Essential Backups», che le descrive come copie). Al passo 3 si fa una seconda riserva, dello stato da cui nasce la copia del sistema (parte C).

1. Agente: con la microSD nel PC la formatto in FAT32 (oltre i 32 GB Windows di norma non lo propone, dato non verificato su una fonte: lo strumento da usare è da leggere quel giorno nella guida), poi copio nella sua radice la cartella `bootloader` del pacchetto di hekate (pagina «Sending a Payload», sezione «Preparing hekate»). La microSD verrà cancellata alla parte C, quindi qui basta hekate.
2. Proprietario: console spenta del tutto, microSD inserita. Infila il jig nella guida del Joy-Con destro, tieni premuto Volume su e premi una volta Accensione. Se compare il logo Nintendo, non è entrata in RCM: spegni e riprova. Se lo schermo resta nero, è in RCM: lascia Volume su e togli il jig (pagina «Entering RCM»).
3. Proprietario: collega la console al PC con il cavo USB-C dati. Agente: invio il payload di hekate con il programma scelto, usando il file `hekate_ctcaer_<versione>.bin` del pacchetto scaricato e non quello incluso in TegraRcmGUI, che la guida dice vecchio. Se lo schermo resta nero anche dopo l'invio, la guida dice che la console è corretta: ci si ferma.
4. Proprietario: se in basso compare «Warning: Nyx is missing!», con Volume su e giù scegli «load nyx» e conferma con Accensione. Compare l'interfaccia grafica di hekate.
5. Proprietario: tocca «Tools», poi «Backup eMMC», poi «eMMC BOOT0 & BOOT1». Bastano pochi secondi.
6. Proprietario: tocca «Close», poi «eMMC RAW GPP». Ci vuole da dieci minuti a un'ora. Con una microSD da 128 GB vuota lo spazio basta; se hekate si ferma per lo spazio, si segue la procedura a parti della stessa pagina.
7. Proprietario: «Close», poi «Home», poi «Tools», «USB tools», «SD card», e collega la console al PC.
8. Agente: copio la cartella `backup` della microSD in `_notes/salvataggi/switch/<data>-prima/` e sul secondo disco, calcolo lo SHA-256 di ogni file sulla microSD e nelle due copie, e mi fermo se un'impronta non coincide. Le impronte vanno nel livello privato. Poi tolgo la cartella `backup` dalla microSD ed espello l'unità da Windows.
9. Proprietario: chiudi la finestra USB di hekate, spegni la console del tutto e togli la microSD.

## B. La console originale in rete: aggiornamento di sistema e versione 4.0.0

1. Proprietario: senza microSD, accendi la console normalmente, crea l'utente come deciso al punto 2 di «Prima del giorno» e collegala alla rete di casa. Se è collegato un account con l'abbonamento, disattiva il salvataggio automatico nel cloud, come consiglia la pagina «RCM» della guida prima del percorso con la copia del sistema.
2. Proprietario: inserisci la cartuccia di Scarlatto e lascia che la console scarichi l'aggiornamento di sistema che chiede e la versione 4.0.0 del gioco.
3. Proprietario: dal menu HOME, opzioni del gioco, informazioni sul software, la versione deve dire 4.0.0. In Impostazioni di sistema, Console, leggi la versione del sistema e mandamela.
4. Agente: confronto quella versione con la pagina «Keeping your system up-to-date» e con le note di rilascio di Atmosphère. Se il firmware non è ancora supportato, ci si ferma e si aspetta la versione di Atmosphère che lo supporta.

## C. La seconda riserva e la copia del sistema

1. Proprietario: in Impostazioni di sistema accendi la modalità aereo; la rete di casa salvata resta, serve agli aggiornamenti futuri della console originale. Spegni la console del tutto.
2. Proprietario e agente: si rifanno i punti da A1 ad A9, con la stessa microSD, e la riserva va in `_notes/salvataggi/switch/<data>-dopo-4.0.0/` e sul secondo disco, con le impronte confrontate. È lo stato da cui nasce la copia del sistema.
3. Proprietario e agente: microSD inserita, si rifanno i punti da A2 ad A4 per riaprire hekate (RCM con il jig, invio del payload, «load nyx» se serve).
4. Proprietario: con hekate aperto, «Tools», «Partition SD card», cursore «emuMMC (RAW)» su «29 FULL», «Next Step», «Start». La partizione cancella tutta la microSD, che a questo punto contiene solo hekate (pagina «Partitioning the microSD Card and creating the emuMMC»).
5. Proprietario: dal menu «Home» di hekate, «emuMMC», «Create emuMMC», «SD Partition», «Part X» (l'opzione non grigia), e aspetta che finisca. Poi «Close», «Change emuMMC», «SD RAW X» (l'opzione non grigia), e due volte «Close».
6. Proprietario: «Tools», «USB Tools», «SD Card», e collega la console al PC. Sul PC la microSD compare come due unità: si usa quella chiamata `SWITCH SD`, e se Windows propone di formattare l'altra si risponde di no, perché è la copia del sistema.
7. Agente: preparo `SWITCH SD` come dice la pagina «microSD Card preparations», sezione II: il contenuto del pacchetto di Atmosphère nella radice, la cartella `bootloader` di hekate e quella dei loghi, `hekate_ipl.ini` in `bootloader`, `emummc.txt` in `atmosphere/hosts/`, `JKSV.nro` in `switch`. Poi rileggo dalla microSD `atmosphere/hosts/emummc.txt` e controllo che sia identico al file scaricato, perché senza quel file, dice la guida, la copia si collega a Nintendo e il ban è probabile. Espello l'unità.

## D. Il primo avvio della copia del sistema e la prima prova

1. Proprietario: in hekate, «Launch», «Atmosphere PKG3 emuMMC». In Impostazioni di sistema, Console, accanto alla versione deve comparire `AMS` e alla fine una `E`, che dice che è partita la copia del sistema (pagina «Launching CFW»). Se manca la `E`, spegni subito e non andare avanti.
2. Proprietario: controlla che la modalità aereo sia accesa. Poi in Impostazioni di sistema, Internet, Impostazioni Internet, elimina la rete di casa ereditata e controlla che l'elenco delle reti sia vuoto. Se in modalità aereo l'elenco non si raggiunge, si riattiva il solo Wi-Fi dentro la modalità aereo, con il blocco dei server già attivo, e si elimina subito la rete: da verificare quel giorno.
3. Proprietario: avvia Scarlatto nella copia del sistema e controlla che dica 4.0.0 (studio, passo 5). Crea il salvataggio d'iniezione con un allenatore tuo.
4. Proprietario: per lo scambio in locale riattiva il solo Wi-Fi dentro la modalità aereo, in modalità portatile o da tavolo. La panoramica delle impostazioni di Nintendo dice che il Wi-Fi «enables internet connection and local wireless play»; la copia non ha reti salvate e ha i server bloccati.
5. Proprietario: prima prova, uno Scambio link in locale con il Violetto della Switch 2, con lo stesso codice di otto cifre su entrambe, e chiuso dal menu del gioco, non spegnendo la console. Si scambia un esemplare qualunque catturato giocando, non ancora uno generato.

## E. L'iniezione: esportazione, scrittura e rilettura

Questa parte si scrive per esteso solo dopo la prima prova riuscita, perché dipende da JKSV, la cui procedura di esportazione e di ripristino non è fra le pagine lette: da leggere quel giorno nella documentazione di JKSV. Lo schema resta quello dello Studio 02 e del 3DS.

1. Proprietario: dalla copia del sistema esporti con JKSV il salvataggio d'iniezione di Scarlatto. Agente: lo copio in due posti, `_notes/salvataggi/switch/<data>-iniezione-prima/` e il secondo disco, con le impronte confrontate.
2. Agente: apro la copia con PKHeX, metto gli esemplari del lotto, li giudico tutti con `tools/pkhex-giudica` nel contesto di quel salvataggio e mi fermo se uno è contestato.
3. Proprietario: rimetti il salvataggio modificato sulla copia del sistema con JKSV, apri il gioco senza salvare e controlla i box che ti indico; poi esci ed esporti di nuovo.
4. Agente: confronto sui byte il salvataggio riletto con quello che intendevo scrivere. Se la differenza sta solo nei campi che il gioco riscrive all'apertura, la misuro e te la dico prima di andare avanti.

## Che cosa si registra a fine giornata

Nella scheda del track: la data, la versione del sistema e di Atmosphère usate, l'esito della prima prova e le caselle qui sotto. Nel livello privato: i percorsi delle riserve e le loro impronte.

## Controlli che si vedono solo con la console in mano

Il track non ha un piano di test a parte: le caselle stanno qui, e si spuntano il giorno in cui la console arriva.

- [ ] Prima riserva (parte A) in due copie, impronte coincidenti, prima che la console vada in rete.
- [ ] Versione del sistema supportata da Atmosphère prima di creare la copia (B4).
- [ ] Seconda riserva (C2) in due copie, impronte coincidenti.
- [ ] `atmosphere/hosts/emummc.txt` riletto dalla microSD e identico al file della guida (C7).
- [ ] `AMS` e `E` accanto alla versione, nella copia del sistema (D1).
- [ ] Elenco delle reti della copia vuoto prima di riattivare il Wi-Fi (D2).
- [ ] Scarlatto alla 4.0.0 nella copia del sistema (D3).
- [ ] Primo Scambio link in locale con la Switch 2 riuscito, con la copia del sistema senza rete e senza abbonamento (D5).
