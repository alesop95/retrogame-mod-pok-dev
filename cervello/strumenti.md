# Strumenti

> Nota generata da `tools/cervello.py`: non si scrive a mano, si rigenera con `python tools/cervello.py genera`.

Gli strumenti deterministici del progetto, uno per misura riproducibile. Ogni file dice in testa perché esiste e come si usa; qui c'è la prima riga di ciascuno, per trovarlo. Il racconto di che cosa fanno e di che cosa hanno misurato sta in [[docs/22-strumenti|22-strumenti]], e quelli che `chiudi` lancia a ogni commit sono in `tools/controlli-progetto.txt`.

| Strumento | Che cosa fa |
|---|---|
| `aggiorna-readme.py` | Aggiorna l'indice pubblico dei sottoprogetti e verifica i link locali del README. |
| `analisi-quantitativa.py` | Calcola le grandezze citate in docs/12-analisi-quantitativa.md. |
| `build-bibliography.py` | Genera la bibliografia della tesi dalla stessa tabella che genera le note di fonte. |
| `build-source-map.py` | Genera la mappa relazionale delle fonti come note collegate, leggibili in Obsidian. |
| `carica-lotto-gen3.py` | Carica un lotto di esemplari di terza generazione nelle scatole di un salvataggio da 128 KiB. |
| `catalogo-eventi-gen3.py` | Genera il catalogo delle distribuzioni di evento di generazione 3 dalla tabella di PKHeX. |
| `catalogo-eventi.py` | Genera il catalogo delle distribuzioni, unendo i fatti meccanici alla provenienza storica. |
| `censimento-condizionati.py` | Censisce gli incontri selvatici che una condizione sblocca, dalla prima alla quinta generazione. |
| `censimento-eventi-tabelle.py` | Censisce gli esemplari da evento che NON stanno nella base dei doni segreti. |
| `censimento-fonti-codice.py` | Censisce i repository di codice citati in SOURCES.md e dice quali il progetto usa già. |
| `censimento-fonti-reddit.py` | Trasforma una corsa del lettore di Reddit in un censimento di fonti, raggruppate per cluster. |
| `censimento-id-notevoli.py` | Censisce gli identificativi di allenatore notevoli, dalla pagina di Bulbapedia salvata su disco. |
| `censimento-incursioni-swsh.py` | Scrive il censimento delle incursioni di evento di Spada e Scudo dal dump di pkhex-incursioni-swsh. |
| `censimento-scambi.py` | Censisce gli scambi in gioco di tutte le generazioni, dalle tabelle del verificatore. |
| `cervello.py` | Genera le note meccaniche di `cervello/` e allarga il vault Obsidian del progetto. |
| `check-thesis-coverage.py` | Verifica che ogni riga dei documenti del progetto finisca da qualche parte nella tesi. |
| `check-thesis-pdf.py` | Verifica che il PDF prodotto contenga davvero ogni capitolo e ogni sezione dei sorgenti. |
| `check-visibilita.py` | Confronta lo stato pubblico o privato dichiarato dal progetto con quello che il servizio riporta. |
| `checklist-pokedex.py` | Genera la lista di spunta del Pokedex completo, con un codice interno per ogni voce. |
| `complemento-rubino-md.py` | Scrive il documento del complemento di terza generazione per il Rubino di prova, dal rapporto del generatore. |
| `confronta-ace-builder.py` | Confronta il costruttore di esemplari della comunità con ciò che questo progetto ha verificato. |
| `confronta-fogli-corpus.py` | Confronta le forme elencate nei fogli di calcolo del corpus con le voci della lista completa. |
| `confronta-foglio-livingdex.py` | Confronta l'enumerazione del progetto con il foglio comunitario del living dex. |
| `confronta-livingdex-pokepc.py` | Confronta l'enumerazione del progetto con quella di PokePC Classic, terza misura indipendente. |
| `conta-letti.py` | Conta le righe di SOURCES.md che portano un indirizzo ma nessuna traccia di lettura. |
| `conteggio-doni-moderni.py` | Conta le voci della base dei doni segreti dalla quarta alla nona generazione. |
| `controlla-date-incontro.py` | Controlla la data di incontro di ogni esemplare dei lotti per HOME e scrive l'esito. |
| `controlla-eventi-nuovi.py` | Controlla, a ogni apertura di sessione, se le fonti degli eventi Pokémon hanno qualcosa di nuovo da censire. |
| `controlla-fonti-vive.py` | Controlla, a ogni apertura di sessione, se le fonti vive da cui dipendono i lotti di Bank sono cambiate. |
| `controllo-prima-di-bank.py` | Il controllo complessivo di ciò che deve passare da Bank prima della chiusura, su ciò che è davvero in HOME. |
| `converti-salvataggio-vc.py` | Converte un salvataggio di Game Boy o Game Boy Color fra il formato grezzo e il `sav.dat` della Virtual Console del 3DS. |
| `copertura-lotti.py` | Quali caselle di specie e forma, fra quelle che esistono fino alla settima generazione, le copie per HOME non coprono. |
| `copertura-verifica.py` | Misura che cosa la verifica esterna copra, e che cosa resti scoperto. |
| `costruisci-lotto-parco-amici.py` | Applica la sintesi del Parco Amici (`pokebridge.parco_amici`) ai tre lotti Gen3 già prodotti. |
| `design-system.py` | Il design system del progetto: dai token agli stili che lo applicano. |
| `disponibilita-titoli.py` | Calcola quali specie e forme la chiusura della banca vincoli davvero, e quali no. |
| `elenco-da-liberare.py` | Lega ogni esemplare con la data fuori finestra al suo sostituto e compone l'elenco stampabile di ciò che va liberato in HOME. |
| `elenco-produzione.py` | L'elenco unico di produzione dei giri dedicati prima della chiusura di Bank, e quanti esemplari chiede. |
| `enumera-differenze-sesso.py` | Enumera le specie con differenze di sesso visibili, dalla pagina di Bulbapedia salvata su disco. |
| `estrai-affermazioni-ollama.py` | Estrae da trascrizioni di video le affermazioni pertinenti con un modello locale servito da Ollama. |
| `export-discord.py` | Esporta i canali di community scelti dal progetto, invocando DiscordChatExporter. |
| `fetch-bulbapedia.py` | Legge una o più pagine di Bulbapedia attraverso la sua API MediaWiki e ne produce lo scheletro di Livello 1. |
| `fetch-discord.py` | Legge la cronologia di un canale Discord tramite un bot account ufficiale. |
| `fetch-reddit.py` | Legge un post di Reddit e risale ricorsivamente i suoi sottolink. |
| `fetch-smogon.py` | Legge i thread e le guide di Smogon senza credenziali, e ne scrive i post come testo con l'autore accanto. |
| `finestre-eventi.py` | Abbina ogni dono da carta di quinta, sesta e settima generazione alla sua finestra di distribuzione. |
| `fiocchi-e-sfere-prima-di-bank.py` | Che cosa si perde con la chiusura di Bank sull'asse delle sfere e su quello dei fiocchi, e che cosa le copie già coprono. |
| `fiocchi.py` | Enumera l'asse dei fiocchi e misura che cosa i nostri lotti ne portano. |
| `fix-accents.py` | Converte gli accenti scritti con l'apostrofo negli accenti veri, secondo grammatica. |
| `fix-dashes.py` | Normalizza i trattini lunghi nel trattino breve, come prescrive la regola di stile. |
| `fix-missing-accents.py` | Ripristina gli accenti mancanti del tutto, dove la parola senza accento non esiste. |
| `genera-evento-gb.py` | Genera gli esemplari da evento di prima e seconda generazione, e li documenta uno per uno. |
| `genera-evento-gen3.py` | Compone un esemplare da evento di generazione 3 e lo scrive nella forma di scambio. |
| `genera-evento-gen4.py` | Compone gli esemplari da evento di quarta generazione a partire dai modelli dei doni segreti. |
| `genera-evento-gen5.py` | Compone gli esemplari da evento di quinta generazione a partire dalle carte dei doni segreti. |
| `genera-incontro-gen3.py` | Compone gli esemplari di terza generazione che i biglietti sbloccavano, e non consegnavano. |
| `genera-incontro-gen4.py` | Compone gli esemplari di quarta generazione che un oggetto sbloccava, e che nessuno consegnava. |
| `genera-scambio-gen3.py` | Compone gli esemplari degli scambi in gioco di terza generazione, byte per byte. |
| `genera-scambio-gen4.py` | Compone gli scambi in gioco di quarta generazione che portano un valore di personalità fissato. |
| `genera-scambio-gen5.py` | Compone gli scambi in gioco di quinta generazione che portano un valore di personalità fissato. |
| `in_home.py` | Quali gruppi ed esemplari delle copie sono davvero in HOME, per gli strumenti che misurano la copertura. |
| `indice-fonti-unico.py` | Rigenera dentro SOURCES.md l'indice unico che lega ogni fonte al documento che la usa e al capitolo che la cita. |
| `indice-refactor.py` | Genera l'indice delle schede didattiche numerate. |
| `leggi-bulbapedia-eventi.py` | Estrae le schede degli esemplari dalle liste di distribuzioni di Bulbapedia salvate in HTML, e le confronta con le copie. |
| `leggi-deposito-gen6.py` | Legge il deposito di un salvataggio di sesta generazione e classifica i suoi esemplari. |
| `leggi-foglio-google.py` | Legge una cartella di calcolo esportata da Google Fogli, per livelli crescenti di dettaglio. |
| `leggi-immagini-corpus.py` | Legge il testo delle immagini del corpus della collezione con il riconoscimento ottico dei caratteri. |
| `leggi-residuo-corpus.py` | Legge i collegamenti del corpus della collezione che il censimento aveva soltanto catalogato. |
| `leggi-serebii-eventi.py` | Attraversa l'archivio delle distribuzioni di Serebii e ne ricava un censimento tracciato. |
| `lint-didattica.py` | Segnala quando i fatti hanno superato le spiegazioni. |
| `lint-md-commands.py` | Lint dei comandi di shell dentro i blocchi recintati dei file Markdown. |
| `lint-md-tables.py` | Verifica la struttura delle tabelle Markdown: celle su riga sola e colonne complete. |
| `lint-memoria.py` | Segnala il lavoro che è atterrato nel repository senza lasciare traccia nella memoria di progetto. |
| `lint-prosa.py` | Segnala nella prosa i segni ricorrenti del testo generato da un modello. |
| `lista-completa.py` | Compone la lista completa delle voci della collezione per HOME, con forme femminili e cosmetiche distinte. |
| `manifesto-complemento-rubino.py` | Costruisce le richieste di generazione del complemento di terza generazione per il Rubino di prova, secondo ADR-080. |
| `marchi.py` | Enumera l'asse dei marchi e dichiara, per ciascuno, da dove viene e se la scadenza lo tocchi. |
| `md-to-docx.py` | Converte un file Markdown del progetto in un .docx parallelo, con titoli, prosa, citazioni, tabelle, blocchi di codice e figure. |
| `md-unwrap.py` | md-unwrap - srotola i paragrafi hard-wrapped nei file Markdown. |
| `misura-istruzioni.py` | Misura il carico degli instruction file che Claude Code legge a ogni avvio di sessione. |
| `mosse-mn.py` | Trova nei lotti prodotti gli esemplari che conoscono una macchina nascosta, e che quindi il |
| `mosse-perdute.py` | Deriva dai dati quali mosse non si possono più usare sui titoli per console corrente. |
| `ottenibilita-titoli.py` | Misura quali specie siano davvero ottenibili nei titoli che parlano al deposito. |
| `piano-ridata.py` | Prepara il piano delle date da riscrivere nei doni da carta: una finestra per ogni esemplare, con la sua fonte. |
| `prepare-cover-sprite.py` | Prepara uno sprite per la copertina: sfondo trasparente e margini ritagliati. |
| `proponi-covers-paths.py` | Propone i `covers-paths` di una scheda didattica estraendoli dal testo, senza dedurli. |
| `raccogli-fonti-codice.py` | Raccoglie metadati e README dei repository di codice citati in SOURCES.md. |
| `racconti-eventi.py` | Unisce e verifica i racconti in inglese degli eventi del catalogo vivente di HOME (ADR-138). |
| `read-chat-export.py` | Converte un export di chat Discord o Telegram in Markdown leggibile e citabile. |
| `rigenera_sicuro.py` | Scrittura dei file generati senza perdere il testo che il generatore non produce. |
| `ripara-deposito-gen6.py` | Ripara i difetti riparabili degli esemplari nel deposito di un salvataggio di sesta generazione. |
| `save-deploy.py` | Cancello di sicurezza e pianificatore per la scrittura di un salvataggio su hardware. |
| `schede-esclusivi.py` | Le schede delle voci speciali: da dove viene ciascun esemplare, perché è esclusivo, a che punto è. |
| `schede-esemplari-gen4.py` | Scrive le schede di pedigree degli esemplari da evento di quarta generazione. |
| `schede-esemplari.py` | Genera la scheda tecnica di ciascun esemplare producibile, con lo stato del suo giudizio. |
| `schede-fonti-codice.py` | Compone le schede tecniche dei repository di codice citati dalle fonti in un documento. |
| `sfide-bank.py` | Le sfide di HOME che diventano impossibili con la chiusura di Bank, confrontate con le copie del progetto. |
| `spoglio-corpus.py` | Legge tutto un corpus scaricato e dice che cosa esso nomina e noi non abbiamo. |
| `stampa-collezione.py` | Compone il pedigree di ogni esemplare delle copie per HOME: un PDF stampabile e un documento generato per gruppo. |
| `stato-residuo-corpus.py` | Scrive lo stato finale di ogni indirizzo del residuo del corpus, e lo riporta nel registro delle fonti. |
| `studio-switch.py` | Studia quali giochi per Switch servono a ottenere le voci della lista completa, in che ordine comprarli, e dove e |
| `sync-codex-skills.py` | Mantiene i wrapper Codex allineati alle skill canoniche del progetto. |
| `Test-Anonymization.py` | Guard-rail di anonimizzazione sui file del repository. |
| `test-tipografia.py` | Prova che i tre strumenti tipografici non riscrivano gli identificatori LaTeX. |
| `trascrivi-video-cpu.py` | Trascrive in locale, sul processore, l'audio dei video che non hanno sottotitoli. |
| `unisci-giudizi.py` | Aggiunge al registro unico dei giudizi le voci di uno o più file di giudizio di un lotto. |
| `vault-progetto.py` | Crea, aggiorna e verifica un vault Obsidian sopra la memoria e la documentazione di un progetto, senza copiare niente. |
| `verifica-affermazioni-corpus.py` | Verifica sulle copie della collezione le distribuzioni che gli estratti del corpus nominano con allenatore e ID. |
| `verifica-integrita-export.py` | Comprime gli export di chat conservando la prova che il contenuto non è cambiato. |
| `verifica-link-progetto.py` | Verifica che ogni collegamento scritto nei documenti del progetto sia classificato. |
| `verifica-milestone.py` | Perimetro di chiusura: inventario verificabile, stage preservato e avvisi didattici. |
| `verifica-ripresa.py` | Dice, alla riapertura, se fra l'ultima sessione e questa si è perso qualcosa. |
| `verifica-salvataggi.py` | Identifica e verifica un salvataggio di provenienza esterna, e ne censisce il contenuto. |
| `verifica-schede.py` | Misura lo stato delle schede di `.claude/context/` rispetto al codice che dichiarano di coprire. |
| `verifica-terza-generazione.py` | Verifica, asse per asse, che cosa della terza generazione il deposito di Smeraldo porta e che cosa manca. |
| `vtt-to-text.py` | Converte i sottotitoli VTT in testo leggibile, togliendo la duplicazione. |

Gli strumenti in PowerShell e in Bash sono 4: `chiudi-sessione.ps1`, `chiudi-sessione.sh`, `latest-screenshot.ps1`, `ripristina-ambiente.ps1`. Gli strumenti in C# che leggono i salvataggi con PKHeX stanno nelle sottocartelle `tools/pkhex-*`.
