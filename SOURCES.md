# Registro delle fonti

Pulizia del 2026-10-05: 1757 collegamenti del residuo del corpus che non sono fonti o che non si possono più leggere sono dimenticati su direttiva del proprietario e tolti dalle tabelle; 1 irrecuperabili restano aperti come richiesta al proprietario. L'elenco dei dimenticati, con il motivo, sta fuori da git in `_notes/fonti/corpus-residuo/dimenticati.json`.

Pulizia del 2026-10-05: 1756 collegamenti del residuo del corpus che non sono fonti o che non si possono più leggere sono dimenticati su direttiva del proprietario e tolti dalle tabelle; 2 irrecuperabili restano aperti come richiesta al proprietario. L'elenco dei dimenticati, con il motivo, sta fuori da git in `_notes/fonti/corpus-residuo/dimenticati.json`.

Questo file è il registro unico delle fonti tecniche del progetto, condiviso da tutti i sottoprogetti. Nasce dal lavoro sul ponte fra generazioni, che è il track che ha richiesto la ricerca più profonda, ma non gli appartiene: i disassemblati dei giochi, la documentazione dell'hardware, i formati di salvataggio e gli editor servono anche alla correzione dell'inventario di Smeraldo, al modding del 3DS e allo scambio con la Switch, e tenerli in un posto solo evita che ogni handoff riscopra le stesse cose.

## Dove stanno le fonti

| Percorso | Ruolo | In Git | Come si aggiorna |
|---|---|---|---|
| `SOURCES.md` | Registro di tutte le fonti, del loro uso e della loro affidabilità; riferimento per le citazioni del progetto | Sì | Si aggiungono qui le fonti nuove; il blocco dell'indice unico si rigenera con `tools/indice-fonti-unico.py` |
| `docs/mappa-fonti/` | Vista generata per Obsidian: schede delle fonti tecniche con abstract, relazioni e rinvii, più la mappa del corpus; non è un secondo registro | Sì | Le schede si rigenerano da `tools/build-source-map.py`; `collezione/` si rigenera con `tools/censimento-fonti-reddit.py` |
| `_notes/fonti/` | Copie grezze locali, separate in `cloni/`, `consegne/`, `discord/`, `raccolte/` e `reddit/` | No | Si conservano solo finché servono a verificare o rigenerare una sintesi |

Una fonte nuova entra nel registro con attribuzione e contenuto utile; il file grezzo non è una seconda voce del registro. Le schede in `docs/mappa-fonti/` servono alla navigazione e non si correggono a mano: per modificarle si cambia il dato nello strumento che le genera. L'indice `docs/mappa-fonti/index-fonti.md` apre il grafo in Obsidian. La colonna dei capitoli nell'indice unico è una fotografia generata dalla tesi locale: dopo la rimozione di `tesi/` da Git, si aggiorna soltanto su una macchina che possiede quei sorgenti.

## Come si usa

Ogni voce dichiara che cosa la fonte documenta in modo autorevole, non solo che esiste, perché il valore di una fonte sta in ciò su cui la si può citare. La colonna dei track usa le sigle BRI per il ponte fra generazioni, SME per la correzione del salvataggio di Smeraldo, 3DS per il modding della console e il dump delle cartucce, LDN per lo scambio fra GBA e Switch, AUT per lo studio dell'automazione su Switch, EVT per la ricreazione delle distribuzioni di eventi, ACE per l'esecuzione di codice come via di generazione, GEN per la generazione e lo scambio dai giochi su console moderna, BAT per la conservazione del supporto e la sostituzione della batteria tampone, PKD per il completamento del Pokedex nel deposito, e TUTTI quando serve trasversalmente.

Le fonti sono ordinate per affidabilità decrescente, e l'ordine è normativo quando due fonti si contraddicono. Il livello 1 è il codice del gioco e la documentazione dell'hardware ricostruita e verificata dalla community: è la verità operativa. Il livello 2 è la documentazione di dominio, wiki e riferimenti, accurata ma non infallibile. Il livello 3 sono le implementazioni di riferimento, cioè codice di terzi che funziona sul campo e quindi incorpora conoscenza verificata dall'uso, ma anche scelte arbitrarie che non vanno confuse con specifiche. Il livello 4 sono articoli, blog e video, preziosi per capire il perché e inaffidabili per gli offset. Il livello 5 sono forum e community, che rispondono a domande senza risposta scritta e non sono citabili finché non si verifica.

La gerarchia non è un formalismo, e vale la pena registrare cosa ha prodotto in concreto durante la stesura di `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md`. Il livello 2 sbagliava la tabella caratteri di generazione 1, collocando le cifre a 0xF0 invece di 0xF6, e quella di generazione 3, collocando le maiuscole a 0xC1 invece di 0xBB. Sbagliava il calcolo del checksum di generazione 3, descrivendolo byte per byte invece che per parole da 16 bit, che è un errore capace di distruggere un Pokemon. Dava due cifre in conflitto sulla dimensione del blocco di scambio, 415 e 424, mentre la somma di costanti nel disassemblato dice 424 sul filo e 418 di dati. E il livello 3 si è rivelato in disaccordo con la propria documentazione, perché il PCCS documenta quattro metodi di conversione nel README e nel codice ne implementa uno. In tutti i casi ha vinto il livello 1.

Quando una sessione futura trova una fonte nuova che serve, la aggiunge qui con la sua riga e la sua colonna dei track, invece di lasciarla dentro il proprio handoff: gli handoff citano il registro, il registro non duplica gli handoff.

Nota operativa sul recupero automatico, che serve a non ripetere tentativi inutili. I file grezzi di GitHub e le pagine di Bulbapedia si recuperano bene, e per i repository conviene comunque un clone superficiale con `git clone --depth 1`, perché permette di cercare nel codice invece di leggere riassunti. Il dominio `glitchcity.wiki` respinge le richieste automatiche con un errore 403 e va letto dal mirror statico di Ninty Conservation o a mano dal browser. YouTube restituisce una pagina di consenso invece del contenuto, quindi i canali sono identificati per URL ma i video non sono stati guardati.

Su Reddit la situazione è cambiata il 2026-09-07 e va detta con precisione, perché per due settimane questo paragrafo ha detto il contrario. Reddit resta una fonte tecnica di prima qualità, e per un certo tempo il progetto l'ha catalogata senza leggerla: il crawler del modello è bloccato a livello di dominio, le sei vie tentate fallivano tutte, e la sesta falliva nel modo peggiore, cioè restituendo un codice duecento con una pagina di verifica anti-bot al posto del contenuto, che è un successo apparente e inganna più di un rifiuto. L'errore di ragionamento che teneva chiusa la questione era che quelle sei vie chiedevano tutte il contenuto a Reddit, quindi non erano sei vie diverse ma la stessa via ripetuta.

La via che funziona cambia il capo invece del tragitto ed è l'archivio pubblico Arctic Shift, successore di Pushshift, che conserva una copia dei contenuti pubblici di Reddit e ne pubblica di propria iniziativa un'interfaccia programmatica documentata senza credenziali. Lo strumento è `tools/fetch-reddit.py`, che non legge un post soltanto ma attraversa in ampiezza il grafo dei rinvii che parte da esso, perché un post di raccolta è un indice e non un documento. La diagnosi completa delle vie, il criterio che separa quelle legittime da quelle vietate e la tecnica in due passi per i collegamenti di condivisione stanno in `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md`. Le voci Reddit di questo registro ancora marcate come non lette lo sono per debito di lettura nostro e non per indisponibilità, che è una differenza sostanziale: si chiudono lanciando lo strumento.

Sulle condizioni dell'API ufficiale, che resta la via preferibile il giorno in cui fosse concessa, il progetto ha verificato direttamente la documentazione il 2026-08-26, e vale registrare cosa dice perché correggeva una supposizione. L'uso gratuito esiste e non richiede alcuna approvazione preventiva per il caso non commerciale: il modulo di contatto che la pagina cita serve alle richieste commerciali, aziendali, accademiche o di superamento dei limiti, non alla registrazione di un'applicazione di tipo script. Il limite è di cento richieste al minuto per identificativo di client, mediato su dieci minuti così da tollerare le raffiche, e va osservato leggendo le intestazioni di risposta. È obbligatorio autenticarsi con un token e dichiarare uno user agent descrittivo, perché quelli generici delle librerie sono deliberatamente limitati. C'è infine un obbligo che riguarda noi come archivio e non come lettori, e che vale anche per la via dell'archivio pubblico: il contenuto cancellato va rimosso anche dalle copie in proprio possesso, il che è la ragione per cui l'identificativo dell'autore viaggia accanto al contenuto e per cui qui sta la sintesi con l'attribuzione e non la copia.

## La struttura di questo file

Questa sezione descrive il file a chi lo apre per la prima volta, e serve perché un registro di trecento voci senza una mappa si legge cercando con il ricerca-testo invece che navigando, il che funziona solo per chi già sa che cosa cercare.

Il corpo del registro sono cinque livelli di affidabilità decrescente, e la loro numerazione è normativa e non decorativa: quando due fonti si contraddicono ha ragione quella di livello più basso, e la sezione precedente elenca i casi concreti in cui questa regola ha impedito di scrivere codice sbagliato.

| Sezione | Che cosa contiene | Quando la si cita |
|---|---|---|
| Livello 1 | disassemblati, decompilazioni e documentazione dell'hardware ricostruita e verificata dalla community | sempre, ed è l'unico livello su cui un'affermazione di formato si può dare per stabilita senza altra conferma |
| Livello 2 | wiki e riferimenti di dominio | per orientarsi e per il contesto storico; su un offset, un byte o una formula va confermato al livello 1 |
| Livello 3 | implementazioni di riferimento, cioè codice di terzi che funziona sul campo | per ciò che il codice fa davvero; le sue scelte arbitrarie non sono specifiche e non vanno citate come tali |
| Livello 4 | articoli, blog e ricerca applicata | per il perché di una cosa, mai per il come |
| Livello 5 | forum e community | per le domande che non hanno una risposta scritta altrove; una risposta in un thread non è una fonte finché non è verificata |

Attorno ai cinque livelli stanno quattro sezioni che non sono un sesto livello ma un taglio diverso dello stesso materiale, e vale dire quale.

La sezione sul corpus della collezione raccoglie le milleduecentonovantanove fonti che discendono da un solo post di raccolta, e si legge in due parti: le centosettantuno che il post cita direttamente, ordinate per argomento e con un livello ciascuna, e le millecentoventotto che il grafo ha trovato dentro i post rinviati, ordinate per host e senza livello perché nessuno le ha ancora lette. La prima parte è ordinata per argomento invece che per affidabilità, perché quel corpus porta già la propria tassonomia e conservarla lo tiene confrontabile con la fonte; il livello di ciascuna voce non si perde e sta in una colonna. La sezione dei canali e dei video raccoglie le fonti in forma parlata, che si citano soltanto attraverso la loro trascrizione: il video non è la fonte, la trascrizione lo è, e finché non esiste la voce vale come indicazione di dove guardare. La sezione delle fonti operative dei track su hardware fisico raccoglie ciò che serve a un runbook e non a un'argomentazione, cioè manuali, procedure e schede di prodotto, tenute separate perché il criterio di affidabilità che governa i cinque livelli non si applica a un manuale del produttore. La sezione su che cosa è stato usato davvero è il presidio contro il difetto tipico di un registro che cresce, cioè sembrare consultato quando è soltanto catalogato: separa le voci lette da quelle registrate come luoghi dove cercare, e una voce non letta lo dichiara nella propria riga con il motivo.

Chiude il file la sezione su ciò che non entra qui, che esiste per la ragione opposta e altrettanto importante: un registro che non dichiara i propri confini induce a credere che ciò che non contiene non esista.

Ogni riga porta quattro cose e la quarta è quella che si dimentica: il luogo, l'indirizzo, che cosa la fonte documenta in modo autorevole, e le sigle dei track che serve. La terza colonna non dice che la fonte esiste ma su che cosa la si può citare, ed è la differenza fra un elenco di collegamenti e un registro utilizzabile. Le sigle sono elencate nella sezione precedente e vanno messe tutte, perché una fonte senza track è una fonte che nessuna sessione futura ritroverà quando le servirà.

Sul rapporto fra questo file e il resto del progetto valgono due direzioni obbligate, e sono la ragione per cui il registro non è un archivio morto. Ogni fonte che entra qui e che porta peso su un'affermazione va poi citata nel punto o nei punti del progetto dove quell'affermazione vive, cioè nel documento di track, nella nota di studio o nel capitolo della tesi che la impiega: una fonte registrata e mai citata non sta corroborando nulla. E ogni affermazione scritta in un documento di progetto va accompagnata dalla fonte da cui è corroborata, il che è il vincolo speculare e il più facile da violare, perché una frase senza fonte non produce alcun errore visibile finché qualcuno non prova a verificarla.

## Le fonti sul vincolo delle macchine nascoste, consegnate il 2026-09-09

Nascono da una ricerca che l'utente ha condotto in un'altra sessione e consegnato come handoff. Il vincolo in sé il progetto lo aveva già, con la sua misura sul lotto di quarta generazione; queste fonti lo corroborano per vie indipendenti e portano la parte che mancava, cioè perché la mossa non si possa cancellare e quale via resti. L'assorbimento sta in `pokedex-home-completo/CATENA-DI-TRASFERIMENTO.md` e la misura in `MOSSE-MN.md`; il file dell'handoff è stato eliminato dopo l'assorbimento, come l'utente ha chiesto.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Parco Amico, Pokemon Central Wiki | https://wiki.pokemoncentral.it/Parco_Amici | il rifiuto categorico degli esemplari che conoscono una macchina nascosta nel gioco d'origine; corrobora in italiano ciò che Bulbapedia dava dal 2026-08-28 Stato al 2026-10-05, letta ora: Parco Amici: i Pokémon che conoscono una mossa che è MN nel gioco d'origine non possono essere trasferiti; si aggira scambiandoli su Rosso Fuoco e Verde Foglia, dove Sub non è MN. Anche gli strumenti tenuti passano. | PKD, EVT |
| Scambio, Pokemon Central Wiki | https://wiki.pokemoncentral.it/Scambio | il Parco Amico come unico mezzo fra terza e quarta generazione Stato al 2026-10-05, letta ora: Scambio: solo i giochi di prima e seconda generazione scambiano fra generazioni diverse; da Gen 3 in poi serve il trasferimento (Parco Amici), e la Gen 3 non riceve da quella precedente. | PKD |
| Trasferimento, Pokemon Central Wiki | https://wiki.pokemoncentral.it/Trasferimento | come il deposito tratta gli insiemi di mosse fra ambienti di gioco diversi Stato al 2026-10-05, letta ora: Trasferimento: HOME conserva i dati specifici per ambiente di gioco e assegna un moveset di 4 mosse recenti per aumento di livello quando il Pokémon entra in un ambiente nuovo; il trasferimento è a senso unico. | PKD |
| Pokemon HOME, Pokemon Central Wiki | https://m.wiki.pokemoncentral.it/Pok%C3%A9mon_HOME | i passaggi dalla banca e dal gioco per telefono verso il deposito Stato al 2026-10-05, letta ora: Pokémon HOME: i Pokémon da Banca o Trasferitore GO sono convertiti nel formato di Spada e Scudo e non rientrano in Let's Go; HOME gestisce trasferimenti con tutti i giochi della ottava generazione. | PKD |
| Pocket Monsters Stadium, Wikipedia | https://en.wikipedia.org/wiki/Pocket_Monsters_Stadium | che Surf su Pikachu è un premio di torneo di Stadium e che la specie non lo apprende altrimenti Stato al 2026-10-05, letta ora: Wikipedia: in Pocket Monsters Stadium un Pikachu trasferito dal Game Boy può imparare Surf, mossa non apprendibile altrimenti, e sblocca un minigioco in Giallo. Il premio di torneo non è esplicito nel testo letto. | EVT |
| Waxing Nostalgic About Surfing Pikachu, pokemon.com | https://www.pokemon.com/us/pokemon-news/waxing-nostalgic-about-surfing-pikachu | la storia del Pikachu surfista, dal titolare della serie Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/surfing-pikachu.md (letto: si, livello 2). | EVT |
| Dalla Tempocapsula a Pokemon HOME, Pokemon Millennium | https://www.pokemonmillennium.net/rubriche/184574-dalla-tempocapsula-a-pokemon-home-la-guida-completa-ai-passaggi-tra-generazioni/ | la guida ai passaggi fra generazioni, con gli aggiramenti esistenti e la loro assenza per Surf Stato al 2026-10-05, letta ora: Guida ai passaggi fra generazioni: condizioni Gen 1 verso Gen 2 (nessuna mossa di Gen 2, nessun strumento), Eliminamosse, Glitch della guardia di Johto. Non ho trovato una menzione esplicita di Surf nel testo estratto. | PKD |
| Macchina nascosta, Bulbapedia | https://bulbapedia.bulbagarden.net/wiki/HM | quali mosse siano macchine nascoste in ciascuna generazione, che è la tavola su cui `tools/mosse-mn.py` poggia il controllo Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia-macchine-nascoste.md (letto: si). | PKD, EVT |

## Le fonti sui nomi italiani degli oggetti, lette il 2026-09-17 per il caso Smeraldo

Nascono dalla correzione dell'inventario reale (`gba-save-extraction-smeraldo/STUDIO-01-diagnosi-e-correzione-inventario.md`), dove l'ottenibilità di ciascun oggetto è verificata sul sorgente `pret/pokeemerald` ma il nome italiano no: per quello serve una fonte in italiano, e queste due lo sono. Citate nelle sezioni 7, 10 e 12 di quello studio.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Elenco degli strumenti base in terza generazione, Pokemon Central Wiki | https://wiki.pokemoncentral.it/Elenco_degli_strumenti_base_in_terza_generazione | quali Oggetti Chiave sono esclusivi di Rubino, Zaffiro e Smeraldo contro quelli di Rosso Fuoco e Verde Foglia, e il loro nome italiano Stato al 2026-10-05, letta ora: Strumenti base di Gen 3: Biglietto Aurora, Eone, Magico e Mappa Stinta sono solo di terza generazione e ottenibili via evento Nintendo; con i nomi italiani, utili per i doni di Smeraldo. | SME |
| Elenco strumenti per numero d'indice (terza generazione), Pokemon Central Wiki | https://wiki.pokemoncentral.it/Elenco_strumenti_per_numero_d%27indice_(terza_generazione) | il nome italiano ufficiale di un oggetto dato il suo identificativo numerico; letta per confronto diretto sull'esadecimale e non sulla colonna decimale della pagina, che si è rivelata disallineata di un'unità rispetto all'identificativo vero verificato sul sorgente | SME |

## Le fonti sui doni segreti e sui flag delle isole, lette il 2026-09-18 per il caso Smeraldo

Nascono dal riscontro in gioco del 2026-09-18, dove i biglietti presenti nello zaino non aprivano alcuna isola al porto, e sono tutte citate in `gba-save-extraction-smeraldo/STUDIO-03-doni-segreti-e-flag-delle-isole.md`. Le prime tre sono file precisi di una decompilazione già registrata al livello 1, e stanno qui perché la riga generica su `pret/pokeemerald` non dice su quali file la si possa citare per questa questione. La quarta è un'implementazione di terzi, e vale al suo livello.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| pokeemerald, `src/script_menu.c` | https://github.com/pret/pokeemerald/blob/master/src/script_menu.c | la congiunzione fra oggetto nello zaino e flag di abilitazione in `CreateLilycoveSSTidalMultichoice`, che è la regola per cui un biglietto senza il suo flag non apre nulla Stato al 2026-10-05, già letta: Letta: gba-save-extraction-smeraldo/STUDIO-03-doni-segreti-e-flag-delle-isole.md e .claude/memory/progress.md (regola oggetto più flag in CreateLilycoveSSTidalMultichoice). | SME |
| pokeemerald, gli script di consegna dei doni | https://github.com/pret/pokeemerald/tree/master/data/scripts | `gift_aurora_ticket.inc`, `gift_old_sea_map.inc`, `gift_mystic_ticket.inc` e `cable_club.inc` accoppiano `giveitem` e `setflag` nello stesso punto, e i loro controlli d'ingresso saltano la consegna se l'oggetto è già in tasca o se il leggendario risulta già incontrato; `questionnaire.inc` mostra che i due canali si abilitano dal questionario del negozio Stato al 2026-10-05, già letta: Letta: gba-save-extraction-smeraldo/STUDIO-03-doni-segreti-e-flag-delle-isole.md; la cartella data/scripts è nel clone _notes/fonti/cloni/pokeemerald. | SME |
| pokeemerald, `include/constants/flags.h` e `include/global.h` | https://github.com/pret/pokeemerald/blob/master/include/constants/flags.h | gli identificativi dei flag, con `SYSTEM_FLAGS` a 0x860, e la posizione di `flags[]` a 0x1270 e `vars[]` a 0x139C dentro SaveBlock1 Stato al 2026-10-05, già letta: Letta: gba-save-extraction-smeraldo/STUDIO-02-box-glitch-storici-e-frontiera.md e STUDIO-03; clone _notes/fonti/cloni/pokeemerald. | SME |
| NDSEventTool.nds 1.0, mrhappyasthma | https://github.com/mrhappyasthma/NDSEventTool.nds/releases/tag/1.0 | l'iniezione degli eventi Nintendo ufficiali in un salvataggio GBA da un Nintendo DS con scheda di flash; `arm9/source/poke.cpp` distingue i due canali (`wc_inject` sulla Carta Meravigliosa, `me_inject` sul Mistery Event) e dichiara quale flag ciascuno pretende, `arm9/source/me.h` porta i dati ufficiali per lingua e `arm9/source/main.cpp` mostra che per Smeraldo italiano le sole voci offerte sono Biglietto Aurora in italiano e Biglietto Magico in inglese. Vale da conferma incrociata degli offset di SaveBlock1, perché li esprime in coordinate di sezione e non di struttura Stato al 2026-10-05, già letta: Clone _notes/fonti/cloni/2026-09-18-ndseventtool/source-1.0; citato in STUDIO-03-doni-segreti-e-flag-delle-isole.md e in .claude/memory/decisions.md. | SME |

## Le fonti sul Parco Lotta e i simboli d'oro, consegnate il 2026-09-21 per il caso Smeraldo, in parte lette il 2026-09-21

Circa quaranta indirizzi consegnati insieme dall'utente per il nuovo fronte "sette edifici, simboli d'oro, record mondiali", in coda al completamento della cartuccia. Alla data del 2026-09-21 sono lette tutte, con una sola eccezione dichiarata più sotto, e la colonna dedicata lo dice voce per voce.

L'etichetta che dichiarava le circa trenta voci Smogon dietro autenticazione è caduta, e vale registrare come, perché è il difetto che `fonti-non-recuperabili/RIFERIMENTO.md` chiama una etichetta di indisponibilità sopravvissuta alla propria causa. Nessuna di quelle pagine richiede credenziali: il recupero locale risponde duecento e il corpo dei post è nel documento, su tutte tranne una. L'etichetta era stata applicata in blocco su una supposizione e ha tenuto fuori dal progetto per settimane le fonti che più servivano, cioè quelle che dicono che cosa ha funzionato e non soltanto contro che cosa si combatte. La sola indisponibilità vera dell'insieme è la discussione numero 2246, che risponde quattrocentotré anche con uno user agent da browser perché sta in un forum archiviato, e resta catalogata come luogo dove cercare e non come fonte letta. Le voci non lette restano catalogate come luoghi dove cercare, per `fonti-non-recuperabili/RIFERIMENTO.md`, e non come fonti verificate. I thread Smogon con login richiedono credenziali dell'utente, che non si scrivono in alcun file di questo progetto: per leggerli si usa `claude-in-chrome` con l'utente che entra le proprie credenziali, o si chiede all'utente di incollare il contenuto pertinente.

Le nove pagine Bulbapedia sono state recuperate per la via dell'API MediaWiki con `tools/fetch-bulbapedia.py`, che è il canale programmatico che il servizio espone senza credenziali, e non per il recupero della pagina destinata alle persone. Stanno in `_notes/fonti/raccolte/bulbapedia-parco-lotta-2026-09-21/`, 7120 righe di wikitesto, ciascuna con la propria revisione e il momento della lettura nell'intestazione, con lo scheletro di Livello 1 accanto. Il loro contenuto misurato è entrato in `gba-save-extraction-smeraldo/STUDIO-04-parco-lotta-simboli-oro.md`, e le due fonti lette sono registrate nella tabella di `tools/build-source-map.py` con gli slug `bulbapedia-parco-lotta` e `domeassistant`, quindi compaiono in bibliografia e in `docs/mappa-fonti/`.

Le due copie del catalogo degli avversari, cioè il database dello strumento e il foglio dei massimi, sono state confrontate l'una contro l'altra il 2026-09-21 con `gba-save-extraction-smeraldo/tools/parco_lotta_spoglio_avversari.py` prima di fidarsi di entrambe, ed è l'esito che rende utilizzabile il catalogo: 882 insiemi condivisi, zero divergenze su natura, strumento, mosse e punti base. Le due differenze apparenti sono spiegate e non residue, cioè una grafia diversa sulle due sole specie il cui nome porta un simbolo di sesso, e sei voci in più nel database che sono le due squadre di Tucker, tenute lì per simulare il Cupola Lotta e prive di indice nel sorgente. Il derivato sta in `_notes/fonti/raccolte/parco-lotta-spoglio-2026-09-21/`.

Sopra entrambe sta il sorgente `pret/pokeemerald`, già registrato al livello 1, e le righe che seguono dicono su quali suoi file lo si possa citare per questo fronte, perché la riga generica non lo direbbe. Il sorgente ha chiarito in quale unità ciascun edificio conta le proprie soglie, che è ciò che rende confrontabili i sette calendari, e ha confermato voce per voce la rotazione dei venti giri della Piramide.

Una fonte in italiano è stata aggiunta il 2026-09-21 per una ragione che vale registrare, perché nasce da un errore e non da una previsione. Le fonti di questo fronte sono tutte in inglese, e i nomi degli edifici erano stati tradotti invece che verificati: quattro su sette ne erano usciti con un nome che nel gioco italiano non esiste, ed è lo stesso difetto già registrato in `CLAUDE.md` a proposito di un nome di strumento inventato in chat. La cartuccia di questo progetto è italiana, quindi una fonte in italiano sui nomi non è un di più ma un requisito, ed è la stessa `wiki.pokemoncentral.it` che il progetto usava già per i nomi degli strumenti.

Sul foglio Dropbox va registrata una correzione, perché la diagnosi data il 2026-09-21 in prima battuta era sbagliata e avrebbe fatto perdere tempo a chi la seguisse. L'indirizzo registrato era nella forma `dropbox.com/scl/fi/...`, che è quella dei collegamenti recenti, e restituiva la pagina di accesso al servizio: da qui la conclusione che mancasse il parametro `rlkey` che quella forma richiede. La conclusione era plausibile e falsa. L'indirizzo vero, trovato risalendo alla fonte che lo ospita, è nella forma vecchia `dropbox.com/s/...` e porta un identificativo completamente diverso: quello registrato non era un collegamento incompleto ma un collegamento inesistente, e nessun parametro aggiunto lo avrebbe fatto funzionare. La lezione è quella generale della gerarchia delle fonti applicata agli indirizzi: quando un collegamento non risponde, prima di dedurre che cosa gli manchi conviene tornare al documento che lo pubblica, che qui è il post Smogon della riga precedente, leggibile senza credenziali.

Una nota tecnica che vale per chiunque riprovi, perché il sintomo inganna: la verifica del certificato verso Bulbapedia fallisce dallo store di sistema di questa macchina Windows con `certificate has expired`, mentre passa con il paniere di radici di `certifi` e passa con `curl`, che ne usa uno proprio. Non è un blocco del servizio e non si aggira disattivando la verifica, che sarebbe un declassamento silenzioso della sicurezza per un sintomo che non c'entra: si usa un paniere aggiornato, ed è quello che lo strumento fa.

| Fonte | URL | Autorevole su (da verificare alla lettura) | Track |
|---|---|---|---|
| Bulbapedia, Battle Frontier (Generation III) | https://bulbapedia.bulbagarden.net/wiki/Battle_Frontier_(Generation_III) | LETTA il 2026-09-21: i tre vincoli di iscrizione validi ovunque, l'elenco chiuso delle dieci specie escluse più l'uovo (coincidente voce per voce con `gFrontierBannedSpecies[]` del sorgente), e la tabella dei sette edifici con il proprio Asso e i propri due simboli | SME |
| Bulbapedia, Battle Arena | https://bulbapedia.bulbagarden.net/wiki/Battle_Arena | LETTA per intero il 2026-10-05 dalla copia su disco (201 righe): giudizio in mente, tecnica e corpo con le soglie dell'Asso, punti battaglia per round da 1 a 15 che arrivano a 25, Greta dopo 28 e 56 vittorie con il simbolo Coraggio (argento: Heracross, Umbreon, Shedinja; oro: Umbreon, Gengar, Breloom); nulla di pertinente alla collezione | SME |
| Bulbapedia, Battle Dome | https://bulbapedia.bulbagarden.net/wiki/Battle_Dome | LETTA il 2026-09-21 nelle sezioni di meccanica: il piazzamento dei sedici concorrenti, calcolato sulla somma dei totali di statistiche base più un ventesimo del prodotto fra numero di tipi e livello massimo; il fatto che le lotte fra due avversari controllati dal calcolatore non si simulano ma si decidono a punteggio; e il criterio con cui l'avversario sceglie quali due dei propri tre mandare in campo contro la squadra iscritta, che rende la squadra in parte informazione data all'avversario | SME |
| Bulbapedia, Battle Factory (Generation III) | https://bulbapedia.bulbagarden.net/wiki/Battle_Factory_(Generation_III) | LETTA in parte il 2026-09-21: la progressione dei punti individuali degli esemplari in prestito per serie (3, 6, 9, 12, 15, 21, poi 31) e la tabella diversa dell'ultimo allenatore di ogni serie (6, 9, 12, 15, 18, poi 31). Porta inoltre due difetti dichiarati alla nona serie e sul ricaricare dopo il riposo, non ancora verificati sul sorgente e quindi VERIFICATI il 2026-11-23 sul sorgente `pret/pokeemerald`, `src/battle_factory.c` righe 744-756 e 396 (clone locale) | SME |
| Bulbapedia, Battle Palace | https://bulbapedia.bulbagarden.net/wiki/Battle_Palace | LETTA il 2026-09-21, ed è la fonte più densa delle nove: la tripartizione delle mosse in attacco, difesa e supporto, e la tabella completa con cui ciascuna delle venticinque nature sceglie la categoria sopra e sotto la metà dei punti salute. Estratta con `gba-save-extraction-smeraldo/tools/parco_lotta_estrai_tabelle.py`; RILETTO il 2026-11-04 dopo l'avviso del controllo: la revisione 4651157 del 2026-10-20 aggiunge solo la spiegazione dei messaggi di preferenza del Pokémon in lotta, che non cambia la guida del Parco Lotta | SME |
| Bulbapedia, Battle Pike | https://bulbapedia.bulbagarden.net/wiki/Battle_Pike | LETTA il 2026-09-21 nelle sezioni di meccanica: gli otto eventi equiprobabili delle sale, di cui solo quattro sono lotte, e soprattutto la tabella della stanza delle alterazioni di stato con le probabilità dichiarate, cioè iperavvelenamento 35, congelamento 25, paralisi 20, sonno 10 e scottatura 10, con le immunità di tipo e di abilità voce per voce. Chiarisce inoltre che le sale sono quattordici per serie ma che solo sette ospitano un evento, il che riconcilia la sua prosa con il contatore del sorgente. Lo stato del simbolo su questa cartuccia resta materia di `STUDIO-02` | SME |
| Bulbapedia, Battle Pyramid | https://bulbapedia.bulbagarden.net/wiki/Battle_Pyramid | LETTA il 2026-09-21 nelle sezioni di meccanica, ed è la più lunga delle nove con 1007 righe: la spoliazione degli strumenti all'ingresso, la borsa dedicata che si raccoglie dentro e sopravvive alla sfida, e la tabella dei venti giri tematici del bestiario selvatico, che il sorgente ha poi confermato voce per voce | SME |
| Bulbapedia, Battle Tower (Generation III) | https://bulbapedia.bulbagarden.net/wiki/Battle_Tower_(Generation_III) | LETTA il 2026-09-21: è il solo edificio che non aggiunge alcuna regola ai vincoli generali, il che spiega perché quasi tutte le squadre pubblicate sui forum siano squadre da Torre. Porta inoltre il vincolo di livello della modalità cinquanta, che il sorgente ha poi confermato essere un rifiuto all'iscrizione e non una penalizzazione | SME |
| Bulbapedia, List of Battle Frontier Trainers in Generation III | https://bulbapedia.bulbagarden.net/wiki/List_of_Battle_Frontier_Trainers_in_Generation_III | letta il 2026-10-05, introduzione e regole (copia su disco del 2026-09-21, revisione 4605618, 3651 righe di wikitesto): i 300 allenatori standard del Parco Lotta di Smeraldo usano tre Pokemon nei singoli, quattro nei doppi e due nei multi, con IV fissi per fascia (1-100: 3, 101-120: 6, 121-140: 9, 141-160: 12, 161-180: 15, 181-200: 18, 201-220: 21, 221-300: 31). Le tabelle degli insiemi restano consultate tramite `DomeAssistantWeb` e il foglio Smogon, che le portano in forma di tabella e concordano con zero divergenze su 882 insiemi, quindi la prosa non aggiunge una terza trascrizione. Resta su disco in `_notes/fonti/raccolte/bulbapedia-parco-lotta-2026-09-21/` | SME |
| Smogon, Gen III Battle Frontier discussion and records (thread principale) | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/ | indice della discussione comunitaria e dei record, punto di partenza per tutti i post citati sotto | SME |
| Smogon, Battle Frontier Max Stats Pokemon Database | https://www.smogon.com/forums/threads/battle-frontier-max-stats-pokemon-database.15426/ (post specifico: #post-315130) | LETTO il 2026-09-21 nella sola parte che serviva, cioè il collegamento al foglio della riga seguente. Il thread è leggibile senza credenziali, contrariamente a quanto la sezione dava per scontato per tutte le fonti Smogon: il post con il foglio sta a pagina 4 e non nella pagina che l'indirizzo del post apre | SME |
| Dropbox, EmeraldBattleFrontierComplete.xlsx e .txt | https://www.dropbox.com/s/qaujn3plwdgfadc/EmeraldBattleFrontierComplete.xlsx | LETTA il 2026-09-21, indirizzo corretto: 888 voci con specie, esemplare, natura, strumento, quattro mosse, abilità possibili, punti base, statistiche già calcolate a livello 100 e a livello 50, e i punti individuali fissi dei soli Assi; più un secondo foglio con le formazioni degli allenatori. L'indirizzo registrato in precedenza era sbagliato e non soltanto incompleto, vedi la nota sotto la tabella | SME |
| Smogon ingame, Battle Pyramid strategy dex | https://www.smogon.com/ingame/bc/battle_pyramid#mt20 | guida di riferimento alla Piramide Lotta Stato al 2026-10-05, già letta: Letta: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/battle_pyramid.md; usata in gba-save-extraction-smeraldo/STUDIO-04-parco-lotta-simboli-oro.md. | SME |
| Pastebin, guida ai sette simboli d'oro | https://pastebin.com/c796fkZT | guida completa citata dall'utente come riferimento per l'obiettivo dichiarato Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/pastebin-simboli-oro.md (letto: si, livello 3); copia in _notes/fonti/reddit/reddit-pokemonemerald-16xbd0g-2026-09-28/esterni/pastebin.com/. | SME |
| Pokemon Central Wiki, Parco Lotta (terza generazione) e le sette pagine di edificio | https://wiki.pokemoncentral.it/Parco_Lotta_(terza_generazione) | LETTA il 2026-09-21, ed è la sola fonte autorevole sui nomi italiani: i sette edifici sono Torre Lotta, Palazzo Lotta, Azienda Lotta, Piramide Lotta, Cupola Lotta, Dojo Lotta e Serpe Lotta, con i rispettivi Assi del Parco e Simboli. Porta inoltre due vincoli generali che le pagine inglesi non danno, cioè che la Cuorugiada è priva di efficacia in tutto il Parco e che lo stile di lotta è forzato su Fisso, e chiarisce che le sale della Serpe Lotta sono quattordici per serie ma solo sette ospitano un evento. Le otto pagine sono in `_notes/fonti/raccolte/pokemoncentral-parco-lotta-2026-09-21/` | SME |
| Smogon, i sei thread del Parco Lotta, letti per intero | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/ | LETTI il 2026-09-21 con `tools/fetch-smogon.py`, senza credenziali: 2427 post su sei fonti, di cui 2187 nel solo thread principale su 88 pagine. Sono autorevoli su che cosa ha funzionato nella pratica, che il catalogo degli avversari non dice: 268 post portano una squadra dichiarata e 111 di questi anche la serie con cui è stata provata. Il derivato, l'indice di Livello 1 e la tabella delle squadre ordinate per serie stanno in `_notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/`. La lunghezza di una serie è una dichiarazione di chi la scrive e non una misura, e il thread stesso lo avverte nel proprio post di apertura | SME |
| Smogon, "lol a RMT for battle frontier though" | https://www.smogon.com/forums/threads/lol-a-rmt-for-battle-frontier-though.2246/ | letta il 2026-10-05 dalla copia della Wayback Machine del 2015-09-12 (HTTP 200); dal vivo risponde ancora 403, anche a `tools/fetch-smogon.py`. È una richiesta di valutazione del 2005 di una squadra per il Parco Lotta di Smeraldo con Salamence, Suicune e Snorlax, EV dichiarati a mano e circa cento Bagon allevati per le statistiche: opinione di forum e contesto storico, nessun dato tecnico per la collezione | SME |
| Pastebin, la guida ai sette simboli d'oro e le sue sette FAQ per edificio | https://pastebin.com/c796fkZT | LETTA il 2026-09-21 insieme alle FAQ collegate, che il registro non conosceva perché sono citate solo dentro la guida: generale, Azienda, Piramide, Cupola, Torre, Dojo e Palazzo. È la fonte da cui vengono i tre difetti del gioco della sezione 12 di `STUDIO-04`, cioè i punti individuali fermi a tre alla Cupola Lotta, i punti individuali dell'Azienda Lotta legati alla serie della Torre, e la convenienza di portare al Palazzo solo mosse d'attacco. Porta anche la squadra Latios-Swampert-Metagross con gli insiemi di mosse per edificio e l'ordine di conduzione per i dieci giri della Piramide. La FAQ della Serpe Lotta è stata cancellata dal servizio. In `_notes/fonti/raccolte/guide-parco-lotta-2026-09-21/` | SME |
| pokeemerald, `src/battle_dome.c` | https://github.com/pret/pokeemerald/blob/master/src/battle_dome.c | LETTA il 2026-09-21, e conferma sul sorgente il difetto più azionabile di tutto il fronte: `CreateDomeOpponentMon` passa alla funzione dei punti individuali l'identificativo del concorrente nel torneo invece di quello dell'allenatore del Parco, quindi ogni avversario della Cupola Lotta ha tre punti individuali su ogni statistica, a qualunque punto della serie. La decompilazione lo dichiara difetto in un commento accanto alla riga. `IncrementDomeStreaks` conferma inoltre che il contatore di quell'edificio conta tornei vinti e non lotte | SME |
| pokeemerald, `src/battle_tower.c` | https://github.com/pret/pokeemerald/blob/master/src/battle_tower.c | LETTA il 2026-09-21: `sFrontierTrainerIdRanges` e `sFrontierTrainerIdRangesHard` danno l'intervallo di allenatori per numero di sfida, con la settima lotta di ogni serie che pesca dalla tabella dura; `GetFrontierTrainerFixedIvs` dà la scala dei punti individuali da 3 a 31; il confronto `monId > FRONTIER_MONS_HIGH_TIER` esclude a livello 50 i trentadue insiemi più forti; e `FillFactoryTrainerParty` usa per l'Azienda Lotta la serie di vittorie della TORRE invece di quella dell'Azienda, difetto dichiarato in un commento e attivo nel gioco pubblicato, da cui discende un vincolo di sequenza sull'ordine in cui affrontare i due edifici | SME |
| pokeemerald, `src/frontier_util.c` | https://github.com/pret/pokeemerald/blob/master/src/frontier_util.c | LETTA il 2026-09-21: `sFrontierBrainStreakAppearances` è il calendario vero degli Assi, in quattro colonne (argento, oro, passo dopo l'oro, scarto), e corregge due letture della scheda informativa di Bulbapedia; `sFrontierBrainsMons` porta le squadre degli Assi con strumenti e punti individuali fissi | SME |
| pokeemerald, `src/battle_pyramid.c` e `include/constants/battle_pyramid.h` | https://github.com/pret/pokeemerald/blob/master/src/battle_pyramid.c | LETTA il 2026-09-21: il giro della Piramide è `(serie / 7) % 20` con `TOTAL_PYRAMID_ROUNDS` pari a venti, e `ClearPyramidPartyHeldItems` è la spoliazione degli strumenti all'ingresso, cioè il vincolo più pesante dell'edificio | SME |
| pokeemerald, `src/data/battle_frontier/battle_pyramid_level_50_wild_mons.h` | https://github.com/pret/pokeemerald/blob/master/src/data/battle_frontier/battle_pyramid_level_50_wild_mons.h | LETTA il 2026-09-21: i venti gruppi di otto specie selvatiche fra cui la Piramide ruota, con livello e mosse; l'ordine coincide voce per voce con la tabella di Bulbapedia, che risulta quindi confermata | SME |
| pokeemerald, `include/constants/battle_pike.h` | https://github.com/pret/pokeemerald/blob/master/include/constants/battle_pike.h | LETTA il 2026-09-21: `NUM_PIKE_ROOMS` è quattordici, e corregge la sezione delle sfide della pagina Bulbapedia della Serpe Lotta, che ne dichiara sette; è la correzione che riconcilia le centoquaranta stanze del simbolo d'oro con le dieci serie della scheda informativa | SME |
| GitHub, taxicat1/DomeAssistantWeb | https://github.com/taxicat1/DomeAssistantWeb/ | LETTA nella sola parte dei dati il 2026-09-21, licenza MIT: 888 insiemi distinti di esemplare con natura, strumento, quattro mosse e punti base, su 376 specie, in 130 formazioni fra 302 allenatori. In `_notes/fonti/raccolte/domeassistant-2026-09-21/`. Il codice dello strumento non è stato letto, i soli otto file sotto `data/` | SME |
| Imgur, Gen 3 Battle Tower guide by u/porta-14 | https://imgur.com/a/gen-3-battle-tower-guide-by-u-porta-14-FuEakPo | guida specifica alla Torre Lotta Stato al 2026-10-05, letta ora con l'API pubblica di Imgur: album di immagini, lette in `_notes/fonti/consegne/2026-10-05-imgur-battle-tower/lettura.md` | SME |
| Smogon, thread principale, post #post-8081012 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/#post-8081012 | squadra/record citata dall'utente Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 18 #post-8454785 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-18#post-8454785 | squadra/record citata dall'utente Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 3 #post-8197535 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-3#post-8197535 | LETTA il 2026-09-21 insieme a tutte le 88 pagine del thread: è di Golden Blissey e sta nel derivato con il proprio autore accanto | SME |
| Smogon, thread principale, pagina 19 #post-8457065 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-19#post-8457065 | squadra/record citata dall'utente Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 35 #post-8744004 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-35#post-8744004 | Pokemon "sempre disponibili" da tenere pronti, secondo l'utente Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 44 #post-8823238 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-44#post-8823238 | squadra/record citata dall'utente Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 45 #post-8854987 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-45#post-8854987 | squadra/record citata dall'utente Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 45 #post-8859661 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-45#post-8859661 | squadra/record citata dall'utente Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 51 #post-9014973 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-51#post-9014973 | risorse dell'hub RBNG, da valutare se estendono lo strumento del progetto Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale (guida alla Battle Factory di JoebertIII, citata dall'utente senza ancora, di questa sessione, un indirizzo di post distinto) | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/ | guida all'Azienda Lotta | SME |
| Smogon, "lol a RMT for battle frontier though" | https://www.smogon.com/forums/threads/lol-a-rmt-for-battle-frontier-though.2246/ | squadra di riferimento, richiede login Stato al 2026-10-05, già letta: è lo stesso thread della riga del registro di Smogon letta il 2026-10-05 dalla copia Wayback del 2015 | SME |
| Smogon, "Dan's Macabre: a record breaking Gen 3 Battle Tower singles team" | https://www.smogon.com/forums/threads/dans-macabre-a-record-breaking-gen-3-battle-tower-singles-team.3651964/ | squadra da record per la Torre Lotta, richiede login | SME |
| Smogon, "Team Azure: a Gen 3 Battle Tower team" | https://www.smogon.com/forums/threads/team-azure-a-gen-3-battle-tower-team.3642308/ | squadra per la Torre Lotta, richiede login Stato al 2026-10-05, già letta: Letta: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/team-azure-a-gen-3-battle-tower-team.3642308.md (13 post, letti il 2026-09-21). | SME |
| Smogon, thread principale, pagina 40 #post-8783288 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-40#post-8783288 | squadra citata dall'utente, richiede login Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |
| Smogon, thread principale, pagina 43 #post-8815224 | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/page-43#post-8815224 | squadra citata dall'utente, richiede login Stato al 2026-10-05, già letta: Thread principale Smogon letto per intero (88 pagine, 2187 post) il 2026-09-21: _notes/fonti/raccolte/smogon-parco-lotta-2026-09-21/derivato/ e docs/mappa-fonti/smogon-frontier-thread.md. | SME |

Sotto la sezione record del thread principale l'utente segnala inoltre "un'altra miriade di link" a squadre copiabili per ogni edificio in base ai record: non ancora individuati singolarmente, da estrarre quando si legge il thread principale per intero.

## Le fonti sull'RTC dopo il cambio di pila, lette da screenshot il 2026-09-21

Irraggiungibili con `curl` (HTTP 403 diretto su entrambe, nessun reindirizzamento), lette dagli screenshot che l'utente ha consegnato (`screenshot_53.png`-`screenshot_65.png`, cartella Screenpresso). Autori conservati per una eventuale richiesta di rimozione mirata, per lo stesso principio già in vigore per Discord e per l'archivio di Reddit.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Reddit, r/PokemonEmerald, "How to actually fix/reset the Emerald RTC? \| PKHex/GB Operator" (autore Ok-Acanthisitta9247, soluzione con l'assistenza di u/Jiimmb0, confermata nei commenti da mischkewitz63, Dekiam, Ok-Meringue-8476, TheReptain, MountEchoView) | https://www.reddit.com/r/PokemonEmerald/s/bftTWDmjpf Stato al 2026-10-05, già letta: Letta dagli screenshot consegnati dall'utente (screenshot_53-65); registrato in .claude/memory/pending.md. Il collegamento Reddit /s/ risponde 403 diretto. | la procedura in dieci passi via PKHex per risincronizzare l'RTC di Smeraldo dopo il cambio di pila, senza perdere il salvataggio | SME |
| Reddit, r/Gameboy, "Resetting RTC on emerald after replacing the battery" (post originale cancellato, note di Dryja123, confronto di RipperSquid sulle tre vie alternative) | https://www.reddit.com/r/Gameboy/s/iPeYLiqFr5 | l'avviso che la combinazione a quattro tasti con L è specifica di Rubino/Zaffiro e non di Smeraldo, e le tre vie alternative (PKHex, ROM DS via slot GBA, nuova partita) Stato al 2026-10-05, già letta: Letta dagli screenshot consegnati dall'utente (screenshot_53-65); registrato in .claude/memory/pending.md. | SME |

## Le fonti sulla completezza del deposito, consegnate e lette il 2026-09-23

Cinque consegnate dal proprietario come collegamenti e una come schermate. Le quattro discussioni di Reddit sono lette dall'archivio Arctic Shift con `tools/fetch-reddit.py` e non dalla fonte viva, quindi la loro fotografia è quella dell'archivio al 2026-09-23; il grezzo sta sotto `_notes/fonti/reddit/reddit-<sub>-<id>-2026-09-23/`. Il carosello di Instagram è trascritto dalle schermate `screenshot_214.png`-`screenshot_230.png` in `_notes/fonti/consegne/2026-09-23-instagram-clorogaming-banca.md`, con il confronto contro la checklist. Autori conservati per una eventuale richiesta di rimozione mirata. Nessuna di queste è una fonte primaria: sono testimonianze di livello 5 e valgono come puntatori e come doppio controllo, e ciò che portano di nuovo va verificato prima di cambiare la checklist.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Reddit, r/PokemonHome, "Guys im so close!" (Party-Comfort1166, 2026-09-17, 58 commenti letti) | https://www.reddit.com/r/PokemonHome/comments/1wiexvz/ | testimonianza concorde di almeno sette utenti che Spinda da Diamante Lucente e Perla Splendente e da Pokemon GO non entra in HOME e va portato dalla Banca, seconda conferma indipendente di ciò che il progetto registrava; vie citate per Celebi, Deoxys, Victini e Zarude, con Zarude oggi ottenibile solo per scambio da evento e Victini per la via del DNS nella quinta generazione. DA VERIFICARE: le affermazioni su Rosso Fuoco e Verde Foglia per Switch e su un Celebi premio di completamento a ottobre, e Victini in GO, su cui due commentatori si contraddicono | PKD, EVT |
| Reddit, r/PokemonHome, "What are the rarest pokemon you can have in Pokemon home?" (Creeper_1706, 2026-09-16, 134 nodi letti) | https://www.reddit.com/r/PokemonHome/comments/1whsivx/ | lista di doppio controllo delle classi rare che la checklist potrebbe non enumerare: combinazioni di palla esclusive di HeartGold e SoulSilver, evoluti sottolivellati da scambi in gioco, esemplari di XD e di e-Reader con il Nastro Nazionale, Magearna beta, il contrassegno Game Boy, Vivillon Motivo Poke Ball. Non letti: un Google Doc sui sottolivellati, che andrebbe esportato dal proprietario. Porta anche citazioni di salvataggi scaricati, fuori perimetro | PKD |
| Reddit, r/PokemonBlackandWhite, "Mystery Gift pokemon in 2026!" (lamperouge01, 2026-09-14) | https://www.reddit.com/r/PokemonBlackandWhite/comments/1wgfaqy/ | testimonianza che la ricezione dei vecchi doni segreti di Nero e Bianco via server di replica funziona al settembre 2026 in quinta generazione, con esito incerto in quarta; il contenuto dei doni e i DNS sono in un video di Kevdog Plays non visto Stato al 2026-10-05, già letta: Scaricata e letta: _notes/fonti/reddit/reddit-pokemonblackandwhite-1wgfaqy-2026-09-23/ (post e MAPPA.md). | EVT, PKD |
| Reddit, r/PokemonHome, "Pokémon HOME full Living Form Dex as of September 2026" (Kawaii_Desu-Chan, 2026-09-17) | https://www.reddit.com/r/PokemonHome/comments/1wikysp/ | solo le categorie di un catalogo completo di forme al 2026, cioè scatole degli Alpha per gioco e i cosiddetti Legacy Alphas, da confrontare con la checklist; la sostanza è in un video del canale Blinky non visto Stato al 2026-10-05, già letta: Scaricata e letta: _notes/fonti/reddit/reddit-pokemonhome-1wikysp-2026-09-23/ (post e MAPPA.md). | PKD |
| Instagram, clorogaming, carosello sui Pokemon da trasferire prima della chiusura della Banca (circa 2026-09-19) | https://www.instagram.com/clorogaming/ | nulla in modo autorevole; sette voci da controllare, di cui una IN DISACCORDO con la checklist, cioè il Vivillon Motivo Poke Ball che il carosello dice ottenibile solo dalla Banca e la checklist per via diretta, disaccordo RISOLTO il 2026-09-23 a favore del carosello sul verificatore e su Serebii, come registrato in `pending.md`, e una nuova, cioè le distribuzioni della Banca con il Classic Ribbon | PKD |
| PokePC, living dex in linea, riletto il 2026-09-23 | https://pokepc.net/livingdex | aggiornamento della voce già registrata: è ora un'applicazione nuova con i dati incorporati nell'HTML e leggibili da programma, le sette disposizioni sono le stesse e quella usata dal confronto conta ancora 1387 voci; il tracciatore classico ha chiuso le iscrizioni il 2026-09-22 con la release v3.20.0, e i dati vivi vengono verosimilmente da `pokepc/dataset`, aggiornato lo stesso giorno, quindi il confronto sul classico può invecchiare. Copie della pagina viva in `_notes/fonti/raccolte/pokepc/2026-09-23-livingdex-live-*.html` | PKD |

## Le fonti sulle voci speciali, consegnate il 2026-09-25

La pagina è stata indicata dal proprietario per le schede delle voci del Pokewalker. La pagina viva risponde a `curl` con la verifica anti-bot di Cloudflare, sia sull'indirizzo normale sia sul testo grezzo, quindi è stata letta, per la seconda via di `fonti-non-recuperabili/RIFERIMENTO.md`, da un archivio pubblico. La copia usata è quella della Wayback Machine del 2026-08-22, ed è salvata in `_notes/fonti/consegne/2026-09-25-bulbapedia-pokewalker-wayback-20260822000650.html`. Ciò che se ne ricava va citato come tratto dall'archivio a quella data.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Bulbapedia, List of Pokémon found through the Pokéwalker, copia della Wayback Machine del 2026-08-22 | https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_found_through_the_Pok%C3%A9walker | per ciascuna posizione del Pokewalker: area, gruppo, sesso, condizione di sblocco, livello, passi, rarità e strumento tenuto. Le 162 voci della tabella del verificatore vi trovano tutte la loro riga per specie, corso e livello, e alimentano `pokedex-home-completo/SCHEDE-ESCLUSIVI.md`. Per i nomi inglesi due corsi si scrivono «Icy Mountain Rd.» e «Winner's Path» | PKD, EVT |

## Le fonti sull'Azienda Lotta e sullo scambio fra GBA e Switch 2, consegnate e lette il 2026-09-28

Il proprietario ha consegnato le fonti che usa per l'Azienda Lotta di Smeraldo insieme a un proprio ragionamento, salvato con il nome mascherato in `_notes/fonti/consegne/2026-09-28-azienda-lotta/logica-ottimizzata.md`, e un video su uno scambio fra Rosso Fuoco e Switch 2. I post Reddit sono stati letti dall'archivio Arctic Shift con `tools/fetch-reddit.py`, la pagina Bulbapedia dalla copia della Wayback Machine del 2026-08-22, perché la pagina viva risponde 403, e i video dalle trascrizioni automatiche scaricate con `yt-dlp`. Il ragionamento del proprietario è stato verificato sul sorgente di pokeemerald, clone superficiale al commit `c925b84` del 2026-09-26 in `_notes/fonti/cloni/pokeemerald`, e l'esito punto per punto sta in `_notes/fonti/consegne/2026-09-28-azienda-lotta-verifica-sorgente.md`. La tesi principale è confermata e precisata: gli IV degli allenatori ordinari si leggono dalla serie attuale della Torre Lotta al livello 50, nella stessa modalità singola o doppia, e non dal record; il numero si azzera iniziando una sfida nuova nella Torre senza serie attiva, non con un ritiro a metà serie. È smentita invece la prima ipotesi della consegna, che il record contasse.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| pokeemerald, `src/battle_factory.c`, `src/battle_factory_screen.c` e `FillFactoryFrontierTrainerParty` in `src/battle_tower.c` | https://github.com/pret/pokeemerald/blob/master/src/battle_factory.c | LETTA il 2026-09-28: IV degli allenatori ordinari da `towerWinStreaks[modo][LV50]/7` e non dalla serie dell'Azienda (`battle_tower.c:1834-1847`); Nolan da `factoryWinStreaks` con due round in avanti, 15 e 31 IV; `sFixedIVTable` del draft 3, 6, 9, 12, 15, 21, 31; fasce degli scambi 15, 22, 29, 36, 43, con il draft che conta come scambio e l'incremento alla vittoria successiva; esemplari elevati con set e IV del round successivo; lettura oltre la tabella al round 9 e riposo che riduce gli IV al valore di Attacco. Chiude il da verificare della riga Bulbapedia del 2026-09-21 | SME |
| Bulbapedia, Battle Factory (Generation III), copia della Wayback Machine del 2026-08-22 | https://bulbapedia.bulbagarden.net/wiki/Battle_Factory_(Generation_III) | LETTA per intero il 2026-09-28: le due tabelle IV, la tabella degli scambi, il bug della Torre, Nolan due round avanti, il bug degli IV del round 9 e il riposo; i due difetti sono CONFERMATI sul sorgente | SME |
| Reddit, r/stunfisk, "Pokémon Emerald Battle Factory: To the Top!" (Wildcat_Formation, 2021-01-22) | https://www.reddit.com/r/stunfisk/comments/l2pk83/ | LETTA il 2026-09-28 da Arctic Shift: strategia di squadra per tipo, significato delle frasi dello scienziato, bug della Torre e regola dei 15 scambi, coerenti con il sorgente | SME |
| Reddit, r/PokemonEmerald, 1hvy404 e 1j8sf9v (2025) | https://www.reddit.com/r/PokemonEmerald/comments/1hvy404/ e https://www.reddit.com/r/PokemonEmerald/comments/1j8sf9v/ | LETTE il 2026-09-28 da Arctic Shift, la seconda riletta il 2026-10-06 (tre commenti, in disaccordo sul livello libero; ha ragione quello per cui conta solo la serie del livello 50): testimonianze su serie attuale e non record, e sulla Torre al solo livello 50; confermate dal sorgente | SME |
| Reddit, r/PokemonEmerald, "Battle Frontier Information & Resource Compendium" (ValentinoPokemon, 2023) | https://www.reddit.com/r/PokemonEmerald/comments/16xbd0g/ | LETTA il 2026-09-28 da Arctic Shift: indice delle risorse, da cui sono state lette le pastebin di Werster, di Valentino e di Exarion | SME |
| Reddit, r/PokemonEmerald, "Advanced techniques for the Battle Pike" (Snicker40, 2023) | https://www.reddit.com/r/PokemonEmerald/comments/15u8o9w/ | LETTA il 2026-09-28 da Arctic Shift: le otto stanze della Battle Pike, i quattro indizi della dama con due esiti ciascuno, e vincoli empirici sullo stato della squadra che l'autore dichiara non verificati sul codice | SME |
| Pastebin, "Battle Factory IVs (updated 2023)" (Exarion) | https://pastebin.com/khTDyatY | LETTA il 2026-09-28: IV del draft per round con elevati e anomalie dei round 8 e 9; coerente con il sorgente salvo il quarto e il quinto elevato del round 9, che il sorgente dà a 31 | SME |
| Calcolatore dei danni, fork di KABoissonneault | https://kaboissonneault.github.io/turskain.github.io/ | LETTO il 2026-09-28: fork con licenza MIT di turskain, a sua volta fork del calcolatore di Honko; 882 set dell'Azienda in `js/data/setdex_rse.js` con indice pari a `FRONTIER_MON` più uno, campo "IV Tier" che imposta tutti gli IV a quel valore; tre set controllati a campione coincidono con `battle_frontier_mons.h`. Sorgente in github.com/KABoissonneault/turskain.github.io | SME |
| Dropbox, EmeraldBattleFrontierComplete.xlsx, collegamento `scl/fi` con `rlkey` | https://www.dropbox.com/scl/fi/vd8o0yarnwpvn0dodb4bd/EmeraldBattleFrontierComplete.xlsx?rlkey=uu0i23o648p7klsummu9ihjtk&dl=1 | LETTO il 2026-09-28: con `dl=1` scarica lo stesso file letto il 2026-09-21, identico byte per byte; le statistiche al livello 50 sono calcolate con 31 IV, quindi il foglio serve a identificare il set e non a leggerne le statistiche reali | SME |
| Foglio OneDrive del video di LRXC, "Level 50 Round 1- Round 15" | https://1drv.ms/x/c/565a57df3b251b95/EZUbJTvfV1oggFaWAQAAAAABN3sXNAmnjeexCyg1bKgWPg | LETTO il 2026-09-28 dalla copia scaricata dal proprietario, `_notes/fonti/consegne/2026-09-28-LRXC-Level-50-Round-1-Round-15.xlsx`, e verificato con `gba-save-extraction-smeraldo/tools/parco_lotta_confronta_lrxc.py`: scheda Pokémon con i set 372-881, cioè il bacino del livello libero, 510 su 510 identici a `battle_frontier_mons.h`, con i due set numero 10 scritti `X` in numero romano; stile per mossa 504 su 510 concordi con `sMoveStyles`, con sei errori; velocità a livello 50 con 31 punti, 505 su 508; tipi errati per Electrode 1 e Cradily 1. Le undici celle sono corrette nella copia locale `…-CORRETTO.xlsx` e descritte nell'errata per l'autore `_notes/fonti/consegne/2026-09-28-LRXC-errata-for-author.md`. Al livello 50 non copre le lotte 1-21 e include 32 set che lì non escono. Scheda Trainers identica al sorgente per tutti i 300 allenatori, ma all'Azienda non serve, perché le squadre avversarie non dipendono dall'allenatore. Rapporto in `_notes/fonti/consegne/2026-09-28-LRXC-confronto-sorgente.txt` | SME |
| Foglio Google «Emerald Frontier» di Donly Phans, dal canale Discord dell'Azienda Lotta | link mandato da Wildcat il 2026-11-24 nel canale, non trascritto; copia locale `_notes/fonti/consegne/2026-11-24-discord-emerald-frontier/Emerald-Frontier-2026-11-24.xlsx` (SHA-256 `3e1e3464…6c710bb7`) | LETTO il 2026-11-27 dalla copia locale e confrontato con il sorgente di pokeemerald da `gba-save-extraction-smeraldo/tools/parco_lotta_confronta_lrxc.py`: schede «Pokémon» (Livello Aperto) e «50s Rd 1-3» (livello 50, lotte 1-21), 771 set distinti, 768 identici al gioco; 3 tipi sbagliati, 9 velocità arrotondate, 1 stile sbagliato, 13 celle in tutto, più la stessa cella di stile nelle due copie della scheda; scheda Trainers identica in 300 allenatori su 300. Segnalati gli errori nel canale il 2026-11-30, il curatore ha scritto il 2026-12-01 di averli corretti nel foglio principale; RILETTO il 2026-12-01 dall'esportazione pubblica in xlsx dello stesso foglio (link di Wildcat, `_notes/fonti/consegne/2026-12-01-emerald-frontier-aggiornato/`, SHA-256 `8492b505…`): 771 set su 771 identici al gioco, anche per stile e velocità, 300 allenatori su 300. Autorevole sui set dell'Azienda Lotta di Smeraldo, senza errori noti (`GUIDA-PARCO-LOTTA.md`, sezione 4) | SME |
| YouTube, BlueBoyPhin, «13 Obscure Pokemon Facts You DONT Know» (2026-11-26) | https://www.youtube.com/watch?v=GEAKkJa5_bo | sottotitoli automatici inglesi LETTI il 2026-11-27 con `yt-dlp`, copia in `_notes/fonti/consegne/2026-11-27-video-celebi/`; indicato dal proprietario. Il fatto usato, il Celebi della GS Ball di Cristallo con la Baccamiracolo nel 2% dei casi, è confermato da pokecrystal (`celebi.asm`, `IlexForest.asm`, `engine/battle/core.asm`); il resto del video non è verificato (ADR-151) | PKD |
| YouTube, Methodical, «These Shinies are About to Become Impossible» (2026-11-15) | https://www.youtube.com/watch?v=q1txaHAI8ng | sottotitoli automatici inglesi LETTI per intero il 2026-11-30 con `yt-dlp` da un agente delegato, copia in `_notes/fonti/consegne/2026-11-30-video-shiny-bank/`; indicato dal proprietario senza collegamento e riconosciuto per titolo e data, quindi l'identificazione è la migliore corrispondenza e non una certezza. Confronto con la collezione del 2026-11-30 (`dopo-20261130-giro18.json`, 8759 esemplari): Celebi cromatico della Console Virtuale, Tipo Zero e Silvally cromatici, Poipole e Naganadel cromatici, Mew cromatico, Darkrai cromatico, i Pokémon di N e i doni di scambio con nome già presenti; il Rattata di Alola cromatico manca solo con l'origine dei giochi del 3DS: come cromatico resta ottenibile dopo la chiusura, dallo scambio di Let's Go e da Pokémon GO, secondo la misura sistematica dello stesso giorno (`tools/pkhex-cromatici-solo-3ds/`, `pokedex-home-completo/data/cromatici-solo-3ds.json`), che trova 28 cromatici ottenibili solo dai giochi del 3DS, tutti già nella collezione. Zarude, Chien-Pao e Shaymin cromatico non dipendono da Bank. Livello 4 | PKD |
| Buried Relic, Emerald Battle Frontier Sets | https://buriedrelic.neocities.org/pages/emerald_battle_frontier_sets | LETTA il 2026-09-28 con `curl`: strumento di consultazione che dalla classe e dal nome di uno dei 300 allenatori del Parco Lotta elenca i set che può schierare, fra gli 882 condivisi, con le statistiche al livello 50 o 100; indicato dal proprietario fra gli strumenti dell'Azienda Lotta, ma all'Azienda l'elenco per allenatore non si applica, verificato su `GenerateOpponentMons` in `battle_factory.c`: vale per la Torre, la Cupola e gli altri edifici | SME |
| YouTube, LRXC, "The Official Pokemon Emerald Battle Factory Guide" (2023-09-27) | https://www.youtube.com/watch?v=kMAyGfeFTOw | trascrizione automatica LETTA il 2026-09-28: tabelle IV, elevati al round 4 con 15 scambi, due esemplari perfetti al round 6 con 22 scambi, bug del round 9; coerente con il sorgente | SME |
| YouTube, Magpie Labs, "This Is Why Emerald Factory Streaks Are So Long" (2025-11-12) | https://www.youtube.com/shorts/OtC2H86sNh0 | trascrizione LETTA il 2026-09-28: conta la serie della Torre al livello 50, in singole o in doppie secondo la modalità; il consiglio di ritirarsi è impreciso, perché il ritiro non azzera il numero | SME |
| YouTube, Kevdog Plays, "Trading Pokémon from GBA to Nintendo Switch is HERE!" (2026-09-24) | https://www.youtube.com/watch?v=44U2WXd8SfM | trascrizione LETTA il 2026-09-28: scambio fra un Rosso Fuoco su GBA SP reale e Rosso Fuoco su una Switch 2 non modificata, con un adattatore GB-Link collegato al PC, una pagina web che pilota una scheda ESP32-S3 con firmware bridge nella sessione LDN della Switch, e le `prod.keys` caricate nella pagina; modalità da PC con file .pk3. Crediti dichiarati Starlark, raf5376, Lorenzooone; firmware github.com/GB-Link/GBLink-Firmware. Lo scambio con Rubino, Zaffiro e Smeraldo reali è solo promesso. Da verificare dove finiscano le `prod.keys` | LDN, PKD |

## Le fonti sulla chiusura di Bank, consegnate il 2026-09-29 per il Pokédex completo

Consegnate dal proprietario il 2026-09-29 con uno scopo dichiarato: controllare se allo stato del progetto manca qualcosa, per non lasciare indietro neanche una specie. Sono 21 video e la playlist quotidiana «Pokémon Bank Countdown», elencati in `_notes/fonti/consegne/2026-09-29-video-chiusura-bank/LISTA.md`. Si leggono dalle trascrizioni automatiche, scaricate con `yt-dlp` e ripulite con `tools/vtt-to-text.py`, e le trascrizioni stanno in `testo/` della stessa cartella. Il download ha ricevuto da YouTube risposte 429 ripetute ma si è concluso per tutti i 48 video. Una voce LETTA è stata letta per intero, dall'agente o da un agente delegato; una voce FILTRATA è stata ridotta alle affermazioni pertinenti da un modello locale con `tools/estrai-affermazioni-ollama.py`, e di quelle soltanto le affermazioni che cambiano lo stato sono state verificate sulla trascrizione e sulla libreria, quindi il resto della trascrizione non è letto nel senso pieno. Ogni affermazione dei video che cambia lo stato del progetto è stata verificata sul verificatore prima di essere scritta, e i punti del sorgente usati sono in fondo alla tabella.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| YouTube, «Get These UNIQUE Pokemon (Before You CAN'T)» | https://www.youtube.com/watch?v=Hh4GdQsZVEY | trascrizione LETTA il 2026-09-29. Elenco di esemplari unici per provenienza: Ombra di Colosseum e XD con il fiocco Nazionale, Monte Battaglia, dischi bonus, i giochi Ranger (Manaphy, Riolu con Sferapulsar, Darkrai, Heatran con Eruzione, Shaymin, Deoxys), le Rovine di Sinjoh, il Dream Radar, le demo di Rubino Omega e Zaffiro Alpha e di Sole e Luna (Greninja con Morfosi), il Celebi della Sfera GS in Cristallo per Console Virtuale. Livello 4: orienta, i fatti si verificano altrove | PKD |
| YouTube, «Nobody Ever 100% Completed Pokémon Gen 2» | https://www.youtube.com/watch?v=WpzBESzjLs8 | trascrizione LETTA il 2026-09-29. Decorazioni di Oro, Argento e Cristallo e premi di Pokémon Stadium; per il catalogo tocca solo i premi di Stadium, già in `SCHEDE-EVENTI-GB.md`. Livello 4 | PKD |
| YouTube, Nintendof, «My Gen 1 Pokémon Bank Plans Before Bank Shuts Down» | https://www.youtube.com/watch?v=zUv9dZ7B2Ks | trascrizione LETTA il 2026-09-29. Blu giapponese (Jynx selvatico, scambi di Haunter e Graveler, già in `CENSIMENTO-SCAMBI.md`), Stadium giapponese con un identificativo diverso, cromatici di prima generazione, il Mew ufficiale della Console Virtuale come solo Mew di prima generazione accettato da HOME. Livello 4 | PKD |
| YouTube, Nintendof, «My FINAL Pokémon Bank Plan Before it Shuts Down» | https://www.youtube.com/watch?v=rl31AqSOhto | trascrizione LETTA il 2026-09-29. Zeraora e Marshadow da evento con l'exploit DNS, i premi di Stadium giapponese con identificativo 1999, cromatici dei leggendari su cartuccia. Livello 4 | PKD |
| YouTube, Capsule the Collector, «Using the 3DS's Secret Feature to Officially Get IMPOSSIBLE Pokémon Before Pokémon Bank Shuts Down!» | https://www.youtube.com/watch?v=oDQmsNTEBLQ | trascrizione LETTA il 2026-09-29. Il Trasferitore registra come gioco d'origine quello da cui si trasferisce, quindi un esemplare di seconda generazione passato in Giallo per Console Virtuale risulta di Kanto in prima generazione. Fatto di provenienza, da verificare sulle mutazioni del Trasferitore in `CATENA-DI-TRASFERIMENTO.md`. Livello 4 | PKD |
| YouTube, Pain Pro Games, «EVERYTHING You Need To Do Before Pokemon Bank Shuts Down Forever!» | https://www.youtube.com/watch?v=YiSsHpkg4rE | trascrizione LETTA il 2026-09-29. Poipole, Tipo Zero, Raticate di Alola con il proprio identificativo, Spinda non trasferibile da Diamante Lucente e Perla Splendente, Pikachu con berretto, Magearna da codice QR, Greninja con Morfosi non scambiabile nella GTS di HOME, Celebi della Sfera GS, Mew della Vecchia Mappa, Jirachi di Wishmaker e di Channel, Manaphy di Ranger, Shaymin e Darkrai con l'exploit DNS, Victini, Genesect. Livello 4 | PKD |
| YouTube, Austin John Plays, «Top 20 Things to Do in Pokemon Bank NOW!» | https://www.youtube.com/watch?v=PY0p0zWsRt4 | trascrizione LETTA il 2026-09-29. Mette al primo posto Spinda, per la stessa ragione del video precedente, e rimanda come fonte principale al post di electroswingmix su r/PokemonHome e al proprio foglio, già in questo registro nel corpus della collezione. Livello 4 | PKD |
| YouTube, «Shiny Hunting Type Null Before Pokemon Bank Shuts Down» | https://www.youtube.com/watch?v=0PnkEHD4xKI | LETTA per intero da un agente il 2026-09-30: diretta su Tipo Zero cromatico, Poipole, Spinda, Mew, Celebi e Jirachi, specie già coperte. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 164 days left» | https://www.youtube.com/watch?v=1FsptgcqyB0 | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: affermazioni già coperte dal progetto. Livello 4 | PKD |
| YouTube, «The Complete Pokemon Bank Checklist - What to Transfer Before It's Gone» | https://www.youtube.com/watch?v=6cKYzA-96cg | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Ha portato al Pikachu con Surf di Ultrasole e Ultraluna, verificato su `Encounters7USUM.cs` riga 39 e da produrre; conferma Spinda, il Greninja con Morfosi e il Mew GF. Livello 4 | PKD |
| YouTube, «OpenHome: The Future of Pokemon Bank? (il proprietario: interessante)» | https://www.youtube.com/watch?v=9xTYV5hrSmo | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: OpenHome come strumento di terze parti per spostare esemplari fra generazioni; nessun fatto nuovo sulla catena ufficiale. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 167 days left» | https://www.youtube.com/watch?v=A8wJtebJOP0 | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 169 days left» | https://www.youtube.com/watch?v=AehwFNxuE5Q | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Can we complete EVERY Pokedex before Pokemon Bank CLOSES?!?!» | https://www.youtube.com/watch?v=CPK2oF9bCJc | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 155 days left» | https://www.youtube.com/watch?v=E7gyFtQHAJM | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokemon Bank is Shutting Down... Here's What I'm Gonna Do About it» | https://www.youtube.com/watch?v=G94WxHFfN5A | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Cacce ai cromatici e provenienze; conferma Spinda, nessuna specie nuova. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 165 days left» | https://www.youtube.com/watch?v=Gu-ncCDH7oQ | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 178 days left» | https://www.youtube.com/watch?v=J44tMB1ytzw | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 161 days left» | https://www.youtube.com/watch?v=J6xARhpJU2s | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 177 days left» | https://www.youtube.com/watch?v=K7kg7W1-Kmg | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 170 days left» | https://www.youtube.com/watch?v=OkhFwsrd4sw | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «My Gen 3 Pokémon Bank Plans Before Bank Shuts Down» | https://www.youtube.com/watch?v=PdiZQVSuvuk | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Ha portato alla lacuna delle Ombre giapponesi dell'e-Reader di Colosseum, Togepi, Mareep e Scizor, verificata su `Encounters3Colo.EReader`; il disco bonus e il Monte Battaglia sono già coperti. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 174 days left» | https://www.youtube.com/watch?v=QeDMQHxW3gg | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: affermazioni già coperte dal progetto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 172 days left» | https://www.youtube.com/watch?v=QilZJexCeqs | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «EVERYTHING I'VE SAVED BEFORE POKÉMON BANK SHUTS DOWN» | https://www.youtube.com/watch?v=R4oebXZTVo4 | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Ha portato, con altri tre, ai doni di Stadium giapponese con identificativo 1999, prodotti in `_notes/lotti/lotto-doni-gb/`. Livello 4 | PKD |
| Discord, PRET, `pokered`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/pret-pokered.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/pret-pokered.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, PRET, `pokecrystal`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/pret-pokecrystal.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/pret-pokecrystal.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, PRET, `pokefirered`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/pret-pokefirered.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/pret-pokefirered.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, PRET, `pokeruby`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/pret-pokeruby.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/pret-pokeruby.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, PRET, `gen-3-help`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/pret-gen-3-help.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/pret-gen-3-help.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, GBAdev, `documentation`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/gbadev-documentation.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/gbadev-documentation.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, GBAdev, `hardware`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/gbadev-hardware.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/gbadev-hardware.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, GBAdev, `asm`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/gbadev-asm.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/gbadev-asm.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, Glitch City, `glitch-documentation-archive`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/GlitchCity-glitch-documentation-archive.json` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/GlitchCity-glitch-documentation-archive.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Discord, Glitch City, `glitch-general`, esportato dal proprietario il 2026-09-30 | `_notes/fonti/discord/dce/GlitchCity-glitch-general.json.gz` | FILTRATA il 2026-10-01: ridotto con `tools/read-chat-export.py` alle parole su banca, deposito, trasferimenti e distribuzioni, in `_notes/fonti/discord/filtrati-2026-10-01/GlitchCity-glitch-general.md`, e filtrato con `tools/estrai-affermazioni-ollama.py --chat`, estratto in `_notes/fonti/discord/estratti/`. Nessuna distribuzione mancante; conferme di ciò che il progetto sa. Livello 5 | PKD |
| Bulbapedia, Pokémon Bank, copia della Wayback Machine del 2026-09-08 | https://web.archive.org/web/20260908201948/https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Bank | LETTA il 2026-10-01 per la capienza: la banca tiene fino a 3000 esemplari in 100 box da 30. È il vincolo che fa svuotare la banca verso il deposito a metà della roadmap di `COPIE-PER-HOME.md`. Livello 2 | PKD |
| YouTube, «Pokémon Bank Countdown - 150 days left» | https://www.youtube.com/watch?v=_xmsvXvI878 | LETTA per intero il 2026-09-30, aggiornamento della playlist a quel giorno: diario di caccia a Heatran cromatico, nessuna affermazione pertinente. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 176 days left» | https://www.youtube.com/watch?v=1iSlRr5AGug | LETTA per intero il 2026-10-05 dai sottotitoli (`_notes/fonti/consegne/2026-10-05-countdown/testo/`), aggiornamento della playlist a quel giorno: diario di caccia a Lugia cromatico in Oro della Virtual Console, nessuna affermazione pertinente. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 156 days left» | https://www.youtube.com/watch?v=pOOr_h9vxUI | LETTA per intero il 2026-10-05 dai sottotitoli (`_notes/fonti/consegne/2026-10-05-countdown/testo/`), aggiornamento della playlist a quel giorno: catena SOS per Elgyem cromatico, nessuna affermazione pertinente. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 149 days left» | https://www.youtube.com/watch?v=PLEtCZNyXFE | LETTA per intero il 2026-10-05 dai sottotitoli (`_notes/fonti/consegne/2026-10-05-countdown/testo/`), aggiornamento della playlist a quel giorno: caccia a Heatran cromatico, nessuna affermazione pertinente. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 148 days left» | https://www.youtube.com/watch?v=S8i_zfy-hNc | LETTA per intero il 2026-10-05 dai sottotitoli (`_notes/fonti/consegne/2026-10-05-countdown/testo/`), aggiornamento della playlist a quel giorno: caccia a Heatran cromatico, nessuna affermazione pertinente. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 147 days left» | https://www.youtube.com/watch?v=LOnVPtymU_U | LETTA per intero il 2026-10-05 dai sottotitoli (`_notes/fonti/consegne/2026-10-05-countdown/testo/`), aggiornamento della playlist a quel giorno: orde di Whismur in Rubino Omega; ribadisce che Spinda entra in HOME solo da un gioco di settima generazione o precedente, già verificato sulla libreria e coperto dai lotti. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 146 days left» | https://www.youtube.com/watch?v=A87svCVON24 | LETTA per intero il 2026-10-05 dai sottotitoli (`_notes/fonti/consegne/2026-10-05-countdown/testo/`), aggiornamento della playlist a quel giorno: orde di Spinda cromatico in Rubino Omega, nessuna affermazione nuova. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 145 days left» | https://www.youtube.com/watch?v=5ERkLBuLcB4 | LETTA per intero il 2026-10-05 dai sottotitoli (`_notes/fonti/consegne/2026-10-05-countdown/testo/`), aggiornamento della playlist a quel giorno: orde di Spinda cromatico in Rubino Omega, nessuna affermazione pertinente. Livello 4 | PKD |
| Reddit r/PokemonHome, «List of Unobtainable Pokemon?» (TheIncredibleCarrot, 1vufyxe) | https://www.reddit.com/r/PokemonHome/comments/1vufyxe/list_of_unobtainable_pokemon/ | LETTA per intero il 2026-10-06 da Arctic Shift con 48 commenti (`_notes/fonti/reddit/reddit-pokemonhome-1vufyxe-2026-10-06/`); era uno dei due link brevi di `3ds-related/pokemon-home-collection-manipulation.txt`, rimosso con T16 <!-- ref-assente -->. Nessuna specie mancante: Victini, Diancie e Genesect sono già nelle copie; il resto riguarda cromatici e allenatore proprio, fuori dal profilo di ADR-096; conferma che il Mew 8F cromatico è illegale, coerente con l'esclusione di `EVT-2-0006`. Livello 4 | PKD |
| Reddit r/PokemonHome, guida alle collezioni di HOME, versione aggiornata (1vtj5hf) | https://www.reddit.com/r/PokemonHome/comments/1vtj5hf/guide_on_pokemon_home_collections_updated_version/ | già letta e censita (corsa `reddit-pokemonhome-1vtj5hf-2026-09-08`); era il secondo link breve di `3ds-related/pokemon-home-collection-manipulation.txt`, rimosso con T16 il 2026-10-06 <!-- ref-assente -->. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 151 days left» | https://www.youtube.com/watch?v=S7TgAkeowwg | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 171 days left» | https://www.youtube.com/watch?v=U-lIHaBGw7w | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «How to easily RNG Manipulate Shadow Shiny Pokémon for Ribbon Master in Pokémon Colosseum (per la sfida dei fiocchi)» | https://www.youtube.com/watch?v=VoPHz3aVwr0 | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Manipolazione del generatore in Colosseum per Ombre cromatiche, per la sfida dei fiocchi; metodo, nessuna voce nuova. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 158 days left» | https://www.youtube.com/watch?v=XH_LzRDkkkM | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 153 days left» | https://www.youtube.com/watch?v=ZrvJ3JzUnkc | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 160 days left» | https://www.youtube.com/watch?v=_FXNxbXja3I | LETTA per intero da un agente il 2026-09-30: diario di caccia ai cromatici, specie già coperte. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 162 days left» | https://www.youtube.com/watch?v=dHxJzcvZqx8 | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Conferma il Greninja con Morfosi della demo di Sole, prodotto il 2026-09-30. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 154 days left» | https://www.youtube.com/watch?v=fX0KTsgaYPc | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 180 days left» | https://www.youtube.com/watch?v=gmpbz7HpMyE | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: affermazioni già coperte dal progetto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Is Closing, I Have 6 Months to Finish Everything» | https://www.youtube.com/watch?v=iwcYV5uMFN0 | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: affermazioni già coperte dal progetto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 166 days left» | https://www.youtube.com/watch?v=k-iBITceTGE | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: affermazioni già coperte dal progetto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 173 days left» | https://www.youtube.com/watch?v=ks2vqD0r408 | LETTA per intero da un agente il 2026-09-30: diario di caccia ai cromatici, specie già coperte. Livello 4 | PKD |
| YouTube, «Pokémon Crystal - Home Living Form Dex Hardcore Nuzlocke - Part 15 - Pokemon Bank Shutdown Marathon» | https://www.youtube.com/watch?v=lsJ2YPVQzoQ | LETTA per intero da un agente il 2026-09-30: diretta di sette ore, solo osservazioni sugli scambi fra utenti dentro HOME, da verificare su fonte primaria. Livello 4 | PKD |
| YouTube, «My Gen 2 Pokémon Bank Plans Before Bank Shuts Down» | https://www.youtube.com/watch?v=r0qoepkcdYY | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Ha portato all'Uovo Strano e ai doni di Stadium 2 giapponese, prodotti in `_notes/lotti/lotto-doni-gb/`. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 152 days left» | https://www.youtube.com/watch?v=rnPnPtOdcuA | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 163 days left» | https://www.youtube.com/watch?v=tQLFv59ZHwo | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 168 days left» | https://www.youtube.com/watch?v=vO3qR1qSi0k | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 159 days left» | https://www.youtube.com/watch?v=w8JjlNs7yUY | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «All Pokémon You Need for the END of Pokemon Bank» | https://www.youtube.com/watch?v=wemD0DTUbUw | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Ha portato ai doni di taglia totem di Ultrasole (`Encounters7USUM.cs` righe 182-209), che al trasferimento tornano alla forma base e restano lacuna di esemplare a bassa priorità; conferma le Abilità speciali assegnate dal Trasferitore agli esemplari della Console Virtuale e le icone d'origine. Livello 4 | PKD |
| YouTube, «CATCH THESE POKÉMON NOW BEFORE BANK SHUTS DOWN AND THEY'RE GONE FOREVER!!» | https://www.youtube.com/watch?v=xhCnvNyNmQ8 | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: Conferma Spinda solo dalla banca, il Greninja con Morfosi e il Pikachu Cosplay non trasferibile, quest'ultimo verificato in `FormVerifier.cs` righe 45-47 e senza codice di forma nel deposito. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 157 days left» | https://www.youtube.com/watch?v=yXwhS7ABAJI | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: estratto vuoto per un limite del modello, trascrizione letta dall'agente: diario di caccia, nessuna affermazione pertinente. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 175 days left» | https://www.youtube.com/watch?v=yt2u9vR2KiQ | FILTRATA il 2026-09-30 con `tools/estrai-affermazioni-ollama.py`, estratto in `estratti/`, e le affermazioni che cambiano lo stato verificate sulla trascrizione e sulla libreria: nessuna affermazione pertinente nell'estratto. Livello 4 | PKD |
| YouTube, «Pokémon Bank Countdown - 179 days left» | https://www.youtube.com/watch?v=zmymiKuTwqk | LETTA per intero da un agente il 2026-09-30: diario di caccia ai cromatici, specie già coperte. Livello 4 | PKD |
| PKHeX.Core, `Legality/Evolutions/EvolutionGroup/EvolutionGroupHOME.cs`, righe 152-165, al commit `e15d246` | `_notes/fonti/cloni/pkhex` | LETTO il 2026-09-29: Spinda e Nincada non possono lasciare Diamante Lucente e Perla Splendente né entrarvi. Livello 3 | PKD |
| PKHeX.Core, `Legality/Verifiers/Ball/BallVerifier.cs`, riga 142, e `PersonalTable.IsPresentInGame` | `_notes/fonti/cloni/pkhex` | LETTO il 2026-09-29: Spinda non si trasferisce attraverso HOME; fra i titoli collegati a HOME è presente nei dati del solo Diamante Lucente e Perla Splendente. Livello 3 | PKD |
| PKHeX.Core, `Legality/Tables/FormInfo.cs`, `IsBattleOnlyForm`, e `Legality/Breeding.cs`, riga 141 | `_notes/fonti/cloni/pkhex` | LETTO il 2026-09-29: la sola forma di battaglia di Greninja è la 2, Ash-Greninja, mentre la 1, con Morfosi, si deposita e non si alleva; interrogata la regola su tutte le 170 forme che la checklist dichiara di sola battaglia, 29 si depositano. Livello 3 | PKD |

## Il residuo del corpus e lo studio Switch, letti il 2026-10-01

Il residuo del corpus della collezione, cioè i 2582 indirizzi che il censimento aveva soltanto catalogato, è letto con `tools/leggi-residuo-corpus.py`; gli esiti per indirizzo, con il motivo di ogni indirizzo non letto o saltato, stanno in `_notes/fonti/corpus-residuo/esiti.json`, e il riepilogo misurato è nel work log del 2026-10-01, quarta parte. Le affermazioni estratte dalla prosa sono verificate in `_notes/fonti/corpus-residuo/verifica-ot-id.md` e `affermazioni-prosa.md`, i fogli di calcolo in `fogli-forme-ignote.md`. Esito della prosa: nessuna lacuna nella collezione.

Le fonti del vecchio debito di lettura tecnico, cioè le mappe RAM di Data Crystal, i disassemblati `pokeyellow`, `pokegold`, `pokered` e `pokecrystal`, la pagina di Bulbapedia sull'esecuzione di codice, le pagine di 3dbrew sui salvataggi delle cartucce, il wiki di pokeemerald, `gameboy-spoof` e il blog del suo autore, `REONTeam/trade-corner` e `libmobile`, il riferimento di `ldn.readthedocs.io` e le guide di pomeg-letterbombers, sono lette il 2026-10-01: indirizzi, commit, istantanee della Wayback Machine e stato di ciascuna in `archivio/knowledge/sources/notes/debito-tecnico-2026-10-01.md`.

Le fonti sui regali di HOME ancora riscattabili, lette nell'estratto della ricerca del 2026-10-01, sono Serebii, https://www.serebii.net/pokemonhome/giftpokemon.shtml, e Pokémon.com, https://www.pokemon.com/us/pokemon-news/complete-pokedexes-to-earn-shiny-keldeo-and-shiny-meltan-in-pokemon-home: Livello 2 e Livello 1 per le condizioni ufficiali. Gli eventi dei giochi per Switch vengono dalla base della libreria PKHeX, Livello 3.

La raccolta dei codici QR cromatici del Pokédex di settima generazione, letta il 2026-10-02 per la pagina `_notes/qr-pokedex/index.html`: il post Reddit r/pokemon `78w0cb`, «Shiny Pokemon QR Codes for 784 Pokemon Bank Pokedex Entries», letto da Arctic Shift, che spiega come la banca componga il proprio Pokédex da quelli dei giochi collegati e rimanda a sette album Imgur con 1124 codici generati da Project Pokémon (https://projectpokemon.org/home/gallery/category/9-generation-7-qr-codes/); il video di Salted Neos `IdlKn5oJyxI`, trascritto, per la procedura dalla banca a HOME e l'elenco dei Pokémon senza alternativa. Livello 5 per il meccanismo dalla banca a HOME, che nessuna fonte primaria conferma e che la pagina fa verificare dopo il primo giorno.

Per lo studio Switch, `pokedex-home-completo/STRATEGIA-SWITCH.md`, le fonti sono le seguenti. Gli incontri dei giochi per Switch vengono dalla libreria PKHeX, clone `e15d246`, tramite `tools/pkhex-incontri-switch`: Livello 3, autorevole sugli incontri legali. Le disponibilità in Pokémon GO e nei regali di HOME vengono da `pokepc/dataset`, commit `5fd44c1`: Livello 3. Lo stato della modifica della Switch 2 al 2026-10 viene da Notebookcheck, «Switch 2: Developer unveils a universal exploit that works entirely offline», https://www.notebookcheck.net/Switch-2-Developer-unveils-a-universal-exploit-that-works-entirely-offline.1347373.0.html, e da wayayeo.org, «Can You Mod a Switch 2 Yet?», https://wayayeo.org/nintendo-switch-2-modding-early-homebrew-and-hack-news/: Livello 4, lette nell'estratto della ricerca e da rileggere per intero prima di una decisione. Il collegamento di Rosso Fuoco e Verde Foglia per Switch a HOME il 7 ottobre 2026, con la versione 4.1.0 e la capienza a 9000, viene da Nintendo Life, https://www.nintendolife.com/news/2026/09/pokemon-home-firered-and-leafgreen-compatibility-update-arrives-next-week, e da Nintendo Soup, https://nintendosoup.com/pokemon-home-support-for-pokemon-firered-leafgreen-switch-version-coming-october-7th-2026/: Livello 4, lette nell'estratto.

I video dei canali che la trascrizione sulla macchina con GPU non aveva raggiunto prima della dismissione, 89 su 517 scelti per tema, sono letti dal 2026-10-02 al 2026-10-05 attraverso i sottotitoli automatici di YouTube, scaricati con `yt-dlp` su questa macchina e convertiti con `tools/vtt-to-text.py`, e letti direttamente senza modello locale; gli estratti stanno accanto agli altri in `_notes/fonti/corpus-residuo/canali/estratti/`, e i video che non hanno un testo ricavabile, con il motivo di ciascuno, in `canali/senza-testo.json`. Lo stato per canale lo calcola `tools/stato-residuo-corpus.py`, che dal 2026-10-02 verifica davvero che ogni video scelto abbia un testo letto, invece di darlo per trascritto: la versione precedente scriveva «scelti per tema e trascritti» anche per i video senza testo. Due affermazioni nuove per la collezione sono entrate in `pokedex-home-completo/STRATEGIA-SWITCH.md`: ogni regalo di HOME si riscatta una volta per account, quindi la seconda forma di Keldeo, Enamorus e Meloetta cromatici come esemplare distinto chiede un secondo account HOME (video `NieP8AEj3qM`, `zYlgvxnpd4M`, `JdfXvfXBsBY`, Livello 4 come testimonianza di chi l'ha eseguito). Il resto conferma vie già nel censimento.

## I collegamenti scritti nei documenti del progetto e mai registrati, letti il 2026-10-06

Il 2026-10-06 il proprietario ha osservato che la dichiarazione «tutte le fonti lette» copriva questo registro, il residuo del corpus e le consegne, ma non i collegamenti scritti negli handoff, nelle note, negli studi e nelle decisioni. `tools/verifica-link-progetto.py --check` li confronta ora con il registro: sui file tracciati e sul materiale scritto sotto `_notes/` ha trovato 56 indirizzi non classificati, dopo aver tolto i falsi positivi: 54 erano fonti che non stavano qui, e sono le righe della tabella, 2 stavano qui in un'altra forma (il post `1j8sf9v`, ora aggiunto alla sua riga nella sezione dell'Azienda Lotta, e il foglio OneDrive di LRXC, che lo strumento riconosce ora dal parametro `redeem`). Gli indirizzi che non sono fonti, con il motivo di ciascuno, stanno fuori da Git in `_notes/fonti/link-non-fonti.json`. Le letture sono del 2026-10-06; dove la pagina viva rifiuta, la colonna dice da quale copia d'archivio. Le copie grezze della lettura parziale della sessione caduta stanno in `_notes/fonti/consegne/2026-10-06-link-progetto/`.

| Fonte | Link | Cosa documenta in modo autorevole, ed esito del confronto | Track |
|---|---|---|---|
| Tecnocino, trucchi di Smeraldo (2017) | https://www.tecnocino.it/2017/10/articolo/trucchi-pokemon-smeraldo-per-game-boy-advance-e-android/52563/ | letto dal vivo: codici GameShark e Xploder con il master `00006FA7 000A` / `1006F5CC 0007`. LACUNA: non contiene il blocco Action Replay `D8BAE4D9…` né l'Anti-DMA che l'analisi del 2026-08-16 gli attribuisce come conferma | SME |
| Nanotec2009, trucchi di Smeraldo (2019) | https://nanotec2009.it/2019/02/27/trucchi-pokemon-smeraldo-dove-trovarli-e-a-cosa-servono/ | letto dal vivo: stesso master Xploder della voce precedente, più `82005334xxxx` per sostituire un oggetto. LACUNA: stessa della voce precedente | SME |
| PokeTown, «Codici Xploder Smeraldo» (Dialga95, 2008) | https://www.poketown.net/public/poketown/phpbb3/viewtopic.php?f=2&t=2654 | letto dal vivo: master Xploder `00006FA7 000A` / `1006F5CC 0007` e la variante `1006AF88 0007`. LACUNA: nessun master Action Replay né Anti-DMA | SME |
| PokeTown, «Codici Xploder R.F. & V.F.» | https://www.poketown.net/public/poketown/phpbb3/viewtopic.php?f=2&t=2655 | letto dal vivo: master Action Replay italiano di Rosso Fuoco e Verde Foglia, non di Smeraldo; in comune con il blocco del progetto c'è solo la coppia `1C7B3231 B494738C`. LACUNA: il progetto la conta fra le fonti di Smeraldo | SME |
| Pokémon Central Forum, «Codici Xploder ed Action Replay (Smeraldo Ita)» (2006) | https://forum.pokemoncentral.it/threads/201/ | dal vivo 403 con verifica Cloudflare; letto dalla Wayback Machine, istantanea del 2019-11-18: codici Xploder di cervellone1982 e XGaara validi sulla ROM italiana. LACUNA: nessun `D8BAE4D9…` né Anti-DMA | SME |
| Regno delle Passioni, codici Action Replay di Smeraldo (2007) | https://regnodellepassioni.forumattivo.com/t13-pokemon-smeraldo-codici-action-replay | letto dal vivo: master `D8BAE4D9 4864DCE5` / `A86CDBA5 19BA49B3` e DMA Disable `B2809E31 3CEF5320` / `1C7B3231 B494738C`. LACUNA: coincide con il blocco del progetto solo nella prima e nell'ultima coppia, le altre due sono diverse | SME |
| Pokémon Trash, «Entrer un code sur VBA» (2013) | https://www.pokemontrash.com/club/triche/pokemon-emeraude-entrer-un-code-sur-vba-(emulation) | letto dal vivo: è la sola fonte con le otto righe identiche al blocco del progetto, etichettate «Master code + Anti DMA», Anti-DMA `A57E2EDE A5AFF3E4` / `1C7B3231 B494738C`. LACUNA: il thread chiude senza una conferma di funzionamento; consiglia l'Anti-DMA anche su emulatore, contro la nota che lo dice necessario solo sul GBA reale; avverte che su Smeraldo i codici di incontro non sempre funzionano e possono mandare in crash | SME |
| Pokémon Trash, «Comment supprimer des objets rares dans le sac» (2008, ripreso nel 2017) | https://www.pokemontrash.com/club/triche/comment-supprimer-des-objets-rares-dans-le-sac | letto dal vivo: nel 2008 un codice di cinque righe, nel 2017 il consiglio di aprire il salvataggio in PKHeX. LACUNA: la frase che la nota e l'handoff riportano fra virgolette non c'è, è una parafrasi; il thread non dice che il gioco sia Smeraldo | SME |
| GBAtemp, «Action Replay MAX GBA / Max Drive DS DUO help!» (2012) | https://gbatemp.net/threads/action-replay-max-gba-max-drive-ds-duo-help.319947/ | letto dal vivo: i driver Datel non sono firmati e non si installano da Vista in poi; la via è una macchina virtuale Windows 2000 o XP, VirtualBox sì e VMware no. LACUNA: la frase sul software e il firmware della stessa versione, che il manuale del progetto attribuisce a GBAtemp, non c'è, né i nomi di file e percorsi del driver | SME |
| Manualzilla, manuale Action Replay GBA / Max Drive DS «Duo» | https://manualzilla.com/doc/5854635/action-replay-gba---max-drive-ds-%E2%80%9Cduo%E2%80%9D?page=1 | dal vivo 403 con verifica Cloudflare; letto dalla Wayback Machine, istantanea del 2024-12-05: il manuale Datel, stesso testo della voce seguente, requisito Windows 2000 o XP. Coincide | SME |
| Codejunkies, manuale ARMAX GBA DS (PDF) | https://uk.codejunkies.com/support_downloads/ARMAX_GBA_DS_English.pdf | letto dal vivo: cartuccia inserita prima dell'accensione, mai sostituita a console accesa, firmware solo dal sito del produttore, ogni gioco richiede un codice `(M)`. Coincide; non recepito il punto sul codice `(M)` obbligatorio, pertinente al discorso del master | SME |
| Thomas Wandborg, «Action Replay Max GBA» (2010, video) | https://youtu.be/7TCf0a04I4U | senza parlato, verificato il 2026-11-03: due trascrizioni locali con `tools/trascrivi-video-cpu.py`, lingua automatica e inglese forzato, danno zero parole su 2:49, e i sei termini senza senso dei sottotitoli automatici erano rumore; il contenuto visivo non è stato guardato; dalla descrizione, una testimonianza sull'affidabilità dell'unità. Il progetto lo cita solo come collegamento, senza affermazioni | SME |
| SoCal Console Modding, Checkpoint | https://guides.socalconsolemodding.com/how-to-back-up-and-restore-game-saves-with-checkpoint/ | letto dal vivo: la procedura di Checkpoint su Nintendo Switch, percorso `SD:/switch/Checkpoint/saves/`. LACUNA: il testo di `3ds-related/appunti/installare-dump-da-godmode9.txt` la usa per i passi del 3DS, che la pagina non documenta; per il 3DS serve la documentazione di FlagBrew/Checkpoint, non letta | 3DS |
| FunkyScott47, «How to install & Play 3DS games to your 3DS Menu!» (video) | https://youtu.be/MWwTGl6IK_Q | letto dai sottotitoli automatici inglesi: installazione con GodMode9 dalla cartuccia o da `gm9/out`, CIA con FBI, cancellazione da Gestione dati, salvataggio della cartuccia da portare con Checkpoint. Coincide; la persistenza dei salvataggi sulla SD dopo la disinstallazione non è nel video | 3DS |
| Shattered, Azahar emulatore 3DS (2026) | https://shattered.io/it/azahar-emulatore-3ds/ | letto dal vivo: guida generalista di Livello 4 all'installazione di Azahar; la fonte primaria resta azahar-emu.org. Il collegamento `3ds-related/appunti/azahar-emulatore.url` è stato tolto il 2026-12-23 perché duplicava questa voce | 3DS |
| 3DS Hacks Guide, Get Started | https://3ds.hacks.guide/get-started.html | letto dal sorgente su GitHub, `hacks-guide/Guide_3DS` al commit `d0d8a392` del 2026-10-01, e confermato vivo: controllo del CFW con Select, versione di sistema, scelta del metodo. Coincide con `step02_cfw_mset9.md` | 3DS |
| 3DS Hacks Guide, Installing boot9strap (MSET9) | https://3ds.hacks.guide/installing-boot9strap-(mset9).html | letto dal sorgente, stesso commit: pagina di instradamento verso le varianti per PC, Android e iOS. Coincide | 3DS |
| 3DS Hacks Guide, Installing boot9strap (MSET9 CLI) | https://3ds.hacks.guide/installing-boot9strap-(mset9-cli).html | letto dal sorgente, stesso commit: la procedura che `step02_cfw_mset9.md` segue passo per passo. Coincide; il progetto usò MSET9 v2.1, la versione corrente è la v2.2 del 2026-09-03, il che non tocca la console già modificata | 3DS |
| 3DS Hacks Guide, Troubleshooting (MSET9) | https://3ds.hacks.guide/troubleshooting-mset9.html | letto dal sorgente, stesso commit, per sezioni: l'Errore 01 dipende dalla cartella `Nintendo 3DS` mancante o dalla SD non letta. Coincide con il log | 3DS |
| 3DS Hacks Guide, Homebrew Launcher (Ninjhax2-dx) | https://3ds.hacks.guide/homebrew-launcher-(ninjhax2-dx) | letto dal sorgente: reindirizza a una pagina 410, cioè rimossa. Coincide con `docs/strumenti-esterni.md`, che può dirlo con più precisione | 3DS |
| 3DS Hacks Guide, Homebrew Launcher (Super Skaterhax) | https://3ds.hacks.guide/homebrew-launcher-(super-skaterhax) | letto dal sorgente: reindirizza alla guida viva di boot9strap con super-skaterhax. LACUNA minore: `docs/strumenti-esterni.md` la dice nello stesso stato della precedente, che invece è rimossa | 3DS |
| Crystal Clear Injector, pacchetto JavaScript | https://inject.sigkill.tech/assets/index-zORf9oSc.js | letto dal vivo, stesso hash: il componente `3DSVCSaveView` crea un `Uint8Array(32784)` e scarica `sav.dat`. Coincide con `docs/strumenti-esterni.md` e con `tools/converti-salvataggio-vc.py` | 3DS |
| 3dbrew, Savegames | https://www.3dbrew.org/wiki/Savegames | letto dal vivo, revisione `oldid=21575`, la stessa letta il 2026-10-01 dalla Wayback Machine: DISA con FAT, AES-CTR con i keyslot, le tre generazioni della keyY. Coincide; la nota del debito tecnico la dava irraggiungibile con 403, oggi risponde | 3DS |
| Adan's Blog, feed Atom | http://www.adanscotney.com/feeds/posts/default | letto dal vivo, non più solo dalla Wayback Machine: contiene il post sullo scambio di prima generazione con il blocco di 415 byte. Coincide | BRI |
| gameboy-spoof su Bitbucket | https://bitbucket.org/adanscotney/gameboy-spoof | NON RECUPERABILE dal vivo, 404; la CDX elenca istantanee dal 2019, che la nota del 2026-10-01 dice senza contenuto e che non sono state rilette. Coincide con la nota | BRI |
| Arduino-Spoofing-Gameboy-Pokemon-Trades, di EstebanFuentealba | https://github.com/EstebanFuentealba/Arduino-Spoofing-Gameboy-Pokemon-Trades | letto il 2026-11-04 dal clone locale al commit `c91b562` del 2014-05-12: uno scambio di prima generazione simulato da un Arduino sul cavo link, con il pinout della presa a 8 bit e il generatore dei dati dell'esemplare; deriva dall'idea di Adan Scotney e da `gameboy-spoof`. La riga mancava nel registro benché il clone esistesse: emersa il 2026-11-04 dal controllo dei collegamenti | BRI |
| pokeemerald wiki | https://github.com/pret/pokeemerald.wiki.git | clone superficiale, commit `113dd58` del 2026-09-27, 235 pagine: guide al decompilato, non specifica del salvataggio. Coincide | SME, BRI |
| LDN, documentazione | https://ldn.readthedocs.io/en/latest/ | letto dal vivo: la libreria di kinnay per il protocollo wireless locale della Switch, solo Linux. Coincide | LDN |
| LDN, riferimento del modulo | https://ldn.readthedocs.io/en/latest/reference/ldn/ | letto dal vivo: `scan`, `connect`, `create_network`, `load_keys` che legge `prod.keys`. Coincide | LDN |
| Pastebin, codici dei nomi dei box di Rubino e Zaffiro | https://pastebin.com/raw/xxEDMCRW | letto dal vivo: codici di Sleipnir17 e rileyk64 che presuppongono l'esecuzione di codice già attiva. Coincide | ACE |
| pokemon-ace-notes | https://pomeg-letterbombers.github.io/pokemon-ace-notes/ | letto dal vivo e dal clone `ea6f692`: guide di esecuzione di codice per Rosso Fuoco e Verde Foglia e FAQ di Smeraldo, niente per Rubino e Zaffiro. Coincide | ACE |
| PKHeX, `EncounterGift1.cs` | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/Encounters/Templates/Gen1/EncounterGift1.cs | letto dal vivo, identico al clone `e15d246`: tipi di donatore, ID di Stadium, OT dei tour. Coincide con `SCHEDE-EVENTI-GB.md` | EVT, PKD |
| PKHeX, `EncounterGift2.cs` | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/Encounters/Templates/Gen2/EncounterGift2.cs | letto dal vivo, identico al clone `e15d246`: ID e OT di Stadium 2, OT del Pokémon Center di New York. Coincide | EVT, PKD |
| Pokébip, Evendex, distribuzioni in Giappone di seconda generazione | https://www.pokebip.com/page/jeux-video/evendex/event-japon-2g | letto dal vivo: le 17 uova dei Pokémon Center in tre serie, livello 5. Coincide su 16 consegne; RISOLTA il 2026-10-06 a favore della libreria, Growl, verificato sulla tabella degli eventi del clone pkhex e sul disassemblato di Cristallo (`evos_attacks.asm`, `egg_moves.asm`), dove Leer non c'è; la scheda ora dichiara il disaccordo. Testo originale: LACUNA: per Hoothoot (EVT-2-0156) dà Groz'Yeux, cioè Leer, dove PKHeX e la scheda danno Ruggito, cioè Growl, mentre la scheda dichiara accordo campo per campo sulle mosse | EVT |
| PokePC classic, disposizioni delle scatole | https://raw.githubusercontent.com/pokepc/classic.pokepc.net/main/src/lib/data-client/box-presets/legacy-boxpresets.min.json | letto dal vivo, identico alla copia in `_notes/fonti/raccolte/pokepc/`: 27 insiemi, sette disposizioni per HOME. LACUNA nello strumento: la docstring di `tools/confronta-livingdex-pokepc.py` lo dà come origine, mentre il documento generato viene dal clone `pokepc/dataset` | PKD |
| PokePC classic, specie e forme | https://raw.githubusercontent.com/pokepc/classic.pokepc.net/main/src/lib/data-client/pokemon/legacy-pokemon.min.json | letto dal vivo, identico alla copia locale: 1599 voci, 1025 numeri di Pokédex. Stessa LACUNA nella docstring | PKD |
| Bulbapedia, distribuzioni di Spada e Scudo | https://bulbapedia.bulbagarden.net/wiki/List_of_event_Pok%C3%A9mon_distributions_in_Pok%C3%A9mon_Sword_and_Shield | dal vivo 403 con verifica Cloudflare, anche via API; letto dalla Wayback Machine, istantanea del 2026-09-11: Zarude Papà della newsletter con codici scaduti il 31 dicembre 2021, e i codici del film scaduti il 31 marzo 2021 in Giappone e il 30 novembre 2021 in Corea. LACUNA: `STRATEGIA-SWITCH.md` attribuisce la scadenza del 31 dicembre 2021 a tutte le distribuzioni | PKD |
| Dexerto, Magearna in Leggende Z-A (2025) | https://www.dexerto.com/wikis/pokemon-legends-z-a/magearna-pokemon-legends-z-a/ | letto dal vivo: missione secondaria 195 «Restarting Magearna» a Quasartico Inc., 999 Megaframmenti, nel DLC Mega Dimension. Coincide | PKD |
| Game8, Magearna in Leggende Z-A (2025) | https://game8.co/games/Pokemon-Legends-Z-A/archives/570593 | letto dal vivo: come la voce precedente, con il prerequisito della missione principale «The Greatest Gift». Coincide | PKD |
| Newsweek, Magearna Colore Antico in HOME (2020) | https://www.newsweek.com/pokemon-home-original-color-magearna-how-get-gift-1487816 | letto dal vivo: la condizione iniziale del 2020, 890 specie presenti nelle scatole. Fonte storica: la condizione è stata cambiata, e la pagina non dice nulla della disponibilità attuale | PKD |
| Nintendo Life, Magearna Colore Antico (2020) | https://www.nintendolife.com/news/2020/03/its_now_a_little_easier_to_get_original_color_magearna_in_pokemon_home | letto dal vivo: dopo la manutenzione basta il Pokédex nazionale registrato. Coincide con la condizione che il progetto usa | PKD |
| Nintendo Wire, raid di Acquecrespe e Fogliaferrea | https://nintendowire.com/guides/pokemon-scarlet-and-violet/tera-raid-battle/walking-wake-iron-leaves-event | dal vivo 403 con verifica Cloudflare; letto dalla Wayback Machine, istantanea del 2026-02-20: quattro apparizioni, l'ultima dal 25 aprile al 6 maggio 2024. LACUNA: la riproposta dal 21 al 27 febbraio 2025 che `STRATEGIA-SWITCH.md` dà come ultima non compare in questa né nella voce seguente, ed è da confermare | PKD |
| Pokémon.com, ritorno di Acquecrespe e Fogliaferrea | https://www.pokemon.com/us/pokemon-news/walking-wake-and-iron-leaves-return-to-tera-raid-battles | letto dal vivo: la sola riproposta dal 30 aprile al 14 maggio 2023, una cattura per salvataggio. Coincide sulla via, non conferma la data del 2025 | PKD |
| Serebii, codici seriali di Spada e Scudo | https://www.serebii.net/swordshield/serialcode.shtml | letto dal vivo: le distribuzioni di Zarude in Giappone nel 2020, in Europa dal 13 novembre al 13 dicembre 2020 per il gioco di carte, e la newsletter del 2021. LACUNA: `STRATEGIA-SWITCH.md` non conta la distribuzione europea del 2020; la conclusione che Zarude non è più ottenibile regge | PKD |
| Pokémon Scarlatto e Violetto, notizie ufficiali, raid Teracristal di febbraio 2025 | https://sv-news.pokemon.co.jp/en/page/311.html | letto dal vivo il 2026-10-06: Acquecrespe in Scarlatto e Fogliaferrea in Violetto nei raid a cinque stelle dal 21 febbraio 2025 alle 00:00 UTC al 27 febbraio 2025 alle 23:59 UTC, teratipo Acqua e Psico, una cattura per salvataggio. Conferma la data che `STRATEGIA-SWITCH.md` dava senza fonte, non che sia stata l'ultima | PKD |
| Pokémon Scarlatto e Violetto, notizie ufficiali, raid Teracristal di dicembre 2025 | https://sv-news.pokemon.co.jp/en/page/402.html | letto dal vivo il 2026-10-06: la stessa coppia dal 19 dicembre 2025 alle 00:00 UTC al 4 gennaio 2026 alle 23:59 UTC, una cattura per salvataggio, e chi l'ha già catturata in un evento precedente non la cattura di nuovo. È la riproposta più recente trovata; corretto su questa `STRATEGIA-SWITCH.md`, che dava come ultima quella del febbraio 2025 | PKD |
| Serebii, evento «Walking Wake and Iron Leaves Return» | https://serebii.net/scarletviolet/teraraidbattles/event-walkingwakeandironleavesreturn.shtml | letto dal vivo il 2026-10-06: elenca tre periodi, dal 26 aprile al 6 maggio 2024, dal 21 al 27 febbraio 2025 e dal 19 dicembre 2025 al 4 gennaio 2026. Coincide con le due pagine ufficiali precedenti; il ritorno del 2023 sta nella voce di Pokémon.com | PKD |
| Pokémon Central Wiki, Acquecrespe | https://wiki.pokemoncentral.it/Acquecrespe | letto dal vivo: n. 1009, solo Scarlatto, solo da raid Teracristal a evento, assente in Leggende Z-A. Coincide | PKD |
| Pokémon Central Wiki, Fogliaferrea | https://wiki.pokemoncentral.it/Fogliaferrea | letto dal vivo: n. 1010, solo Violetto, solo da raid Teracristal a evento. Coincide | PKD |
| Project Pokémon, «426 unique ROCKS METANG Emerald Save File» (SkyLink98, 2020) | https://projectpokemon.org/home/files/file/4216-426-unique-rocks-metang-emerald-save-file/ | letta dal vivo la sola descrizione, senza scaricare: la ricreazione del Metang ROCKS del 2005, TID 02005, livello 30. Coincide con `decisions.md`; salvataggio di terzi, che `rules/hardware-and-perimeter.md` esclude dalla console | EVT, PKD |
| Project Pokémon, «Pokémon Emerald Five Star Save File (Italian)» (2025) | https://projectpokemon.org/home/files/file/5599-pok%C3%A9mon-emerald-five-star-save-file-italian/ | letta la sola descrizione: Smeraldo italiano completo con le 386 specie, Mew e Celebi dichiarati illegali dall'autore ma trasferibili in HOME. Coincide; stesso vincolo di perimetro | PKD |
| Project Pokémon, «Surf Pichu Modest 6IVs 31 Gen III event» (2026) | https://projectpokemon.org/home/files/file/5895-surf-pichu-modest-6ivs-31-gen-iii-event/ | letta la sola descrizione: un Pichu con Surf ottenuto per manipolazione da Pokémon Box Rubino e Zaffiro. Coincide | EVT, PKD |
| Project Pokémon, «Shiny Gen 3 (1-3) Dex» (2026) | https://projectpokemon.org/home/files/file/5954-shiny-gen-3-1-3-dex/ | letta la sola descrizione: cromatici delle prime tre regioni ottenuti per manipolazione in emulatore, con Jirachi da Channel e Raikou da Colosseum. Coincide; il nome giapponese del file di Smeraldo non è verificabile dalla descrizione | PKD |
| Project Pokémon, «Pre-HOME Regular Living Dex» (theSLAYER) | https://projectpokemon.org/home/files/file/2326-pre-home-regular-living-dex/ | letta la sola descrizione: file `pcdata.bin` con tutte le specie, da trascinare su un salvataggio della stessa generazione. Coincide con la consegna del 2026-09-01; fuori perimetro come salvataggio di terzi | PKD |
| Project Pokémon, «National Dex Completion Magearna» | https://projectpokemon.org/home/files/file/4055-national-dex-completion-magearna/ | letta la sola descrizione: il dono di HOME per il Pokédex nazionale completo, con la storia del difetto di rilevamento iniziale. Coincide | PKD |
| Project Pokémon, «Pokémon GO Transfers» (theSLAYER, 2026) | https://projectpokemon.org/home/files/file/4365-pok%C3%A9mon-go-transfers/ | letta la sola descrizione: le specie e le forme trasferibili da GO a HOME, con le eccezioni, fra cui Spinda, Gimmighoul Scrigno e i leggendari di Paldea. Coincide | PKD |
| Reddit, r/PokemonChampions, «List of sub-legendary to get before December» (2026-09-01) | https://www.reddit.com/r/PokemonChampions/comments/1w46q87/ | letto da Arctic Shift, post e 22 dei 30 commenti archiviati su 135 dichiarati: un'immagine di undici sub-leggendari legata a un cambio di regolamento di Champions, nessuna scadenza di trasferimento. Coincide con la correzione del 2026-09-02; nessuna lacuna nella lista di controllo | PKD |
| Discord, canale indicato dal proprietario il 2026-09-28 | https://discord.com/channels/921538421271449620/921539750672887858 | Stato al 2026-10-06, fuori perimetro: Discord fermo per decisione del proprietario, ADR-094; server e argomento non identificati | PKD |
| Video segnalato dal proprietario il 2026-10-07, legato a PKForge | https://www.youtube.com/watch?v=WDF9JV2Vye0 | NON ANCORA LETTO: consegnato dal proprietario il 2026-10-07, da analizzare nella sessione successiva per capire se aggiunge qualcosa di informativo al progetto (voce «Aperte il 2026-10-07» di `pending.md`); nessuna affermazione del progetto si appoggia oggi su questa fonte | PKD |
| PKForge, repository di codice | https://github.com/sofianeelhor/PKForge | NON ANCORA LETTO: consegnato dal proprietario il 2026-10-07 insieme al video, da analizzare come fonte con codice per il potenziamento degli strumenti di ADR-100; nessuna affermazione del progetto si appoggia oggi su questa fonte | PKD |

Le lacune di questa tabella non sono state corrette nei documenti che citano le fonti: sono registrate qui e nel rapporto del giro perché la correzione tocca handoff e studi che hanno un proprio responsabile. Aggiornamento dello stesso 2026-10-06: su decisione del proprietario tutte e tredici le lacune sono state corrette nei documenti (la tredicesima, Hoothoot, nell'ingresso autorato `recreate-pokemon-distributions-events/provenienze-eventi-gb.json` del generatore delle schede), con una nota di correzione datata accanto all'affermazione nei file storici. Le note di Smeraldo stanno in `gba-save-extraction-smeraldo/2026-08-16-analisi-action-replay/2026-08-16-note-analisi-action-replay.txt`, in `archivio/handoff/gba-save-extraction-smeraldo/HANDOFF_progetto_smeraldo.md` dopo le sezioni 2.2 e 2.4 e in `gba-save-extraction-smeraldo/2026-08-16-analisi-action-replay/manuale-e-caveat-action-replay-duo.txt`; quelle del 3DS in `3ds-related/appunti/installare-dump-da-godmode9.txt`, `docs/strumenti-esterni.md`, `archivio/handoff/3ds-related/step02_cfw_mset9.md` e `archivio/knowledge/sources/notes/debito-tecnico-2026-10-01.md`; quelle del Pokédex in `pokedex-home-completo/STRATEGIA-SWITCH.md` e nella docstring di `tools/confronta-livingdex-pokepc.py`. La tredicesima, Hoothoot EVT-2-0156, è corretta lo stesso giorno a favore della libreria, come dice la riga della fonte Pokébip. Le schede `.claude/context/STACK.md` e `.claude/context/sub-smeraldo-save-fix.md` ripetono ancora che il master e l'Anti-DMA erano verificati su più fonti indipendenti, e vanno allineate.

## Le fonti sull'aggiornamento 4.1.0 di HOME, verificate il 2026-10-09

Il proprietario ha incollato il 2026-10-09 un riassunto delle novità della versione 4.1.0 di HOME, uscita il 2026-10-07, chiedendo di verificarlo sulle fonti. Esito: confermati la compatibilità con Rosso Fuoco e Verde Foglia per Switch, a senso unico verso HOME e senza ingresso da altri giochi; il Celebi in dono nella versione per dispositivi mobili a chi completa il Pokédex di uno dei due giochi, senza trasferire; la capienza da 6000 a 9000 esemplari, ma soltanto per il piano Premium; le Safari Ball di Pokémon GO, che in HOME diventano Strana Ball. Non confermata la fine del supporto ai dispositivi Android a 32 bit, che nelle fonti trovate riguarda Pokémon GO e non HOME. Una sola fonte aggiunge i Biglietti Mistico e Aurora nelle edizioni per Switch: da verificare, perché toccherebbe il track degli eventi. Nessuna nota di versione ufficiale della Pokémon Company è stata letta: le fonti sono testate di settore che la riportano.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| God is a Geek, «Pokémon HOME 4.1.0 Adds FireRed and LeafGreen Transfers and Celebi Gift» | https://godisageek.com/2026/10/pokemon-home-4-1-0-firered-leafgreen-support/ | letto dal risultato di ricerca il 2026-10-09: trasferimenti a senso unico, nessun ingresso da altri giochi, Celebi senza trasferire, Safari Ball che arrivano come Strana Ball | PKD |
| GoNintendo, collegamento di Rosso Fuoco e Verde Foglia con HOME | https://gonintendo.com/contents/63777-pokemon-firered-version-and-pokemon-leafgreen-version-link-with-pokemon-home-october | letto dal risultato di ricerca il 2026-10-09: data del 2026-10-07 | PKD |
| Nintendo Soup, versione 4.1.0 | https://nintendosoup.com/pokemon-home-version-4-1-0-update-now-live-adds-firered-leafgreen-support/ | letto dal risultato di ricerca il 2026-10-09: 9000 esemplari solo con il piano Premium | PKD |
| Level and League, versione 4.1.0 | https://levelandleague.com/news/pokemon-home-update-4-1-0-is-live/ | letto dal risultato di ricerca il 2026-10-09: aumento di 3000 posti, cioè il 50% | PKD |
| Vooks, aggiornamento di HOME | https://www.vooks.net/pokemon-home-updated-adding-support-for-pokemon-firered-and-leafgreen/ | letto dal risultato di ricerca il 2026-10-09: conferma la compatibilità | PKD |
| Nintenderos, versione 4.1.0 | https://www.nintenderos.com/2026/10/pokemon-home-se-actualiza-a-la-version-4-1-0-compatibilizandose-con-pokemon-rojo-fuego-y-verde-hoja-celebi-de-regalo-y-mas/ | letto il 2026-10-09: Celebi nella versione per dispositivi mobili; unica fonte sui Biglietti Mistico e Aurora, da verificare; nessuna menzione dei 32 bit | PKD, EVT |
| Pokémon GO, fine del supporto ad Android a 32 bit | https://pokemongo.com/news/32-bit-android-discontinued-support-2025 | letto dal risultato di ricerca il 2026-10-09: riguarda Pokémon GO, non HOME; è la ragione per cui quel punto del riassunto non è confermato | PKD |

## La risposta su Discord sul foglio dell'Azienda Lotta, consegnata il 2026-10-09

Il proprietario aveva segnalato nel canale dell'Azienda Lotta undici celle del foglio diverse dal decompilato di pokeemerald, trovate con `gba-save-extraction-smeraldo/tools/parco_lotta_confronta_lrxc.py`. Le risposte del 2026-10-06, consegnate come tre schermate il 2026-10-09 e copiate in `_notes/fonti/consegne/2026-10-08-discord-azienda-lotta-risposta/`, dicono: l'autore del foglio ha corretto le velocità, cioè tre celle; per il resto dichiara corretto il proprio foglio, fissato nel canale, e ritiene che il controllo sia stato fatto sulla versione vecchia di un altro autore; un secondo partecipante riconosce l'errore su Machamp 8, senza effetti pratici, e accetta quello sul tipo di Electrode. Resta da avere il foglio fissato, consegnato dal proprietario per ADR-093, e da rilanciare su quello lo stesso confronto.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Discord, canale dell'Azienda Lotta di Smeraldo, risposte del 2026-10-06 | _notes/fonti/consegne/2026-10-08-discord-azienda-lotta-risposta/ | letto il 2026-10-09 dalle schermate del proprietario: velocità corrette nel foglio fissato, resto dichiarato corretto dall'autore, Machamp 8 ed Electrode riconosciuti | SME |

## Le ultime consegne del giro del 2026-10-09

La tabella di connettività di HOME aggiornata al 2026-10-09, pubblicata su r/PokemonHome, non si è potuta leggere: Reddit risponde 403 agli strumenti di sessione, il collegamento breve non si risolve senza un browser, e Arctic Shift ha risposto 522 a due richieste a distanza di pochi minuti. È un'immagine, quindi la via è uno screenshot del proprietario o un nuovo tentativo su Arctic Shift. Lo screenshot del Metagross cromatico di Ray, dalla galleria degli eventi di Project Pokémon, chiedeva se il progetto generi eventi come quello: sì, la carta 132 della quinta generazione è nel lotto `lotto-eventi-gen5` in quattro file, uno per distribuzione, conformi e scritti nelle copie per HOME.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Reddit, r/PokemonHome, tabella di connettività aggiornata al 2026-10-09 | https://www.reddit.com/r/PokemonHome/s/VK7NfjH4v8 | letto il 2026-11-03 attraverso Arctic Shift: è il post `1x128s6` di Muddy0258, «Pokémon HOME Connectivity Chart - Updated 2026.10.07», pubblicato il 2026-10-08, 48 commenti; il post è stato trovato per sottoforum, giorno e titolo, quindi che coincida con il collegamento breve è un'inferenza non verificata. L'immagine, 9600 per 4900 pixel, è in `_notes/fonti/reddit/reddit-pokemonhome-1x128s6-2026-11-03/immagini/` ed è stata letta per intero, con le regole in fondo a piena risoluzione; trascritta e confrontata con il progetto in `pokedex-home-completo/CONNETTIVITA-HOME.md` | PKD |
| Project Pokémon, galleria degli eventi, Metagross cromatico dei campionati nazionali del 2013 (carta 132, Ray, 05113) | _notes/fonti/consegne/2026-10-09-metagross-ray/screenshot_309.png | letto il 2026-10-09 dallo screenshot del proprietario: coincide con `lotto-eventi-gen5/EVT-5-0026`, `-0054`, `-0077` e `-0101`, allenatore Ray 5113, livello 45, mosse Terremoto, Cozzata Zen, Protezione, Meteorpugno | EVT, PKD |

## Le consegne del proprietario del 2026-11-03: HOME, Leggende Z-A, Vivillon e due esportazioni di chat

Il proprietario ha consegnato il 2026-11-03 quindici immagini da Telegram, copiate in `_notes/fonti/consegne/2026-11-03-telegram-home-za/`. Dodici sono notizie dell'app di HOME e tre sono schermate di r/LegendsZA. Ha consegnato anche un video, tre collegamenti di Reddit e due esportazioni di chat già lavorate. Le pagine web sono state lette da due agenti con modelli più economici, e il loro riassunto è stato confrontato con le schermate dove i due coincidono; dove una fonte non si è potuta leggere lo si dice, invece di segnarla letta. Le due esportazioni, `PRE-aggiunta smeraldo.txt` e `aggiunta smeraldo.txt`, sono prompt del proprietario di settembre su Smeraldo e sul Parco Lotta. Dei loro 32 indirizzi, 31 erano già registrati nel progetto; il trentaduesimo è la pagina del Biglietto Magico qui sotto.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| HOME, notizia «Get a Gift for Completing the FireRed and LeafGreen Pokédex», 2026-10-07 | `photo_11` e `photo_12` della consegna | letto in schermata il 2026-11-03: Celebi in dono per il Pokédex di Kanto (GBA) delle versioni per Switch, conferma nella scheda Giochi, solo dalla versione mobile, account Nintendo collegato, una volta per account, vale anche per un Pokédex già completo | PKD |
| HOME, notizia «Raise Spewpa and Add Poké Ball Pattern Vivillon to Your Team!», 2026-10-29 | `photo_1` e `screenshot_294` della consegna | letto in schermata il 2026-11-03: Spewpa da Dono Segreto via Internet dal 2026-10-29 06:00 al 2026-11-19 01:59 UTC, una volta per salvataggio, si evolve a caso in uno di 16 motivi esclusi Prato, Marino e Giardino; Vivillon Motivo Poké Ball in dono se l'obiettivo comunitario si raggiunge, con data da annunciare | GEN |
| The Pokémon Company, «Receive a Spewpa That Can Evolve into a Random Vivillon Pattern» | https://www.pokemon.com/us/news/receive-a-spewpa-that-can-evolve-into-a-random-vivillon-pattern-in-pokemon-legends-z-a | letto il 2026-11-03: pubblicata il 2026-10-29, fine al 2026-11-19 01:59 UTC, obiettivo di 660.000 punti Vivillon, punti anche dagli Spewpa selvatici e dalle missioni secondarie; non menziona HOME | GEN |
| Vivillon Challenge, sito ufficiale | https://vivillon-challenge.pokemon.co.jp/en/ | letto il 2026-11-03: obiettivo di 660.000 punti, totale aggiornato ogni ora ma non estratto dalla pagina, distribuzione da annunciare | GEN |
| r/LegendsZA, «Spread Your Wings for the Vivillon Challenge!» e commenti | https://www.reddit.com/r/LegendsZA/s/0STXjZ6IEt | letto il 2026-11-03 per intero con `tools/fetch-reddit.py` attraverso Arctic Shift: post `1xic6s6` di Amiibofan101 del 2026-10-29, 67 commenti, tre pagine esterne; trovato per autore, titolo e data della schermata. I commenti non portano date di distribuzione; una pagina esterna nuova è la riga di Pokémon Champions sotto | GEN |
| r/LegendsZA, «We did it!» | https://www.reddit.com/r/LegendsZA/s/OO0zF334gc | letto il 2026-11-03 per intero, stessa via: post `1xivff8` di Inside-Okra-2111 del 2026-10-29, 42 commenti. L'obiettivo risulta raggiunto in circa 13 ore dall'apertura; secondo i commenti il Vivillon Motivo Poké Ball arriverà come Dono Segreto via Internet senza obbligo di aver partecipato, affermazione di comunità non confermata dalla fonte ufficiale | GEN |
| HOME, notizia «Season 19 Underway!», Lotte di Rango di Z-A, 2026-10-29 | `photo_3`-`photo_6` e `photo_9` della consegna | letto in schermata il 2026-11-03: dal 2026-10-29 06:00 al 2026-11-13 01:59 UTC, megapietre come ricompense di promozione dal Rango Y al Rango S, Caramelle Esp. XL e Pepite; non tocca la collezione | GEN |
| HOME, notizia «Face a Mighty Hydreigon!», Scarlatto e Violetto, 2026-10-30 | `photo_7`, `photo_8` e `photo_10` della consegna | letto in schermata il 2026-11-03: raid a sette stelle dal 2026-10-30 00:00 al 2026-11-05 23:59 UTC, teratipo Veleno, Marchio del Più Forte, una cattura per salvataggio | GEN |
| Pokémon Central Wiki, «Bigl. Magico» | https://wiki.pokemoncentral.it/Bigl._Magico | letto il 2026-11-03: Monte Cordone, Lugia e Ho-Oh al livello 70, distribuzioni giapponesi, americane e messicane, mai europee; nelle versioni per Switch di Rosso Fuoco e Verde Foglia i Biglietti Magico e Aurora compaiono nella Borsa dopo il primo ingresso nella Sala d'Onore, cioè la seconda fonte che mancava | SME, PKD |
| The Pokémon Company, «Connect Pokémon HOME with Pokémon Legends: Z-A and Pokémon Champions» | https://www.pokemon.com/us/news/connect-pokemon-home-with-pokemon-legends-z-a-and-pokemon-champions | letto il 2026-11-03: pubblicata il 2026-04-03; al primo trasferimento da Z-A, Chikorita, Tepig e Totodile Alfa come Doni Segreti, solo dalla versione mobile; da Z-A non si torna ai giochi precedenti | GEN |
| Leggende Z-A, «Pokémon HOME connectivity» | https://legends.pokemon.com/en-us/news/pokemon-home-connectivity | letto il 2026-11-03: datata 2026-02-27, stessi tre Alfa, e le megapietre di Chesnaught, Delphox, Greninja e Floette Fiore Eterno inviando quei Pokémon a Pokémon Champions | GEN |
| Serebii, «Pokémon HOME Gift Pokémon» | https://www.serebii.net/pokemonhome/giftpokemon.shtml | letto il 2026-11-03: i tre Alfa dal 2026-04-02, maschi, livello 5, con le mosse; Celebi di ottobre 2026 al livello 50, natura Furba, Alternacura; nessun Vivillon | GEN, PKD |
| Bulbapedia, «List of event Pokémon distributions in Pokémon HOME» | https://bulbapedia.bulbagarden.net/wiki/List_of_event_Pok%C3%A9mon_distributions_in_Pok%C3%A9mon_HOME | letta il 2026-11-26 per intero dall'API del sito (revisione 4673322; dal vivo 403), copia in `_notes/fonti/raccolte/bulbapedia-doni-home-2026-11-26/`: tutti i doni di Serebii più cinque giapponesi con tag NFC (compleanni 2024-2027 e Japan Championships 2026), riportati in `DONI-HOME.md` | PKD |
| IGN, checklist dei Pokémon Alfa di Leggende Z-A | https://www.ign.com/games/pokemon-legends-z-a/checklists/alpha-pokemon | letto il 2026-11-04 dalle fotografie dello schermo del proprietario (7), trascrizione in `_notes/lavoro/screenshot-fonti-2026-11-04.md`: 70 voci «Alpha» di Leggende Z-A, senza i luoghi, chiusi nella pagina; l'ultima fotografia è il dono dell'Alpha Charizard con il codice B1G0006, scaduto il 2026-01-19. Tutto lavoro su Switch dopo Bank (ADR-105) | GEN |
| Decompilazioni di quarta generazione, ricerca del 2026-11-03 | https://github.com/pret/pokeplatinum | letto dal risultato di ricerca il 2026-11-03: nessun annuncio datato di completamento dei progetti pret; un articolo di fine ottobre su Platino rev 0 e rev 1 (`https://www.indiekings.com/2026/10/pokemon-platinum-decomp-rev-0-and-rev-1.html`). La decompilazione indicata dal proprietario è la riga seguente | PKD |
| ctrl-cheeb-del, `pokeheartgold`, decompilazione completa di HeartGold e SoulSilver | https://github.com/ctrl-cheeb-del/pokeheartgold | letto il 2026-11-03 con `gh`: README e metadati, creato il 2026-09-17, ultimo push il 2026-10-30, 810 stelle, nessuna licenza; si dichiara fork di pret non affiliato, interamente in C e C++, fatto con agenti a modello linguistico, con le ROM americane ricostruite byte per byte (SHA-1 `4fcded0e…` e `f8dc38ea…`). Clone superficiale al commit `8cbb4a1` in `_notes/fonti/cloni/`, usato per il confronto con le liste del progetto in `_notes/fonti/cloni/confronto-hgss-decomp-2026-11-03.md` | PKD, EVT |
| pret, `pokeheartgold`, disassemblaggio di riferimento | https://github.com/pret/pokeheartgold | letto il 2026-11-03 con `gh`: README, ancora un lavoro in corso e non completamente decompilato, stesse ROM americane con le stesse impronte; pret non accetta codice generato | PKD, EVT |
| The Pokémon Company, «Bring a Vivillon from Pokémon Legends: Z-A to Pokémon Champions for Sweet Rewards» | https://www.pokemon.com/us/news/bring-a-vivillon-from-pokemon-legends-z-a-to-pokemon-champions-for-sweet-rewards | letto il 2026-11-03 dalla corsa di Reddit: dal 2026-10-28 23:00 PDT al 2027-01-30 06:59 PST, un Vivillon di Z-A portato a Pokémon Champions attraverso HOME dà un'icona, sei biglietti di allenamento e 666 VP, nessun esemplare: non tocca la collezione | GEN |
| r/PokemonHome, tabella di connettività, post completo | https://www.reddit.com/r/PokemonHome/comments/1x128s6/ | letto il 2026-11-03, stessa corsa della riga precedente; sotto-fonte letta il 2026-11-04: il file su Google Drive, `https://drive.google.com/file/d/1m5eDT-U-y7I1Vwr525ATFU-CQF6pCcHq/view`, è la stessa tabella in PNG da 9600 per 4750 punti, e coincide con `CONNETTIVITA-HOME.md`; ne viene la correzione delle sfere di Spinda, che non si sposta fra HOME e Diamante Lucente e Perla Splendente | PKD |
| Pocket Monsters, notizia della versione 4.1.0 di HOME | https://pocketmonsters.net/news/9605 | letto il 2026-11-03 da un agente: versione 4.1.0 del 2026-10-07, il piano Premium passa da 6000 a 9000 esemplari | PKD |
| Nintendo, assistenza, come aggiornare Pokémon HOME | https://en-americas-support.nintendo.com/app/answers/detail/a_id/49104/~/how-to-update-pok%C3%A9mon-home | letto il 2026-11-03 da un agente: 4.1.0 scaricabile su Switch dal 2026-10-06; nessuna versione successiva fino al 2026-11-03, confermato anche dalle note di Nintendo Everything | PKD |
| Pokémon HOME, sito ufficiale, tabella dei piani | https://home.pokemon.com/en-us/ | letto il 2026-11-03 da un agente: piano Premium a 9000 esemplari, piano di base a 30; il proprietario ha visto i 9000 posti nell'app 4.1.0 su Switch 2 lo stesso giorno | PKD |
| Project Pokemon, Events Gallery, commit `6c59354` «Add Z-A Item WCs» | https://github.com/projectpokemon/EventsGallery/commit/6c59354 | letto il 2026-11-03 con `tools/controlla-eventi-nuovi.py`: il solo commit dopo la lettura integrale del 2026-10-05, due doni di soli strumenti di Leggende Z-A (100 Frammenti Mega, 100 Ultra Ball), nessun esemplare, quindi nessuna casella nuova | GEN |
| Project Pokémon, forum, risposta di Poke J alla domanda del proprietario sui 36 con mossa MN e sui 122 eventi dell'epoca delle cartucce, 2026-10-06 | consegna in schermata del 2026-11-03, `_notes/community-158/project-pokemon-risposta-2026-10-06.png` | letto il 2026-11-03: le mosse MN vanno cancellate, e un evento con mossa speciale la perde; gli eventi di prima e seconda generazione senza mosse speciali passano a banca e HOME, che non li distinguono; Stadium portato in HOME senza problemi per esperienza diretta, rischio futuro dichiarato sconosciuto. Testo e lettura in `_notes/community-158/risposte.md` | PKD |
| r/PokemonHome, «All Pokemon Home challenges that will become impossible after bank closes», WillowOfWisps, 2026-08-14 | https://www.reddit.com/r/PokemonHome/comments/1voa411/ | letto il 2026-11-03 per intero con `tools/fetch-reddit.py`, 66 commenti e sotto-fonti: 42 sfide visibili e 5 nascoste che diventano impossibili con la chiusura di Bank, prese da Serebii; base di `tools/sfide-bank.py` e di `pokedex-home-completo/SFIDE-BANK.md` | PKD |
| r/PokemonHome, «Pokémon Bank Exclusives Masterpost», electroswingmix, 2024-02-13 | https://www.reddit.com/r/PokemonHome/comments/1apiuee/ | letto il 2026-11-03 nella stessa corsa, come sotto-fonte del post precedente: rimanda ai fogli comunitari sulla chiusura di Bank | PKD |
| Foglio comunitario «Bank Closing all possible things checklist V0.5» | https://docs.google.com/spreadsheets/d/14QTf2q3rRFlaIqHxigfFyKiKZdL9o6uc_bQE-OtOTwk/edit | tutte le 14 schede lette entro il 2026-11-04: «Ribbon Masters» coincide con la misura della libreria sulle specie Ombra; «Unique Ball Matching» dà 14 coppie precise, tre già nelle copie, e un elenco comunitario anteriore a Leggende Z-A; «Living Shadow Dex» è coperta, perché le copie hanno tutte le 131 specie Ombra con il fiocco Nazionale; «Origin Gender Form Varients», «Standard Living origin», «Living Trade other OT Dex», «Other Unique Pokemon», «Mdex Challenge Stars» e «Most Underleveled Pokemon» sono assi da collezionista che il progetto non ha adottato, elencati in `pending.md` per la decisione del proprietario. Prima lettura del 2026-11-03 dall'esportazione pubblica in `.xlsx`, copia in `_notes/fonti/raccolte/fogli-sfide-bank-2026-11-03/`: 14 schede, fra cui le sfide di HOME da Bank, le mosse e le abilità da registrare, i cromatici bloccati e i fiocchi. La scheda delle sfide ha dato tre sfide che il post non elencava, Charizard da Rosso Fuoco o Verde Foglia, Zekrom da Nero o Bianco e Pikachu con il berretto | PKD |
| Foglio comunitario delle sfide di HOME da Bank, collegato dal post 1voa411 | https://docs.google.com/spreadsheets/d/11lZYY9qUE3I1d7_Kc3M3q03KIuYGFBaWvWqN2X_qSOk/edit | letto il 2026-11-03 dall'esportazione pubblica: una sola scheda con generazione, specie, gioco e testo della sfida, coerente con il post | PKD |
| r/PokemonHome, «Here's a Checklist to 100% Complete Pokémon HOME», luuchuu808, 2024-04-05 | https://www.reddit.com/r/PokemonHome/comments/1bwr0l1/ | letto il 2026-11-03 per intero; il foglio collegato, `https://docs.google.com/spreadsheets/d/1R0H24zZ3MaxQY6IBnsPttUMD4MK4fXeOmcqPNrZJaKM/copy`, è stato scaricato dall'esportazione pubblica: scheda «Home Tasks» di 955 righe, con i compiti scritti su più colonne, da usare per l'elenco completo delle sfide; è del 2024 e non conosce le sfide aggiunte dopo | PKD |
| Serebii, sfide di Pokémon HOME | https://www.serebii.net/pokemonhome/challenges.shtml | letto il 2026-11-03 da un agente su Sonnet, in sintesi: circa 150 sfide nella scheda Pokémon, 56 negli scambi, 11 in Altro, 6 Legacy; le sfide che dipendono da Bank coincidono con quelle del post 1voa411. Resoconto in `_notes/fonti/consegne/2026-11-03-sfide-home/ricerca-sfide-web.md`; Bulbapedia ha risposto 403 alla stessa ricerca | PKD |
| r/PokemonHome, «The pokemon bank exclusive challenges save file is here!», Creeper_1706, 2026-11-29 | https://www.reddit.com/r/PokemonHome/comments/1y8p8al/ | letto il 2026-11-30 per intero con `tools/fetch-reddit.py` (Arctic Shift), 12 commenti: elenco dei Pokémon, delle 36 mosse, delle forme e degli starter con cui l'autore chiude le sfide di HOME che dipendono da Bank, in un salvataggio di Ultrasole. Confrontato voce per voce con `SFIDE-BANK.md`, con le misure di `CONTROLLO-PRIMA-DI-BANK.md` e con il testo di Bulbapedia «Challenge (HOME)» alla revisione 4673325 (dopo 4643183 solo l'introduzione cambiata): ogni voce è già coperta in HOME; le mosse non sono fra le 50 che sul 3DS non si imparano; forme, starter per regione, Shaymin, Meloetta e Metagross cromatico sono sfide della scheda Pokémon, tutta d'oro nelle foto del 2026-11-26. Il salvataggio collegato su Google Drive è di terzi: non scaricato e non importato (`hardware-and-perimeter.md`). RILETTO il 2026-12-07 su richiesta del proprietario, 73 commenti: il corpo del post non è cambiato; i commenti nuovi nominano Victini con V-create e Greninja con Morphing (Battle Bond), entrambi già in HOME (HOME1-3 e HOME5), le sfide dei 30 Pikachu, 30 Ditto e 30 fossili, che l'autore dice non legate a Bank, Scatterbug e Spewpa in tutte le forme, che il Pokédex di HOME non distingue, e un Arceus cromatico della Sala dell'Origine di Platino, che la libreria non riconosce perché il Flauto Cielo non è mai stato distribuito. Niente da aggiungere | PKD |
| Serebii (Pokéarth: Riserva Naturale, Grotta Ritorno, Grotta Artigiana, Giardino Trofeo, Monte Argento; Pokédex DP 281 e 188), Pokémon Database (Riserva Naturale), The Dragonfly Cave (alberi di miele di Sinnoh), ricerca delle curiosità del 2026-12-07 | https://serebii.net/pokearth/unova/naturepreserve.shtml | letti il 2026-12-07 da un subagent per la richiesta del proprietario di cercare in rete Pokémon particolari: livelli d'incontro estremi per zona (casella 1-100 di Magikarp e Gyarados in Nero 2 e Bianco 2, massimi della Grotta Ritorno, del Monte Argento e della Grotta Artigiana, minimi del Poké Radar). Ogni voce usata è provata con la libreria e contro HOME in `pokedex-home-completo/data/curiosita.json`, che porta l'indirizzo per voce. Non letti: Bulbapedia (403 a ogni richiesta), la Wayback Machine (non raggiungibile dallo strumento), StrategyWiki (403), Reddit (non tentato); una pagina della Cutting Room Floor conteneva istruzioni rivolte a un agente ed è stata trattata come non letta. Pagine lette dal subagent per i 32 candidati, conservati in `_notes/lavoro/campagna-20261207/curiosita-candidati.md`: https://altissimo1.github.io/Main-Series, https://dragonflycave.com/sinnoh/honey-trees, https://pokemondb.net/location/unova-nature-preserve, https://serebii.net/crystal/odd_egg.shtml, https://serebii.net/omegarubyalphasapphire/dexnav.shtml, https://serebii.net/pokearth/alola/ponigauntlet.shtml, https://serebii.net/pokearth/alola/route3.shtml, https://serebii.net/pokearth/hoenn/3rd/artisancave.shtml, https://serebii.net/pokearth/hoenn/3rd/mirageisland.shtml, https://serebii.net/pokearth/hoenn/3rd/route119.shtml, https://serebii.net/pokearth/hoenn/3rd/skypillar.shtml, https://serebii.net/pokearth/johto/mt.silver.shtml, https://serebii.net/pokearth/kanto/3rd/ceruleancave.shtml, https://serebii.net/pokearth/sinnoh/4th/lakeverity.shtml, https://serebii.net/pokearth/sinnoh/4th/resortarea.shtml, https://serebii.net/pokearth/sinnoh/4th/trophygarden.shtml, https://serebii.net/pokearth/sinnoh/4th/turnbackcave.shtml, https://serebii.net/pokedex-dp/location/188.shtml, https://serebii.net/pokedex-dp/location/281.shtml, https://serebii.net/sunmoon/sosbattle.shtml, https://serebii.net/ultrasunultramoon/islandscan.shtml, https://serebii.net/xy/friendsafari.shtml, https://smogon.com/ingame/misc/adv_tips; la risposta di un singolo utente su https://pokemondb.net/pokebase/103101/who-is-ns-highest-level-wild-pokemon-in-black-2-and-white-2 è letta ma non verificata; https://daily.pokecommunity.com/2018/01/26/generation-2-shiny-guide non è letta, se ne è visto solo l'estratto nei risultati di ricerca | PKD |
| Serebii Forums, «Mistakes on Serebii.net v2» | https://forums.serebii.net/threads/mistakes-on-serebii-net-v2.406603/ | NON LETTO: trovato con una ricerca in rete il 2026-11-26, titolo e pagine fino alla 239 dai risultati. È il thread del forum di Serebii per segnalare gli errori del sito, il canale scelto per la segnalazione delle 26 voci dell'Eventdex (ADR-144); serve un account del forum | PKD |
| Bulbapedia, API, sezioni della pagina Pokémon HOME | https://bulbapedia.bulbagarden.net/w/api.php?action=parse&page=Pok%C3%A9mon_HOME&prop=sections&format=json | letto il 2026-11-03 dall'agente principale attraverso l'API con lo user agent del progetto, dopo un 403 all'agente della ricerca: indice delle sezioni e sezioni «Limitations» e «Achievements», copiate in `_notes/fonti/raccolte/bulbapedia-home-2026-11-03/`; le sfide hanno un articolo a parte, la riga seguente | PKD |
| Bulbapedia, «Challenge (HOME)» | https://bulbapedia.bulbagarden.net/wiki/Challenge_(HOME) | letto il 2026-11-03 per intero dall'API, revisione 4643183, copia in `_notes/fonti/raccolte/bulbapedia-home-2026-11-03/challenge.wiki`: 269 sfide, 204 Pokémon, 60 di scambio, 5 altre; conferma tutte le sfide dipendenti da Bank di `tools/sfide-bank.py`, identifica lo Snorlax «Pulverizing» come Snorlax da evento (Munchlax con Snorlium Z evoluto o Snorlax di Nihonbashi) e aggiunge le sfide di Rosso Fuoco e Verde Foglia per Switch | PKD |
| Serebii, sezione Pokémon HOME | https://www.serebii.net/pokemonhome/ | non letto il 2026-11-03 come pagina a sé: le sfide sono state lette dalla sottopagina `challenges.shtml` | PKD |
| RPG Site, collegamento di Rosso Fuoco e Verde Foglia per Switch con HOME | https://www.rpgsite.net/news/21104-pokemon-firered-leafgreen-on-switch-will-get-pokemon-home-link-this-october | letto il 2026-11-03 da un agente: articolo del 2026-08-13, collegamento da ottobre 2026, a senso unico, Celebi per il Pokédex, piano Premium a 9000 | PKD |
| Nintendo Everything, dettagli di HOME per Rosso Fuoco e Verde Foglia e Celebi | https://nintendoeverything.com/pokemon-home-details-pokemon-firered-and-leafgreen-support-celebi-reward-for-completing-the-pokedex-more/ | letto il 2026-11-03 da un agente: funzioni di HOME per Rosso Fuoco e Verde Foglia per Switch, Celebi, GTS, Safari Ball di GO come Strana Ball, Premium a 9000 | PKD |
| RPG Site, chiusura di Pokémon Bank il 25 febbraio 2027 | https://www.rpgsite.net/news/21103-pokemon-bank-will-be-completely-shut-down-on-february-25-2027 | letto il 2026-11-03 da un agente: cita l'annuncio, 25 febbraio 2027 alle 19:00 PST, cioè 26 febbraio alle 12:00 ora giapponese, la data del progetto; Bank non è più scaricabile | PKD |
| Dexerto, chiusura di Bank, cromatici, forme e fiocchi | https://www.dexerto.com/pokemon/pokemon-bank-shutdown-shiny-forms-ribbons-3398610/ | VERIFICATO SULLA PAGINA il 2026-11-04 da un agente, con le citazioni in `_notes/fonti/raccolte/fiocchi-e-sfere-2026-11-04/`: i 15 fiocchi «senza via nuova senza Bank» ci sono tutti, il Campione di terza generazione no perché Rosso Fuoco e Verde Foglia per Switch lo danno; le combinazioni di sfere sono solo per categorie, con Carnivine come unico esempio. Prima lettura del 2026-11-03 da un agente, in sintesi: elenco di ciò che si perde con la chiusura, cioè forme, cromatici senza altra via, fiocchi, leggendari e mitici a origine finita, combinazioni di sfere e mosse, sfide; trascritto per categorie in `pokedex-home-completo/DA-PORTARE-PRIMA-DI-BANK.md`, con le voci da verificare sulla pagina | PKD |
| The Pokémon Company, annuncio ufficiale della chiusura di Pokémon Bank | https://my.portal-pokemon.com/topics/pokemonbank/ | letto il 2026-11-03 da un agente: Bank chiude il 26 febbraio 2027 alle 10:00, senza fuso dichiarato; dopo, nessun passaggio da Bank a HOME | PKD |
| Notebookcheck, chiusura di Pokémon Bank | https://www.notebookcheck.net/Pokemon-Bank-is-shutting-down-Fans-need-to-save-their-Pokemon-now.1384723.0.html | letto il 2026-11-03 da un agente: dà il 27 febbraio 2027, in conflitto con la data ufficiale; vale la più prudente | PKD |
| ListChallenges, sfide di HOME | https://www.listchallenges.com/pokemon-home-challenges/list/7 | scartato il 2026-11-03: elenco di un utente, ritenuto dubbio dall'agente della ricerca, non letto | PKD |
| Linneus, «THE ABSURD DEPTHS OF THE POKÉBLOCK» (2023-08-05, video di 55:20) | https://youtu.be/tCJ-chH26qE | trascritto il 2026-11-03 sul processore con `tools/trascrivi-video-cpu.py`, 9102 parole in `_notes/fonti/consegne/2026-11-03-video/testo/`, audio cancellato; le affermazioni sono in `affermazioni-tCJ-chH26qE.md` nella stessa cartella. Autorevole sulla meccanica delle Pokémelle di terza generazione: Lustro, morbidezza, Frullabacche, le 12 bacche e-Reader; numeri da verificare su `pret/pokeemerald`. Per il deposito porta un solo fatto: le bacche e-Reader tenute da un esemplare diventano Baccaenigma in quarta generazione. Serve al lavoro sulle Pokémelle di Smeraldo, che viene dopo la chiusura della banca (ADR-105) | SME |
| Bulbapedia, «List of Ribbons in the games» | https://bulbapedia.bulbagarden.net/wiki/List_of_Ribbons_in_the_games | letto il 2026-11-04 per intero dall'API, revisione 4634572, copia in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`: 115 fiocchi, con i luoghi per generazione; ne vengono i 63 fiocchi che si ottengono giocando solo fino alla settima generazione, generati in `pokedex-home-completo/FIOCCHI-PRIMA-DI-BANK.md` da `tools/fiocchi-e-sfere-prima-di-bank.py` | PKD |
| Bulbapedia, pagine di Dream Ball, Beast Ball, Safari Ball, Sport Ball e Moon Ball | https://bulbapedia.bulbagarden.net/wiki/Dream_Ball | lette il 2026-11-04 dall'API, revisioni 4642216, 4591381, 4643455, 4611976 e 4613503 (rilette il 2026-12-09 nelle differenze fino a Beast 4684980, Moon 4683806, Safari 4679182, nessun effetto sui lotti, `_notes/lavoro/controllo-completo-20261209/02-fonti-cambiate.md`), copie in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`: in Leggende Z-A si ottengono Dream Ball, Beast Ball, Safari Ball e le Ball Apricorn (premi delle lotte classificate, missioni secondarie, Lumiose Iperspazio), come dice la libreria; l'elenco comunitario delle sfere perse è anteriore a Z-A | PKD |
| Bulbapedia, «Beast Ball» | https://bulbapedia.bulbagarden.net/wiki/Beast_Ball | letta il 2026-11-04 dall'API con la pagina di Dream Ball, copia in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`: dove si ottiene la sfera, per `SFERE-PRIMA-DI-BANK.md`; sorvegliata a ogni apertura da `tools/controlla-fonti-vive.py`, con la revisione censita in `pokedex-home-completo/data/fonti-sorvegliate.json`; riga aggiunta il 2026-12-01, quando il conto delle fonti ha trovato che la pagina era sorvegliata ma non registrata | PKD |
| Bulbapedia, «Safari Ball» | https://bulbapedia.bulbagarden.net/wiki/Safari_Ball | letta il 2026-11-04 dall'API con la pagina di Dream Ball, copia in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`: dove si ottiene la sfera, per `SFERE-PRIMA-DI-BANK.md`; sorvegliata a ogni apertura da `tools/controlla-fonti-vive.py`, con la revisione censita in `pokedex-home-completo/data/fonti-sorvegliate.json`; riga aggiunta il 2026-12-01, quando il conto delle fonti ha trovato che la pagina era sorvegliata ma non registrata | PKD |
| Bulbapedia, «Sport Ball» | https://bulbapedia.bulbagarden.net/wiki/Sport_Ball | letta il 2026-11-04 dall'API con la pagina di Dream Ball, copia in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`: dove si ottiene la sfera, per `SFERE-PRIMA-DI-BANK.md`; sorvegliata a ogni apertura da `tools/controlla-fonti-vive.py`, con la revisione censita in `pokedex-home-completo/data/fonti-sorvegliate.json`; riga aggiunta il 2026-12-01, quando il conto delle fonti ha trovato che la pagina era sorvegliata ma non registrata | PKD |
| Bulbapedia, «Moon Ball» | https://bulbapedia.bulbagarden.net/wiki/Moon_Ball | letta il 2026-11-04 dall'API con la pagina di Dream Ball, copia in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`: dove si ottiene la sfera, per `SFERE-PRIMA-DI-BANK.md`; sorvegliata a ogni apertura da `tools/controlla-fonti-vive.py`, con la revisione censita in `pokedex-home-completo/data/fonti-sorvegliate.json`; riga aggiunta il 2026-12-01, quando il conto delle fonti ha trovato che la pagina era sorvegliata ma non registrata | PKD |
| Bulbapedia, «Diamond Storm (move)» | https://bulbapedia.bulbagarden.net/wiki/Diamond_Storm_(move) | letta il 2026-11-04 fra le 13 pagine per fiocchi, scambi, periferiche e forme: chi impara la mossa e da quale distribuzione, per `ELENCO-PRODUZIONE.md`; sorvegliata a ogni apertura da `tools/controlla-fonti-vive.py`, con la revisione censita in `pokedex-home-completo/data/fonti-sorvegliate.json`; riga aggiunta il 2026-12-01, quando il conto delle fonti ha trovato che la pagina era sorvegliata ma non registrata | PKD |
| Bulbapedia, «Victini (Pokémon)» | https://bulbapedia.bulbagarden.net/wiki/Victini_(Pok%C3%A9mon) | letta il 2026-11-04 fra le 13 pagine per fiocchi, scambi, periferiche e forme: le distribuzioni e le mosse d'evento di Victini, per `ELENCO-PRODUZIONE.md` e `COPERTURA-LOTTI.md`; sorvegliata a ogni apertura da `tools/controlla-fonti-vive.py`, con la revisione censita in `pokedex-home-completo/data/fonti-sorvegliate.json`; riga aggiunta il 2026-12-01, quando il conto delle fonti ha trovato che la pagina era sorvegliata ma non registrata | PKD |
| Bulbapedia, «Challenges (HOME)» | https://bulbapedia.bulbagarden.net/wiki/Challenges_(HOME) | letta con la pagina «Pokémon HOME»: le sfide dell'app e le loro soglie, per `SFIDE-BANK.md` e `CONTROLLO-PRIMA-DI-BANK.md`; sorvegliata a ogni apertura da `tools/controlla-fonti-vive.py`, con la revisione censita in `pokedex-home-completo/data/fonti-sorvegliate.json`; riga aggiunta il 2026-12-01, quando il conto delle fonti ha trovato che la pagina era sorvegliata ma non registrata | PKD |
| Serebii, notizie della pagina principale | https://www.serebii.net/index2.shtml | sorvegliata a ogni apertura da `tools/controlla-eventi-nuovi.py`, che confronta i titoli delle notizie con quelli già visti: è il primo luogo dove compaiono raid, doni e distribuzioni nuove dei giochi per Switch, che il registro delle pendenze riporta con la data di lettura; riga aggiunta il 2026-12-01 | PKD, GEN |
| Bulbapedia, «Pokédex (HOME)» | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9dex_(HOME) | letto il 2026-11-03 dall'API, revisione 4643615: le regole con cui HOME registra le forme, cioè quali forme chiedono un esemplare dedicato e quali no (oggetto tenuto di Arceus, Genesect e Silvally, Giratina Origine, forme tecniche, differenze di sesso); è la base delle esclusioni di `tools/copertura-lotti.py`. Riga aggiunta il 2026-11-04, quando il controllo dei collegamenti ha mostrato che la fonte era usata senza riga nel registro | PKD |
| Bulbapedia, «Furfrou (Pokémon)» e «Diamond Storm (move)» | https://bulbapedia.bulbagarden.net/wiki/Furfrou_(Pok%C3%A9mon) | letti il 2026-11-04 dall'API, copie in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`: le tosature di Furfrou e la loro durata, che con il codice della libreria hanno dato la decisione di ADR-110 di portarle da Leggende Z-A; la mossa Diamond Storm per le sfide del Pokédex delle mosse. Righe aggiunte il 2026-11-04, quando il controllo dei collegamenti ha mostrato che le due pagine erano usate senza riga | PKD |
| Bulbapedia, undici pagine collegate dal post `1apiuee` (scambi di Hayley, Battle Revolution, Rovine Sinjoh, Dream Radar, Diamond Storm, Pokémon Box, Pokémon Channel, disco bonus di Colosseum, My Pokémon Ranch, Pikachu con il berretto, Victini) | https://bulbapedia.bulbagarden.net/wiki/My_Pok%C3%A9mon_Ranch | lette il 2026-11-04 dall'API, dopo che l'agente aveva avuto 403 dalla pagina; copie in `_notes/fonti/raccolte/bulbapedia-2026-11-04/`. Tutti gli argomenti sono già nei censimenti del progetto (`CENSIMENTO-FONTI-COLLEZIONE.md`, `CENSIMENTO-EVENTI-FUORI-DONI.md`), e le copie per HOME hanno gli esemplari: l'intera serie del Dream Radar, Diancie con Diamond Storm, 17 Victini, 7 Pikachu con il berretto, Phione | PKD |
| ribbons.guide, dati del repository `SlyAceZeta/Ribbons.Guide` | https://github.com/SlyAceZeta/Ribbons.Guide | letto il 2026-11-04 da un agente dai file della cartella `data/` (licenza GPL-3.0), estratto in `_notes/fonti/raccolte/fiocchi-e-sfere-2026-11-04/`: fiocchi ed emblemi con i giochi in cui si ottengono, specie per gioco. L'app non calcola il Fiocco Maestro né il massimo; dà National ed Earth anche per XD su Switch, che nessuna fonte collega a HOME | PKD |
| PokéOS, database dei fiocchi in italiano | https://www.pokeos.com/it/db/pokemon-ribbons | letto il 2026-11-04 dalle fotografie dello schermo del proprietario (12), trascrizione in `_notes/lavoro/screenshot-fonti-2026-11-04.md`: per ogni specie il numero di fiocchi ottenibili in tutta la vita, per esempio Squirtle 135, Charizard 139, Caterpie 132, e un tracciatore per specie con il conto per generazione (Squirtle: 27 in terza, 39 in quarta, 1 in quinta, 15 in sesta, 4 in settima, 46 in ottava, 3 in nona). Non dice in quali giochi né in che ordine; conferma che il percorso più ricco parte dalla terza generazione, come `FIOCCHI-PRIMA-DI-BANK.md` | PKD |
| PokéOS, elenco dei fiocchi e degli emblemi | https://www.pokeos.com/it/db/ribbons | letto il 2026-11-04 dalle fotografie dello schermo del proprietario (17), trascrizione in `_notes/lavoro/pokeos-fiocchi-2026-11-04.md`: 159 voci, 106 fiocchi e 53 emblemi, con nome italiano, tipo, categoria e descrizione in inglese, senza generazione né gioco. Ha dato la domanda della misura di `tools/pkhex-fiocco-maestro`: il massimo legale per un esemplare è 45 voci nel formato della nona generazione, cioè 91 fiocchi contati uno per uno, sezione «Il massimo misurato» di `FIOCCHI-PRIMA-DI-BANK.md` | PKD |
| Pokémon Millennium, forum, «Guida: lista dei fiocchi e loro ottenimento dalla terza alla sesta generazione» | https://forum.pokemonmillennium.net/topic/84063-guida-lista-dei-fiocchi-e-loro-ottenimento-dalla-terza-alla-sesta-generazione/ | letto il 2026-11-04 da un agente, in sintesi, estratto in `_notes/fonti/raccolte/fiocchi-e-sfere-2026-11-04/`: guida del 2015, doppio controllo sui fiocchi dalla terza alla sesta generazione, concorde con Bulbapedia | PKD |
| Athis' Ribbon Handbook, pagine home, emergency-prep e choosing-a-ribbon-master | https://sites.google.com/view/athis-ribbon-handbook | letto il 2026-11-04 da un agente: il Fiocco Maestro è «tutti i fiocchi disponibili per la sua specie»; per partire da Colosseum o XD le specie sono 13 di XD e 5 di Colosseum, che coincidono con la misura della libreria. Le pagine per gioco non sono ancora lette | PKD |
| Athis' Ribbon Handbook, pagine per gioco (Orre, Hoenn, Sinnoh, Johto Remake, Kalos, Hoenn Remake, Alola, Galar, Sinnoh Remake, Hisui, Paldea) | https://sites.google.com/view/athis-ribbon-handbook | letto il 2026-11-04 da un agente, undici pagine, come sintesi dello strumento di lettura e non come testo integrale: nessuna pagina dichiara fiocchi ottenibili solo prima della chiusura di Bank; le sole dipendenze sono i fiocchi Ricordo di Kalos, che nascono dai fiocchi di terza e quarta generazione passati da Bank, la Torre Wi-Fi di quarta generazione, chiusa, e il Mini Mark, scaduto il 2023-05-29. Le pagine Introduction, Starting Tips e Updates sono NON LETTE. Sintesi in `_notes/lavoro/video-e-athis-2026-11-04.md`. Indirizzi delle pagine lette: https://sites.google.com/view/athis-ribbon-handbook/alola, https://sites.google.com/view/athis-ribbon-handbook/galar, https://sites.google.com/view/athis-ribbon-handbook/hisui, https://sites.google.com/view/athis-ribbon-handbook/hoenn, https://sites.google.com/view/athis-ribbon-handbook/hoenn-remake, https://sites.google.com/view/athis-ribbon-handbook/johto-remake, https://sites.google.com/view/athis-ribbon-handbook/kalos, https://sites.google.com/view/athis-ribbon-handbook/orre, https://sites.google.com/view/athis-ribbon-handbook/paldea, https://sites.google.com/view/athis-ribbon-handbook/sinnoh, https://sites.google.com/view/athis-ribbon-handbook/sinnoh-remake | PKD |
| Google Fonts, repository dei caratteri con licenza aperta | https://github.com/google/fonts | letto il 2026-11-04 al commit `2fe1e8c`: i file e la licenza SIL OFL 1.1 di M PLUS Rounded 1c, Zen Old Mincho, DotGothic16 e IBM Plex Mono, scaricati da `tools/design-system.py caratteri` con l'impronta registrata in `pokedex-home-completo/design-system/tokens.json` | PKD |
| Serebii, Pokémon Alfa di Leggende Z-A | https://www.serebii.net/legendsz-a/alphapokemon.shtml | letto il 2026-11-04 da un agente al posto della checklist di IGN, estratto in `_notes/fonti/raccolte/fiocchi-e-sfere-2026-11-04/`: elenco per zona; dopo la zona 19 la pagina non ha intestazioni e l'elenco può essere incompleto. Serve al lavoro su Switch dopo Bank | GEN |
| Nintendo Everything, Pokémon da prendere prima della chiusura di Bank | https://nintendoeverything.com/pokemon-to-get-before-pokemon-bank-shuts-down/ | letto il 2026-11-04 da un agente: Vivillon Motivo Poké Ball solo dalla distribuzione del 2014; Tipo Zero e Poipole cromatici in Poké Ball con il proprio allenatore; Rattata e Raticate di Alola dopo la chiusura solo per scambio in Let's Go. Tutte le voci sono già nel progetto | PKD |
| r/BankBallExchange, elenco delle combinazioni di sfere del 2023 | https://www.reddit.com/r/BankBallExchange/ | letto il 2026-11-04 attraverso l'archivio Arctic Shift: i 100 post più recenti del subreddit, filtrati per titolo, danno due discussioni pertinenti, registrate nelle due righe sotto; l'elenco del 2023 noto dal riassunto del motore di ricerca non compare fra quei post ed è superato dalla misura della libreria in `SFERE-PRIMA-DI-BANK.md` | PKD |
| r/BankBallExchange 1vsgu6l, «Which Bank Ball combinations will be unavailable (legitimately) after the shutdown of Pokemon Bank?», choatixtherobot, 2026-08-19 | https://www.reddit.com/r/BankBallExchange/comments/1vsgu6l/ | letto il 2026-11-04 con i 17 commenti, da Arctic Shift con `tools/fetch-reddit.py`: conferma le specie della misura delle sfere (Rattata di Kanto e di Alola, Spearow, Paras, Ledyba, Taillow, Castform, Clamperl, Spinda, Wurmple) e aggiunge Mew in qualunque sfera da Smeraldo, Victini da Nero e Bianco, Darkrai da Diamante, Perla e Platino, entrati in `ELENCO-PRODUZIONE.md` come «sfere dei mitici», 33 voci prodotte | PKD |
| r/BankBallExchange 1vnb8sz, «"Permanent" Strange Ball ball combinations», PokeFreak7000, 2026-08-13 | https://www.reddit.com/r/BankBallExchange/comments/1vnb8sz/ | letto il 2026-11-04 con i 2 commenti: i Pokémon di GO catturati nella Safari Ball diventano Strana Ball in HOME; lavoro su Switch, nessun legame con Bank | PKD |
| r/PokemonHome, «How hard is it to obtain legitimate versions of these?», 2026-11-03 | https://www.reddit.com/r/PokemonHome/comments/1xmnrw6/ | letto il 2026-11-04 con `tools/fetch-reddit.py`, 142 commenti, dopo che `tools/verifica-link-progetto.py` ha risolto il collegamento di condivisione del proprietario https://www.reddit.com/r/PokemonHome/s/9rsKBS4SMX: tratta quattro cromatici evento di Scarlatto e Violetto, non le sfere; dice che oggi non hanno una via legittima se non lo scambio con chi li ha riscattati su più salvataggi, e che un esemplare generato dai dati della distribuzione è indistinguibile per HOME. Riguarda il lavoro su Switch | GEN |
| r/pokemonribbons, «What pokemon can get EVERY ribbon?», 2025-09-10 | https://www.reddit.com/r/pokemonribbons/comments/1ndpcj6/ | letto il 2026-11-04 con `tools/fetch-reddit.py`, 23 commenti, risolto dal collegamento del proprietario https://www.reddit.com/r/pokemonribbons/s/WDfgiJBDJe: le specie Ombra che possono avere ogni fiocco sono Sudowoodo, Sneasel, Piloswine, Heracross e Scizor da e-Reader in Colosseum, e 13 in XD, cioè le stesse 18 della misura della libreria in `FIOCCHI-PRIMA-DI-BANK.md`; un commento elenca per generazione le specie che arrivano a tutti i giochi rinunciando al fiocco Nazionale | PKD |
| r/pokemonribbons, «Updated list of All-Ribbon Masters?», 2025-04-17 | https://www.reddit.com/r/pokemonribbons/comments/1k16fpf/ | letto il 2026-11-04 con `tools/fetch-reddit.py`, risolto dal collegamento del proprietario https://www.reddit.com/r/pokemonribbons/s/P4uqKGRKoH: chiede un'infografica delle specie che possono avere tutti i fiocchi; la risposta rimanda a https://www.reddit.com/r/pokemonribbons/s/sKXeSNUy7D, aggiornata fino al DLC di Scarlatto e Violetto, letta nella riga seguente | PKD |
| r/pokemonribbons, «Shadow Pokémon compatibility for Switch games», 2023-12-18 | https://www.reddit.com/r/pokemonribbons/comments/18kzhk0/ | letto il 2026-11-04 nei 33 commenti con `tools/fetch-reddit.py`; il corpo è un diagramma in immagine, non aperto. È il diagramma di Venn delle specie Ombra di Colosseum e XD per Spada e Scudo, Scarlatto e Violetto e Leggende Arceus: chi sta al centro prende tutti i fiocchi. I commenti dicono che gli Ombra di XD sono bloccati al non cromatico, mentre quelli di Colosseum no | PKD |
| r/pokemonribbons, collegamento di condivisione del proprietario non risolto | https://www.reddit.com/r/pokemonribbons/s/Jkfgeb4zzk | letto il 2026-11-04 dalle fotografie dello schermo del proprietario (11), trascrizione in `_notes/lavoro/screenshot-fonti-2026-11-04.md`: il collegamento porta alla wiki di r/pokemonribbons, non a un post. Definisce il Fiocco Maestro, i giochi d'origine possibili, l'hardware necessario (cavo GBA-GameCube, pila, Transporter, Bank), due trappole (il fiocco Vittoria di Rubino, Zaffiro e Smeraldo solo con un esemplare al livello 50 o meno, il fiocco Orma da prendere in quarta generazione) e i limiti di legalità della comunità (clonazione, Pomeg, ACE, ROM di debug, fiocco Wi-Fi, cromatici di XD da immagine modificata). Serve alla produzione del Fiocco Maestro | PKD |
| Sotto-fonte di `1voa411`: Guide with Pictures: How to tell if a pokemon is legit or hacked (Maeno-san) | https://www.reddit.com/r/PokemonHome/comments/12vvhbk/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Guida alla legittimita degli esemplari: solo il bollo Pogo/HOME Recent prova la legittimita; segnali di falso sono 6 IV perfetti, OT sospetto o 00000, cromatici bloccati, nastri anomali, mosse o abilita errate, luogo di incontro al primo indice; nessuna voce persa con Bank, ma serve per valutare le copie da scambio. | PKD |
| Sotto-fonte di `1voa411`: Underleveled Pokemon guide (Pikmin34, post del 2020) | https://www.reddit.com/r/PokemonHome/comments/hhlm8k/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Guida alle forme sottolivellate (catturabili a livello minore di quello di evoluzione naturale): Gyarados L1 in B2W2, Magcargo L25 in FRLG, Pidgeot L3 in LGPE, Seismitoad L15 in BW, Salamence L9 e Toucannon L26 in USUM; nessuna voce di Bank, ma e una sfida di HOME da fare in gen 1-7 prima della chiusura. | PKD |
| Sotto-fonte di `1voa411`: Updated my overview: Transfer Pokemon from 2002 to 2024 (CengizMan) | https://www.reddit.com/r/PokemonHome/comments/1997e0q/ | letto il 2026-11-04 da un agente (letto (solo commenti; il corpo e un'immagine non letta)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Il corpo e un'immagine; i commenti dicono che Bank e Transporter sono l'unico ponte da gen 1-2 VC e GBA/DS verso HOME, che con firmware personalizzato si possono aggirare, e che la chiusura taglia fuori i giochi 3DS come gen 1-2. | PKD |
| Sotto-fonte di `1voa411`: Nearly 13 years ago, I bred a Porygon2 (Noaxzl) | https://www.reddit.com/r/PokemonHome/comments/18n6upy/ | letto il 2026-11-04 da un agente (letto (solo commenti; il corpo e una galleria non letta)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Post di racconto su un Porygon2 allevato in BW e portato avanti per generazioni; nessuna informazione operativa su Bank, un commento nota che i giochi vanno rigiocati prima che Bank chiuda. | PKD |
| Sotto-fonte di `1voa411`: Any advice for the battle tree I'm about to give up (LadyCiel97) | https://www.reddit.com/r/PokemonHome/comments/18sbp6k/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Richiesta di consigli sull'Albero Lotta di Sole/Luna: non è una fonte sulla chiusura di Bank, nessuna voce concreta. | PKD |
| Sotto-fonte di `1voa411`: Gen VI and Gen VII: The Post-Bank Ark (Roval3, 2026-10-14) | https://www.reddit.com/r/PokemonHome/comments/1x5rw3w/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Elenco di cio che va portato dentro i giochi gen 6 e 7 prima che Bank chiuda, perché li non si ottiene più: mitici (Mew, Celebi, Jirachi, Manaphy, Darkrai, Shaymin, Arceus, Victini, Keldeo, Meloetta, Genesect, Diancie, Hoopa, Volcanion; in gen 7 anche Deoxys, Marshadow, Zeraora), seconde copie di Keldeo e Hoopa e 3 Deoxys per le forme, Deerling non primaverile, Pumpkaboo, i primi 6 Pikachu con cappello, Darmanitan Zen e Rockruff Own Tempo, e le famiglie evolutive gen 7 non ottenibili; commenti: il Celebi VC passa solo da Transporter+Bank, i Vivillon sono bloccati per regione della console, lo Shiny Charm di gen 6 richiede il Pokedex Nazionale. | PKD |
| Sotto-fonte di `1voa411`: All new MoveDex entries available on Switch via FRLG (YOM2_UB, 2026-10-08) | https://www.reddit.com/r/PokemonHome/comments/1x0foc8/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Da FRLG su Switch verso HOME le mosse vengono riscritte con le ultime 4 di livello di Spada/Scudo (o USUM se la specie non è in SwSh): sblocca nel MoveDex mosse prima solo 3DS/GO: Feint Attack, Flame Burst, Foresight, Magnitude, Me First, Mud Sport, Natural Gift, Odor Sleuth, Punishment, Pursuit, Signal Beam, Snatch, Spider Web, Synchronoise, Wake-Up Slap, Water Sport, Wring Out; restano 36 mosse solo 3DS/GO/eventi (nei commenti). | PKD |
| Sotto-fonte di `1voa411`: Original Region Guides: Gen 1 (electroswingmix, 2025-11-18) | https://www.reddit.com/r/PokemonHome/comments/1p0hzxn/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Guida per ottenere ogni specie nel gioco d'origine (Oregional): esclusivita Rosso/Blu/Giallo, scambi in gioco (MARCEL, SPOT, MILES, ecc.), Mew solo con iniezioni/glitch, cromatici gen 1 solo per regali/scambi/statici, premi Stadium (Psyduck Amnesia, Farfetch'd Baton Pass, Gligar Earthquake); il genere di gen 1 si vede solo dopo Bank. | PKD |
| Sotto-fonte di `1voa411`: Here's a Checklist to 100% Complete Pokemon HOME (luuchuu808) | https://www.reddit.com/r/PokemonHome/comments/1bwr0l1/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Rimanda a un foglio da copiare con le attività di HOME e la scheda di cosa trasferire prima della chiusura di Bank (foglio 1R0H24, scaricato). | PKD |
| Sotto-fonte di `1voa411`: [DNS] Gen IV & V events (list inside) (JoseGamer33, 2020) | https://www.reddit.com/r/PokemonHome/comments/fugd8l/ | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Via DNS personalizzato per i Mystery Gift DS/3DS (DNS 178.62.43.212), con elenchi per gioco: Pearl 31 voci (Jirachi, Celebi, Manaphy, Darkrai, Shaymin, Arceus, Regigigas, cromatici di Milotic/Suicune/Entei/Raikou/Pichu, Lucario Doll, Pokétch), Platino 18, HG/SS 16 (Mew, Eevee cromatico, rotte Pokewalker), Bianco 27 (Victini, Keldeo, Meloetta, Genesect, Zekrom/Reshiram, cromatici di Larvitar/Dialga/Palkia/Giratina/Metagross); fonte non autorevole sulla legittimita. | PKD |
| Sotto-fonte di `1voa411`: Serebii: Black 2 / White 2 N's Pokemon | https://www.serebii.net/black2white2/nspokemon.shtml | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Con il Memory Link di BW si sbloccano in B2W2 a Chargestone Cave i Pokemon di N (OT N, ID 00002, non rinominabili): Purrloin, Boldore e gli altri della sua squadra; non è un contenuto esclusivo di Bank ma e legato al Memory Link. | PKD |
| Sotto-fonte di `1voa411`: Serebii: Sun/Moon unobtainable Pokemon | https://www.serebii.net/sunmoon/unobtainable.shtml | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Elenco di circa 419 specie non ottenibili in SM e raggiungibili solo via Pokemon Bank (da Bulbasaur a Yveltal, Diancie, Hoopa, Volcanion). | PKD |
| Sotto-fonte di `1voa411`: Serebii: Ultra Sun/Ultra Moon unobtainable Pokemon | https://www.serebii.net/ultrasunultramoon/unobtainable.shtml | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Elenco di 246 specie non disponibili in USUM e ottenibili solo con Bank, tra cui Nidoran, Hoopa, Volcanion, Marshadow, Zeraora. | PKD |
| Sotto-fonte di `1voa411`: Serebii: Alola Photo Club | https://www.serebii.net/ultrasunultramoon/alolaphotoclub.shtml | letto il 2026-11-04 da un agente (letto), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Gli sfondi del Photo Club si sbloccano usando Pokemon di Kanto, Johto, Hoenn, Sinnoh, Unova e Kalos (che richiedono Pokemon portati da Bank): Indigo Plateau, Bell Tower, Seafloor Cavern, Spear Pillar, Skyarrow Bridge, Lumiose City. | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: Hayley's Trades from | https://bulbapedia.bulbagarden.net/wiki/Hayley%27s_trades | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: *Pokémon Battle Revolution* | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Battle_Revolution | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: More details on Bulbapedia. | https://bulbapedia.bulbagarden.net/wiki/Sinjoh_Ruins | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: *Dream Radar* | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Dream_Radar | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: Swablu egg | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Box_Ruby_%26_Sapphire | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: CHANNEL Jirachi | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Channel | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: WISHMKR Jirachi | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Colosseum_Bonus_Disc | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: Hayley's Phione | https://bulbapedia.bulbagarden.net/wiki/My_Pok%C3%A9mon_Ranch | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: Gen VIII | https://bulbapedia.bulbagarden.net/wiki/Pikachu_in_a_cap | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: level 63 in Sw/Sh | https://bulbapedia.bulbagarden.net/wiki/Victini_(Pok%C3%A9mon | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Bulbapedia: Diamond Storm | https://m.bulbapedia.bulbagarden.net/wiki/Diamond_Storm_(move | non raggiunta dall'agente il 2026-11-04 (403 Cloudflare), poi letta lo stesso giorno dall'API di Bulbapedia: vedi la riga «Bulbapedia, undici pagine collegate dal post `1apiuee`» | PKD |
| Sotto-fonte di `1voa411`: Foglio pubblicato: elenco esaustivo dei Pokemon ottenibili da PNG (greenpangolin17) | https://docs.google.com/spreadsheets/d/e/2PACX-1vTusrkjjQVxfqANVboZbw-VplOUBioFRDcHi5yEz4tXupmNvs9s2MHDBPA0jBzS38Ic9UT6Xulr0Sko/pubhtml | letto il 2026-11-04 da un agente (letto (xlsx via /pub?output=xlsx)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: 5 schede: Info (categorie: scambio in gioco, regalo, uovo, interagibile, fossile, Game Corner, altro), Pre-Switch era (569 righe, da Rosso/Blu a USUM), Switch era (248 righe, da LGPE a Legends Z-A), Spin-offs (89 righe: Stadium, Colosseum, XD, Channel, Battle Revolution, Ranger, Dream Radar, demo ORAS/SM), Storage games (81 righe: Box RS, Ranch, HOME); colonne Gioco, Nome, OT/ID, richieste di scambio, categoria, commenti, spunta. | PKD |
| Sotto-fonte di `1voa411`: Documento pubblicato: Guide to Underleveled Pokemon (aggiornato 2026-08-16) | https://docs.google.com/document/d/e/2PACX-1vSZHF4sdFUmF0ttnVfgwFrKzfa99gm1OEy0UJ9KkFWvBA4fFKPyNcwWyfqaGS5CbFGtuk0M67cKEWI8/pub | letto il 2026-11-04 da un agente (letto (?output=txt rispondeva HTML, ne ho tolto i tag)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Versione aggiornata della guida del post hhlm8k: con la chiusura di Bank il 26 febbraio 2027 conviene dare priorità alle gen 1-7, in particolare 4-7; nessuna sottolivellata in Legends Z-A; elenca i luoghi per ogni specie sottolivellata (esclusi GO). | PKD |
| Sotto-fonte di `1voa411`: Foglio eventi DS gen 4-5 (1xvCQs2...) | https://docs.google.com/spreadsheets/d/1xvCQs2JprtSVOf47omRvoaMwTO7EXtRLKbdZyAnRc4U/edit?gid=1179485747 | letto il 2026-11-04 da un agente (letto (xlsx)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Schede BWB2W2Details, Orders, PlatinumDetails: elenco per gioco (B, W, B2, W2) con date di inizio e fine delle distribuzioni (es. Cloyster 2013-01-20), con DNS 178.62.43.212; serve per gli eventi di gen 4-5 recuperabili solo via DNS. | PKD |
| Sotto-fonte di `1voa411`: Foglio HOME Tasks (checklist di luuchuu808) | https://docs.google.com/spreadsheets/d/1R0H24zZ3MaxQY6IBnsPttUMD4MK4fXeOmcqPNrZJaKM/copy | letto il 2026-11-04 da un agente (letto (xlsx, esportazione pubblica)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Schede ReadMe e Home Tasks (957 righe, giapponese e inglese): ricerca Switch, sfide di scambio, sfide HOME, MoveDex, AbilityDex; contiene voci che richiedono Bank o Transporter ("Move Pokemon from Pokemon Bank", Eevee e Litwick portati con Poke Transporter, registrare Zekrom/Reshiram e Kyurem da B2W2) e rimanda al video di David Geese su cosa trasferire prima della chiusura. | PKD |
| Sotto-fonte di `1voa411`: Documento Johto Under-leveled Pokemon | https://docs.google.com/document/d/1lbcUDFVjqDQLn0INCJBrJvMTzzlQ-cpmzQCzp9rAQTs/edit?usp=drivesdk | letto il 2026-11-04 da un agente (letto (export txt)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Appunti su dove catturare in Johto le specie sottolivellate di G/S/C (es. Geodude L2, Bellsprout L3, Ledyba L3, Dunsparce L2 in Crystal durante uno sciame, Hoppip L3); non cita Bank ma sono sfide di HOME da giochi 3DS/VC. | PKD |
| Sotto-fonte di `1voa411`: Foglio Living Dex personale (TORNADO03) | https://docs.google.com/spreadsheets/d/1JOdD5FECYkZqWuLoc6vV1mhbBl_4AuvE/edit?gid=179090297 | letto il 2026-11-04 da un agente (letto (xlsx)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Tracker personale di living dex e dex cromatico con schede Hall of Fame, GO, Future Projects (Ribbon Master); non è una fonte sulla chiusura di Bank. | PKD |
| Sotto-fonte di `1voa411`: Foglio abilita nascoste perse con la chiusura (HA_Pokemon) | https://docs.google.com/spreadsheets/d/13rnovLx8TdIPAbh60Z--Q-kpDGxSkfvTw69QfpwDIE8/edit?usp=drivesdk | letto il 2026-11-04 da un agente (letto (xlsx)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Schede HA_Pokemon, Friend Safari, Data, Availability: segue i Pokemon non più ottenibili con abilita nascosta dopo lo spegnimento dei server 3DS; la colonna di acquisizione gen 7 dice Pokemon Bank per 395 specie, più 136 con SOS Battle e 38 con Evoluzione. | PKD |
| Sotto-fonte di `1voa411`: Archivio Google Drive (https://drive.google.com/file/d/1gX85mbFEIi7DrQSwe) | https://drive.google.com/file/d/1gX85mbFEIi7DrQSweJpX_xWFNtCVwIJR/view?usp=sharing | letto il 2026-11-04 dalla fotografia dello schermo del proprietario: è l'immagine `spewpa-fancy_south1.png` delle mappe di Scarlatto e Violetto di @vbbcla, la stessa raccolta delle due cartelle di Drive sotto; lavoro su Switch | PKD |
| Sotto-fonte di `1voa411`: Archivio Google Drive (https://drive.google.com/drive/folders/159W-2Wlo5s) | https://drive.google.com/drive/folders/159W-2Wlo5sPA5DSqHwijdVWuA9z4-qfe | letto il 2026-11-04 dalla copia scaricata dal proprietario, assorbita e poi cancellata dai suoi Download: «Pokemon Scarlet/Violet Random Encounter Maps» v2.0.1 di @vbbcla, dai dati di pkNX, 2 archivi (impronte in `_notes/fonti/raccolte/mappe-incontri-sv-2026-11-04/impronte-archivi.txt`), 763 testi conservati e riassunti in `riepilogo.tsv` della stessa cartella (701 specie e forme, 449 di Paldea e 252 di Kitakami; 29 solo in Scarlatto, 29 solo in Violetto), 2762 immagini di mappa non conservate. Lavoro su Switch, per trovare in Scarlatto e Violetto gli incontri dopo Bank | PKD |
| Sotto-fonte di `1voa411`: Archivio Google Drive (https://drive.google.com/drive/u/0/folders/1aBDkBW) | https://drive.google.com/drive/u/0/folders/1aBDkBWJbZj-3AYjDCd7K5NG9zCSFP9WT | letto il 2026-11-04: per il proprietario è la stessa raccolta della cartella sopra, assorbita insieme | PKD |
| Sotto-fonte di `1voa411`: Messaggio su Twitter/X | https://twitter.com/riiconnect24/status/1583996519325147137?s=46&t=zixZJ1jNdh4EIWdujbBRGg | letto il 2026-11-04 dalla fotografia dello schermo del proprietario, trascrizione in `_notes/lavoro/screenshot-fonti-2026-11-04.md`: RiiConnect24, 2022-10-23, chiede di cambiare il DNS di Wii e DS da 164.132.44.106 a 167.86.108.126, e precisa che Nero e Bianco si configurano dalle Impostazioni di sistema di DSi e 3DS. Utile solo alla via DNS per i doni di quarta e quinta generazione; il valore attuale del DNS non è verificato | PKD |
| Sotto-fonte di `1voa411`: Messaggio su Twitter/X | https://twitter.com/JoeMerrick/status/1664958038657187842 | letto il 2026-11-04 dalle fotografie dello schermo del proprietario (3), trascrizione in `_notes/lavoro/screenshot-fonti-2026-11-04.md`: Joe Merrick, 2023-06-03, un Basculegion al livello 1 da un Basculin Strisce Bianche che usa Struggle 98 volte contro un Magikarp, evoluto in Leggende Arceus e riportato in Scarlatto e Violetto. Solo Switch, nessun legame con Bank | PKD |
| Sotto-fonte di `1voa411`: How to Get Shiny Mew in Pokemon Home from 3DS Pokemon Red & Blue (8F) (AustinJohn) | https://www.youtube.com/watch?v=rvhuJsS4EhE | letto il 2026-11-04 da un agente (letto (sottotitoli automatici, tutti)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Procedura 8F per il Mew evento in Rosso/Blu VC su 3DS e il suo invio fino a Spada/Scudo e HOME passando da Poke Transporter e Bank, con il metodo per renderlo cromatico; richiede Bank e Transporter, quindi con la chiusura la via si perde. | PKD |
| Sotto-fonte di `1voa411`: Pokemon Heart Gold and Soul Silver - How To Get All Trade Pokemon | https://www.youtube.com/watch?v=xOBSFSiK2R0 | NON LETTO il 2026-11-04 nella corsa sulle sotto-fonti di `1voa411`: non trascritto (i sottotitoli automatici contengono solo musica e applausi, 634 caratteri) | PKD |
| Sotto-fonte di `1voa411`: Pokemon Black 2 and White 2: Yancy/Curtis SideQuest Guide (TheOneIntegral) | https://www.youtube.com/watch?v=tb0eeLjTMOo | letto il 2026-11-04 con la trascrizione locale sul processore (2494 parole): un ciclo di 12 scambi di Yancy e Curtis, tutti al livello 50, con oggetto e abilità nascosta; specie ricostruite da nomi storpiati, soprannomi e allenatori non dichiarati, nessun legame con Bank. Sintesi in `_notes/lavoro/video-e-athis-2026-11-04.md` | PKD |
| Sotto-fonte di `1voa411`: These Shiny Pokemon will soon be IMPOSSIBLE to register in Pokemon Home | https://www.youtube.com/watch?v=IdlKn5oJyxI | letto il 2026-11-04 da un agente (letto (sottotitoli automatici)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Le voci cromatiche del Pokedex di HOME si ottengono scansionando i QR code di Isola in SM/USUM (10 al giorno), salvando, aprendo il gioco in Bank e poi trasferendo: necessari per Victini, Keldeo (2 forme), Meloetta (2), Ash-Greninja, Vivillon Poke Ball, Hoopa (2), Volcanion; consigliati Mew, Unown, Celebi, Jirachi, Deoxys, Manaphy, Darkrai, Shaymin, Arceus, Genesect, Diancie, Type: Null, Silvally; Cosmog, Cosmoem, Magearna (anche colore originale) e Marshadow non hanno QR. | PKD |
| Sotto-fonte di `1voa411`: Everything LOST without Pokemon Bank | https://www.youtube.com/watch?v=Om0Wljzq5Oc | letto il 2026-11-04 da un agente (letto (sottotitoli automatici, tutti)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Video del 2023 (prima dell'Indigo Disk): senza Bank non si registrano in HOME 37 specie/forme non su Switch: Celebi (VC Crystal) e Deoxys (ORAS, 4 forme), gen 5 Snivy/Tepig e linee, Pansage/Pansear/Panpour, Patrat/Watchog, Blitzle/Zebstrika, i mitici Victini/Meloetta/Genesect (via DNS), Furfrou, Pikipek/Trumbeak/Toucannon, Minior, Magearna, Zeraora, Marshadow, Pikachu con cappello, Greninja Battle Bond; 72 mosse fuori da gen 8-9 (24 in LGPE) tra cui Barrage, Dragon Rage, Heal Order, Powder, Psycho Boost, Nightmare, Return, Frustration; abilita non su Switch: Victory Star, Shields Down, Battle Bond, Soul-Heart; alcuni dati superati (Minior e Zebstrika tornano nel DLC). | PKD |
| Sotto-fonte di `1voa411`: Everything STILL Stuck Behind Pokemon Bank (Indigo Disk Update) | https://www.youtube.com/watch?v=yyIa9611uZk | letto il 2026-11-04 con la trascrizione locale sul processore (`tools/trascrivi-video-cpu.py`, 4706 parole, in `_notes/fonti/raccolte/sotto-fonti-1voa411-2026-11-04/video/`), perché i sottotitoli automatici hanno risposto 429 a tre tentativi; nomi propri storpiati dal riconoscimento e tempi stimati, da riverificare sul video prima di citarli. Elenca come bloccati dietro Bank Spinda, Celebi, le forme di Deoxys, dieci specie di quinta generazione, Furfrou, Vivillon Poké Ball, i mitici di sesta e settima, i cromatici di Celebi, Deoxys, Mew, Jirachi, Manaphy, Darkrai, Genesect e Diancie, 46 mosse, Victory Star, Battle Bond e Soul-Heart; Deoxys, Manaphy e Darkrai cromatici entrano in `ELENCO-PRODUZIONE.md` con la legalità da verificare. Sintesi in `_notes/lavoro/video-e-athis-2026-11-04.md` | PKD |
| Sotto-fonte di `1voa411`: How much can you complete the Pokemon Home Pokedex using only the Switch games? | https://www.youtube.com/watch?v=RHybpfl1Cgo | letto il 2026-11-04 da un agente (letto (sottotitoli manuali)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Con soli giochi Switch senza Bank, GO ne eventi: 959 specie su 1008 (95%), 742/808 mosse (92%), 290/296 abilita (98%); abilita non ottenibili: Battle Bond, Galvanize e Power of Alchemy (nascoste di Geodude e Grimer di Alola), Shields Down, Soul-Heart, Victory Star; le abilita legate a Mega e Primal si registrano depositando la forma base. | PKD |
| Sotto-fonte di `1voa411`: HOW EASILY CAN YOU COMPLETE PROFESSOR OAK'S CHALLENGE IN POKEMON RED/BLUE? | https://www.youtube.com/watch?v=1nC7gAAdSPo | letto il 2026-11-04 da un agente (letto (sottotitoli automatici, solo introduzione)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Video su una sfida di Pokedex in Rosso/Blu; non cita Bank ne HOME. | PKD |
| Sotto-fonte di `1voa411`: HOW EASILY CAN YOU CATCH EVERY POKEMON IN RED/BLUE/YELLOW? (PART 1) | https://www.youtube.com/watch?v=7dcg_XMBUTI | letto il 2026-11-04 da un agente (letto (sottotitoli automatici, solo introduzione)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Pokedex completo in gen 1 senza scambi; non cita Bank ne HOME. | PKD |
| Sotto-fonte di `1voa411`: How I got a FULL GEN 1 LIVING DEX using POKEBALLS ONLY! (The domiNATION) | https://www.youtube.com/watch?v=NByMz7VUCr4 | letto il 2026-11-04 da un agente (letto (sottotitoli automatici)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Living dex gen 1 in HOME; avverte di scaricare i giochi VC gen 1-2, Bank e Poke Transporter prima della chiusura dell'eShop il 27 marzo (2023) e di abbonarsi a Bank per usarlo; il metodo manda gli starter a Bank per ricominciare. | PKD |
| Sotto-fonte di `1voa411`: Completing the Pokedex in Pokemon Yellow without trading to another game | https://www.youtube.com/watch?v=CL3xn_Miai0 | letto il 2026-11-04 da un agente (letto (sottotitoli automatici)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Pokedex di Giallo con glitch senza scambi; nessun riferimento a Bank o HOME. | PKD |
| Sotto-fonte di `1voa411`: Low Level Kingambits | https://www.youtube.com/watch?v=alqy1Truez8 | NON LETTO il 2026-11-04 nella corsa sulle sotto-fonti di `1voa411`: non trascritto (nessun sottotitolo; trascrizione CPU non fatta perché per titolo non tratta Bank) | PKD |
| Sotto-fonte di `1voa411`: Pokemon EMERALD is AMAZING for SHINY JIRACHIS (e-Reader) | https://www.youtube.com/watch?v=8neWF6tQBRc | letto il 2026-11-04 da un agente (letto (sottotitoli automatici)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: RNG di un Jirachi cromatico tramite e-card in Smeraldo con e-Reader GBA; nessun riferimento a Bank o HOME. | PKD |
| Sotto-fonte di `1voa411`: I made DLC for Pokemon Emerald (Without hacking...) | https://www.youtube.com/watch?v=gjcrMzTGuwk | letto il 2026-11-04 da un agente (letto (sottotitoli automatici)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Eventi personalizzati in Smeraldo con e-Reader su gioco non modificato; nessun riferimento a Bank o HOME. | PKD |
| Video di im a blisy, «the toughest RNG manip of all time. It's kyogre. It's shiny. it's 6 iv. it's using a painting.», 2023-04-01 | https://www.youtube.com/watch?v=xxyQFPqltiM | riletto il 2026-11-04 su richiesta del proprietario: diretta di 2 ore e 26 minuti in cui si ottiene in Zaffiro, non in Smeraldo come scritto qui fino al 2026-11-04, un Kyogre cromatico con 6 IV perfetti, cambiando il seme del generatore casuale guardando un dipinto del museo; trascrizione locale in corso in `_notes/fonti/raccolte/rng-blisy-2026-11-04/`, descrizione letta per intero, e le sue fonti nelle righe che seguono. Il Kyogre entra nei lotti (ADR-113) | ACE, PKD |
| Canale YouTube di im a blisy, elenco dei video e delle dirette | https://www.youtube.com/channel/UCpXZeYuWGhw_zBdjajmol9w | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115): 434 video e 683 dirette elencati, 27 descrizioni lette, che danno solo l'elenco degli strumenti; seme, fotogramma, natura e IV dei candidati vengono dai titoli | ACE, PKD |
| Video di blisy, Mewtwo Timido 31/28/31/31/31/31 in Verde Foglia, seme C93C, fotogramma 10636 | https://www.youtube.com/watch?v=DLhMYbMS4b8 | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), solo titolo e descrizione: il seme e il fotogramma del titolo rifanno il Mewtwo conforme, trovato al fotogramma 10635 per la diversa convenzione di conteggio | ACE, PKD |
| Video di blisy, Latias 31/28/31/31/31/31 in Smeraldo con il metodo del video di lotta | https://www.youtube.com/watch?v=2l3srBIvhAE | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), solo titolo e descrizione: oltre 480 ore di tentativi | ACE, PKD |
| Video di blisy, Articuno Calmo 31/29/31/31/31/31 in Verde Foglia con il Teachy TV | https://www.youtube.com/watch?v=OUqPVGgimAs | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), solo titolo | ACE, PKD |
| Video di blisy, Zapdos Calmo 31/x/31/30/31/31 Introforza Erba 68 in Rosso Fuoco e Verde Foglia | https://www.youtube.com/watch?v=AisCXjqPonI | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), solo titolo e descrizione | ACE, PKD |
| Video di blisy, Lapras Sicuro 31/x/31/31/30/31 in Verde Foglia con il Teachy TV | https://www.youtube.com/watch?v=fPLzV0MR7rk | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), solo titolo | ACE, PKD |
| Post di r/pokemonrng 1w0hbtz, Lugia cromatico Sicuro 31/0/31/31/31/30 in Chic Ball, Smeraldo | https://redd.it/1w0hbtz | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), via Arctic Shift, solo titolo e testo del post | ACE, PKD |
| Post di r/pokemonrng 1sgeqjn, Groudon cromatico Deciso 31/31/31/17/31/31, Smeraldo | https://redd.it/1sgeqjn | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), via Arctic Shift, solo titolo e testo del post | ACE, PKD |
| Post di r/pokemonrng 1x6j16r, Giratina cromatico Modesto con sei IV perfetti in Sub Ball, Platino | https://redd.it/1x6j16r | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), via Arctic Shift, solo titolo e testo del post | ACE, PKD |
| Post di r/pokemonrng 1xkhq1a, Mew cromatico Timido con sei IV perfetti in Sub Ball, Smeraldo giapponese | https://redd.it/1xkhq1a | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), via Arctic Shift, solo titolo e testo del post | ACE, PKD |
| Post di r/pokemonrng 12bh50n, Deoxys cromatico con sei IV perfetti, Smeraldo | https://redd.it/12bh50n | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), via Arctic Shift, solo titolo e testo del post | ACE, PKD |
| Post di r/pokemonrng 1vsrydf, Eevee cromatico Timido con sei IV perfetti, Rosso Fuoco | https://redd.it/1vsrydf | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115), via Arctic Shift, solo titolo e testo del post | ACE, PKD |
| Retail Pokémon RNG, guida agli statici perfetti di Smeraldo | https://retailrng.com/emerald/advanced/perfectstatic/ | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115): dipinto e Battle Record come sorgenti del seme | ACE, PKD |
| Retail Pokémon RNG, guida agli statici perfetti di Rosso Fuoco e Verde Foglia | https://retailrng.com/frlg/advanced/perfect-static-manip/ | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115) | ACE, PKD |
| Retail Pokémon RNG, sezione di Rubino e Zaffiro | https://retailrng.com/rs/ | NON LETTO il 2026-11-04: indicato dal censimento come la guida da leggere per la ricetta del Kyogre | ACE, PKD |
| Retail Pokémon RNG, convertitore per i dipinti di FlowTimer | https://retailrng.com/tools/flowtimertools/paintflowtimerconverter/ | NON LETTO il 2026-11-04: strumento, elencato dal censimento | ACE, PKD |
| Retail Pokémon RNG, articolo sulla sezione inutilizzata della memoria flash di terza generazione | https://retailrng.com/article/gen3sunusedflashmemorysection/ | letto il 2026-11-04 da un agente nel censimento della comunità RNG (`_notes/lavoro/rng-comunita-2026-11-04.md`, ADR-115): la base degli eventi E-Reader di blisy | ACE, PKD |
| Strumenti di blisy per i dipinti | https://blisy.net/blisypaint.html | NON LETTO il 2026-11-04: elencato nelle descrizioni dei video di blisy | ACE, PKD |
| Gen 3 Seed Assistant | https://github.com/jjaldridge2009/Gen-3-Seed-Assistant | NON LETTO il 2026-11-04: strumento elencato nelle descrizioni dei video di blisy | ACE, PKD |
| Foglio dei seme di Rosso Fuoco e Verde Foglia, indirizzo senza scheda | https://docs.google.com/spreadsheets/d/1Mf3F4kTvNEYyDGWKVmMSiar3Fwh1PLzWVXUvGx9YxfA/ | lo stesso foglio sorvegliato da `tools/controlla-fonti-vive.py`; trovato cambiato a ogni apertura dal 2026-11-04; riletto il 2026-11-09 (esportazione xlsx in `_notes/fonti/raccolte/frlg-seeds-2026-11-09/`) e confrontato cella per cella con la copia del 2026-11-07: nessuna cella diversa nelle 9 schede. Il cambiamento era un falso allarme dello strumento, che improntava l'indirizzo in memoria delle formule matriciali | ACE, PKD |
| Wiki di r/pokemonrng | https://www.reddit.com/r/pokemonrng/wiki/index/ | NON LETTO il 2026-11-04: pagina di verifica anti-bot, old.reddit.com risponde 403 | ACE, PKD |
| Smogon, forum Pokémon RNG Research | https://www.smogon.com/forums/forums/pokemon-rng-research.86/ | NON LETTO il 2026-11-04: pagina con script offuscato | ACE, PKD |
| pokemon-rng.com | https://pokemon-rng.com/ | NON LETTO il 2026-11-04: Access Denied | ACE, PKD |
| Project Pokémon | https://projectpokemon.org/home/ | raggiunto il 2026-11-04, nessuna pagina sull'RNG trovata | ACE, PKD |
| Video consegnato dal proprietario sul Mew in Cura Ball | https://www.youtube.com/watch?v=curzFUfXvHg | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): solo titolo e descrizione con yt-dlp, il parlato è NON LETTO; non parla di sfere | PKD |
| Video consegnato dal proprietario sul glitch di Mew di prima generazione | https://www.youtube.com/watch?v=5RJMO1t-4wY | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): solo titolo e descrizione con yt-dlp, il parlato è NON LETTO | PKD |
| Pokémon Millennium, il bug di Mew | https://www.pokemonmillennium.net/videogiochi/bug-dei-giochi-pokemon/bug-di-mew/ | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): descrive il glitch di prima generazione e non nomina sfere | PKD |
| Bulbapedia, Heal Ball | https://bulbapedia.bulbagarden.net/wiki/Heal_Ball | NON LETTO il 2026-11-05: 403 | PKD |
| Serebii, pagina di Mew | https://www.serebii.net/pokemon/mew/ | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116) | PKD |
| Serebii, Mystery Box di Pokémon GO | https://www.serebii.net/pokemongo/mysterybox.shtml | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): Meltan e Melmetal si ottengono da GO | PKD |
| Serebii, trasferimenti di Pokémon HOME | https://serebii.net/pokemonhome/transfer.shtml | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116) | PKD |
| Nintendo, come trasferire Pokémon in Let's Go Pikachu ed Eevee | https://www.nintendo.com/en-gb/Support/Nintendo-Switch/How-to-Transfer-Pokemon-Pokemon-Let-s-Go-Pikachu-Pokemon-Let-s-Go-Eevee--1471453.html | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): esclude da GO verso Let's Go i Pokémon scoperti in un'altra regione | PKD |
| PokeAPI | https://pokeapi.co/api/v2/ | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): mosse e metodi di apprendimento dei compagni di Let's Go e di Doppio Pugno d'Acciaio | PKD |
| Pokémon Database, Zippy Zap | https://pokemondb.net/move/zippy-zap | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): le mosse dei compagni non si usano in Spada e Scudo, Diamante Lucente e Scarlatto e Violetto | PKD |
| PKHeX, verificatori della sfera | https://github.com/kwsch/PKHeX/tree/master/PKHeX.Core/Legality/Verifiers/Ball | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): la base della conclusione sul Mew, letta anche nel clone locale | PKD |
| PKHeX, dati degli incontri | https://github.com/kwsch/PKHeX/tree/master/PKHeX.Core/Legality/Encounters/Data | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116) | PKD |
| PKHeX, incontri | https://github.com/kwsch/PKHeX/tree/master/PKHeX.Core/Legality/Encounters | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116) | PKD |
| PKHeX, trasferimenti alla settima generazione | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/Encounters/Templates/Gen7/EncounterTransfer7.cs | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116): la Console Virtuale arriva sempre in Poké Ball | PKD |
| PKHeX, mosse di Let's Go | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/LearnSource/Sources/LearnSource7GG.cs | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116) | PKD |
| PKHeX, allevamento | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/Breeding.cs | letto il 2026-11-05 da un agente per la domanda sul Mew in Cura Ball e sulle mosse di Let's Go (`_notes/lavoro/mew-cura-ball-e-mosse-lgpe-2026-11-05.md`, ADR-116) | PKD |
| Post di r/pokemonrng 1x5scg3, Eevee cromatico di XD Deciso 31/31/29/22/31/30 | https://redd.it/1x5scg3 | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116), via Arctic Shift | ACE, PKD |
| Video di blisy, Celebi di Ageto Sicuro 31/12/31/31/31/31 | https://www.youtube.com/watch?v=w6NnD2eToHs | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Video, Mewtwo Timido 31/1/31/31/31/31 in Pokémon Y | https://www.youtube.com/watch?v=fcLZvXbsvaM | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Video, Uxie Placido 31/x/31/31/31/0 in Platino | https://www.youtube.com/watch?v=K4jmAp_AQKU | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Video, Phantump cromatico da uovo in XY | https://www.youtube.com/watch?v=cXdu0i97Tqg | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Video di blisy, Taillow cromatico da uovo in Zaffiro | https://www.youtube.com/watch?v=6KBoOurIeeU | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Video, Salandit cromatico in Sole | https://www.youtube.com/watch?v=x6Hn46znGVA | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Video, Cobalion cromatico in Ultraluna | https://www.youtube.com/watch?v=cqliC1D7T7g | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Video, Thundurus cromatico in Ultraluna | https://www.youtube.com/watch?v=Yle2D56lHlY | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116) | ACE, PKD |
| Post di r/pokemonrng 1avo158, Jirachi WISHMKR cromatico | https://redd.it/1avo158 | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117), via Arctic Shift; la ricerca del seme del 2026-11-05 misura che nessuno dei 9 WISHMKR cromatici è Allegro con PS, Attacco e Velocità a 31 | ACE, PKD |
| Post di r/pokemonrng 1x6sx7p, Metang cromatico della Zona Safari di HeartGold | https://redd.it/1x6sx7p | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117), via Arctic Shift | ACE, PKD |
| Video di blisy, Jirachi di Channel Sicuro 31/19/30/31/30/31 | https://www.youtube.com/watch?v=AusQZbBSrFE | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117); la ricerca del seme misura tre semi per quegli IV, nessuno cromatico | ACE, PKD |
| Video di blisy, Hitmontop ombra 31/31/31/x/31/31 | https://www.youtube.com/watch?v=BdTgd0iQx_0 | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117) | ACE, PKD |
| Video di blisy, Skarmory ombra 31/31/31/x/31/31 | https://www.youtube.com/watch?v=BucjlvtgK9Y | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117) | ACE, PKD |
| Video di blisy, Miltank ombra 31/31/31/x/31/31 | https://www.youtube.com/watch?v=rsaaoHNaYjY | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117) | ACE, PKD |
| Video di blisy, Croconaw ombra cromatico Deciso | https://www.youtube.com/watch?v=OMj9N2F_6pc | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117) | ACE, PKD |
| Video di blisy, Raikou ed Entei ombra cromatici | https://www.youtube.com/watch?v=hLnVdejs73A | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117) | ACE, PKD |
| Video di blisy, Suicune ombra cromatico Modesto 31/10/30/31/31/31 | https://www.youtube.com/watch?v=wPDPLSzbVYU | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117) | ACE, PKD |
| Video, Zapdos cromatico o perfetto di prima generazione | https://www.youtube.com/watch?v=yZQ10BBIz-Y | letto il 2026-11-05 da un agente nel censimento della comunità RNG, solo titolo e descrizione (ADR-116, ADR-117) | ACE, PKD |
| PokéFinder (Admiral-Fish), strumento RNG gen 3-8 | https://github.com/Admiral-Fish/PokeFinder | letto il 2026-11-04 da un agente: README e release lette, v4.4.2 del 2026-10-18, GPL-3.0, codice non letto il 2026-11-04 | ACE |
| RNGReporter (Admiral-Fish), archiviato | https://github.com/Admiral-Fish/RNGReporter | letto il 2026-11-04 da un agente: README e release lette, v10.3.4 del 2018-04-30, superato da PokéFinder il 2026-11-04 | ACE |
| FlowTimer-Java (stringflow) | https://github.com/stringflow/FlowTimer-Java | letto il 2026-11-04 da un agente: README e release lette, 1.8 del 2019-10-04, binario non scaricato il 2026-11-04 | ACE |
| 3DSRNGTool (wwwwwwzx), RNG gen 6/7 | https://github.com/wwwwwwzx/3DSRNGTool | letto il 2026-11-04 da un agente: README parziale e release lette, v1.0.6 del 2024-04-08, MIT il 2026-11-04 | ACE |
| FlowTimer web (gunnermaniac) | https://gunnermaniac.com/ft | letta solo la pagina statica, rimanda al download il 2026-11-04 | ACE |
| Convertitore Frames to MS (blisy.net) | https://blisy.net/flowtimerconverter.html | letta solo l'interfaccia, formule non verificate il 2026-11-04 | ACE |
| BlisyTV, calcolatore Teachy TV (blisy.net) | https://blisy.net/blisytv.html | letta solo l'interfaccia, formule non verificate il 2026-11-04 | ACE |
| FRLG Seeds, foglio Google di seed iniziali | https://docs.google.com/spreadsheets/d/1Mf3F4kTvNEYyDGWKVmMSiar3Fwh1PLzWVXUvGx9YxfA/edit#gid=0 | letto il 2026-11-04 da un agente: esportato xlsx, 9 schede lette a campione, seed non verificati il 2026-11-04 | ACE |
| Foglio «Leaf Green Seeds» di po e 10Ben, collegato dal foglio FRLG Seeds | https://docs.google.com/spreadsheets/d/12TUcXGbLY_bBDfVsgWZKvqrX13U6XAATQZrYnzBKP6Y | letto il 2026-11-04 dall'esportazione pubblica, copia in `_notes/fonti/raccolte/rng-blisy-2026-11-04/fonti/`: semi iniziali di Verde Foglia inglese per tempo d'introduzione su GBA e NDS e per impostazione audio e pulsanti, 2440 righe per scheda in cinque varianti di pulsante tenuto, e una scheda di semi utili con le distribuzioni di IV e il metodo; dati non verificati sul gioco | ACE |
| Cartella Drive di Eon Timer 3 | https://drive.google.com/drive/folders/1UAIyj7bTW6bWACfgwo7OLo541lF2r_gF | NON LETTO nel contenuto: solo tre archivi eseguibili, non scaricati, elenco visibile senza login il 2026-11-04 | ACE |
| EonTimer web (DasAmpharos), sostituto leggibile | https://github.com/DasAmpharos/EonTimer | letto il 2026-11-04 da un agente: README e release lette, 3.0.0-rc.8 del 2026-03-17 il 2026-11-04 | ACE |
| Playlist Gen 3 del canale im a blisy | https://www.youtube.com/playlist?list=PL4o9bTT3px_h08zUFb3oChEFku_jG6zyt | letto il 2026-11-04 da un agente: solo 20 titoli, NON TRASCRITTA, elenco del 2026-11-04 | ACE |
| Playlist Colosseum del canale im a blisy | https://www.youtube.com/playlist?list=PL4o9bTT3px_iW1BJ9aqAv59cp-oB_CxV4 | letto il 2026-11-04 da un agente: solo 15 titoli, NON TRASCRITTA, elenco del 2026-11-04 | ACE |
| Playlist XD del canale im a blisy | https://www.youtube.com/playlist?list=PL4o9bTT3px_iXpGqyn9FsmlhRZ2eDacXQ | letto il 2026-11-04 da un agente: solo 7 titoli, NON TRASCRITTA, elenco del 2026-11-04 | ACE |
| Blog di sina-poke (CoTool, Colosseum) | http://sina-poke.hatenablog.com/ | letto il 2026-11-04 dalla copia della Wayback Machine del 2025-03-25, perché il sito risponde 403 a un client senza browser: blog giapponese di ricerca sulla manipolazione del generatore casuale, con il Mew cromatico di My Pokémon Ranch, la generazione di Ho-Oh in Colosseum, la protezione dalla cromaticità in XD con gli ID fittizi, e strumenti per la sesta e la settima generazione; autore di CoTool | ACE |
| CoTool v1.01, strumento per la manipolazione del generatore casuale di Colosseum, di sina-poke | http://sina-poke.hatenablog.com/ | letto il 2026-11-04 dall'archivio consegnato dal proprietario (`CoTool v1.01.7z`, 237 MB, SHA-256 `7cc63a6a…`, cancellato dopo la lettura): letti l'elenco dei file e il `readme.txt`, conservati in `_notes/fonti/raccolte/rng-blisy-2026-11-04/`; l'eseguibile, 239 MB, non è stato avviato. Ricerca del seme iniziale con riconoscimento d'immagine, calcolo dell'attesa per l'ID allenatore, ricerca del seme dal battito di ciglia, versione del 2020-02-27 | ACE |
| Sotto-fonte di `1voa411`: How to Get Events & Online to Work in the DS Pokemon Games in 2026 | https://www.youtube.com/watch?v=HSYtttS0nWI | letto il 2026-11-04 da un agente (letto (sottotitoli automatici)), in sintesi, nella corsa sulle sotto-fonti di `1voa411`: Configurazione del DNS (3DS per gen 5, hotspot per DS o gen 4, rete senza password) che riattiva eventi, scambi e GTS dei giochi gen 4-5; il codice DNS va cercato sul sito Pokemon Classic Network. | PKD |
| Sotto-fonti di `1voa411` che non sono fonti o sono immagini | https://www.reddit.com/r/PokemonHome/comments/1apiuee/ | catalogate il 2026-11-04: 17 non fonti (bot di Reddit, pagine di composizione, profili, canali, invito Discord) e 33 immagini dei post non aperte; elenco in `_notes/lavoro/sotto-fonti-1voa411-2026-11-04.md` | PKD |

## Le consegne del proprietario del 2026-11-06: i 46 eventi senza carta e le fonti per completarli

Il proprietario ha consegnato il 2026-11-06 un file di testo compilato a mano, copiato per intero in `_notes/fonti/consegne/2026-11-06-retrogame/RETROGAME.txt` (SHA-256 `1642aa34…857b`) e assorbito in `_notes/fonti/consegne/CONSEGNA-2026-11-06-EVENTI.md`. Il file porta 69 indirizzi distinti, tutti qui sotto: 36 sono nuovi nel registro, 33 erano già nominati. Nessuno è stato letto nel giro della consegna; lo stato di ciascuno si aggiorna qui quando lo si legge. Le schede che il file associa a questi indirizzi sono in gran parte sintesi automatiche di un motore di ricerca e non valgono come lettura della fonte (ADR-118).

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Bulbapedia, Ash's Charizard: le distribuzioni del Charizard di Ash | https://bulbapedia.bulbagarden.net/wiki/Ash%27s_Charizard | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, Hayley: il personaggio del Ranch | https://bulbapedia.bulbagarden.net/wiki/Hayley | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, Hayley: il personaggio del Ranch | https://bulbapedia.bulbagarden.net/wiki/Hayley%27s_trades | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni Nintendo Network americane di sesta generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_American_region_Nintendo_Network_event_Pok%C3%A9mon_distributions_in_Generation_VI | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni Nintendo Network americane di Sole, Luna, Ultrasole e Ultraluna (indirizzo completo, con le virgole del titolo) | https://bulbapedia.bulbagarden.net/wiki/List_of_American_region_Nintendo_Network_event_Pok%C3%A9mon_distributions_in_Pok%C3%A9mon_Sun%2C_Moon%2C_Ultra_Sun%2C_and_Ultra_Moon | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni a codice americane di sesta generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_American_region_serial_code_event_Pok%C3%A9mon_distributions_in_Generation_VI | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni tedesche di terza generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_German_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni a codice giapponesi di sesta generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_Japanese_region_serial_code_event_Pok%C3%A9mon_distributions_in_Generation_VI | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni a codice giapponesi di Sole, Luna, Ultrasole e Ultraluna (indirizzo completo, con le virgole del titolo) | https://bulbapedia.bulbagarden.net/wiki/List_of_Japanese_region_serial_code_event_Pok%C3%A9mon_distributions_in_Pok%C3%A9mon_Sun%2C_Moon%2C_Ultra_Sun%2C_and_Ultra_Moon | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni a codice coreane di sesta generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_Korean_region_serial_code_event_Pok%C3%A9mon_distributions_in_Generation_VI | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, gli eventi del Tanabata | https://bulbapedia.bulbagarden.net/wiki/List_of_Tanabata_event_Pok%C3%A9mon | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, il Trade and Battle Day di Toys 'R' Us del 2004 (JEREMY) | https://bulbapedia.bulbagarden.net/wiki/List_of_Trade_and_Battle_Day_event_Pok%C3%A9mon_distributions | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni Wi-Fi giapponesi di quinta generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_Wi-Fi_Japanese_event_Pok%C3%A9mon_distributions_in_Generation_V | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, indice di tutte le liste di distribuzioni | https://bulbapedia.bulbagarden.net/wiki/List_of_event_Pok%C3%A9mon_distributions | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, distribuzioni locali giapponesi di quinta generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_local_Japanese_event_Pok%C3%A9mon_distributions_in_Generation_V | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Bulbapedia, Pokémon with You | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_with_You | letta il 2026-11-07 da una copia della Wayback Machine (l'API era dietro una verifica anti-bot), in `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/`; per le pagine di sesta e settima generazione la copia archiviata porta i soli titoli delle distribuzioni (ADR-119) | PKD, EVT |
| Pastebin collegato al filo dei semi del Jirachi di Channel | https://pastebin.com/KAqQCEGa | letta il 2026-11-07 in forma grezza: semi e spread del Jirachi di Channel, nessuna riga 31/19/30/31/30/31 Sicuro | PKD, EVT |
| Pastebin collegato al filo dei semi del Jirachi di Channel | https://pastebin.com/YnFVxHDR | letta il 2026-11-07 in forma grezza: semi e spread del Jirachi di Channel, nessuna riga 31/19/30/31/30/31 Sicuro | PKD, EVT |
| PocketMonsters.net, scheda evento 388 | https://pocketmonsters.net/eventpokemon/388 | letta il 2026-11-07 per intero da un subagent: 1447 schede su 1447, dal 2003 al 2016, in `_notes/fonti/raccolte/pocketmonsters-2026-11-06/`; il sito non dà ID, lingua e oggetto (ADR-119) | PKD, EVT |
| Pokémon Historian, sito intero da esplorare in ogni sottosezione | https://pokemonhistorian.com/ | letta il 2026-11-07 per intero da un subagent attraverso l'API REST di WordPress: 501 pagine, 498 lette, 3 protette da password, 982 voci in `_notes/fonti/raccolte/pokemonhistorian-2026-11-06/` (ADR-119) | PKD, EVT |
| Pokémon Historian, sezione Daisuki GTS | https://pokemonhistorian.com/daisukigts/ | letta il 2026-11-07 per intero da un subagent attraverso l'API REST di WordPress: 501 pagine, 498 lette, 3 protette da password, 982 voci in `_notes/fonti/raccolte/pokemonhistorian-2026-11-06/` (ADR-119) | PKD, EVT |
| Pokémon Historian, Daisuki goes Platinum | https://pokemonhistorian.com/daisukigts/daisuki-goes-platinum/ | letta il 2026-11-07 per intero da un subagent attraverso l'API REST di WordPress: 501 pagine, 498 lette, 3 protette da password, 982 voci in `_notes/fonti/raccolte/pokemonhistorian-2026-11-06/` (ADR-119) | PKD, EVT |
| Pokémon Historian, Game Freak Psyduck | https://pokemonhistorian.com/daisukigts/gamefreak-psyduck/ | letta il 2026-11-07 per intero da un subagent attraverso l'API REST di WordPress: 501 pagine, 498 lette, 3 protette da password, 982 voci in `_notes/fonti/raccolte/pokemonhistorian-2026-11-06/` (ADR-119) | PKD, EVT |
| Pokémon Historian, Magikarp of Love | https://pokemonhistorian.com/daisukigts/magikarp-of-love/ | letta il 2026-11-07 per intero da un subagent attraverso l'API REST di WordPress: 501 pagine, 498 lette, 3 protette da password, 982 voci in `_notes/fonti/raccolte/pokemonhistorian-2026-11-06/` (ADR-119) | PKD, EVT |
| Pokémon Historian, Minidaisukis | https://pokemonhistorian.com/daisukigts/minidaisukis/ | letta il 2026-11-07 per intero da un subagent attraverso l'API REST di WordPress: 501 pagine, 498 lette, 3 protette da password, 982 voci in `_notes/fonti/raccolte/pokemonhistorian-2026-11-06/` (ADR-119) | PKD, EVT |
| Pokémon Historian, indice degli eventi | https://pokemonhistorian.com/pokemon-event-index/ | letta il 2026-11-07 per intero da un subagent attraverso l'API REST di WordPress: 501 pagine, 498 lette, 3 protette da password, 982 voci in `_notes/fonti/raccolte/pokemonhistorian-2026-11-06/` (ADR-119) | PKD, EVT |
| Project Pokémon, archivio dei file da analizzare per intero | https://projectpokemon.org/home/files | l'archivio dei file è la galleria `projectpokemon/EventsGallery`, letta per intero il 2026-10-05 e sorvegliata a ogni apertura; le carte sono quelle della libreria, confrontate tutte con le copie il 2026-11-07 (ADR-119) | PKD, EVT |
| Project Pokémon, Singing Eevee | https://projectpokemon.org/home/files/file/1283-singing-eevee/ | letta il 2026-11-07 da un subagent (dati della carta), in `_notes/fonti/raccolte/consegna-2026-11-06-web/letture.json` | PKD, EVT |
| Project Pokémon, WCS14K Houndoom | https://projectpokemon.org/home/files/file/2644-wcs14k-houndoom/ | letta il 2026-11-07 da un subagent (dati della carta), in `_notes/fonti/raccolte/consegna-2026-11-06-web/letture.json` | PKD, EVT |
| Project Pokémon, Tanabata '18 Jirachi | https://projectpokemon.org/home/files/file/2871-tanabata-18-jirachi/ | letta il 2026-11-07 da un subagent (dati della carta), in `_notes/fonti/raccolte/consegna-2026-11-06-web/letture.json` | PKD, EVT |
| PocketMonsters.net, elenco degli eventi da spulciare per intero | https://www.pocketmonsters.net/eventpokemon | letta il 2026-11-07 per intero da un subagent: 1447 schede su 1447, dal 2003 al 2016, in `_notes/fonti/raccolte/pocketmonsters-2026-11-06/`; il sito non dà ID, lingua e oggetto (ADR-119) | PKD, EVT |
| PokéCommunity, filo «My events legit», forum storico | https://www.pokecommunity.com/threads/my-events-legit.151595/ | letta il 2026-11-07 da un subagent: 2 pagine, 27 messaggi del 2008, lista di scambio personale, nessun Pokémon della consegna | PKD, EVT |
| Pokémon Millennium, annuncio del Jirachi del Tanabata | https://www.pokemonmillennium.net/giochi/73677-annunciata-una-nuova-distribuzione-di-jirachi-in-occasione-del-festival-tanabata-2/ | letta il 2026-11-07 da un subagent, in sintesi dello strumento: Tanabata 2016, ID 08016 secondo l'articolo, contro 08076 della carta della libreria | PKD, EVT |
| Reddit r/pokemonrng, «Filtered Channel Jirachi spreads», testo incollato per intero nella consegna | https://www.reddit.com/r/pokemonrng/comments/452ymo/spreads_filtered_channel_jirachi_spreads/ | letta il 2026-11-07 via Arctic Shift: metodo di filtro dei semi del Jirachi di Channel, nessuno spread 31/19/30/31/30/31 | PKD, EVT |
| Serebii, Eventdex #006 Charizard | https://www.serebii.net/events/dex/006.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #023 Ekans | https://www.serebii.net/events/dex/023.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #025 Pikachu | https://www.serebii.net/events/dex/025.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #027 Sandshrew | https://www.serebii.net/events/dex/027.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #037 Vulpix | https://www.serebii.net/events/dex/037.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #043 Oddish | https://www.serebii.net/events/dex/043.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #054 Psyduck | https://www.serebii.net/events/dex/054.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #058 Growlithe | https://www.serebii.net/events/dex/058.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #067 Machoke | https://www.serebii.net/events/dex/067.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #068 Machamp | https://www.serebii.net/events/dex/068.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #079 Slowpoke | https://www.serebii.net/events/dex/079.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #090 Shellder | https://www.serebii.net/events/dex/090.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #093 Haunter | https://www.serebii.net/events/dex/093.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #094 Gengar | https://www.serebii.net/events/dex/094.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #120 Staryu | https://www.serebii.net/events/dex/120.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #127 Pinsir | https://www.serebii.net/events/dex/127.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #128 Tauros | https://www.serebii.net/events/dex/128.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #129 Magikarp | https://www.serebii.net/events/dex/129.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #133 Eevee | https://www.serebii.net/events/dex/133.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #151 Mew | https://www.serebii.net/events/dex/151.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #212 Scizor | https://www.serebii.net/events/dex/212.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #248 Tyranitar | https://www.serebii.net/events/dex/248.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #310 Manectric | https://www.serebii.net/events/dex/310.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #381 Latios | https://www.serebii.net/events/dex/381.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #385 Jirachi | https://www.serebii.net/events/dex/385.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #396 Starly | https://www.serebii.net/events/dex/396.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #399 Bidoof | https://www.serebii.net/events/dex/399.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #417 Pachirisu | https://www.serebii.net/events/dex/417.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #445 Garchomp | https://www.serebii.net/events/dex/445.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #489 Phione | https://www.serebii.net/events/dex/489.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #491 Darkrai | https://www.serebii.net/events/dex/491.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #700 Sylveon | https://www.serebii.net/events/dex/700.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #716 Xerneas | https://www.serebii.net/events/dex/716.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Serebii, Eventdex #788 Tapu Fini | https://www.serebii.net/events/dex/788.shtml | letta il 2026-11-04 nella raccolta locale dell'Eventdex (`_notes/fonti/raccolte/serebii-eventdex-2026-11-04/`, 1591 eventi), riconfrontata il 2026-11-07 per specie e allenatore (ADR-119) | PKD, EVT |
| Video sui semi del Jirachi di Channel | https://www.youtube.com/watch?v=AusQZbBSrFE | letti il 2026-11-07 titolo e descrizione («31/19/30/31/30/31 Bold Jirachi from Pokemon Channel. Receiving video.», blisy, 2020-01-23), nessuna trascrizione; il seme 8E85895B lo riproduce (ADR-119) | PKD, EVT |


## Le raccolte lette il 2026-11-07 per completare i lotti prima di Bank (ADR-119)

Il proprietario ha chiesto il 2026-11-06 che Bulbapedia, Pokémon Historian, PocketMonsters.net e l'archivio di Project Pokémon si leggessero per intero. Pokémon Historian e PocketMonsters.net sono stati letti da subagent, le liste di Bulbapedia dall'agente attraverso la Wayback Machine, perché l'API rispondeva con una verifica anti-bot. Ogni raccolta è stata confrontata con il giudizio di tutte le copie per specie e allenatore, poi per specie, livello e mosse; l'esito voce per voce sta in `_notes/fonti/consegne/CONSEGNA-2026-11-06-EVENTI.md`.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Bulbapedia, 108 liste di distribuzioni dalla Wayback Machine | https://web.archive.org/web/2026/https://bulbapedia.bulbagarden.net/wiki/List_of_event_Pok%C3%A9mon_distributions | letta il 2026-11-07: 103 pagine leggibili su 108, 802 schede estratte da `tools/leggi-bulbapedia-eventi.py`; non trovate nelle copie solo 15 varianti di New York con ID casuale e 5 carte coreane con allenatore variabile; la lista del GTS di quarta generazione ha dato gli ID di 11 esemplari dello staff, prodotti | PKD, EVT |
| Bulbapedia, Trade and Battle Day (JEREMY), copia del 2026-08-02 | https://bulbapedia.bulbagarden.net/wiki/List_of_Trade_and_Battle_Day_event_Pok%C3%A9mon_distributions | letta il 2026-11-07: per ogni specie un esemplare documentato con sesso, natura, luogo e livello d'incontro, mosse, ID e, per dieci, i valori individuali; Machoke e Haunter con ID 13579, contro il 24680 di Serebii; i 12 sono riprodotti con quei dati | PKD, EVT |
| Bulbapedia, distribuzioni del GTS di quarta generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_GTS_event_Pok%C3%A9mon_distributions_in_Generation_IV | letta il 2026-11-07: ID dei Bidoof del GTS09 (62475, 08348, 02730, 27471), degli Psyduck dei creatori (05458, 38793, 53437), degli Heracross di Nintendo of America (50039, 08604, 24974) e del Ralts di Nana (37030) | PKD, EVT |
| Poképédia, «Liste des Pokémon distribués en 2004» | https://www.pokepedia.fr/Liste_des_Pok%C3%A9mon_distribu%C3%A9s_en_2004 | letta il 2026-11-07 da un subagent: sezione JEREMY con livelli, ID e nature; concorda con Bulbapedia su Machamp e Gengar a 13579 | PKD, EVT |
| PKHeX, `EncountersWC3.cs` (clone `bfe89c7`) | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/Encounters/Data/Gen3/EncountersWC3.cs | letto il 2026-11-07: il Latios 10JAHRE ha ID 06227, quindi il 6277 di Serebii è un refuso | PKD, EVT |
| PKHeX, `Encounters4DPPt.cs` e `EncounterTrade4RanchGift.cs` | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/Encounters/Data/Gen4/Encounters4DPPt.cs | letto il 2026-11-07: i 22 doni del Ranch e gli allenatori per lingua (ユカリ, Hayley, EULALIE, GIULIA, EUKALIA, Eulalia) | PKD, EVT |
| Reddit r/PokemonHome, «All new MoveDex entries available on Switch via FRLG» | https://www.reddit.com/r/PokemonHome/comments/1x0foc8/ | letta il 2026-11-07 via Arctic Shift e in 13 schermate consegnate dal proprietario (album imgur `7FUjbSZ`): 17 mosse del Movedex ottenibili su Switch da Rosso Fuoco e Verde Foglia, e 36 esclusive di 3DS, GO ed eventi; nessuna mossa registrabile solo da Bank manca alle copie (33 delle 36 sono nelle copie, le 3 assenti sono mosse di Switch) | PKD |
| HOME, notizie del 2026-11-06 (Vivillon Motivo Poké Ball, Goodra con il Marchio del Più Forte) | `_notes/fonti/consegne/2026-11-06-telegram/nuovi-eventi-home/` | letto in schermata il 2026-11-07: Vivillon Motivo Poké Ball via dono segreto di Leggende Z-A fino al 2027-02-26 01:59 UTC; Goodra di teratipo Acqua nei raid a 7 stelle di Scarlatto e Violetto dal 2026-11-06 00:00 al 2026-11-12 23:59 UTC, uno per salvataggio | GEN |

## Le fonti lette il 2026-11-09: marchio Game Boy, evento GO, dump di Luma (ADR-120)

Il proprietario ha chiesto il 2026-11-09 di controllare se serva avere Pokémon con il marchio Game Boy prima della chiusura di Bank, di aggiornarsi sull'evento di Pokémon GO per la fase Switch e di leggere il dump di Luma3DS del giro 3. I due post di Reddit sono letti per intero con `tools/fetch-reddit.py` attraverso Arctic Shift, e le immagini della galleria dagli screenshot del proprietario, copiati in `_notes/fonti/consegne/2026-11-09-screenshot/`.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Reddit r/PokemonHome, «Pokemon Gameboy Mark List», `1vwg1gd`, Royal_pancake, 2026-08-23 | https://www.reddit.com/r/PokemonHome/comments/1vwg1gd/ | letta il 2026-11-09: corpo, 9 commenti e le 5 immagini della galleria più quella aggiornata del commento dell'autore (Chansey e Blissey); elenca le specie della Console Virtuale con evoluzioni nate dopo, quelle da evolvere fra prima e seconda generazione e i 12 Gigamax con la Zuppa Max; un commento ricorda le due forme di Dudunsparce. Confrontata con il giudizio delle copie: mancavano 5 voci, prodotte (ADR-120) | PKD |
| Reddit r/PokemonLegendsZA, evento GO dal 9 al 15 novembre 2026, `1xq4qvd`, JKKM2445, 2026-11-07 | https://www.reddit.com/r/PokemonLegendsZA/comments/1xq4qvd/ | letta il 2026-11-09: corpo e 23 commenti; Meltan cromatico con la Scatola Misteriosa e Gimmighoul cromatico con il Sacchetto di monete in GO, da trasferire a HOME e a Leggende Z-A; Meltan cromatico di HOME per il Pokédex di Kanto, che non si evolve; Gimmighoul forma Ambulante al grado 79 del GO Pass; Melmetal si ottiene solo evolvendo in GO. Fase Switch | PKD, GEN |
| Pokémon GO, «Into the Wild 2026» | https://pokemongo.com/en/news/into-the-wild-2026 | letta il 2026-11-09 nella versione inglese e in quella italiana (`/it/`), copie in `_notes/fonti/web/melmetal-2026-11-09/`: evento dal 9 novembre alle 10 al 15 novembre alle 18 ora locale per i bonus; il pacco sorpresa si ottiene inviando un Pokémon da GO a HOME o a Let's Go, con Meltan cromatico possibile e attesa ridotta (senza dire di quanto); Meltan Dynamax nel biglietto GO; biglietto GO gratuito con limite giornaliero di punti dal 9 al 13 novembre e senza limite il 14 e il 15, ricompense da riscattare entro il 17 novembre alle 23:59 | PKD |
| Pokémon HOME, notizia 527 | https://news.pokemon-home.com/en/page/527.html | letta il 2026-11-09, copia in `_notes/fonti/web/melmetal-2026-11-09/`: il Meltan cromatico è il dono segreto dell'app per telefono per il Pokédex di Kanto, cioè quello di Let's Go, Pikachu! e Let's Go, Eevee!, confermato nella scheda Giochi di HOME; uno per account Nintendo. Senza Let's Go il dono non si può chiedere | PKD |
| Leek Duck, GO Pass di «Into the Wild 2026» | https://leekduck.com/events/into-the-wild-2026/#go-pass | letta il 2026-11-09, copia in `_notes/fonti/web/melmetal-2026-11-09/`: nel biglietto GO gratuito il grado 79 dà Gimmighoul forma Ambulante, il 45 un Meltan Dynamax, e alcuni gradi danno caramelle Meltan | PKD |
| 3dbrew, Title list, copia della Wayback Machine | https://web.archive.org/web/2024id_/https://www.3dbrew.org/wiki/Title_list | letta il 2026-11-09 dall'archivio, perché il sito risponde 403 al recupero diretto: 0000D602 è l'applet eShop europeo, nome di processo `mint`, «used by applications for accessing the eShop»; 0000C602 giapponese, 0000CE02 americano. Serve a leggere il dump di Luma3DS del giro 3 | 3DS, PKD |
| Bulbapedia, cinque revisioni del 2026-11-06 sulle fonti vive (Pokémon Bank 4663695, Sinjoh Ruins 4663535, Pokémon HOME 4664179, Battle Frontier e Battle Tower di terza generazione 4663566 e 4663583) | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_HOME | lette il 2026-11-09 con l'API del confronto fra revisioni: ritocchi di forma, e nella pagina di HOME una frase nuova, «Spinda is the only Pokémon that cannot be obtained in Pokémon HOME without transferring it from Pokémon Bank» (il Vivillon Motivo Poké Ball non è più solo da Bank) | PKD |
| Project Pokémon, EventsGallery, confronto dal commit `6c59354` | https://github.com/projectpokemon/EventsGallery | letta il 2026-11-09 con `gh api`: 19 file nuovi, Fidough del Pokémon Center per Scarlatto e Violetto (0072), Audino del Pokémon Center (0105), 17 Spewpa della carta 1615 e il Vivillon Poké Ball della 1616 per Leggende Z-A; fase Switch | EVT, PKD |
| PKHeX, `EvolutionGroupHOME.cs` (clone `bfe89c7`) | https://github.com/kwsch/PKHeX/blob/master/PKHeX.Core/Legality/Evolutions/EvolutionGroup/EvolutionGroupHOME.cs | letto il 2026-11-09: righe 81-87, Raichu, Exeggutor e Marowak di Alola nati da un'evoluzione divisa non si raggiungono in nessun gioco dall'ottava generazione in poi, quindi solo in settima | PKD |
| Bulbapedia, Celadon Game Corner, revisione 4667002 del 2026-11-09 | https://bulbapedia.bulbagarden.net/wiki/Celadon_Game_Corner | letta il 2026-11-09 dall'API, copia in `_notes/fonti/bulbapedia/celadon-game-corner-2026-11-09/`: la sezione «Prize corner» della prima generazione dà per il Blu giapponese Abra 8, Pikachu 12, Horsea 18, Clefable 24, Dragonair 30 e Porygon 22; i quattro premi che esistono solo in quella versione, con i livelli, sono quelli di `pokedex-home-completo/premi-blu-giapponese.json` (ADR-119), che la citava come fonte senza che fosse nel registro: il controllo dei collegamenti l'ha segnalata quando il file è entrato nel commit | PKD |
| Bulbapedia, Mystery Box (revisione 4520851), GO Transporter (4638136), Meltan (4629689) e Melmetal (4637547) | https://bulbapedia.bulbagarden.net/wiki/GO_Transporter | lette il 2026-11-09 dall'API, copie in `_notes/fonti/web/melmetal-2026-11-09/`: il pacco sorpresa dura 60 minuti, fa comparire Meltan solo con l'ora automatica, si riattiva dopo 72 ore con un nuovo trasferimento a HOME ed esclude Aroma e Portamonete; il GO Transporter chiede lo stesso account Nintendo per GO e HOME e HOME aperto almeno una volta sul telefono, manda fino a 25 Pokémon per volta, ha 10.000 di energia con ricarica di 60 all'ora, e un Pokémon misterioso cromatico costa 10.000; la lingua di origine è quella della prima apertura di HOME sul telefono; Meltan si evolve in Melmetal solo in GO con 400 caramelle; HOME dà un Melmetal con il fattore Gigamax al primo trasferimento da GO, dal 10 novembre 2020 | PKD |
| YouTube, playlist «Pokémon Bank Countdown», puntate dalla 144 alla 110 | https://www.youtube.com/playlist?list=PLXTXdTvQxVmc | lette il 2026-11-09 dalle trascrizioni automatiche (33 su 35, in `_notes/fonti/consegne/countdown-2026-11-09/`), da un subagente, per intero; la 111 e la 119 sono clip di un minuto senza parlato e senza sottotitoli, non lette. È il diario di un giocatore: Living Dex di quinta generazione, Ribbon Master in Platino, cromatici; nessuna voce nuova per i lotti | PKD |
| Bulbapedia, List of Pokémon by Alola Pokédex number in Pokémon Ultra Sun and Ultra Moon, revisione 4643535 | https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_Alola_Pok%C3%A9dex_number_in_Pok%C3%A9mon_Ultra_Sun_and_Ultra_Moon | letta il 2026-11-09 dall'API, copia in `_notes/fonti/web/alola-dex-2026-11-09/`: confrontata con le copie, 183 specie del Pokédex di Alola con origine Alola, sopra le 100 della sfida di HOME | PKD |
| Reddit r/pokemonrng, «Square Shiny, Naive, 31/31/31/31/31/31, Luxury Ball, Method 4 Rayquaza on Retail Pokémon Box via Live Battery RNG», `1k5qwde`, 2025-04-23 | https://www.reddit.com/r/pokemonrng/comments/1k5qwde/ | letto il 2026-11-09 con `tools/fetch-reddit.py` attraverso Arctic Shift, corpo e 14 commenti: Pokémon Box dà un incontro statico del Metodo 4 invece del Metodo 1 in circa il 90% dei casi se lo si avvia in bicicletta nell'ottava più alta del tema della bici (ricerca attribuita a un utente del Discord di blisy); il tutorial citato nei commenti non è letto. Base del Rayquaza C32 di `pokedex-home-completo/rng-comunita-3.json`, prodotto con l'ID del progetto, quindi a stelline e non a quadratini | PKD |

## Le fonti consegnate il 2026-11-13, alla chiusura del giro 9

Il proprietario le ha consegnate il 2026-11-13 insieme alla foto del totale di HOME a 5818. La prima è un collegamento di condivisione di Reddit, risolto con `tools/verifica-link-progetto.py` e letto con `tools/fetch-reddit.py` attraverso Arctic Shift; il confronto con le copie è misurato su `_notes/lavoro/giudizi-copie/dopo-20261109b.json`, tutti i gruppi. La seconda è una pagina della wiki di RetroSix, letta da un subagente di lettura web: risponde, ma non ha contenuto.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Reddit r/PokemonHome, «Pokemon/forms that aren't obtainable anymore?», `1xo6ud7`, Warper2187, 2026-11-05 | https://www.reddit.com/r/PokemonHome/comments/1xo6ud7/ | letto il 2026-11-13, corpo e 48 commenti, dal collegamento del proprietario https://www.reddit.com/r/PokemonHome/s/DspF8cW92H; copia in `_notes/fonti/reddit/reddit-pokemonhome-1xo6ud7-2026-11-13/`. È un'opinione di comunità, non una misura: elenca forme ed esemplari che dopo la chiusura di Bank non arrivano più a HOME. Confronto con le copie: Greninja Morfosintonia 9 in HOME5, Pikachu con il berretto di settima generazione in sette forme in HOME5, Vivillon Poké Ball in HOME2 e HOME3, Celebi cromatico della Console Virtuale in HOME7, 5 Mew cromatici di Smeraldo in HOME6, Type: Null e Silvally cromatici di settima generazione in HOME4, HOME5 e HOME7, Rattata e Raticate di Alola in HOME7, 26 Spinda di Ultrasole in HOME7 (il filo dice che lo Spinda di Diamante Lucente e Perla Splendente non passa a HOME, come la tabella di connettività), tutti già in HOME; il Pikachu Cosplay e i quattro totem concordano con ciò che i giri 6 e 8 hanno misurato, e il Pichu Spunzorecchio con la sua esclusione. Due differenze: nessun Jirachi cromatico di terza generazione (Colosseum o Pokémon Channel) nelle copie, e nessun Magearna Colore Originale, che il filo lega allo Spinda e al Victini senza dire come; il Floette Fiore Eterno non ha avuto una distribuzione legittima in sesta e settima generazione secondo lo stesso filo. L'immagine `i.redd.it/p7unqve10qzh1.png` e il collegamento breve del regolamento non sono letti | PKD, EVT |
| RetroSix Wiki, «Game Boy Color Board Scans» | https://retrosix.wiki/wiki/gbc-board-scans | letta il 2026-11-13: la pagina risponde (HTTP 200) ma è vuota, con il solo titolo e «Updated Apr 18, 2026»; nessuna scansione, nessuna revisione di scheda, niente su pila, memoria di salvataggio o MBC, nessuna licenza. Non è citabile per niente finché non viene riempita; le pagine vicine della stessa sezione sui condensatori del Game Boy Color, del Pocket e del DMG-01 non sono lette | BAT, BRI |

## Le fonti delle date di incontro, 2026-11-16

Servono alla questione aperta dal proprietario il 2026-11-16 guardando il calendario delle catture di HOME, misurata in `pokedex-home-completo/DATE-INCONTRO.md`. Il recupero del contenuto di Bulbapedia con `tools/fetch-bulbapedia.py` ha risposto 403 e non è stato aggirato: le due voci di Bulbapedia sotto sono estratti di un motore di ricerca, non pagine lette per intero, e valgono solo per la frase citata.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| PKHeX.Core, `MysteryGifts/WC6.cs` (riga 388), `WC7.cs` (riga 463), `WC6Full.cs` e `WC7Full.cs`, clone alla 26.10.18 (`bfe89c7`) | https://github.com/kwsch/PKHeX | letto il 2026-11-16 nel clone locale: `ConvertToPKM` scrive come data di incontro la data della carta, e solo se manca quella del giorno; le carte complete del server ufficiale ricevono da `WC6Full` e `WC7Full` la data del giorno in cui la libreria gira, quelle estratte dai salvataggi dei giocatori tengono la data di ricezione di quel giocatore. Misurato con un programma di prova sulla base dei doni: 789 carte di sesta generazione, 4 con una data anteriore all'uscita di X e Y (523 in una delle sue copie, 119, 81 giapponese, 1504 spagnola); 611 di settima, nessuna anteriore all'uscita di Sole e Luna, ma le carte di Magearna da QR portano 2016-11-26, anteriore a Ultrasole e Ultraluna | pokedex-home-completo |
| Bulbapedia, «List of local event Pokémon distributions in Pokémon Sun, Moon, Ultra Sun, and Ultra Moon» e lista giapponese dei codici seriali della settima generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_local_event_Pok%C3%A9mon_distributions_in_Pok%C3%A9mon_Sun,_Moon,_Ultra_Sun,_and_Ultra_Moon | NON LETTA PER INTERO, estratto di ricerca del 2026-11-16, corretto il 2026-12-09 dopo la lettura di un subagent: la frase non è nel testo della pagina ma nel template delle schede, «Date received is the receiving system's date when the Wonder Card is received»; la sostanza, cioè la data della console al momento della ricezione, regge. Vale per la settima generazione; per la sesta lo stesso meccanismo è probabile ma non confermato da questa fonte | pokedex-home-completo |
| Bulbapedia, «Poké Transfer», e Project Pokémon, fili `57246` e `65100` sulla data di incontro fra quarta e quinta generazione | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9_Transfer | NON LETTI PER INTERO, estratti di ricerca del 2026-11-16: Poké Transfer sostituisce la data di incontro con quella del trasferimento, che passa invariata alle generazioni successive; la terza generazione non ha data propria e la riceve passando alla quarta. Coerente con il sorgente di PKHeX (`PK3.ConvertToPK4` scrive il giorno della migrazione; `PK4.ConvertToPK5` ha l'impostazione `RetainMetDateTransfer45`, che esiste proprio perché il gioco la cambia). Ne segue che in HOME nessun esemplare di terza o quarta generazione mostra una data anteriore al 2010-09-18 | pokedex-home-completo |
| Bulbanews, «European, Australian Black and White release confirmed» | https://bulbanews.bulbagarden.net/wiki/European,_Australian_Black_and_White_release_confirmed | estratto di ricerca del 2026-11-17, NON LETTO PER INTERO, concorde con RPGSite e Pokémon Database: Bianco e Nero escono in Europa il 4 marzo 2011, quindi una cartuccia italiana non usa Poké Transfer prima di quel giorno; limite inferiore della data di ADR-128 | pokedex-home-completo |
| Bulbapedia, liste di distribuzione della quinta, sesta e settima generazione salvate dalla Wayback Machine il 2026-11-07 (ADR-119) | `_notes/fonti/raccolte/bulbapedia-wayback-2026-11-07/` | rilette il 2026-11-16 da `tools/finestre-eventi.py`, che ne estrae finestra, ID, allenatore e livello di ogni scheda. Frasi lette sulle pagine intere: quinta generazione «The date this Pokémon was received is determined by the date on the DS when the Wonder Card is received»; sesta «Date received is the receiving system's date when the Wonder Card is received»; settima «Date received is the date on the system when the gift is picked up from the deliveryman». Correggono l'estratto di ricerca della riga sopra, che lasciava supporre la regola del fattorino anche per la sesta | pokedex-home-completo |
| Bulbapedia, «Pokémon Bank» | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Bank | NON LETTA PER INTERO, estratto di ricerca del 2026-11-16: il deposito di Bank ha 100 box da 30 posti chiamati da «Bank 1» a «Bank 100». Nessuna fonte trovata dice che HOME crei da sé un'etichetta con quel nome | pokedex-home-completo |

## Le fonti del 2026-11-17: la banca e una Switch da modificare

Lette da subagenti di lettura web il 2026-11-17 per lo studio `switch-modding/switch-modding.md` e, dopo ADR-132, per l'errore della banca. Copie locali, in forma di riassunto fedele perché il recupero diretto è stato negato dai permessi, in `_notes/fonti/raccolte/switch-modding-2026-11-17/`.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| NH Switch Guide, «Getting started» | https://switch.hacks.guide/user_guide/getting_started | GUIDA DI RIFERIMENTO del track `switch-modding`, scelta dal proprietario il 2026-11-17; letta il 2026-11-17: tabella dei numeri di serie non corretti, forse corretti e corretti; V2 e Lite non modificabili senza modchip; requisiti RCM (jig, cavo, microSD da 128 GB per l'emuMMC); versioni Atmosphère 1.12.2, hekate 6.5.5, firmware 23.5.0 | PKD |
| NH Switch Guide, «Modchip» | https://switch.hacks.guide/user_guide/modchip/ | letta il 2026-11-17: solo Picofly sostenuto, installazione con microsaldatura, rischi dichiarati | PKD |
| NH Switch Guide, «Keeping your system up-to-date» | https://switch.hacks.guide/extras/updating/ | letta il 2026-12-22 dalle schermate del proprietario (il sito non risponde alla lettura automatica): firmware 23.6.0 supportato, Atmosphère 1.12.3 dell'11 dicembre 2026, hekate v6.5.6 del 13 dicembre 2026; estrazione del firmware della memoria interna con nxdumptool, TegraExplorer o Goldleaf in sysCFW per aggiornare l'emuMMC; nessuna parola sugli aggiornamenti dei giochi. La pagina della creazione dell'emuMMC all'indirizzo `user_guide/emummc/making_emummc/` risponde 404, non letta | PKD |
| NH Switch Guide, FAQ | https://switch.hacks.guide/faq | letta il 2026-11-17: casi di ban noti, emuMMC isolata e 90DNS, avvio del firmware originale per andare online | PKD |
| Is My Switch Patched, home e guida al numero di serie | https://ismyswitchpatched.com/guides/how-locate-nintendo-switch-serial-number | letta il 2026-11-17: strumento in linea, posizione del numero di serie su console e scatola | PKD |
| GBAtemp, «Switch informations by serial number» | https://gbatemp.net/threads/switch-informations-by-serial-number.481215/ | NON LETTA, 403 il 2026-11-17: fonte primaria dei dati di ismyswitchpatched | PKD |
| Nintendo Support, «Error Code: 006-0112», Pokémon Bank sul 3DS | https://en-americas-support.nintendo.com/app/answers/detail/a_id/4203/kw/006-0112 | letta il 2026-11-17: DNS su automatico (o un DNS diverso se lo è già), riavvio del router, riprovare più tardi, poi l'assistenza; è il codice dato dalla banca il 2026-11-09 e due volte il 2026-11-17 prima che il passaggio riuscisse | PKD |
| Nintendo UK, «Error code 002-0102» | https://www.nintendo.co.uk/Support/Nintendo-3DS-2DS/Troubleshooting/Error-codes/Error-code-002-0102/Error-code-002-0102-1129268.html | letta il 2026-11-17 dopo un redirect 308 a nintendo.com/en-gb: «problema generale» della console o dell'applicazione, contattare Nintendo; il legame con i blocchi di console del 2015 e del 2017 viene dalle cronache e dai forum, non da questa pagina | PKD |
| PokéCommunity, «pokebank error 006 0112 help» | https://www.pokecommunity.com/threads/pokebank-error-006-0112-help.357555/ | NON LETTA, 403 il 2026-11-17; solo estratto di ricerca: caduta della connessione | PKD |
| Bulbapedia, «List of decorations in Generation III» | https://bulbapedia.bulbagarden.net/wiki/List_of_decorations_in_Generation_III | letta il 2026-11-18 via API (`tools/fetch-bulbapedia.py`, copia in `_notes/fonti/raccolte/decorazioni-gen3-2026-11-18/`): le 120 decorazioni con la provenienza; Sedia Vetro e Scrivania Vetro dal Laboratorio del Vetro per cenere, Sedia Mattoni e Sedia Roccia dal negozio di Forestopoli, Cuscino Bacio dal Parco Lotta per 32 punti, bambola Seedot solo in Rubino, bambole dei Regi solo dalla carta e-Reader «Decoration Present»; concorda con gli script delle mappe di pokeemerald, ADR-134 | SME |
| Bulbapedia, «Decoration» e «List of decorations in Generation II» | https://bulbapedia.bulbagarden.net/wiki/Decoration | letta il 2026-11-18 via API, stessa cartella: in seconda generazione le decorazioni della cameretta arrivano per lo più dal Dono Segreto; la lista della seconda generazione è salvata per il giro di Argento e non ancora spogliata | SME |
| YouTube, EveryGameEver, «Every Pokémon Ever #89: EVERY Pokémon Gen 2 Room Decoration feat. @SirToastyToes» | https://www.youtube.com/watch?v=Dsxv0J9UY2M | LETTA il 2026-11-18 dalla trascrizione automatica incollata dal proprietario, non riletta contro l'audio (`_notes/fonti/raccolte/video-decorazioni-argento-2026-11-18/Dsxv0J9UY2M-trascrizione.md`): decorazioni della mamma ai risparmi di 10.000, 30.000, 50.000 e 100.000; Dono Segreto a fasce con le rare legate all'ID allenatore; Carrie in Pokémon Stadium 2; trofei d'argento e d'oro da Pokémon Stadium con Normal Box e Gorgeous Box; letto Pikachu, bambola Unown e bambola Tentacool solo con l'esecuzione di codice del Portamonete; da verificare su pret/pokegold | SME |

## Le fonti del 2026-11-23: il foglio delle specie precedenti a Switch, come controllo dei lotti

Consegnate dal proprietario il 2026-11-23 come controllo dei lotti, per vedere se manca ancora qualcosa. Il post è letto dall'archivio Arctic Shift con `tools/fetch-reddit.py`, record archiviato il 2026-11-17 21:18 UTC; copia in `_notes/fonti/reddit/reddit-pokemonhome-1xywjrc-2026-11-23/`. Il foglio è scaricato come `.xlsx` dall'esportazione pubblica di Google Fogli in `_notes/fonti/raccolte/foglio-pre-switch-2026-11-23/`. La pagina di Bulbapedia è letta via API in `_notes/fonti/raccolte/bulbapedia-disponibilita-2026-11-23/`. L'esito del controllo è in `pokedex-home-completo/CONTROLLO-FOGLIO-PRE-SWITCH.md`.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Reddit, r/PokemonHome, «I Made a Spreadsheet for Tracking Pre-Switch Pokémon for Transfer» (Tezzeret_the_Lemur, 2026-11-17, 7 commenti) | https://www.reddit.com/r/PokemonHome/comments/1xywjrc/ | letta dall'archivio il 2026-11-23. Nulla in modo autorevole: presenta il foglio, con l'obiettivo di un catalogo vivente in HOME senza marchio d'origine e con ogni esemplare incontrato nella sua regione; dichiara di ignorare le mosse | PKD |
| Google Fogli, tracciatore delle specie precedenti a Switch dello stesso autore | https://docs.google.com/spreadsheets/d/1Az2qCxDcvSY4DiDIDh4s693F5pkkoHqOuMuksrRGRbg/edit | letto il 2026-11-23, materiale di community di quinto livello. Tre schede: la legenda, la tabella di Bulbapedia incollata (1163 righe) e il tracciamento (862 righe, specie da 1 a 807 con 56 righe di forme, manca il 701). Controprova indipendente, non autorità | PKD |
| Bulbapedia, «List of Pokémon by availability» | https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_availability | letta il 2026-11-23 via API: la disponibilità di ogni specie gioco per gioco, da cui il foglio deriva | PKD |

## Le fonti della verifica del 2026-12-02, chiesta dal proprietario dopo gli ultimi giri

Il proprietario ha chiesto di dimostrare con le decompilazioni e con tutte le fonti che dopo gli ultimi giri non manca niente, e ha indicato il post qui sotto. Gli esiti sono in ADR-161 e nella tabella degli obblighi di `pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK.md`.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Post di r/PokemonHome `1ya8lld`, «Which Pokémon are must gets before the bank shutdown now I have got all my essentials», FStewart308, 2026-12-01, con 35 commenti; letto il 2026-12-02 dall'archivio Arctic Shift con `tools/fetch-reddit.py` (copia in `_notes/fonti/reddit/reddit-pokemonhome-1ya8lld-2026-12-02/`) | https://www.reddit.com/r/PokemonHome/comments/1ya8lld/ | opinioni della comunità su ciò che va portato prima della chiusura: Spinda, Pokémon di N, scambi di Hayley, Greninja di Ash, Victini e Magearna con il proprio allenatore, cromatici bloccati; rimanda alle due fonti sotto | PKD |
| altissimo1, «Bank-Exclusive Entities», pagina aggiornata fino al 2026-11 (dal 2026-11-09), letta il 2026-12-02 con una richiesta locale (copia in `_notes/fonti/raccolte/reddit-1ya8lld-fonti-2026-12-02/bank-exclusives.html`) | https://altissimo1.github.io/General/bank-exclusives.html | classi di ciò che dopo la chiusura arriva in HOME solo da Bank: Spinda, forme, cromatici, voci cromatiche del Pokédex con lo scanner QR, fiocchi, 29 mosse del Move Dex, combinazioni di specie e sfera, simboli d'origine per specie, nomi di soli spazi, sfide e Mitici per sfera; misurata contro HOME da `tools/confronta-bank-exclusives.py` | PKD |
| Nintendo Support, «Pokémon HOME: compatible games» (pagina 48802), letta il 2026-12-09 da un subagent | https://en-americas-support.nintendo.com/app/answers/detail/a_id/48802/p/856 | spostamenti fra HOME e i giochi per Switch solo con HOME per console, i Pokémon in squadra non si spostano, il Premium serve per Bank e non per Diamante Lucente, Perla Splendente, Scarlatto e Violetto (ADR-164, parcheggio) | PKD |
| Nintendo Support, FAQ di Pokémon HOME (pagina 48803), letta il 2026-12-09 da un subagent | https://en-americas-support.nintendo.com/app/answers/detail/a_id/48803 | un Pokémon va solo nei giochi in cui compare, deposito e ritiro da ciascun gioco compatibile, restrizioni non elencate per alcuni Pokémon, account Nintendo necessario (ADR-164, parcheggio) | PKD |
| Nintendo Support, Poké Portal di Scarlatto e Violetto (pagina 60278), letta il 2026-12-09 da un subagent | https://en-americas-support.nintendo.com/app/answers/detail/a_id/60278/kw/scarlet | Poké Portal e Dono Segreto si aprono dopo il primo Centro Pokémon di Los Platos; la pagina non nomina HOME, quindi lo sblocco del collegamento con HOME resta un'inferenza (ADR-164) | PKD |
| Nintendo, notizia del collegamento di HOME con Scarlatto e Violetto, versione 3.0.0, letta il 2026-12-09 da un subagent | https://www.nintendo.com/whatsnew/pokemon-home-can-now-be-linked-with-pokemon-scarlet-and-pokemon-violet/ | collegamento con Scarlatto e Violetto dalla versione 3.0.0 di HOME; il Premium dà funzioni in più ma non serve al collegamento (ADR-164) | PKD |
| Serebii, «Pokémon HOME: Transfer», letta il 2026-12-09 da un subagent | https://serebii.net/pokemonhome/transfer.shtml | regole di trasferimento verso Diamante Lucente e Perla Splendente (Gigantamax di Pikachu, Eevee e Meowth esclusi, Nincada solo se nato lì, Spinda bloccato, mosse riportate a quelle della specie nel gioco) e spostamenti liberi con Scarlatto e Violetto (ADR-164, parcheggio) | PKD |
| greenpangolin17, foglio degli scambi in gioco, dei doni e degli esemplari interagibili, versione scaricata il 2026-12-02 in xlsx dal collegamento del post (`_notes/fonti/raccolte/reddit-1ya8lld-fonti-2026-12-02/foglio-scambi-doni.xlsx`); già registrato il 2026-09-08 e il 2026-11-04 (righe di `1voa411` e del post `17rt8yo`) | https://docs.google.com/spreadsheets/d/1ClSTolvZmTHeI4uItfKIVsSHfUxws7BnzlUTVV9zEYs/htmlview | elenco per gioco di scambi in gioco, doni ed esemplari interagibili con allenatore e ID; il confronto riga per riga con HOME non è ancora fatto | PKD |
| Decompilazioni di pret `pokeplatinum` (commit `79f40c44`) e `pokeheartgold` (commit `1bb969b`), clonate il 2026-12-02 in `_notes/fonti/cloni/` | https://github.com/pret/pokeplatinum e https://github.com/pret/pokeheartgold | script dei giochi: doni, incontri fissi, uova e scambi in gioco di Platino e di HeartGold e SoulSilver, letti da `tools/verifica-decompilati.py` | PKD |

## Le fonti del controllo finale prima del giro 19, lette il 2026-12-01

Raccolte il 2026-12-01 da un agente delegato su richiesta del proprietario, che prima del giro 19 voleva un controllo finale di ciò che manca davvero: ricerche in inglese, italiano, spagnolo, francese, tedesco e giapponese su ogni lista, guida, video e discussione che elenca che cosa si perde con la chiusura di Pokémon Bank, fino a quando le ricerche nuove non portavano più voci nuove. Delle 73 fonti trovate 54 sono lette e 19 no, ciascuna con il motivo nella sua riga; le discussioni di Reddit sono lette dall'archivio Arctic Shift e non dalla fonte viva, la pagina di Bulbapedia dalla copia Wayback del 2026-11-13. Le copie stanno in `_notes/fonti/raccolte/controllo-finale-2026-12-01/`, gli indirizzi per il controllo dei collegamenti in `fonti.json` nella stessa cartella, registro dichiarato in `tools/verifica-link-progetto.json`.

Le 114 voci estratte e l'esito di ciascuna, con il motivo, stanno in `pokedex-home-completo/data/controllo-finale-esterno.json`, e `pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK.md` le riporta nella sezione «Le liste della comunità, voce per voce». Gli esiti sono: «coperta da una misura» 73, «procedura, non una mancanza» 22, «fuori dagli assi adottati» 10, «non dipende da Bank» 6, «da decidere dal proprietario» 2, «smentita dalla libreria» 1. Nessuna voce indica qualcosa che si perde con Bank e che la collezione non ha, a parte Rattata e Raticate di Alola cromatici con origine nei giochi del 3DS, che vanno nel giro 19 (ADR-155). Queste fonti sono autorevoli soltanto su che cosa la comunità ritiene perso; l'esito lo danno le misure del progetto e la libreria PKHeX, che smentisce per esempio il Pikachu con il berretto di Partner cromatico in Ultrasole e Ultraluna. Quattro di esse portano peso su un'affermazione del progetto e stanno anche nella mappa delle fonti e nella tesi, capitolo 29: la guida di PokeMaps, l'elenco di Ichino Lugia su note.com, la discussione di r/pokemon con la lista per generazione e il video di Methodical sui cromatici, registrato nella sezione dell'Azienda Lotta il 2026-11-30.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| PokeMaps, «Before Pokemon Bank Closes: DS, 3DS & GBA Checklist» | https://pokemaps.net/guides/before-pokemon-bank-shuts-down | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 19 voci estratte, con esito «coperta da una misura» 16, «procedura, non una mancanza» 2, «smentita dalla libreria» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| note.com, Ichino Lugia, «[Pokemon Bank] Checklist Before Shutdown: Spin-off Titles etc.» | https://note.com/lugia_jp/n/na0372f8af239 | LETTA il 2026-12-01: curl con UA browser sulla versione ?hl=en tradotta dalla piattaforma. 13 voci estratte, con esito «coperta da una misura» 12, «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| Pokeled, «Pokemon Bank Closes on February 26, 2027: How to Rescue Your Oldest Pokemon» | https://pokeled.com/en/blogs/pokemon/pokemon-bank-closing-transfer-to-home | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 5 voci estratte, con esito «procedura, non una mancanza» 3, «coperta da una misura» 1, «non dipende da Bank» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| Bill's Archive, «Pokemon Bank Shuts Down: The End of GBA and DS Transfers» | https://billsarchive.com/articles/pokemon-bank-shutdown.html | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito (letta quasi tutta, manca la coda). 3 voci estratte, con esito «procedura, non una mancanza» 3. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| TheDashDouble, «Pokemon Bank closes in February 2027: how to transfer to Pokemon HOME» | https://thedashdouble.com/pokemon-bank-closes-february-2027-transfer-guide/ | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 1 voce estratta, con esito «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| Pixel Twelve, «Pokemon Bank Shutdown Date and Transfer Checklist» | https://pixeltwelve.com/articles/pokemon-bank-shutdown-february-26-2027-transfer-guide | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 3 voci estratte, con esito «procedura, non una mancanza» 3. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| The Candid Gamer, «PSA: Pokemon Bank is Closing Soon (And Why It Matters)» | https://www.thecandidgamer.com/2026/09/16/psa-pokemon-bank-closing-soon-why-it-matters/ | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito; letti solo i primi ~7000 caratteri su 37000 (introduzione e perimetro, non le procedure per generazione). 2 voci estratte, con esito «procedura, non una mancanza» 2. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| GosuGamers, «Pokemon Bank is shutting down in 2027» | https://www.gosugamers.net/entertainment/news/78968-pokemon-bank-is-shutting-down-in-2027-trainers-will-need-to-move-old-pokemon-to-home | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. Nessuna voce estratta, perché riporta l'annuncio della chiusura o informazioni generali già coperte. Livello 4 | PKD |
| Nintendo Everything, «Pokemon Bank is shutting down, announcement released» | https://nintendoeverything.com/pokemon-bank-is-shutting-down-announcement-released/ | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 1 voce estratta, con esito «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| Vice, «Pokemon Bank Shutdown Date Confirmed» | https://www.vice.com/en/article/pokemon-bank-shutdown-date-classic-game-transfers-ending/ | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 1 voce estratta, con esito «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| Nintendo Support, «Pokemon Bank End of Service» | https://en-americas-support.nintendo.com/app/answers/detail/a_id/61543/~/pok%C3%A9mon-bank-service-update | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. Nessuna voce estratta, perché riporta l'annuncio della chiusura o informazioni generali già coperte. Avviso ufficiale del produttore | PKD |
| Bulbapedia, «Pokemon Bank» | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Bank | LETTA il 2026-12-01: Bulbapedia diretta 403 anti-bot su pagina e API; letta la copia Wayback Machine 20261113213143 (suffisso id_, gzip); lette introduzione, Passes, Rewards, Event distributions. 2 voci estratte, con esito «procedura, non una mancanza» 1, «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto; già nel registro, sezione «Le fonti sulla chiusura di Bank, consegnate il 2026-09-29 per il Pokédex completo». Livello 2 | PKD |
| Nintendo World Report, «Pokemon Bank Is Not Too Big To Fail, And That's Terrible» | https://www.nintendoworldreport.com/editorial/76866/pokemon-bank-is-not-too-big-to-fail-and-thats-terrible | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 2 voci estratte, con esito «coperta da una misura» 2. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| Hackaday, «Large-Scale Pokemon Eviction Looms With Pokemon Bank Server Shutdown» | https://hackaday.com/2026/08/14/large-scale-pokemon-eviction-looms-with-pokemon-bank-server-shutdown/ | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 1 voce estratta, con esito «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| Kotaku, «Pokemon Announces It's Ending Support For Bank Storage App» | https://kotaku.com/pokemon-3ds-bank-transporter-app-shutdown-online-services-2000724131 | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. Nessuna voce estratta, perché riporta l'annuncio della chiusura o informazioni generali già coperte. Livello 4 | PKD |
| «PokeMondays: Things I Need To Do Before Game Freak Pulls The Plug on Pokemon Bank (FBTB, 2023)» | https://www.fbtb.net/video-games/nintendo-3ds/2023/08/07/pokemondays-things-i-need-to-do-before-game-freak-pulls-the-plug-on-pokemon-bank/ | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| EternalRadiant, «Catching Many Shiny Pokemon Before Bank Shuts Down» | https://www.youtube.com/watch?v=Wq19dx0tC44 | LETTA il 2026-12-01: yt-dlp sottotitoli automatici en convertiti in srt (unico video su 7 che non ha dato 429); trascrizione non rivista, nomi di specie storpiati dal riconoscimento. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 4 | PKD |
| TigerJek, «Pokemon Bank shutdown: Every Shiny, form and Ribbon affected» | https://tigerjek.com/pokemon-bank-shutdown-every-shiny-form-and-ribbon-affected/ | NON LETTA il 2026-12-01: scaricata; letto solo l'inizio, riconosciuta come copia della versione precedente di Dexerto 3398610 (già nel progetto); non estratta. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| Dexerto, «Pokemon Bank shutdown: Every Shiny, form and Ribbon affected» | https://www.dexerto.com/pokemon/pokemon-bank-shutdown-shiny-forms-ribbons-3398610/ | LETTA il 2026-12-01: curl con user agent da browser, HTML ripulito; già nel progetto, riletto per intero ma non riestratto: nessuna voce in questo file. Nessuna voce estratta, perché riporta l'annuncio della chiusura o informazioni generali già coperte; già nel registro, sezione «Le consegne del proprietario del 2026-11-03: HOME, Leggende Z-A, Vivillon e due esportazioni di chat». Livello 4 | PKD |
| Reddit, r/pokemon, «All of the Pokemon that you should collect before the Pokemon Bank shutdown (lista personale di ShadowRider_777)» | https://www.reddit.com/r/pokemon/comments/1wztgst/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 6 voci estratte, con esito «coperta da una misura» 5, «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Obscure things to do before bank closes?» | https://www.reddit.com/r/PokemonHome/comments/1xjtnei/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 4 voci estratte, con esito «coperta da una misura» 3, «non dipende da Bank» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Anyone else have specific goals before Bank shutdown?» | https://www.reddit.com/r/PokemonHome/comments/1x6lfc2/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 4 voci estratte, con esito «coperta da una misura» 3, «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «What are your 3DS goals before bank shuts down?» | https://www.reddit.com/r/pokemon/comments/1wpc272/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 2 voci estratte, con esito «coperta da una misura» 1, «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Gen VI and Gen VII: The Post-Bank Ark» | https://www.reddit.com/r/PokemonHome/comments/1x5rw3w/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 5 voci estratte, con esito «coperta da una misura» 2, «non dipende da Bank» 2, «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto; già nel registro, sezione «Le consegne del proprietario del 2026-11-03: HOME, Leggende Z-A, Vivillon e due esportazioni di chat». Livello 5 | PKD |
| Reddit, r/PokemonHome, «Pokemon Bank Shutdown (discussione sugli obiettivi)» | https://www.reddit.com/r/PokemonHome/comments/1xiotwm/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 3 voci estratte, con esito «da decidere dal proprietario» 1, «coperta da una misura» 1, «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «PSA: Bank shutdown cannot be bypassed, not even with a modded Switch» | https://www.reddit.com/r/pokemon/comments/1vzt788/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 2 voci estratte, con esito «coperta da una misura» 1, «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «One thing I have not seen people talking about in regard to the bank shutdown (sfide HOME)» | https://www.reddit.com/r/pokemon/comments/1vppjtr/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «The 2027 Bank shutdown is killing the Ribbon Master challenge forever» | https://www.reddit.com/r/pokemon/comments/1vontvv/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 2 voci estratte, con esito «coperta da una misura» 1, «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Switch Unobtainable Pokemons?» | https://www.reddit.com/r/pokemon/comments/1vo8sep/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «What pokemon are unavailable in switch?» | https://www.reddit.com/r/pokemon/comments/1vpnyzn/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. Nessuna voce estratta, perché riporta l'annuncio della chiusura o informazioni generali già coperte. Livello 5 | PKD |
| Reddit, r/pokemon, «What pokemon/forms are unobtainable in the switch pokemon games?» | https://www.reddit.com/r/pokemon/comments/1vpcjy2/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Moves removed from transfer» | https://www.reddit.com/r/pokemon/comments/1xosqkw/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «FRLG have no transfer moves» | https://www.reddit.com/r/PokemonHome/comments/1wzukf7/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «What moves and abilities will be impossible to obtain after Bank shuts down?» | https://www.reddit.com/r/PokemonHome/comments/1x104kl/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 2 voci estratte, con esito «coperta da una misura» 2. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Pokemon Bank Closing: What You Should Get Done Before February 26, 2027 (post cancellato dall autore, generato con AI secondo i commentatori)» | https://www.reddit.com/r/pokemon/comments/1vp79s1/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 4 voci estratte, con esito «coperta da una misura» 4. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Update on the bank 100% for pokemon home save file» | https://www.reddit.com/r/PokemonHome/comments/1xjqpuv/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «The pokemon bank exclusive challenges save file is here!» | https://www.reddit.com/r/PokemonHome/comments/1y8p8al/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto; già nel registro, sezione «Le consegne del proprietario del 2026-11-03: HOME, Leggende Z-A, Vivillon e due esportazioni di chat». Livello 5 | PKD |
| Reddit, r/PokemonHome, «Why cant these pokemon be moved into bank? (Totem USUM)» | https://www.reddit.com/r/PokemonHome/comments/1y8im3l/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «2,133 Japanese Pokemon events (archivio in 3 salvataggi Ultra Moon)» | https://www.reddit.com/r/PokemonHome/comments/1xpczbf/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 2 voci estratte, con esito «da decidere dal proprietario» 1, «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Made a list of gen 5-7 interesting met locations» | https://www.reddit.com/r/pokemon/comments/1wxb8yh/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Unique Pokemon or Pokemon in Balls?» | https://www.reddit.com/r/pokemon/comments/1w8458p/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/BankBallExchange, «Which Bank Ball combinations will be unavailable (legitimately) after the shutdown» | https://www.reddit.com/r/BankBallExchange/comments/1vsgu6l/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto; già nel registro, sezione «Le consegne del proprietario del 2026-11-03: HOME, Leggende Z-A, Vivillon e due esportazioni di chat». Livello 5 | PKD |
| Reddit, r/pokemon, «Are there any Pokemon DS/3DS games worth playing through one last time for rare/unobtainable Pokemon?» | https://www.reddit.com/r/pokemon/comments/1wkrrv9/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Sad that I will probably be one of the last people to claim the Manaphy Egg on original hardware» | https://www.reddit.com/r/PokemonHome/comments/1y515lj/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «With the shutdown date of Pokemon Bank looming, how will veterans handle the separation between 3DS / Switch eras?» | https://www.reddit.com/r/pokemon/comments/1xfqblt/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Living Dex Before Pokemon Bank Shutdown. Part 03» | https://www.reddit.com/r/pokemon/comments/1xny0o6/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «procedura, non una mancanza» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Well, it seems all my pokemons from the DS era will be stuck in the ultra games» | https://www.reddit.com/r/PokemonHome/comments/1xb0o3c/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «non dipende da Bank» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Does GBA mons count for the FRLG HOME dex?» | https://www.reddit.com/r/PokemonHome/comments/1x03n74/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «non dipende da Bank» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Bank Museum Boxes project» | https://www.reddit.com/r/pokemon/comments/1wh5m0x/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Hidden challenge question» | https://www.reddit.com/r/PokemonHome/comments/1x2lgag/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «LF: Help with Pokemon Home Challenges before Pokemon Bank shuts down» | https://www.reddit.com/r/PokemonHome/comments/1ws0tf9/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «coperta da una misura» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Origin Living Dex and DS games pokemon» | https://www.reddit.com/r/PokemonHome/comments/1x4prtz/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/pokemon, «Pokemon bank shutdown and how it should be handled» | https://www.reddit.com/r/pokemon/comments/1vqcbtq/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. Nessuna voce estratta, perché riporta l'annuncio della chiusura o informazioni generali già coperte. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Do you have a completed HGSS Safari? I need your help regarding Pokemon HOME» | https://www.reddit.com/r/PokemonHome/comments/1y8gxk2/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| Reddit, r/PokemonHome, «Jigglypuff with Gen II-Exclusive Moves (+Pound)» | https://www.reddit.com/r/PokemonHome/comments/1xcw8o5/ | LETTA il 2026-12-01: Arctic Shift API (post + albero commenti): copia da archivio, non dalla fonte viva. 1 voce estratta, con esito «fuori dagli assi adottati» 1. Autorevole solo su che cosa la comunità ritiene perso con la chiusura di Bank; l'esito di ciascuna voce lo danno le misure del progetto. Livello 5 | PKD |
| «Elenco di ~275 post r/pokemon, r/PokemonHome, r/ShinyPokemon, r/BankBallExchange da ricerche Arctic Shift (agosto-dicembre 2026)» | https://arctic-shift.photon-reddit.com/api/posts/search?subreddit=PokemonHome&query=before%20bank&after=2026-08-01 | NON LETTA il 2026-12-01: solo titoli e primi caratteri dei post nei JSON di ricerca, senza commenti; i post non elencati come fonti qui non sono stati letti. Indica dove cercare e non è una fonte consultata. Livello 5 | PKD |
| YouTube wSBPWz0Qs3A "Rare Shinies AREN'T Lost Once Pokemon Bank Closes" | https://www.youtube.com/watch?v=wSBPWz0Qs3A | NON LETTA il 2026-12-01: trovata con WebSearch; sottotitoli automatici rifiutati da YouTube con HTTP 429 (tre giri a distanza di minuti); non letta. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| YouTube xhCnvNyNmQ8 (già nel progetto, non riletto) | https://www.youtube.com/watch?v=xhCnvNyNmQ8 | NON LETTA il 2026-12-01: trovata con WebSearch; sottotitoli automatici rifiutati da YouTube con HTTP 429 (tre giri a distanza di minuti); non letta. Indica dove cercare e non è una fonte consultata; già nel registro, sezione «Le fonti sulla chiusura di Bank, consegnate il 2026-09-29 per il Pokédex completo». Livello 4 | PKD |
| YouTube H6aOwJxE44s "Pokemon Bank Is Shutting Down?! (Explained)" | https://www.youtube.com/watch?v=H6aOwJxE44s | NON LETTA il 2026-12-01: trovata con WebSearch; sottotitoli automatici rifiutati da YouTube con HTTP 429 (tre giri a distanza di minuti); non letta. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| YouTube MuccGiKN_Ms "Hunt These Shiny Pokemon Before Bank Shuts Down!" | https://www.youtube.com/watch?v=MuccGiKN_Ms | NON LETTA il 2026-12-01: trovata con WebSearch; sottotitoli automatici rifiutati da YouTube con HTTP 429 (tre giri a distanza di minuti); non letta. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| YouTube AsRAP2-5PFs "Do These Shiny Hunts BEFORE Pokemon Bank Shuts Down!" | https://www.youtube.com/watch?v=AsRAP2-5PFs | NON LETTA il 2026-12-01: trovata con WebSearch; sottotitoli automatici rifiutati da YouTube con HTTP 429 (tre giri a distanza di minuti); non letta. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| YouTube I7Cc-pJ8X8E "Pokemon Might Actually be Doing it!!" | https://www.youtube.com/watch?v=I7Cc-pJ8X8E | NON LETTA il 2026-12-01: trovata con WebSearch; sottotitoli automatici rifiutati da YouTube con HTTP 429 (tre giri a distanza di minuti); non letta. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| «Bulbagarden: Celeste tries to outrun Pokemon Bank closure (blog)» | https://bulbagarden.net/threads/celeste-tries-to-outrun-pokemon-bank-closure-the-blog.307875/ | NON LETTA il 2026-12-01: 403 Cloudflare con UA browser; Wayback non tentata. Indica dove cercare e non è una fonte consultata. Livello 5 | PKD |
| «The Click: Pokemon Bank Shutdown» | https://www.theclick.gg/pokemon-bank-shutdown/ | NON LETTA il 2026-12-01: 403 Cloudflare. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| «PokeCommunity: Pokemon Bank to end service» | https://www.pokecommunity.com/threads/pok%C3%A9mon-bank-to-end-service-26th-february-2027.543421/ | NON LETTA il 2026-12-01: 403 Cloudflare; secondo la ricerca contiene una lista delle sfide HOME per gioco. Indica dove cercare e non è una fonte consultata. Livello 5 | PKD |
| «Smogon Public Announcements: Pokemon Bank EOS» | https://www.smogon.com/forums/threads/public-announcements-latest-pokemon-bank-eos-announced-for-feb-26-2027-08-13-26.3679115/ | NON LETTA il 2026-12-01: verifica del browser JavaScript, corpo non ottenuto. Indica dove cercare e non è una fonte consultata. Livello 5 | PKD |
| «Siliconera Pokemon Bank» | https://www.siliconera.com/?p=1121030 | NON LETTA il 2026-12-01: 403 Cloudflare. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| «Allthings.how Pokemon Bank shuts down» | https://allthings.how/pokemon-bank-shuts-down-transfer-your-pokemon-first/ | NON LETTA il 2026-12-01: 403 Cloudflare. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| «Lib.ink The Pokemon Bank shutdown is real» | https://lib.ink/post/2621-the-pokemon-bank-shutdown-is-real-how-to-move-your-collection-to-pokemon-home-before-2027 | NON LETTA il 2026-12-01: 404. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| «Automaton-media (JP)» | https://automaton-media.com/articles/newsjp/20260813-460079/ | NON LETTA il 2026-12-01: connessione non riuscita. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| «Bulbapedia Pokemon Bank (API)» | https://bulbapedia.bulbagarden.net/w/api.php?action=parse&page=Pok%C3%A9mon_Bank&format=json | NON LETTA il 2026-12-01: 403 sia con parse sia con query; sostituita dalla copia Wayback (vedi fonte Bulbapedia). Indica dove cercare e non è una fonte consultata. Livello 2 | PKD |
| «Serebii Pokemon Bank» | https://www.serebii.net/pokemonbank/ | NON LETTA il 2026-12-01: 404; pagina generale HOME di Serebii scaricata, senza contenuto utile. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |
| «Gematsu, VGC, LevelUp, Vida Extra, Famitsu, Giga.de, ComicBook, Nintendo Life, Toy-People (notizie dell'annuncio)» | https://gematsu.com/2026/08/pokemon-bank-to-end-service-on-february-26-2027-pokemon-home-to-add-pokemon-firered-and-leafgreen-version-support-in-october | NON LETTA il 2026-12-01: scaricate (copie in raccolte/) ma non lette per l'estrazione: riportano l'annuncio già coperto da Nintendo e NE; i riassunti di ricerca citano solo data e Poké Miles. Indica dove cercare e non è una fonte consultata. Livello 4 | PKD |

## Le fonti del controllo completo del 2026-12-09, lette da subagent

Lette la sera e la notte del 2026-12-09 da subagent delegati, su richiesta del proprietario di un controllo completo prima di Bank anche sul web. I rapporti con le citazioni stanno in `_notes/lavoro/controllo-completo-20261209/` (03 eventi, 06 sfide, 07 parcheggio); le pagine indicate come lette sono quelle che il subagent dichiara di avere aperto.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Nintendo Support, «Pokémon Bank End of Service» | https://en-americas-support.nintendo.com/app/answers/detail/a_id/61543 | LETTA il 2026-12-09: Bank chiude «on Thursday, February 25, 2027, at 7:00 p.m. PST», e da allora non si trasferisce più da Bank a HOME; non dice nulla della durata di HOME. Avviso ufficiale del produttore | PKD |
| Serebii, eventi 2026 | https://www.serebii.net/events/2026.shtml | LETTA il 2026-12-09: Xerneas cromatico di Z-A dal 2026-11-12 al 2027-01-07, Yveltal cromatico dal 2026-12-10 al 2027-02-04, sfida Vivillon con il motivo Poké Ball dal 2026-11-06 al 2027-02-26; nessun codice pubblicato sulla pagina. Livello 3 | PKD |
| Serebii, eventi in corso | https://www.serebii.net/games/currentevents.shtml | LETTA il 2026-12-09 per il controllo degli eventi a tempo, nessuna voce nuova oltre a quelle della riga sopra. Livello 3 | PKD |
| Pokémon, notizie italiane | https://www.pokemon.com/it/novita | LETTA il 2026-12-09 per il controllo degli eventi a tempo. Livello 2 | PKD |
| Pokémon GO, notizie | https://pokemongo.com/en/post/ | LETTA il 2026-12-09 per gli eventi di GO, compreso il Community Day di dicembre 2026. Livello 2 | PKD |
| Pokémon GO, Community Day di dicembre 2026 | https://pokemongo.com/en/post/community-day-december-2026/ | LETTA il 2026-12-09, nessun esemplare per il perimetro chiuso. Livello 2 | PKD |
| Nintendo, notizia del collegamento di HOME con Diamante Lucente e Perla Splendente | https://www.nintendo.com/whatsnew/pokemon-home-can-now-be-linked-with-more-pokemon-games/ | LETTA il 2026-12-09: HOME 2.0.0 collega i due giochi, per il parcheggio. Avviso ufficiale del produttore | PKD |
| Serebii, trasferimenti di HOME | https://serebii.net/pokemonhome/transfer.shtml | LETTA il 2026-12-09: esclusi da Diamante Lucente e Perla Splendente Spinda, Nincada non nato lì, i Gigantamax, un leggendario per specie e per salvataggio. Livello 3 | PKD |
| Gfinity, trasferimenti da e verso Diamante Lucente e Perla Splendente | https://www.gfinityesports.com/pokemon/transferz-from-brilliant-diamond-shining-pearl-to-home/ | LETTA il 2026-12-09: le mosse si riportano a quelle del gioco, la sfera appare come Strana Ball e torna normale in HOME. Livello 4, da confermare con la prova di andata e ritorno | PKD |
| iMore, quando si può scambiare con Diamante Lucente e Perla Splendente | https://www.imore.com/pokemon-home-when-can-i-trade-brilliant-diamond-and-shining-pearl | LETTA il 2026-12-09, nessuna condizione di trama indicata. Livello 4 | PKD |

## Le fonti della verifica del parcheggio, 2026-12-10

Lette dai subagent della mattina del 2026-12-10, su richiesta del proprietario di verificare subito cloud, compatibilità con Switch 2, tempo di gioco e box prima di comprare giochi per il parcheggio. Rapporti in `_notes/lavoro/controllo-completo-20261209/09-cloud-switch2.md` e `10-tempo-sblocco.md`.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| bulbapedia.bulbagarden.net | https://bulbapedia.bulbagarden.net/wiki/PC_storage_system | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| cbr.com | https://www.cbr.com/pokemon-longest-games-ranked-howlongtobeat | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| ec.nintendo.com | https://ec.nintendo.com/AU/en/titles/70010000039956 | LETTA il 2026-12-10 da un subagent: eShop australiano di Perla Splendente: Save Data Cloud «Not supported». Avviso del produttore | PKD |
| ec.nintendo.com | https://ec.nintendo.com/AU/en/titles/70010000099366 | LETTA il 2026-12-10 da un subagent: eShop australiano di Leggende Z-A, Switch 2 Edition: Save Data Cloud «Not supported». Avviso del produttore | PKD |
| ec.nintendo.com | https://ec.nintendo.com/apps/0100000011d90000/AU?lang=en | LETTA il 2026-12-10 da un subagent: eShop australiano di Diamante Lucente: Save Data Cloud «Not supported». Avviso del produttore | PKD |
| en-americas-support.nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/41213/p/897/c/978 | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| en-americas-support.nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/41267/kw/brilliant%20diamond | LETTA il 2026-12-10 da un subagent: Save Data Cloud su Switch 2: il supporto si legge nell'eShop. Avviso del produttore | PKD |
| en-americas-support.nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/45047 | LETTA il 2026-12-10 da un subagent: trasferimento dei salvataggi fra console vicine per singolo titolo: è uno spostamento, l'origine si cancella, quindi non è una copia di riserva. Avviso del produttore | PKD |
| en-americas-support.nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/48803/c/183 | LETTA il 2026-12-10 da un subagent: FAQ di HOME: nessun requisito di trama citato; Premium per account; sulla stessa console si deposita anche nei salvataggi di altri utenti. Avviso del produttore | PKD |
| en-americas-support.nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/60278/p/989/c/120 | LETTA il 2026-12-10 da un subagent: Scarlatto e Violetto: il Poké Portal si apre al primo Centro Pokémon di Los Platos; non nomina HOME. Avviso del produttore | PKD |
| game8.co | https://game8.co/games/Pokemon-Brilliant-Diamond-Shining-Pearl/archives/347181 | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| gamerant.com | https://www.gamerant.com/pokemon-games-main-series-ranked-completion-times | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| gamewith.net | https://gamewith.net/pokemon-scarletviolet/article/show/37224 | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| nintendo.com | https://www.nintendo.com/us/store/products/pokemon-home-switch | LETTA il 2026-12-10 da un subagent: HOME su Switch 2 supportato, collega Scarlatto, Violetto, Diamante Lucente, Perla Splendente, Arceus, Spada e Scudo. Avviso del produttore | PKD |
| nintendo.com | https://www.nintendo.com/us/store/products/pokemon-scarlet-114549 | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| nintendo.com | https://www.nintendo.com/us/store/products/pokemon-sword-switch | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| nintendolife.com | https://www.nintendolife.com/guides/which-nintendo-switch-games-do-not-support-cloud-saves | LETTA il 2026-12-10 da un subagent: guida del 2025-06-16: senza cloud Arceus, Let's Go, Scarlatto e Violetto, Spada e Scudo. Livello 3 | PKD |
| pokemon.com | https://www.pokemon.com/us/pokemon-news/players-can-now-connect-pokemon-scarlet-and-pokemon-violet-to-pokemon-home | LETTA il 2026-12-10 da un subagent: HOME 3.0.0 con Scarlatto e Violetto: un Pokémon passa solo dove compare. Livello 2 | PKD |
| rpgsite.net | https://www.rpgsite.net/guide/18700-how-to-transfer-pokemon-legends-z-a-save-data-from-switch-1-to-2-edition-sync | LETTA il 2026-12-10 da un subagent: Z-A senza cloud; il salvataggio si sposta fra console, non si copia. Livello 4 | PKD |
| serebii.net | https://serebii.net/brilliantdiamondshiningpearl/boxcustom.shtml | LETTA il 2026-12-10 da un subagent: Diamante Lucente e Perla Splendente: fino a 40 box. Livello 3 | PKD |
| serebii.net | https://serebii.net/brilliantdiamondshiningpearl/pokemonhome.shtml | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| serebii.net | https://serebii.net/scarletviolet/pokemonhome.shtml | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |
| switch-software-compatibility.nintendo.com | https://switch-software-compatibility.nintendo.com/en-GB/details/010018e011d92000 | LETTA il 2026-12-10 da un subagent: compatibilità con Switch 2 di Perla Splendente, «Supported», problemi precedenti risolti il 2026-01-13. Avviso del produttore | PKD |
| switch-software-compatibility.nintendo.com | https://switch-software-compatibility.nintendo.com/en-US/details/0100000011d90000 | LETTA il 2026-12-10 da un subagent: compatibilità con Switch 2 di Diamante Lucente, «Supported», crash risolti il 2026-01-13. Avviso del produttore | PKD |
| switch-software-compatibility.nintendo.com | https://switch-software-compatibility.nintendo.com/en-US/details/01001f5010dfa000 | LETTA il 2026-12-10 da un subagent: compatibilità con Switch 2 di Leggende Arceus, «Supported». Avviso del produttore | PKD |
| techbloat.com | https://www.techbloat.com/how-nintendo-switch-online-cloud-saves-work-and-which-games-are-excluded.html | LETTA il 2026-12-10 da un subagent: fonte secondaria che riprende l'elenco Nintendo al 2026-07-30: senza cloud tutti i giochi Pokémon per Switch, da Let's Go a Z-A. Livello 4 | PKD |
| touchtapplay.com | https://www.touchtapplay.com/how-to-get-more-storage-boxes-in-pokemon-scarlet-and-violet | NON LETTA il 2026-12-10: estratto di ricerca o pagina bloccata (403 o 404). Indica dove cercare e non è una fonte consultata | PKD |

## Le fonti del 21 e 22 dicembre 2026: raid di Scarlatto e Violetto, fase Switch e studio 02

Raccolte nei giri del 2026-12-21 e del 2026-12-22, per il ritorno dei raid di Walking Wake e Iron Leaves, per l'iniezione su Switch nella fase dopo Bank e per lo studio 02 di `switch-modding/switch-modding.md`, chiuso il 2026-12-22. Le voci marcate «ESTRATTO DI RICERCA» vengono da ricerche web e indicano dove cercare, senza che la pagina sia stata aperta. Le quattro pagine di assistenza di Nintendo lette il 2026-12-21 le ha lette un subagente di lettura web; la pagina «Play With Nearby Consoles», che alla lettura automatica rispondeva 403, è stata letta il 2026-12-22 dalle schermate catturate dal proprietario; le voci lette il 2026-12-22 sull'emuMMC e sulla documentazione di Atmosphère dicono nella propria riga che cosa è stato letto.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| serebii.net | https://serebii.net/scarletviolet/teraraidbattles/event-walkingwakeandironleavesreturn.shtml | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: il ritorno dei raid di Walking Wake (Scarlatto) e Iron Leaves (Violetto), uno per salvataggio, entro il 7 gennaio 2027. Indica dove cercare e non è una fonte consultata | PKD |
| nintendowire.com | https://nintendowire.com/guides/pokemon-scarlet-and-violet/tera-raid-battle-walking-wake-iron-leaves-december-2026/ | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: stesso evento, dal 3 dicembre 2026 alle 19:00 UTC al 7 gennaio 2027 alle 18:59 UTC, ci si unisce anche con l'altra versione. Indica dove cercare e non è una fonte consultata | PKD |
| sv-news.pokemon.co.jp | https://sv-news.pokemon.co.jp/en/page/402.html | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: le notizie ufficiali dei raid dicono che chi non ha finito la storia partecipa unendosi ad altri giocatori, con l'abbonamento online. Indica dove cercare e non è una fonte consultata | PKD |
| nintendo.com | https://www.nintendo.com/en-gb/Support/Purchases-Subscriptions/Games/How-to-Set-Up-a-Local-or-Online-Multiplayer-Game-Pokemon-Scarlet-Pokemon-Violet--2843740.html | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: nel Poké Portal il tasto L passa dalla comunicazione locale a quella in internet, Scambio link dopo il primo Centro Pokémon a Los Platos; non dice se il solo locale chiede l'abbonamento. Indica dove cercare e non è una fonte consultata | PKD |
| nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/60279/ | Letta il 2026-12-21. Guida al gioco in locale e in rete di Scarlatto e Violetto: tasto L fra comunicazione locale e in internet nello Scambio link, codice di 8 cifre, «Offline Mode» e «Online Mode»; abbonamento e connessione elencati per tutto l'articolo, abbonamento legato a una modalità solo per la Battle Stadium | PKD |
| nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/60277/ | Letta il 2026-12-21. Aggiornamenti di Scarlatto e Violetto: ultima versione 4.0.0 del 2 giugno 2025, stessa versione per giocare insieme, abbonamento per le funzioni in rete | PKD |
| nintendo.com | https://www.nintendo.com/en-gb/Support/Troubleshooting/How-to-Update-Software-Data-Via-a-Local-User-on-Nintendo-Switch-2-and-Nintendo-Switch-1294572.html | Letta il 2026-12-21. «Match Version With Local Users»: aggiornamento del gioco da una console vicina senza internet, anche fra Switch 2 e Switch, salvo i giochi aggiornati con funzioni o prestazioni per Switch 2 | PKD |
| nintendo.com | https://www.nintendo.com/en-gb/Support/Nintendo-Switch/Data-Management-FAQ-1508495.html | Letta il 2026-12-21. I salvataggi stanno nella memoria della console, sia con la cartuccia sia con il gioco scaricato, e non si copiano sulla microSD | PKD |
| nintendo.com | https://support.nintendo.com/ph/switch2/mastery/other-player/bring/index.html | 403 alla lettura automatica il 2026-12-21; letta il 2026-12-22 dalle schermate catturate dal proprietario. Play With Nearby Consoles: un gioco Switch va in locale fra una Switch 2 e qualunque console della famiglia Switch; per i giochi Switch 2 l'abbonamento non serve; uscire dal locale dal gioco, non sospendendo | PKD |
| serebii.net | https://www.serebii.net/scarletviolet/nintendoswitch2.shtml | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: aggiornamento per Switch 2 di Scarlatto e Violetto, versione 4.0.0. Indica dove cercare e non è una fonte consultata | PKD |
| nintendolife.com | https://www.nintendolife.com/news/2025/06/pokemon-scarlet-and-violet-version-4-0-0-is-now-live-here-are-the-full-patch-notes | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: note della versione 4.0.0 del 2 giugno 2025, miglioramenti su Switch 2. Indica dove cercare e non è una fonte consultata | PKD |
| pokejungle.net | https://pokejungle.net/2025/06/02/version-4-0-0-released-for-pokemon-scarlet-violet-adds-switch-2-enhancements | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: la 4.0.0 aggiunge miglioramenti per Switch 2. Indica dove cercare e non è una fonte consultata | PKD |
| game8.co | https://game8.co/games/Pokemon-Scarlet-Violet/archives/393860 | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: che cosa si fa senza abbonamento: lo scambio in locale con una persona vicina. Indica dove cercare e non è una fonte consultata | PKD |
| nintendolife.com | https://www.nintendolife.com/guides/pokemon-scarlet-and-violet-how-to-trade-pokemon | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: come si scambia in Scarlatto e Violetto, in locale e in rete. Indica dove cercare e non è una fonte consultata | PKD |
| pokemondb.net | https://pokemondb.net/pokebase/434327/are-switch-lites-unable-to-trade-with-normal-switches | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: scambio in locale fra Switch Lite e Switch, dato possibile. Indica dove cercare e non è una fonte consultata | PKD |
| projectpokemon.org | https://projectpokemon.org/home/forums/topic/62625-questions-on-pokemon-gen-9-save-data-moving-from-cfw-emunand-to-sysnand/ | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: salvataggi della nona generazione dalla copia modificata alla memoria interna, rischio della copia in rete. Indica dove cercare e non è una fonte consultata | PKD |
| projectpokemon.org | https://projectpokemon.org/home/forums/topic/66317-can-i-transfer-pokemon-from-cfw-to-ofw-then-home/ | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: scambio da console modificata a originale e poi HOME, resoconti. Indica dove cercare e non è una fonte consultata | PKD |
| gbatemp.net | https://gbatemp.net/threads/question-about-emummc-and-sysmmc-saves.675838/ | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: salvataggi fra emuMMC e sysMMC, rischio della copia in rete. Indica dove cercare e non è una fonte consultata | PKD |
| dardel.codeberg.page | https://dardel.codeberg.page/nxdumpguide/emummc_guide/ | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: estrarre e installare giochi e aggiornamenti nella copia del sistema, solo con i server bloccati; la cartuccia di solito ha solo il gioco base. Indica dove cercare e non è una fonte consultata | PKD |
| videogameschronicle.com | https://www.videogameschronicle.com/news/pokemon-company-warns-it-could-block-online-play-for-users-trading-modified-pokemon | ESTRATTO DI RICERCA il 2026-12-21, pagina non aperta: avviso del 2022 di The Pokémon Company su chi scambia Pokémon modificati. Indica dove cercare e non è una fonte consultata | PKD |
| wi-fi-labs.github.io | https://wi-fi-labs.github.io/switch-guide/user_guide/emummc/making_emummc/ | Letta il 2026-12-22, copia della guida della comunità alla creazione dell'emuMMC (l'originale switch.hacks.guide non risponde, certificato scaduto): Hekate, «Create emuMMC» e «SD Partition»; memoria interna ed emuMMC non usano la stessa cartella Nintendo della microSD | PKD |
| galacticnx.github.io | https://galacticnx.github.io/guide/extras/updating | Letta il 2026-12-22: memoria interna ed emuMMC hanno firmware separati; un emuMMC senza rete si aggiorna con una cartuccia, da un'altra Switch o con il firmware estratto dalla memoria interna | PKD |
| github.com | https://github.com/Atmosphere-NX/Atmosphere | Repository di Atmosphère, il firmware personalizzato della Switch; letti il 2026-12-22 solo i due file delle righe seguenti, codice non letto | PKD |
| github.com | https://github.com/nh-server/switch-guide | Letto il 2026-12-23 dal sorgente, commit 6207e3f del 2026-12-13: pagine rcm/index, entering_rcm, sending_payload, all/partitioning_sd, sd_preparation, making_essential_backups, launching_cfw, autorevole sui passi del runbook del giorno della Switch e sul ruolo di `atmosphere/hosts/emummc.txt` | switch-modding |
| nintendohomebrew.com | https://nintendohomebrew.com/assets/emummc.txt | Letto il 2026-12-23: l'elenco pronto dei server da bloccare che la guida fornisce, equivalente a 90DNS, quindi non si scrive a mano | switch-modding |
| nintendo.com | https://www.nintendo.com/en-gb/Support/Nintendo-Switch/System-Settings-Overview-1379039.html | Letto il 2026-12-23: dove si leggono nelle Impostazioni di sistema la versione e la modalità aereo; la modalità aereo spegne Wi-Fi e Bluetooth, e il Wi-Fi riattivato abilita il gioco in locale | switch-modding |
| en-americas-support.nintendo.com | https://en-americas-support.nintendo.com/app/answers/detail/a_id/22456 | Letto il 2026-12-23: che cosa spegne la modalità aereo, la rete salvata resta, Bluetooth riattivabile, solo in modalità portatile o da tavolo | switch-modding |
| github.com | https://github.com/Atmosphere-NX/Atmosphere/blob/master/docs/features/dns_mitm.md | Letta il 2026-12-22, documentazione di Atmosphère: file degli host per l'emuMMC `/atmosphere/hosts/emummc.txt`, prima di `default.txt`; il blocco predefinito copre solo la telemetria | PKD |
| github.com | https://github.com/Atmosphere-NX/Atmosphere/blob/master/config_templates/exosphere.ini | Letta il 2026-12-22: `blank_prodinfo_emummc`, predefinito 0, «not known to be safe»; non blocca i server | PKD |
| portal-pokemon.com | https://sg.portal-pokemon.com/topics/announcement_regarding_the_pokemon_scarlet_and_pokemon_violet_version_400_update/ | ESTRATTO DI RICERCA il 2026-12-22, pagina non aperta: annuncio della 4.0.0; la comunicazione locale non è compatibile con le versioni precedenti, la patch serve per le funzioni in rete anche sulla Switch del primo modello. Indica dove cercare e non è una fonte consultata | PKD |
| reddit.com | https://www.reddit.com/r/SwitchHacks/comments/c7nuic/switch_hacking_questions_answers_volume_6/espox5x/ | ESTRATTO DI RICERCA il 2026-12-22, pagina non aperta (copia redlib): Hekate crea l'emuMMC dallo stato attuale della memoria interna, con profili e salvataggi. Indica dove cercare e non è una fonte consultata | PKD |
| gbatemp.net | https://gbatemp.net/threads/moving-game-from-sysmmc-to-emummc.584997/ | ESTRATTO DI RICERCA il 2026-12-22, pagina non aperta: estrarre dalla memoria interna con nxdumptool e installare nell'emuMMC con DBI, via scartata. Indica dove cercare e non è una fonte consultata | PKD |

<!-- indice-fonti-unico: inizio, generato da tools/indice-fonti-unico.py -->

## Indice unico: dove sta ciascuna fonte, e dove finisce

> Blocco generato da `tools/indice-fonti-unico.py`. Non si modifica a mano: si rigenera. Non aggiunge e non toglie fonti, perché non è un registro ma una vista: mette in corrispondenza le tre liste che il progetto già possiede, cioè le fonti registrate, le voci del corpus e le citazioni della tesi.

Esiste per una ragione dichiarata dall'utente il 2026-09-10, ed è la stessa che giustifica `MAPPA-DOCUMENTI.md`: un progetto che produce documenti generati a partire da fonti perde in fretta la relazione fra i due, e la domanda utile non è quali fonti esistano ma dove sia scritto ciò che ciascuna ha dato. Le tre liste non si vedono fra loro: chi legge il registro vede le fonti registrate, chi legge il censimento vede il corpus, e le citazioni della tesi si vedono soltanto compilando.

### Il conto

| Misura | Valore |
|---|---|
| fonti registrate nella tabella unica | 119 |
| di esse, lette | 119 |
| di esse, citate in tesi | 119 |
| di esse, con almeno un documento del progetto che le usa | 119 |
| voci del corpus della collezione | 171 |
| di esse, promosse a fonte registrata | 25 |
| cluster del corpus | 42 |
| di essi, con uno stato di lettura dichiarato | 42 |

### Le fonti registrate, e dove finisce ciascuna

La colonna dei documenti dice dove sta la sintesi di quella fonte dentro il progetto, cioè quale nota, referenza o censimento la usa; la colonna dei capitoli dice dove la tesi la cita. Una riga senza documenti è una fonte registrata e non ancora sfruttata; una riga senza capitoli è una fonte che il documento composto non ha ancora assorbito.

| Fonte | Liv | Track | Dove sta la sintesi | Capitoli |
|---|---|---|---|---|
| L'avviso del deposito sugli incontri a cristallo nero | 1 | Pokedex nel deposito | `MARCHI`, `LETTURA-DEL-CORPUS` | 31 |
| Copetti, architettura del GBA | 1 | ponte fra generazioni | `10-multiboot-hardware` | 06, 12, 23 |
| Pokemon, il collegamento della riedizione con il deposito in rete | 1 | esecuzione di codice, ricreazione degli eventi, scambio locale, modding della console | `CATENA-DI-TRASFERIMENTO`, `STUDIO-09-la-regola-del-tracciatore-e-le-porte-dopo-la-chiusura` | 20, 28 |
| GBATEK, multiboot | 1 | ponte fra generazioni | `10-multiboot-hardware` | 06, 11, 12, 23 |
| kinnay, protocollo LDN | 1 | scambio locale | `04-cifratura-gen3` | 13, 16 |
| unlimitedcoder2/ldnd | 1 | scambio locale | `11-wireless-locale-e-ponte-switch` | 13 |
| Pan Docs, trasferimento seriale | 1 | ponte fra generazioni | `08-cavo-link`, `30-opzioni-implementative` | 03, 06, 10, 11, 23 |
| pret/pokecrystal | 1 | ponte fra generazioni | `DATA-FORMATS_Gen1-Gen2-Gen3`, `06-identita-pokemon`, `08-cavo-link` | 01, 03, 05, 06, 07, 10, 23 |
| pret/pokeemerald | 1 | ponte fra generazioni, salvataggio di Smeraldo | `DATA-FORMATS_Gen1-Gen2-Gen3`, `04-cifratura-gen3`, `03-integrita-checksum`, `22-strumenti`, `14-caso-smeraldo` | 01, 03, 04, 05, 06, 08, 09, 14, 23 |
| pret/pokefirered | 1 | ponte fra generazioni, scambio locale, salvataggio di Smeraldo | `22-strumenti`, `DATA-FORMATS_Gen1-Gen2-Gen3` | 02, 03, 10, 14, 16, 23 |
| pret/pokegold | 1 | ponte fra generazioni | `DATA-FORMATS_Gen1-Gen2-Gen3` | 23 |
| pret/pokered | 1 | ponte fra generazioni | `DATA-FORMATS_Gen1-Gen2-Gen3`, `08-cavo-link`, `09-esecuzione-codice` | 01, 03, 04, 05, 06, 10, 23 |
| pret/pokeruby | 1 | ponte fra generazioni, salvataggio di Smeraldo | `22-strumenti` | 14, 23, 24 |
| pret/pokeyellow | 1 | ponte fra generazioni | `12-analisi-quantitativa` | 23 |
| Pokemon, gestione dei dati alterati per mezzi non autorizzati | 1 | esecuzione di codice, generazione da console corrente, ricreazione degli eventi | `20-architettura-codice` | 20 |
| Nintendo, fine del servizio di Pokemon Bank | 2 | ricreazione degli eventi, modding della console | `11-wireless-locale-e-ponte-switch` | 19 |
| Bulbapedia, pagine sui formati | 2 | ponte fra generazioni, salvataggio di Smeraldo, scambio locale | `DATA-FORMATS_Gen1-Gen2-Gen3`, `23-prove-eseguite` | 03, 08, 23 |
| Bulbapedia, elenco delle specie con differenze di sesso visibili (dal corpus) | 2 | Pokedex nel deposito | `DIFFERENZE-DI-SESSO`, `CONFRONTO-FOGLIO-LIVINGDEX` | 29 |
| Pokemon Dream Radar, l'enciclopedia (dal corpus) | 2 | Pokedex nel deposito, ricreazione degli eventi | `LETTURA-DEL-CORPUS` | 31 |
| Bulbapedia, distribuzioni italiane di eventi in Gen 3 | 2 | ricreazione degli eventi | `23-prove-eseguite` | 19 |
| Bulbapedia, elenco degli identificativi di allenatore notevoli (dal corpus) | 2 | Pokedex nel deposito, ricreazione degli eventi | `ID-NOTEVOLI` | 29 |
| Gli scambi in gioco, l'enciclopedia | 2 | Pokedex nel deposito, ricreazione degli eventi | `CENSIMENTO-SCAMBI`, `LETTURA-DEL-CORPUS` | 31 |
| L'indice delle distribuzioni di evento, l'enciclopedia (dal corpus) | 2 | ricreazione degli eventi, Pokedex nel deposito | `LETTURA-DEL-CORPUS` | 31 |
| La scansione dell'isola, l'enciclopedia (dal corpus) | 2 | Pokedex nel deposito | `LETTURA-DEL-CORPUS` | 31 |
| Bulbapedia, le macchine nascoste per generazione | 2 | Pokedex nel deposito, ricreazione degli eventi | `MOSSE-MN`, `CATENA-DI-TRASFERIMENTO` | 28 |
| I Pokemon di N, l'enciclopedia (dal corpus) | 2 | Pokedex nel deposito | `LETTURA-DEL-CORPUS` | 31 |
| Il Parco Amici, l'enciclopedia | 2 | Pokedex nel deposito | `CATENA-DI-TRASFERIMENTO`, `LETTURA-DEL-CORPUS` | 28 |
| Bulbapedia, le nove pagine del Parco Lotta di terza generazione | 2 | salvataggio di Smeraldo | `14-caso-smeraldo` | 14 |
| Il Trasferimento fra quarta e quinta generazione, l'enciclopedia | 2 | Pokedex nel deposito | `CATENA-DI-TRASFERIMENTO`, `LETTURA-DEL-CORPUS` | 28 |
| Gli scambi in gioco nelle altre lingue, l'enciclopedia | 2 | Pokedex nel deposito, ricreazione degli eventi | `CENSIMENTO-SCAMBI`, `LETTURA-DEL-CORPUS` | 31 |
| Le rovine di Sinjoh, l'enciclopedia | 2 | Pokedex nel deposito | `LETTURA-DEL-CORPUS` | 31 |
| I Pokemon totemici, l'enciclopedia (dal corpus) | 2 | Pokedex nel deposito | `LETTURA-DEL-CORPUS` | 31 |
| Bulbapedia, la catena dei trasferimenti fra generazioni | 2 | ricreazione degli eventi, modding della console | `11-wireless-locale-e-ponte-switch` | 19, 28 |
| Le otto pagine delle classi a via chiusa, l'enciclopedia | 2 | Pokedex nel deposito, ricreazione degli eventi | `STUDIO-06-le-enumerazioni-trasversali`, `LETTURA-DEL-CORPUS` | 31 |
| Glitch City Wiki | 2 | ponte fra generazioni | `09-esecuzione-codice` | 11, 23 |
| Glitch City, i codici del programma di scrittura | 2 | esecuzione di codice, Pokedex nel deposito | `STUDIO-08-esecuzione-di-codice-e-manipolazione-del-generatore` | 30 |
| Pokemon Central Wiki, il Parco Lotta e i suoi sette edifici in italiano | 2 | salvataggio di Smeraldo | `14-caso-smeraldo` | 14 |
| I titoli di Pokemon Champions (dal corpus) | 2 | Pokedex nel deposito, GFS | `MARCHI` | 29 |
| Gli incontri a cristallo nero (dal corpus) | 2 | Pokedex nel deposito | `MARCHI` | 29 |
| I Pokemon titanici (dal corpus) | 2 | Pokedex nel deposito | `MARCHI` | 29 |
| La storia dell'esemplare surfista, dal titolare della serie | 2 | ricreazione degli eventi, Pokedex nel deposito | `CATENA-DI-TRASFERIMENTO` | 28 |
| Guide all'esecuzione di codice in seconda generazione | 2 | esecuzione di codice, Pokedex nel deposito, ricreazione degli eventi | `STUDIO-08-esecuzione-di-codice-e-manipolazione-del-generatore`, `09-esecuzione-codice` | 30 |
| Gen 3 ACE Archive | 3 | esecuzione di codice | `09-esecuzione-codice` | 20, 30 |
| pepijndevos/arduino-boy | 3 | ponte fra generazioni | `30-opzioni-implementative` | 23 |
| arduino-poke-gen2 | 3 | ponte fra generazioni | `30-opzioni-implementative` | 23 |
| CableClub/cable-link | 3 | ponte fra generazioni | `08-cavo-link`, `30-opzioni-implementative` | 10, 22 |
| vaguilar/pokemon-red-cable-club-hack | 3 | ponte fra generazioni | `09-esecuzione-codice`, `21-collaudo` | 11 |
| taxicat1/DomeAssistantWeb, la tabella degli avversari del Parco Lotta | 3 | salvataggio di Smeraldo | `14-caso-smeraldo` | 14 |
| Project Pokemon, Events Gallery (letta il 2026-10-05) | 3 | ricreazione degli eventi | `24-fonti-di-community` | 19 |
| frlg-ldn-trade | 3 | scambio locale | `06-identita-pokemon`, `11-wireless-locale-e-ponte-switch` | 13, 16 |
| gba-link-connection | 3 | ponte fra generazioni | `10-multiboot-hardware`, `30-opzioni-implementative` | 23 |
| gen-iii-event-patcher | 3 | ricreazione degli eventi, ponte fra generazioni | `09-esecuzione-codice`, `10-multiboot-hardware` | 14, 19 |
| Gen 3 ACE Pokemon Builder (letta il 2026-10-05) | 3 | esecuzione di codice, ricreazione degli eventi | `23-prove-eseguite` | 19, 20 |
| Goppier/GEN3PokemonDistributions | 3 | ponte fra generazioni | `10-multiboot-hardware` | 23 |
| Pokemon-Gen3-to-Gen-X | 3 | ponte fra generazioni | `08-cavo-link`, `30-opzioni-implementative` | 09, 11, 23 |
| Pokemon HOME Checklist, inventario vivente e marchi di origine | 3 | esecuzione di codice, generazione da console corrente, ricreazione degli eventi | `CHECKLIST-COMPLETA` | 20 |
| ldn_mitm | 3 | scambio locale | `06-identita-pokemon` | 23 |
| Phasip/PokemonLinkHack | 3 | ponte fra generazioni | `09-esecuzione-codice` | 11 |
| Monarium, generatore di disposizioni del deposito con marchi | 3 | Pokedex nel deposito | `CHECKLIST-COMPLETA` | 29 |
| La guida al completamento dei sette simboli d'oro, con le sette schede per edificio | 3 | salvataggio di Smeraldo | `14-caso-smeraldo` | 14 |
| PCCS | 3 | ponte fra generazioni | `07-conversione-vincoli`, `DATA-FORMATS_Gen1-Gen2-Gen3` | 06, 07, 08, 09, 23 |
| PKHeX.Core, la libreria del verificatore usata come giudice e come generatore (letta il 2026-11-11) | 3 | Pokedex nel deposito, ricreazione degli eventi, salvataggio di Smeraldo | `07-conversione-vincoli`, `pokedex-home-completo/COPIE-PER-HOME.md` | 24, 28 |
| PKHeX, tabella degli eventi Gen 3 e vocabolario dei metodi | 3 | ricreazione degli eventi, ponte fra generazioni, salvataggio di Smeraldo | `06-identita-pokemon`, `12-analisi-quantitativa`, `23-prove-eseguite` | 19 |
| Rete ricostruita dei servizi in rete di quarta e quinta generazione (dal corpus) | 3 | ricreazione degli eventi, Pokedex nel deposito | `STUDIO-04-la-via-del-dns-e-il-servizio-rianimato` | 30 |
| PkSploit | 3 | ponte fra generazioni, salvataggio di Smeraldo | `09-esecuzione-codice`, `30-opzioni-implementative` | 02, 11, 22 |
| Pokemon Automation | 3 | AUT, scambio locale | `30-opzioni-implementative` | 17 |
| PokemonGB_Online_Trades | 3 | ponte fra generazioni | `21-collaudo` | 10, 12, 21, 23 |
| PokePC Classic, i dati del tracciatore di catalogo vivente | 3 | Pokedex nel deposito | `CONFRONTO-LIVINGDEX-POKEPC` | 29 |
| pokerom-trader | 3 | ponte fra generazioni | `30-opzioni-implementative` | 22 |
| Project Wonder, distribuzioni per applicazione di differenze | 3 | ricreazione degli eventi | `10-multiboot-hardware`, `11-wireless-locale-e-ponte-switch` | 19 |
| Poke Transporter GB | 3 | ponte fra generazioni | `09-esecuzione-codice`, `30-opzioni-implementative` | 09, 11, 12, 22, 23 |
| Progetto REON | 3 | ponte fra generazioni | `08-cavo-link` | 23 |
| gba-link-cable-rom-sender | 3 | ponte fra generazioni | `10-multiboot-hardware` | 12 |
| Smogon, le sei discussioni del Parco Lotta di terza generazione | 3 | salvataggio di Smeraldo | `14-caso-smeraldo` | 14 |
| Smogon, il foglio completo del Parco Lotta di Smeraldo | 3 | salvataggio di Smeraldo | `14-caso-smeraldo` | 14 |
| MrCheeze/pokestadium-ace | 3 | ponte fra generazioni | `08-cavo-link` | 23 |
| switch-lan-play | 3 | scambio locale | `06-identita-pokemon` | 23 |
| usb-gba-multiboot | 3 | ponte fra generazioni | `10-multiboot-hardware` | 12 |
| amiibodoctor, generare esemplari per il titolo competitivo | 4 | generazione da console corrente | `24-fonti-di-community` | 20 |
| Blog di Phasip | 4 | ponte fra generazioni | `09-esecuzione-codice` | 11 |
| Dev log di Poke Transporter GB | 4 | ponte fra generazioni | `09-esecuzione-codice`, `10-multiboot-hardware`, `08-cavo-link` | 09, 10, 11, 12, 22, 23 |
| GBAtemp, correzione dei salvataggi in Virtual Console | 4 | modding della console | `01-fondamenta-salvataggio` | 23 |
| Glitch City Research Institute, canali | 4 | ponte fra generazioni | `09-esecuzione-codice`, `05-testo-e-charmap` | 11 |
| Hackaday, il ponte impossibile | 4 | ponte fra generazioni | `30-opzioni-implementative` | 23 |
| Ichino Lugia, la lista dei titoli collaterali prima della chiusura di Bank (letta il 2026-12-01) | 4 | Pokedex nel deposito, ricreazione degli eventi | `CONTROLLO-PRIMA-DI-BANK`, `29-assi-della-collezione` | 29 |
| MankeyMite, avvertenza sui trasferimenti verso il deposito in rete | 4 | esecuzione di codice, ricreazione degli eventi, modding della console, scambio locale | `CATENA-DI-TRASFERIMENTO`, `STUDIO-09-la-regola-del-tracciatore-e-le-porte-dopo-la-chiusura` | 20, 28 |
| Methodical, i cromatici che la chiusura di Bank rende impossibili (letta il 2026-11-30) | 4 | Pokedex nel deposito | `CONTROLLO-PRIMA-DI-BANK`, `29-assi-della-collezione` | 29 |
| Pokemon Multiplayer Research, canali di supporto | 4 | scambio locale, ponte fra generazioni | `11-wireless-locale-e-ponte-switch`, `30-opzioni-implementative` | 13 |
| PokeMaps, la lista di controllo prima della chiusura di Bank (letta il 2026-12-01) | 4 | Pokedex nel deposito | `CONTROLLO-PRIMA-DI-BANK`, `29-assi-della-collezione` | 29 |
| RetroReversing, Game Boy | 4 | ponte fra generazioni | `08-cavo-link` | 23 |
| Come riaprire i doni segreti di quarta e quinta generazione (dal corpus) | 4 | ricreazione degli eventi, Pokedex nel deposito | `STUDIO-04-la-via-del-dns-e-il-servizio-rianimato` | 30 |
| Goppier, la ricreazione delle distribuzioni Gen 3 | 4 | ricreazione degli eventi, ponte fra generazioni | `03-integrita-checksum`, `10-multiboot-hardware`, `06-identita-pokemon` | 19 |
| im a blisy, gli eventi e-Reader su cartuccia vera | 4 | ricreazione degli eventi, salvataggio di Smeraldo | `01-fondamenta-salvataggio`, `22-strumenti` | 19 |
| SuperrSonic, i contenuti bonus dal Game Boy Player | 4 | ricreazione degli eventi | `12-analisi-quantitativa`, `10-multiboot-hardware` | 19 |
| Goppier, i due video sul primo ponte (dal corpus) | 4 | ponte fra generazioni | `08-cavo-link`, `30-opzioni-implementative` | 22, 23 |
| Hard4Games, la macchina del Pokemon Center di New York | 4 | ricreazione degli eventi | `24-fonti-di-community` | 19 |
| Quattro video trascritti su formati, cavo e strumenti | 4 | ponte fra generazioni, salvataggio di Smeraldo, modding della console, scambio locale | `21-collaudo`, `24-fonti-di-community` | 23 |
| Raccolta di ciò che si perde con la chiusura della banca (dal corpus) | 5 | Pokedex nel deposito, ricreazione degli eventi | `STUDIO-05-gli-assi-che-non-contavamo`, `MOSSE-PERDUTE` | 29 |
| berichandev, canale di trasmissione sui bot di scambio | 5 | generazione da console corrente | `24-fonti-di-community` | 20 |
| I doni di quarta e quinta generazione dal servizio ricostruito, elenco e testimonianze (dal corpus) | 5 | Pokedex nel deposito, ricreazione degli eventi | `30-produrre-dentro-il-gioco` | 30 |
| Cartella di calcolo del catalogo per coppia di sessi (dal corpus) | 5 | Pokedex nel deposito | `CHECKLIST-COMPLETA` | 29 |
| Cartella di calcolo della collezione, sei tracciatori in uno (dal corpus) | 5 | Pokedex nel deposito | `STUDIO-06-le-enumerazioni-trasversali` | 29 |
| Cartella di calcolo degli esemplari da evento interno al gioco (dal corpus) | 5 | Pokedex nel deposito | `STUDIO-06-le-enumerazioni-trasversali`, `INDICE-FOGLI-ESTERNI` | 29 |
| Cartella di calcolo degli scambi in gioco, dei doni e delle uova | 5 | Pokedex nel deposito, ricreazione degli eventi | `STUDIO-06-le-enumerazioni-trasversali`, `CENSIMENTO-SCAMBI` | 29 |
| Gambatte con GameLink su TCP | 5 | ponte fra generazioni | `21-collaudo` | 12, 21 |
| GBAtemp, due discussioni sulla scrittura del salvataggio | 5 | salvataggio di Smeraldo | `01-fondamenta-salvataggio`, `22-strumenti` | 14 |
| Guida al catalogo per regione d'origine, prima generazione (dal corpus) | 5 | Pokedex nel deposito, ricreazione degli eventi | `LETTURA-DEL-CORPUS`, `CENSIMENTO-SCAMBI` | 31 |
| Guida al catalogo per regione d'origine, seconda generazione (dal corpus) | 5 | Pokedex nel deposito, ricreazione degli eventi | `LETTURA-DEL-CORPUS`, `CHECKLIST-COMPLETA` | 31 |
| Guida al catalogo per regione d'origine, terza generazione (dal corpus) | 5 | Pokedex nel deposito, ricreazione degli eventi | `LETTURA-DEL-CORPUS`, `OTTENIBILITA-TITOLI` | 31 |
| Il tracciatore del deposito e la regola che governa chi entra senza (dal corpus) | 5 | Pokedex nel deposito, ricreazione degli eventi, esecuzione di codice | `CATENA-DI-TRASFERIMENTO`, `STUDIO-09-la-regola-del-tracciatore-e-le-porte-dopo-la-chiusura` | 28 |
| insideGadgets, canale di assistenza del produttore del lettore | 5 | pila tampone, salvataggio di Smeraldo, ponte fra generazioni | `RUNBOOK-PRIMA-SESSIONE` | 02, 14 |
| MankeyMite's server, comunità dell'esecuzione di codice in generazione III | 5 | esecuzione di codice, ricreazione degli eventi, generazione da console corrente, scambio locale | `24-fonti-di-community` | 20 |
| Project Pokemon, ricerca sull'algoritmo di generazione degli eventi Gen 3 | 5 | ricreazione degli eventi | `24-fonti-di-community` | 19 |
| Project Pokemon, discussioni | 5 | salvataggio di Smeraldo, ponte fra generazioni | `22-strumenti` | 14, 23, 24 |
| r/PokemonHome, tabella di connettività di Pokémon HOME aggiornata al 2026-10-07 (letta il 2026-11-03) | 5 | Pokedex nel deposito | `pokedex-home-completo/CONNETTIVITA-HOME.md` | 28 |
| Reddit, la lista per generazione di ciò che va raccolto prima della chiusura di Bank (letta il 2026-12-01) | 5 | Pokedex nel deposito, ricreazione degli eventi | `CONTROLLO-PRIMA-DI-BANK`, `29-assi-della-collezione` | 29 |
| Le sfide del deposito che la chiusura rende impossibili (dal corpus) | 5 | Pokedex nel deposito | `STUDIO-06-le-enumerazioni-trasversali` | 29 |
| La procedura delle rovine e il terzetto al livello uno (dal corpus) | 5 | Pokedex nel deposito, ricreazione degli eventi | `LETTURA-DEL-CORPUS`, `STUDIO-04-la-via-del-dns-e-il-servizio-rianimato` | 31 |
| Guida agli esemplari sottolivellati (dal corpus) | 5 | Pokedex nel deposito | `STUDIO-06-le-enumerazioni-trasversali` | 29 |

### Il corpus della collezione, cluster per cluster

Ogni riga è un cluster del post di raccolta. Lo stato viene dal registro di lettura e non da questa vista, che si limita a metterlo accanto al conto delle voci e a quante di esse siano diventate fonti registrate. Un cluster letto le cui voci non abbiano prodotto alcuna fonte registrata non è un difetto: significa che il cluster ha confermato cose già note, e il registro di lettura lo dice.

| Cluster | Voci | Promosse | Stato di lettura | Dove sta l'esito |
|---|---|---|---|---|
| Preambolo | 1 | 0 | letto il 2026-09-16: è la versione del giugno 2025 del post di raccolta, cioè il predecessore del seme | questa nota |
| 1) Dex completions | 4 | 2 | letti il 2026-09-10, meno le due voci in forma di video e la pagina non scaricata | questa nota |
| 1) Dex completions / Youtube | 5 | 4 | letti nel residuo del corpus il 2026-10-05: i cinque video NByMz7VUCr4, nhPcPZR9JRk, ni5DpLjidK8, -QhFxVzxc-0 e ISPbxFiZkNg sono `trascritto` in `pokedex-home-completo/data/residuo-corpus.csv` con 83, 23, 40, 18 e 70 affermazioni estratte e verificate | `pending.md` |
| 1) Dex completions / Reddit | 1 | 0 | letti il 2026-09-10, meno le due voci in forma di video e la pagina non scaricata | questa nota |
| 1) Dex completions / Pokemon Collection Trackers | 7 | 1 | letto il 2026-09-10, cinque voci su sette | `CONFRONTO-LIVINGDEX-POKEPC.md` e questa nota |
| 1) Dex completions / Gen 1 | 3 | 1 | letti il 2026-09-09, meno le tre voci in forma di video | questa nota |
| 1) Dex completions / Gen 2 | 5 | 1 | letti il 2026-09-09, meno le tre voci in forma di video | questa nota |
| 1) Dex completions / Gen 3 | 8 | 3 | letti il 2026-09-09, meno le tre voci in forma di video | questa nota |
| 1) Dex completions / Gen 4 | 7 | 3 | letto il 2026-09-09 nelle voci decisive, e chiude il punto sulle rovine di Sinjoh | questa nota e `pending.md` |
| 1) Dex completions / Gen 5 | 5 | 3 | letto il 2026-09-12, meno la voce in forma di video | questa nota e `pending.md` |
| 1) Dex completions / Gen 6 | 2 | 1 | letto il 2026-09-12, meno la voce in forma di video | questa nota |
| 1) Dex completions / Gen 7 | 6 | 5 | letto il 2026-09-12, meno le tre voci in forma di video | questa nota |
| 1) Dex completions / Gen 8 | 2 | 0 | letto il 2026-09-12 | questa nota |
| 1) Dex completions / Gen 9 | 5 | 3 | letto il 2026-09-12, meno la voce in forma di video e i due scheletri JavaScript | `MARCHI.md` e questa nota |
| 1) Dex completions / Spinoffs | 4 | 1 | letto il 2026-09-12, meno il profilo che richiede autenticazione | `MARCHI.md`, questa nota e `pending.md` |
| 1) Dex completions / Overall lists for multiple generations | 10 | 6 | letto il 2026-09-08 | `STUDIO-06` |
| 2) What are we loosing with Pokemon Bank | 6 | 2 | letto il 2026-09-08 | `STUDIO-05` e `INDICE-FOGLI-ESTERNI.md` |
| 3) Collections of one Pokemon species | 6 | 0 | letto il 2026-09-09 | questa nota |
| 4) Ribbon Master | 3 | 0 | letto il 2026-09-09, il manuale resta da recuperare | questa nota |
| 5) Other lists and spreadsheets | 6 | 3 | CHIUSO il 2026-09-14: le due voci dichiarate non recuperabili il 2026-09-09 sono rientrate con il recupero di ADR-057, e l'indice delle distribuzioni è letto | `ID-NOTEVOLI.md` e questa nota |
| 6) How to still get Bank and other games/ 3DS modding | 4 | 1 | letto il 2026-09-09 | `STUDIO-09` e questa nota |
| 7) General tools | 3 | 0 | letto il 2026-09-16 e riverificato il 2026-10-05: sono calcolatori interattivi, senza contenuto da leggere (blisy.net è BlisyDex, un Pokédex interattivo costruito su PokeAPI, smistato in `docs/strumenti-esterni.md`, dragonflycave.com/calculators è un elenco di calcolatori di tasso di cattura, rotomlabs.net non risponde da questa macchina) | questa nota |
| 8) Shiny Hunting | 1 | 0 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Gen 1 | 1 | 0 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Gen 2 | 4 | 0 | letto il 2026-09-16: l'uovo misterioso porta il vincolo del Trasferitore sulla mossa Pugnorapido | questa nota |
| 8) Shiny Hunting / Gen 3 | 2 | 0 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Gen 4 | 4 | 0 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Gen 5 | 3 | 0 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Gen 6 | 5 | 4 | letto il 2026-09-16, meno le voci in forma di video | questa nota |
| 8) Shiny Hunting / Gen 7 | 3 | 1 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Gen 8 | 2 | 1 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Gen 9 | 3 | 0 | letto il 2026-09-16 | questa nota |
| 8) Shiny Hunting / Spinoffs | 9 | 2 | letto il 2026-09-16: gli esemplari oscuri sono bloccati contro la cromaticità nel secondo titolo per console fissa e non nel primo | questa nota |
| 8) Shiny Hunting / General tips | 3 | 0 | letto il 2026-09-16: la pagina delle forme non ottenibili è la più densa del lotto | questa nota |
| 9) RNG Manipulation and Glitches / RNG Manipulation - the best sources to start | 7 | 1 | letto il 2026-09-09 | `STUDIO-08` |
| 9) RNG Manipulation and Glitches / Item Printer Gen 9 | 3 | 1 | letto il 2026-09-09 | `STUDIO-08` |
| 9) RNG Manipulation and Glitches / Glitches | 1 | 0 | letto il 2026-09-09 | `STUDIO-08` |
| 9) RNG Manipulation and Glitches / 8F for Gen 1 games | 1 | 0 | letto il 2026-09-09 | `STUDIO-08` |
| 9) RNG Manipulation and Glitches / Coin Case Glitch for Gen 2 games | 1 | 0 | letto il 2026-09-09 | `STUDIO-08` |
| 9) RNG Manipulation and Glitches / ACE coding in Gen 2 & Gen 3 | 4 | 1 | letto il 2026-09-09 | `STUDIO-08` |
| 10) Lastly, a shootout the YT channels I follow closely on the topic of collecting | 6 | 0 | letti nel residuo del corpus il 2026-10-05: i sei canali AustinJohnPlays, JohnstoneYT, LEOsMINDgames, PapaJefeYT, ThedomiNATION e trailspokemon sono `catalogo letto` in `pokedex-home-completo/data/residuo-corpus.csv`, con 79, 38, 37, 6, 160 e 4 video scelti per tema letti dalla trascrizione (quattro di ThedomiNATION senza testo ricavabile) | `pending.md` |
| Commenti al post | 5 | 1 | letto il 2026-09-16 | questa nota |

### I buchi, dichiarati invece che dedotti

Non ci sono fonti registrate che nessun capitolo cita.

Non ci sono fonti registrate che nessun documento del progetto usa.

Ogni riga del registro di lettura corrisponde a un cluster del censimento.

<!-- indice-fonti-unico: fine -->

## Livello 1: disassemblati, decompilazioni e documentazione dell'hardware

Sono la fonte autorevole su ogni offset, ogni campo di bit, ogni formula e ogni tabella. Un dato letto qui non ha bisogno di conferma; un dato che li contraddice è sbagliato.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| 3dbrew, DISA e DIFF | https://www.3dbrew.org/wiki/DISA_and_DIFF | letto il 2026-09-04 con una richiesta locale, dopo che lo strumento di sessione aveva ricevuto un rifiuto: è la documentazione del contenitore dentro cui vive un salvataggio 3DS, ed è la fonte che chiude una questione aperta del track del Pokedex. Il valore di sicurezza esiste ed è documentato, ma non sta dove il progetto aveva ipotizzato: sta nell'intestazione del contenitore DISA, che riserva quattro voci da dodici byte a partire da 0x8C, ciascuna con un numero di posizione a trentadue bit e un valore a sessantaquattro, e dichiara a 0x69 quante ne siano in uso. Ne segue il fatto che cambia la diagnosi: il valore di sicurezza non è dentro il file `main`, quindi sostituire quel file non lo tocca, e la firma CMAC che protegge il contenitore è calcolata con una chiave che dipende dal supporto, cioè 0x19 e 0x33 per una cartuccia e 0x30 per la scheda | 3DS, PKD |
| pret/pokered | https://github.com/pret/pokered | strutture, salvataggio, protocollo di scambio e costanti seriali di Rosso e Blu; `macros/ram.asm`, `ram/wram.asm`, `constants/serial_constants.asm`, `engine/link/cable_club.asm`; RILETTO il 2026-11-04 dopo l'avviso di `tools/controlla-fonti-vive.py`, clone portato al commit `0dbf95c`: rinomine, costanti audio e contatori seriali identificati, niente che cambi i formati | BRI |
| pret/pokeyellow | https://github.com/pret/pokeyellow | clonato e confrontato il 2026-08-25: la macro `box_struct` e le costanti di lunghezza sono identiche a quelle di Rosso e Blu, quindi il parser di generazione 1 copre Giallo senza modifiche. Risultato negativo e utile; RILETTO il 2026-11-04 dopo l'avviso di `tools/controlla-fonti-vive.py`, clone portato al commit `b452f2a`: rinomine di etichette e costanti, niente che cambi i formati | BRI |
| pret/pokegold | https://github.com/pret/pokegold | clonato e confrontato il 2026-08-25: la macro `party_struct` è identica a quella di Cristallo, quindi il parser di generazione 2 copre Oro e Argento senza modifiche. Restano diversi gli offset del salvataggio, che erano già registrati; RILETTO il 2026-11-04 dopo l'avviso di `tools/controlla-fonti-vive.py`, clone portato al commit `f2cde36`: rinomine e aggiornamento degli strumenti di compilazione | BRI |
| pret/pokecrystal | https://github.com/pret/pokecrystal | ordine dei nibble dei DV in `engine/pokemon/move_mon.asm`, tabella caratteri in `constants/charmap.asm`, strutture di invio native e Time Capsule in `ram/wram.asm` Stato al 2026-10-05, già letta: Clone _notes/fonti/cloni/pokecrystal; docs/mappa-fonti/pokecrystal.md (letto: si), docs/23-prove-eseguite.md.; RILETTO il 2026-11-04 dopo l'avviso di `tools/controlla-fonti-vive.py`, clone portato al commit `3c813b0`: rinomine e strumenti di compilazione | BRI |
| pret/pokeruby | https://github.com/pret/pokeruby | clonato e letto: nessuna chiave di cifratura, quindi nessuna maschera sulle quantità; conteggio squadra a 0x234, denaro a 0x490, tasche a 0x498, 0x560, 0x5B0, 0x600, 0x640 e 0x740 con capienze 50, 20, 20, 16, 64 e 46, e 349 oggetti. Tutti i valori che il nostro strumento già usava sono confermati. Riclonato il 2026-10-07 (commit `5784633`) e letto per il Pokédex: `GetSetPokedexFlag` in `src/pokedex.c` riga 3986, visto valido solo se acceso nelle tre copie `gSaveBlock2.pokedex.seen`, `gSaveBlock1.dexSeen2` e `dexSeen3`, catturato valido solo se coincide con le tre; offset in `include/global.h` (Pokédex a 0x18 di SaveBlock2, catturati +0x10, visti +0x44, Unown +0x04, Spinda +0x08; `dexSeen2` 0x938, `dexSeen3` 0x3A8C); personalità di Unown e Spinda scritte alla prima cattura, `battle_script_commands.c` riga 9525. Usato da `tools/pkhex-allinea-gen3` | BRI, SME, PKD |
| pret/pokeemerald | https://github.com/pret/pokeemerald | struttura cifrata Gen 3 e checksum in `src/pokemon.c`, chiave di cifratura e offset dello zaino in `include/global.h`, maschera delle quantità in `src/item.c`, settori del salvataggio in `include/save.h` e `src/save.c` Stato al 2026-10-05, già letta: Clone _notes/fonti/cloni/pokeemerald; docs/mappa-fonti/pokeemerald.md (letto: si).; RILETTO il 2026-11-04 dopo l'avviso di `tools/controlla-fonti-vive.py`, clone portato al commit `731ad5b`: corretti due commenti di offset del salvataggio (`factoryRentsCount` 0xDF2, `dewfordTrends` 0x2E68), che il progetto non usa, e una costante per i bit dei fiocchi di gara | BRI, SME |
| pret/pokefirered | https://github.com/pret/pokefirered | clonato e letto: chiave di cifratura a 0xF20 dentro un SaveBlock2 che misura 0xF24, e non a 0x0AF8 come riporta una fonte secondaria; conteggio squadra a 0x34, denaro a 0x290, tasche a 0x298, 0x310, 0x3B8, 0x430, 0x464 e 0x54C con capienze 30, 42, 30, 13, 58 e 43, e 375 oggetti in tutto | BRI, LDN, SME |
| Documentazione pokeemerald | https://pret-pokeemerald.mintlify.app/ | guida navigabile alla decompilazione di Smeraldo, comoda per orientarsi prima di aprire il sorgente Stato al 2026-10-05, letta ora: Documentazione navigabile di pokeemerald (installazione, build che riproduce il ROM byte per byte, struttura dei sorgenti, sistema di battaglia). Indice di orientamento: la sostanza resta nel clone. | BRI, SME |
| Pan Docs | https://gbdev.io/pandocs/ | riferimento tecnico completo dell'hardware Game Boy, compreso il trasferimento seriale via cavo Link Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/pandocs.md (letto: si, trasferimento seriale); citata in DATA-FORMATS_Gen1-Gen2-Gen3.md. | BRI |
| Pan Docs, sorgente | https://github.com/gbdev/pandocs | la stessa cosa in Markdown, diffabile e citabile per revisione Stato al 2026-10-05, già letta: Sorgente Markdown della stessa documentazione; vedi docs/mappa-fonti/pandocs.md (letto: si). | BRI |
| GBATEK | https://problemkaputt.de/gbatek.htm | riferimento tecnico dell'hardware Game Boy Advance | BRI, SME, LDN |
| GBATEK, multiboot | https://problemkaputt.de/gbatek-bios-multi-boot-single-game-pak.htm | protocollo di avvio di un programma in RAM ricevuto dal cavo, cioè il meccanismo su cui poggia il ponte Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/gbatek.md (letto: si, multiboot). | BRI |
| GBATEK, porte di comunicazione | https://problemkaputt.de/gbatek-gba-communication-ports.htm | modalità normale, multiplayer, UART e JOY Bus della porta seriale GBA Stato al 2026-10-05, letta ora: GBATEK, porte di comunicazione: la porta seriale GBA ha modalità Normal (due GBA), Multi-player (fino a quattro), UART, JOY Bus e General Purpose; il DS non ha porta seriale. Base per ponte e scambio LDN. | BRI, LDN |
| Pan Docs, trasferimento seriale | https://gbdev.io/pandocs/Serial_Data_Transfer_(Link_Cable).html | letto: registri SB a 0xFF01 e SC a 0xFF02 con i loro bit, clock interno 8192 Hz su Game Boy e fino a 524288 Hz su Color, clock esterno accettato fino a 500 kHz e senza limite inferiore, necessità di un timeout perché con clock esterno il trasferimento non termina mai da solo. Blocca il crawler del modello, si scarica con `curl` locale | BRI |
| GBATEK, multiboot | https://problemkaputt.de/gbatek-bios-multi-boot-single-game-pak.htm | letto: sequenza di handshake con 0x6200 e risposta 0x0000, poi 0x610y e 0x720x; lunghezza del trasferimento multipla di 0x10 fra 0x100 e 0x3FF40; intestazione a 0x2000000 e programma da 0x20000C0 a 0x203FFFF; indirizzi assoluti da riferire a 0x2000000 e non a 0x8000000; XOR e checksum CRC a 16 bit; attesa del bit di start e ritardo di 36 microsecondi dopo ogni trasferimento | BRI |
| Copetti, architettura del Game Boy Advance | https://www.copetti.org/writings/consoles/game-boy-advance/ | letto: IWRAM 32 KB a 32 bit e EWRAM 256 KB a 16 bit fino a sei volte più lenta, bus cartuccia a 16 bit con 24 linee di indirizzo, buffer di prefetch da otto parole, retrocompatibilità Game Boy con rilevamento della forma della cartuccia e commutazione di tensione | BRI |
| rgbds | https://github.com/gbdev/rgbds | assemblatore necessario per compilare i disassemblati Game Boy Stato al 2026-10-05, strumento o sito generico: Assemblatore RGBDS per compilare i disassemblati Game Boy; usato per costruire pokecrystal, pokered e pokeyellow (vedi INSTALL.md nei cloni). | BRI |
| devkitPro e libtonc | https://github.com/devkitPro/libtonc | toolchain e libreria C per compilare homebrew GBA Stato al 2026-10-05, strumento o sito generico: Libreria C per homebrew GBA nel toolchain devkitPro; strumento del ponte lato GBA (menzione nell'handoff archiviato), nessun testo da leggere come fonte. | BRI |
| Bulbapedia, distribuzioni italiane Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_Italian_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-08-29: luogo, date e campi delle distribuzioni italiane. La manifestazione del 2006 in un parco di divertimenti, dal 23 al 25 giugno, ha allenatore di provenienza `10ANNI`, identificativo 06227, dieci specie al livello 70, e il partecipante poteva scegliere tre esemplari; quella del 2007 nel medesimo luogo distribuiva un Mew di allenatore `Aura` e identificativo 20078. È la fonte che identifica con precisione gli esemplari che l'utente possiede da quell'evento | EVT |
| Pokemon, collegamento di Rosso Fuoco e Verde Foglia con Home | https://www.pokemon.com/us/news/pokemon-firered-version-and-pokemon-leafgreen-version-link-with-pokemon-home | annuncio ufficiale del 13 agosto 2026, letto il 2026-08-31 attraverso la sintesi dei risultati di ricerca: le versioni per console moderna di quei due giochi si collegheranno a Pokemon Home a ottobre 2026, con l'aggiornamento 4.1.0 del servizio, e da quel momento un esemplare potrà entrare in Home direttamente senza passare da Bank. Il trasferimento è a senso unico, cioè un esemplare che lascia quei giochi non può rientrarvi e nessun esemplare di altri giochi può visitarli; la capienza del piano a pagamento sale da seimila a novemila; chi completa il registro riceve un Celebi. È la fonte che corregge la scadenza del progetto: per la terza generazione il 26 febbraio 2027 cessa di essere l'ultima porta, mentre resta l'ultima per prima, seconda, quarta e quinta generazione | ACE, EVT, LDN, 3DS |
| Pokemon, gestione dei dati alterati | https://support.pokemon.com/hc/en-us/articles/360055828671-Addressing-the-use-of-data-altered-via-unauthorized-means | politica ufficiale, letta il 2026-08-31 attraverso la sintesi dei risultati di ricerca. È l'unico elemento non congetturale sul rischio dei track che producono esemplari: chi risulti impiegare dati alterati può subire la restrizione del gioco in linea, la restrizione delle funzioni di scambio nella versione mobile e la sospensione di Pokemon Home nelle versioni per console e mobile, in forma temporanea o indefinita a discrezione del titolare e senza rimborso. Dichiara una eccezione che delimita il rischio e che non va letta come una assoluzione: non vi sono restrizioni per chi possieda dati alterati senza intenzione, per esempio ricevendoli in uno scambio senza saperlo | ACE, GEN, EVT |
| Nintendo, fine del servizio di Pokemon Bank | https://en-americas-support.nintendo.com/app/answers/detail/a_id/61543 | letta il 2026-08-28 ed è la fonte ufficiale della scadenza esterna del progetto: Pokemon Bank chiude giovedì 25 febbraio 2027 alle 19:00 PST, cioè il 26 febbraio alle 12:00 JST, e con esso cessa il trasferimento verso Pokemon Home. Nintendo dice di spostare prima ciò che si vuole conservare e non annuncia alcuna tolleranza. Va citata questa e non la stampa specializzata, perché la data governa una pianificazione | EVT, 3DS |
| Pokemon, il deposito intermedio diventa gratuito | https://www.pokemon.com/us/news/pokemon-bank-services-will-be-available-at-no-cost-to-players | indicata dall'utente e letta il 2026-09-03, ed è la fonte che chiude un falso problema che il progetto si era creato. Quando il negozio digitale della console è stato chiuso, il servizio è stato reso gratuito, e chi lo pubblica ha avvisato in anticipo del comportamento che ne consegue: i giocatori avrebbero visto la dicitura del periodo di prova gratuito seguita da un numero fra zero e novantanove, e quella riga va ignorata perché nessuna data di fine era prevista per il servizio gratuito. Nel marzo 2023 la medesima avvertenza è stata ripetuta. Serve al progetto per una ragione precisa: il 2026-09-03 quel numero era stato letto su una fotografia con la prima cifra illeggibile ed era stata aperta una voce di verifica per recuperarla, cioè una verifica su una stringa priva di significato. La scadenza vera resta quella della riga di Nintendo qui sopra, che il registro portava già dal 2026-08-28 | PKD, EVT, 3DS |
| Bulbapedia, Pokemon Bank | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Bank | letta il 2026-08-28: Poke Transporter accetta come sorgente soltanto i giochi di quinta generazione e le riedizioni su Virtual Console di prima e seconda, quindi la terza generazione non entra in Bank direttamente. Conferma la data di chiusura e che Bank e Transporter erano gli ultimi software 3DS con funzioni in linea dopo il 9 aprile 2024 | EVT, 3DS |
| Bulbapedia, distribuzioni da gioco in prima generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_game-based_Pok%C3%A9mon_distributions_in_Generation_I | letta il 2026-09-03 e usata come controllo incrociato sui premi di Pokemon Stadium, con esito di accordo pieno sui nove esemplari, i loro livelli, le loro mosse, il nome dell'allenatore e l'identificativo. Porta due fatti che la tabella tecnica non dichiara: gli otto premi erano estratti a sorte uno per vittoria sul Castello dei Capipalestra, mentre il Psyduck era il premio del Pokedex completo, cioè dell'albo riempito con tutte e centocinquantuno le specie. E conferma in modo indipendente la scoperta che il byte del tasso di cattura porta l'identificativo della Scatola Normale o della Scatola Splendida: la fonte la chiama confezione del primo e del secondo giro, dove noi l'avevamo letta come un valore fisso richiesto dal verificatore | EVT, PKD |
| Bulbapedia, distribuzioni da gioco in seconda generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_game-based_Pok%C3%A9mon_distributions_in_Generation_II | letta il 2026-09-03 sui due premi di Pokemon Stadium 2, e ha corretto un mio errore: la specie duecentosette è Gligar e non Sunkern, e lo avevo affermato a memoria invece di leggere la tabella dei nomi. Segnala che la mossa notevole è Staffetta sul Farfetch'd, indisponibile a quella specie in seconda generazione, mentre Terremoto sul Gligar era soltanto distribuito di rado. Divergenza registrata: attribuisce al Gligar quattro mosse contro le tre della tabella tecnica, aggiungendo Velenospina | EVT, PKD |
| Bulbapedia, distribuzioni in lingue europee in prima generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_European_language_event_Pok%C3%A9mon_distributions_in_Generation_I | letta il 2026-09-03, ed è la fonte che ha scomposto un gruppo tecnico in una dozzina di eventi storici. La tabella del verificatore chiama tour europeo un tipo che accetta diciannove nomi di allenatore; questa pagina mostra che quei nomi appartengono a distribuzioni su tre continenti fra il novembre 1999 e la primavera 2001, cioè negozi di giocattoli statunitensi e canadesi, la rivista ufficiale, il tour degli stadi negli Stati Uniti dal 5 febbraio al 9 aprile 2000, la sua tappa canadese, e poi eventi nazionali in Svezia, Norvegia, Finlandia, Danimarca, Austria, Regno Unito e Irlanda. Conferma inoltre i valori individuali fissati, cioè cinque punti salute, dieci attacco, uno difesa, dodici velocità e cinque speciale, che è la conferma indipendente della lettura corretta di quei sei numeri. Riporta anche una distribuzione spagnola con valori individuali diversi che la tabella tecnica non copre | EVT, PKD |
| Bulbapedia, distribuzioni giapponesi in prima generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_Japanese_event_Pok%C3%A9mon_distributions_in_Generation_I | letta il 2026-09-03: conferma le tre manifestazioni che stanno dentro un solo tipo di donatore e ne dà le tappe una per una, cioè Fukuoka il 7 dicembre 1997, Chiba il 10 e 11 gennaio 1998, Osaka il primo febbraio, Sapporo l'8 e Nagoya il 15, oltre allo Space World del 22-24 novembre 1997 al Makuhari Messe. Conferma i medesimi valori individuali fissati del gruppo internazionale. Non elenca il nome Makuhari fra quelli della coppa itinerante, che è la ragione per cui l'attribuzione di quel nome allo Space World del 1999 si può scrivere invece di essere supposta | EVT, PKD |
| Bulbapedia, distribuzioni del Pokemon Center di New York in seconda generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_PCNY_event_Pok%C3%A9mon_distributions_in_Generation_II | letta il 2026-09-03, e ha trasformato una nostra congettura in un fatto. La tabella tecnica ammette quattro nomi di allenatore da PCNYa a PCNYd e noi avevamo scritto che fossero quattro postazioni oppure quattro periodi: al secondo piano del negozio, aperto il 16 novembre 2001, c'era una postazione con quattro macchine distributrici, e i quattro nomi sono le quattro macchine. Porta due fatti che cambiano come si leggono i nostri dati: tutti gli esemplari tranne gli evoluti, i leggendari e i mitici erano consegnati come uova, e ciascuna distribuzione aveva una probabilità del quindici per cento di essere cromatica salvo dichiarazione contraria, quindi le voci non marcate come cromatiche potevano esserlo e la nostra scelta di produrle non cromatiche è una fra due legittime | EVT, PKD |
| Bulbapedia, distribuzioni giapponesi in seconda generazione | https://bulbapedia.bulbagarden.net/wiki/List_of_Japanese_event_Pok%C3%A9mon_distributions_(Generation_II) | letta il 2026-09-03, ed è la fonte che ha chiuso l'ultimo gruppo di prima e seconda generazione senza provenienza. Le quindici voci che la tabella tecnica classifica come consegnate al destinatario, senza nome né data né luogo, sono le uova misteriose distribuite nei negozi Pokemon Center di Tokyo e Osaka in tre campagne, cioè dal 15 dicembre 2001 al 14 gennaio 2002, dal 16 marzo al 7 aprile 2002 e dal 27 aprile al 12 maggio 2002. La conferma non poggia sul nome ma sul conto e sulle mosse, che coincidono voce per voce, e il marcatore che separa le campagne è Petalodanza, assegnata dalla seconda a quasi tutte le proprie uova. Due voci coprono due consegne storiche ciascuna, perché coincidono nei byte | EVT, PKD |
| Bulbapedia, Parco Amico | https://bulbapedia.bulbagarden.net/wiki/Pal_Park | letta il 2026-08-28: il passaggio dalla terza alla quarta generazione richiede un Nintendo DS o DS Lite, cioè una console con lo slot per le cartucce Game Boy Advance, con i due giochi nella stessa lingua; sei esemplari per volta, non più di sei ogni ventiquattro ore in Diamante, Perla e Platino mentre HeartGold e SoulSilver rimuovono il limite, e nessun esemplare che conosca una mossa macchina nascosta | EVT, 3DS |
| Bulbapedia, Trasferitore | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Transfer | letta il 2026-08-28: il passaggio dalla quarta alla quinta generazione usa la comunicazione fra due console della famiglia DS, richiede il Pokedex nazionale e la storia completata sul gioco di destinazione, sposta sei esemplari per volta senza limite giornaliero, rifiuta uova e mosse macchina nascoste, e lascia indietro gli oggetti tenuti. Come il Parco Amico è irreversibile | EVT, 3DS |
| Discord, account automatizzati e self-bot | https://support.discord.com/hc/en-us/articles/115002192352-Automated-User-Accounts-Self-Bots | letta il 2026-10-05 dall'API del centro assistenza (HTTP 200; la pagina dal vivo risponde 403 anti-bot) e dalla Wayback Machine: i bot account sono dedicati all'automazione e si autenticano con un token, mentre l'automazione di un normale account utente (self-bot) fuori dall'API OAuth2 e bot è vietata e può portare alla terminazione dell'account; conferma il criterio di ADR-018 | TUTTI |
| Discord, Channel Following FAQ | https://support.discord.com/hc/en-us/articles/360028384531-Channel-Following-FAQ | letta il 2026-08-31 attraverso la sintesi dei risultati di ricerca sulla pagina ufficiale, non aprendo la pagina. Documenta la sola via che non richiede il consenso del server di origine: i canali di annunci di un server community si possono seguire da un altro server, con replica dei messaggi pubblicati, e il permesso necessario è quello di gestire i webhook nel server di destinazione. Il limite è che riguarda i soli canali di annunci e non le discussioni, dove sta la conoscenza tecnica | TUTTI |
| 3dbrew | https://www.3dbrew.org | documentazione tecnica dell'hardware e del software di sistema del 3DS, compreso il formato dei salvataggi Stato al 2026-10-05, già letta: Sito generico, ma lette le pagine Savegames e DISA_and_DIFF via Wayback il 2026-10-01: archivio/knowledge/sources/notes/debito-tecnico-2026-10-01.md. | 3DS |

## Livello 2: wiki e riferimenti di dominio

Vale la pena elencare le pagine singole e non solo i domini, perché una wiki grande è inutilizzabile come citazione mentre una pagina precisa è una fonte.

| Fonte | URL | Autorevole su | Track |
|---|---|---|---|
| Bulbapedia, struttura dati Gen 1 | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_data_structure_(Generation_I) | offset dei 44 e 33 byte, impaccamento dei PP Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI |
| Bulbapedia, struttura dati Gen 2 | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_data_structure_(Generation_II) | offset dei 48 e 32 byte, dati di cattura di Cristallo, Pokerus Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI |
| Bulbapedia, struttura dati Gen 3 | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_data_structure_(Generation_III) | intestazione in chiaro ed estensione di squadra Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI, SME, LDN |
| Bulbapedia, sottostrutture Gen 3 | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_data_substructures_(Generation_III) | tabella delle 24 permutazioni e campi di bit delle quattro sottostrutture Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI, SME, LDN |
| Bulbapedia, salvataggio Gen 1 | https://bulbapedia.bulbagarden.net/wiki/Save_data_structure_(Generation_I) | banchi, offset di squadra e box, checksum Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI |
| Bulbapedia, salvataggio Gen 2 | https://bulbapedia.bulbagarden.net/wiki/Save_data_structure_(Generation_II) | offset per gioco e lingua, doppio checksum, copia di backup Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI |
| Bulbapedia, salvataggio Gen 3 | https://bulbapedia.bulbagarden.net/wiki/Save_data_structure_(Generation_III) | sezioni da 4096 byte, firma, scelta dello slot Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | SME, BRI, LDN |
| Bulbapedia, valore di personalità | https://bulbapedia.bulbagarden.net/wiki/Personality_value | formule di natura, sesso, abilità, lucentezza, lettera di Unown | BRI |
| Bulbapedia, valori individuali | https://bulbapedia.bulbagarden.net/wiki/Individual_values | derivazione del DV dei punti salute, lucentezza da DV in Gen 2 Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI |
| Bulbapedia, codifica caratteri Gen 1 | https://bulbapedia.bulbagarden.net/wiki/Character_encoding_(Generation_I) | tabella caratteri; sbagliata sulle cifre, usare il charmap del disassemblato Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md; la tabella delle cifre risulta sbagliata, corretta con il charmap del disassemblato (docs/23-prove-eseguite.md). | BRI |
| Bulbapedia, codifica caratteri Gen 3 | https://bulbapedia.bulbagarden.net/wiki/Character_encoding_(Generation_III) | codici di controllo 0xFC, 0xFD e 0xFE; sbagliata sulle maiuscole Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md; la tabella delle maiuscole di Gen 3 risulta sbagliata, corretta con il disassemblato (docs/23-prove-eseguite.md). | BRI, SME |
| Bulbapedia, indici Gen 1 | https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_index_number_(Generation_I) | mappatura da indice interno a numero nazionale e posizioni di MissingNo Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI |
| Bulbapedia, indici Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_index_number_(Generation_III) | numerazione interna e ordinamento delle specie di Hoenn Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/bulbapedia.md (letto: si); SOURCES.md «Che cosa è stato usato davvero» (sedici pagine enciclopediche); errori verificati in docs/23-prove-eseguite.md. | BRI |
| Bulbapedia, esecuzione di codice arbitrario | https://bulbapedia.bulbagarden.net/wiki/Arbitrary_code_execution | inquadramento enciclopedico della tecnica e della sua storia Stato al 2026-10-05, già letta: Letta via Wayback il 2026-10-01: archivio/knowledge/sources/notes/debito-tecnico-2026-10-01.md, sezione 3. | BRI |
| Glitch City Wiki | https://glitchcity.wiki | catalogo dell'esecuzione di codice arbitrario e dei glitch di Gen 1 e 2; respinge il recupero automatico Stato al 2026-10-05, strumento o sito generico: Pagina principale di Glitch City Wiki, catalogo generale; la lettura utile sta nelle pagine specifiche (docs/mappa-fonti/glitchcity.md). | BRI |
| Glitch City, mirror statico | https://nintyconservation.github.io/glitchcity.wiki/glitchcity.wiki/Arbitrary_code_execution.html | la stessa conoscenza in forma recuperabile automaticamente Stato al 2026-10-05, già letta: Docs: docs/mappa-fonti/glitchcity.md (letto: si, dal mirror statico); copie in _notes/fonti/reddit/reddit-pokemonhome-1vtj5hf-2026-09-08/esterni/glitchcity.info/. | BRI |
| Glitch City, esecuzione remota | https://glitchcity.wiki/wiki/Remote_code_execution | il vettore che passa dal cavo Link, cioè quello che usa il ponte Stato al 2026-10-05, letta ora: Esecuzione remota di codice (mirror statico): tecnica fra due giochi o gioco e dispositivo, usata in Gen 1, 2 e 3; in Gen 1 e 2 passa da una squadra corrotta via cavo Link. È il vettore del ponte. | BRI |
| Glitch City, cart-swap | https://glitchcity.wiki/wiki/Cart-swap_arbitrary_code_execution | esecuzione di codice sfruttando ciò che resta in RAM dopo uno scambio di cartuccia Stato al 2026-10-05, letta ora: Cart-swap ACE (mirror statico): esecuzione di codice sfruttando i dati rimasti in RAM dopo lo scambio di cartuccia; elencata fra le tecniche ACE della serie. Pertinente al ponte Gen 1/2 verso Gen 3. | BRI |
| Data Crystal, Gen 3 | https://datacrystal.tcrf.net/wiki/Pok%C3%A9mon_3rd_Generation | mappe di RAM e ROM dei giochi Gen 3, utili nella diagnosi di un salvataggio corrotto Stato al 2026-10-05, letta ora: Data Crystal Gen 3 (da Wayback, gzip): RSE, FRLG condividono le strutture dati e si trattano come un solo gioco con le differenze di offset; pagina da riorganizzare, con sottopagine e offset ROM. | SME, BRI |
| Data Crystal, mappa RAM di Cristallo | https://datacrystal.tcrf.net/wiki/Pok%C3%A9mon_Crystal/RAM_map | indirizzi in RAM di Gen 2, complementari al disassemblato Stato al 2026-10-05, già letta: Letta via Wayback il 2026-10-01: archivio/knowledge/sources/notes/debito-tecnico-2026-10-01.md (RAM map di Cristallo). | BRI |
| Data Crystal, mappa RAM di Rosso e Blu | https://datacrystal.tcrf.net/wiki/Pok%C3%A9mon_Red_and_Blue/RAM_map | indirizzi in RAM di Gen 1, utili per capire dove cade un payload Stato al 2026-10-05, già letta: Letta via Wayback il 2026-10-01: archivio/knowledge/sources/notes/debito-tecnico-2026-10-01.md (RAM map di Rosso e Blu). | BRI |
| Hacks Guide Wiki, 3DS | https://wiki.hacks.guide/wiki/3DS:Dump_titles_and_game_cartridges | procedura di dump di titoli e cartucce, versione wiki e aggiornata della guida Stato al 2026-10-05, letta ora: GodMode9 scarica titoli installati in .cia, i dati della cartuccia in .3ds, e installa direttamente la cartuccia; richiede v2.0.0 o successiva. Procedura di dump del sottoprogetto 3DS. | 3DS |
| Hacks Guide Wiki, esportazione salvataggi | https://wiki.hacks.guide/wiki/3DS:Export_saves | estrazione dei salvataggi dalla console Stato al 2026-10-05, letta ora: Esportazione salvataggi 3DS: i salvataggi di cartuccia stanno sulla cartuccia, altri come extdata; la pagina è in lavorazione e descrive backup e ripristino. Supporta il track 3DS. | 3DS |
| ConsoleMods Wiki, backup di gioco | https://consolemods.org/wiki/3DS:Creating_Game_Backups | seconda fonte indipendente sulla procedura di dump Stato al 2026-10-05, letta ora dalla Wayback Machine (copia 2026, HTTP 200): con CFW e GodMode9 si estrae una cartuccia 3DS o DS per la console o per un emulatore, e un titolo installato; coerente con Hacks Guide | 3DS |
| ConsoleMods Wiki, backup dei salvataggi | https://consolemods.org/wiki/3DS:Creating_Game_Save_Backups | seconda fonte indipendente sui backup dei salvataggi Stato al 2026-10-05, letta ora dalla Wayback Machine (copia 2026, HTTP 200): con CFW e Checkpoint si salva il salvataggio di una cartuccia 3DS o DS in /3ds/Checkpoint/saves, la procedura che il progetto usa | 3DS |
| DS-Homebrew Wiki | https://wiki.ds-homebrew.com/godmode9i/ | GodMode9i, il gestore di file di basso livello del lato DS Stato al 2026-10-05, letta ora: GodMode9i è un gestore di file open source per DS: dump dei giochi, SD, NitroFS, SHA1, editor esadecimale. Strumento del lato DS per il dump delle cartucce. | 3DS |
| dumping.guide | https://dumping.guide/carts/nintendo/ds | procedura di dump delle cartucce DS orientata alla conservazione Stato al 2026-10-05, letta ora: dumping.guide per Nintendo DS: dump da console 3DS, DSi, DS via Wi-Fi e DS via flashcart slot-2 GBA, con strumenti e un esempio di output wooddumper. | 3DS |
| GameBrew | https://www.gamebrew.org/wiki/3DS_Save_File_Extraction_Tools | censimento degli strumenti di estrazione dei salvataggi 3DS Stato al 2026-10-05, letta ora: Censimento di strumenti di estrazione dei salvataggi 3DS: 3ds-save-tool di wwylele (alpha, 2020) analizza file DISA e DIFF ed estrae i file; funziona su file decifrati, e cifrati con le chiavi. | 3DS |
| PokeAPI | https://pokeapi.co | dati di specie, mosse e abilità via API, alternativa alla lettura da ROM per un tool su PC Stato al 2026-10-05, strumento o sito generico: Servizio API di dati su specie, mosse e abilità; alternativa citata alla lettura da ROM, nessun testo da leggere come fonte. | BRI |
| Serebii | https://www.serebii.net | dati di gioco enciclopedici, utile come controprova rapida Stato al 2026-10-05, strumento o sito generico: Sito enciclopedico generale usato come controprova rapida; pagine specifiche lette nel corpus (docs/mappa-fonti/serebii-*.md). | TUTTI |
| Smogon, guide RNG | https://www.smogon.com/ingame/rng/ | comportamento del generatore pseudocasuale dei giochi | BRI |
| Bulbapedia, elenco dei Pokemon con differenze di forma | https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_with_form_differences | l'inventario enciclopedico delle differenze di forma, che distingue le categorie che il campo della forma non separa: forme regionali, forme di sesso, forme di sola battaglia, forme cosmetiche. È la fonte di controprova dell'asse delle forme, e serve in particolare sulle differenze di sesso, che il nostro censimento non vede perché non stanno nel campo della forma Stato al 2026-10-05, letta ora dalla Wayback Machine (copia 2025, la copia 2026 risponde 403), salvata in `_notes/fonti/consegne/`: 63 specie con forme, tutte presenti in `LISTA-COMPLETA.md` (Paldean Tauros vi sta con il nome italiano) | PKD |
| Pokemon Fandom in italiano, forme regionali | https://pokemon.fandom.com/it/wiki/Forme_Regionali | l'elenco delle sole forme regionali con la nomenclatura italiana, utile come controprova mirata e come sorgente dei nomi da usare nei nostri documenti Stato al 2026-10-05, letta ora: Forme regionali, Pokemon Fandom italiano (via API MediaWiki): forme di Alola, Galar, Hisui e Paldea, con la nomenclatura (es. Vulpix di Alola, già Keokeo). Fonte dei nomi italiani. WebFetch 402, curl 403. | PKD |
| Pokemon NJ Wiki, guida di Pokemon Home | https://pokemonnj.fandom.com/wiki/Pok%C3%A9mon_HOME/Features/Guidebook | trascrizione della guida interna del deposito, che è il punto in cui il servizio stesso dichiara quali specie abbiano forme alternative e quali no. Vale come indice della fonte primaria, non come sostituto Stato al 2026-10-05, letta ora: Guida di HOME mobile (v3.2.2), via API MediaWiki: una scheda per Pokémon con sezioni Forms (forme alternative), Appears In (giochi Switch) e video; senza abilità e statistiche. | PKD |
| Serebii, archivio delle distribuzioni di eventi | https://www.serebii.net/events/ | l'archivio storico delle distribuzioni per generazione e per regione, tenuto dal 1999 e con la copertura più lunga di qualsiasi altra fonte. È il controllo indipendente da fare sulla base dei doni del verificatore, che conosce le carte e non gli eventi che non hanno lasciato una carta | EVT, PKD |
| Serebii, Eventdex #0025 Pikachu | https://www.serebii.net/events/dex/025.shtml | letto il 2026-11-04 come doppio controllo chiesto dal proprietario: «Pikachu Outbreachu - Special Distribution», Giappone, dall'8 al 16 agosto 2015, soprannome «ダンサー♪», allenatore ヨコハマ ID 08085, cromatico, livello 10, Persim Berry (Baccaki), Statico, mosse Teeter Dance, Play Nice, Tail Whip e Nuzzle. Coincide con i due esemplari della copia `oras-giro-3-fin3` (HOME3, box 20 posti 22 e 23, carta 107), compreso lo strumento | EVT, PKD |
| Pokemon Showdown, vetrina dei dati | https://dex.pokemonshowdown.com/ | l'interfaccia di consultazione della medesima base dati già registrata al livello 3 come file JSON; è l'indirizzo che gli aggregati di terzi citano come propria sorgente, quindi va tenuto perché la catena delle derivazioni resti ricostruibile Stato al 2026-10-05, strumento o sito generico: Interfaccia di consultazione di Pokemon Showdown; i dati JSON della stessa base sono usati al livello 3 e questa vetrina è solo l'indirizzo che gli aggregati citano. | PKD |
| Serebii, i Pokemon cromatici | https://www.serebii.net/games/shiny.shtml | la pagina di riferimento sui cromatici, con le probabilità, i metodi e l'elenco delle specie a cui il gioco impedisce di esserlo. È la fonte da confrontare con la misura che ricaveremo dagli archivi degli incontri, perché un elenco enciclopedico e una misura sul dato sono due cose diverse e la seconda va verificata contro la prima | PKD |
| Bulbapedia, Manaphy, copia della Wayback Machine del 2025-12-31 | https://web.archive.org/web/20251231170315/https://bulbapedia.bulbagarden.net/wiki/Manaphy_(Pok%C3%A9mon) | letta il 2026-10-06 nella sezione delle località di gioco, perché la pagina viva risponde 403 con la verifica anti-bot sia a WebFetch sia a `curl`: in quarta generazione Manaphy si ottiene in Diamante, Perla, Platino, HeartGold e SoulSilver schiudendo l'uovo trasferito da un gioco di Pokémon Ranger. Coincide con la libreria del verificatore nel clone `_notes/fonti/cloni/pkhex` (commit e15d2467 del 2026-08-27): `PGT.Version` vale `GameVersion.Gen4` per l'uovo di Manaphy, e la schiusa usa il luogo di HeartGold e SoulSilver o quello di Diamante, Perla e Platino secondo la versione. Ha corretto il testo di `SCHEDE-ESCLUSIVI.md`, che diceva «a cominciare da Diamante e Perla» | EVT, PKD |

## Livello 3: implementazioni di riferimento

Codice che funziona sul campo. Va letto come prova di fattibilità e come repertorio di soluzioni, mai come specifica: dove una di queste implementazioni fa una scelta, la scelta è sua e non del formato.

| Fonte | URL | Che cosa offre | Track |
|---|---|---|---|
| Poke Transporter GB | https://github.com/Striaton-Lab-Team/Poke_Transporter_GB | il ponte di riferimento: homebrew GBA in multiboot, cavo GBC, licenza MIT; `source/gameboy_colour.cpp` mostra che il payload Z80 viaggia sul cavo al posto della squadra, e `payload-generator`, nella cartella `tools/` di quel repository, lo costruisce per lingua e variante di ROM Stato al 2026-10-05, già letta: Nota docs/mappa-fonti/ptgb.md (letto: si); repository clonato e cercato nel codice, citato in docs/23-prove-eseguite.md. | BRI |
| PCCS | https://github.com/Striaton-Lab-Team/Pokemon-Community-Conversion-Standard | specifica dei quattro metodi di conversione nel README e implementazione del solo ORIGINAL nel codice; `source/GBPokemon.cpp` contiene il campionamento con rifiuto del valore di personalità e l'uso dell'ID segreto per la lucentezza Stato al 2026-10-05, già letta: Nota docs/mappa-fonti/pccs.md (letto: si); clonato e cercato nel codice, citato in docs/23-prove-eseguite.md. | BRI |
| Pokemon Automation | https://pokemonautomation.github.io/ | letto il 2026-08-26 nelle pagine principale, controller, domande frequenti e programma di base, e studiato in `poke-automation-study/poke-automation-study.md`. È un anello di controllo chiuso su un sistema che non espone stato: la percezione è il fotogramma video più in alcuni titoli l'audio, l'attuazione è un controller emulato da un microcontrollore, la decisione è uno di oltre cento programmi. La tabella dei controller dichiara costo e difficoltà di ciascuna combinazione, dal Raspberry Pi Pico W in modalità USB a circa otto dollari e difficoltà uno, all'ESP32-S3 cablato a quindici dollari indicato come la scelta migliore per l'uso continuativo, fino alle famiglie RP2040 e RP2350 in modalità UART a difficoltà dieci e dichiarate vulnerabili al power glitching; le schede storiche sono dismesse. Il perimetro dichiarato è compatibile con le regole di questo progetto, perché è pensato per console non modificate, non accede alla memoria di gioco o di sistema e non risultano casi di sospensione per l'uso di schede di acquisizione e controller di terze parti; su console modificata l'attuatore diventa `sys-botbase`. Due limiti registrati: Linux non è ufficialmente supportato per lo sfarfallio dell'acquisizione video, e un Raspberry Pi o un tablet al posto del computer sono esclusi per il costo dell'inferenza. Il fatto più rilevante per gli altri track è che fra i titoli automatizzati compaiono Rosso Fuoco e Verde Foglia su Nintendo Switch | AUT, LDN |
| Gambatte con GameLink su TCP | https://gbatemp.net/threads/mission-wireless-trading-on-gen1-and-gen2-pokemon-games.632492/ | letto dagli screenshot dell'utente: un membro ha compilato una versione di Gambatte con il collegamento seriale emulato su TCP, funzionante in modalità client e server, e ha scambiato e combattuto con successo nei giochi di generazione 1 e 2 fra dispositivi diversi, Switch compreso. Non è specifico dei Pokemon: è un cavo seriale Game Boy generico su rete, quindi copre anche altri giochi multigiocatore. È la seconda via di collaudo del protocollo oltre a BGB | BRI |
| Pokemon-Gen3-to-Gen-X | https://github.com/Lorenzooone/Pokemon-Gen3-to-Gen-X | homebrew GBA che scambia fra Gen 3 e Gen 1 e 2 usando il protocollo normale e non exploit, più gestione dell'orologio di Rubino, Zaffiro e Smeraldo Stato al 2026-10-05, già letta: Nota docs/mappa-fonti/gen3togenx.md (letto: si); clonato e cercato, citato in docs/23-prove-eseguite.md e in DATA-FORMATS_Gen1-Gen2-Gen3.md. | BRI |
| PokemonGB_Online_Trades | https://github.com/Lorenzooone/PokemonGB_Online_Trades | implementazione in Python del protocollo di scambio Gen 1, 2 e 3 su adattatore USB o su BGB, con multiboot per il lato Gen 3; è la dimostrazione che il lato Game Boy si collauda su emulatore Stato al 2026-10-05, già letta: Nota docs/mappa-fonti/pokemongb-online.md (letto: si); citato in docs/08-cavo-link.md, 20-architettura-codice.md e 21-collaudo.md. | BRI, LDN |
| PkSploit | https://github.com/binarycounter/PkSploit | letto, e il repository dichiara più della sua pagina: dumpa ROM e salvataggio e riscrive il salvataggio di qualunque cartuccia Game Boy e Game Boy Color, usando soltanto una cartuccia Gen 1 come vettore, un cavo Link e un microcontrollore compatibile Arduino. Contiene le cartelle `arduino`, `gb_asm` e `python`. L'autore avverte che è in sviluppo pesante e che la riscrittura su cartucce contraffatte è poco provata | BRI, SME |
| vaguilar/pokemon-red-cable-club-hack | https://github.com/vaguilar/pokemon-red-cable-club-hack | letto il 2026-10-05 (già in `docs/mappa-fonti/cableclubhack.md`): prova di concetto di un buffer overflow nel Centro Scambi di Rosso, con cablaggio Arduino (clock pin 2, ingresso pin 3, uscita pin 6, massa), un ponte verso l'emulatore BGB sulla porta 8765 e la procedura per compilare un proprio programma da inviare; base dell'exploit e di parte del codice Arduino di PkSploit | BRI |
| Phasip/PokemonLinkHack | https://github.com/Phasip/PokemonLinkHack | letto ed è la catena di exploit più completa documentata: sfrutta il buffer overflow del cavo per leggere e scrivere memoria arbitraria, aggiunge l'oggetto 0x7A allo zaino, fa eseguire dall'uso di quell'oggetto il nome dell'allenatore del Pokemon all'asilo, che salta ai dati del primo box, dove viene messo un programma che elenca ed esegue altri programmi nei box successivi. Per poter salvare lo stato avvelena la squadra. È una strategia di payload persistente, opposta a quella transitoria del ponte | BRI |
| Blog di Phasip | https://www.sn1.se/posts/pokemon/ | letto il 2026-10-05 (già in `docs/mappa-fonti/blog-phasip.md`): introduzione alla catena qui sopra con payload utile di 198 byte, programmi che risiedono come Pokemon nel deposito (nome di 11 byte per il titolo, 32 byte di statistiche per il codice) ed esecuzione tramite l'oggetto glitch 0x7A che salta ai dati del Pokemon in custodia, provata su Game Boy reale | BRI |
| pokerom-trader | https://github.com/savaughn/pokerom-trader | clonato e letto nella struttura: scambio fra due file di salvataggio Gen 1 e Gen 2 su PC, in C con la libreria PKSav e interfaccia Raylib, con ricalcolo dei checksum e regole di evoluzione da scambio | BRI |
| CableClub | https://github.com/CableClub | quattro repository; l'organizzazione viene da un gruppo che ha completato scambi fra Game Boy reali attraverso internet Stato al 2026-10-05, già letta: Organizzazione GitHub di cui il repository cable-link è letto: docs/mappa-fonti/cable-link.md (letto: si), citata in docs/08-cavo-link.md e 30-opzioni-implementative.md. | BRI |
| CableClub/cable-link | https://github.com/CableClub/cable-link | letto ed è il riferimento più importante per l'opzione D: PCB KiCad completo con gerber, firmware su Raspberry Pi Pico che apre SPI a 500 kHz, e `src/pokemon_gen1_link_protocol.h` con la macchina a stati e tutte le costanti del protocollo Gen 1. Licenza Apache 2.0, 2021 | BRI |
| kinnay/NintendoClients, wiki LDN | https://github.com/kinnay/NintendoClients/wiki/LDN-Protocol | letto ed è la specifica del protocollo LDN: action frame vendor-specific ogni 100 ms, OUI 00:22:AA, canali 1, 6 e 11 in banda 2.4 GHz, struttura dell'advertisement con i suoi offset, tre livelli di cifratura, derivazione delle chiavi dalle chiavi di console, sequenza di connessione e assegnazione degli indirizzi 169.254.X.Y | LDN |
| unlimitedcoder2/ldnd | https://github.com/unlimitedcoder2/ldnd | letto il 2026-08-26 nel sorgente: demone in C, GPL-2.0, che porta lo stack wireless di Linux su Windows collegando il kernel come libreria statica tramite LKL dentro un eseguibile MinGW, ricevendo l'adattatore via WinUSB e facendogli caricare i driver e i file di `linux-firmware`. La riga di comando del kernel incorporato è `mem=128M mac80211_hwsim.radios=0 rtw88_usb.switch_usb_mode=0`, e quell'ultimo parametro disabilita il passaggio a USB 3 che fa ri-enumerare il dispositivo e annulla la riassegnazione fatta con Zadig. Funziona solo con adattatori USB, e ha una compatibilità hardware diversa dalla via Linux perché scavalca gestore di rete e driver di sistema | LDN |
| ldn.readthedocs.io | https://ldn.readthedocs.io | letta il 2026-10-05 (già letta il 2026-10-01, `archivio/knowledge/sources/notes/debito-tecnico-2026-10-01.md` sezione 8): libreria Python di kinnay che implementa LDN, il protocollo wireless locale della Switch, solo su Linux e con il gestore di rete fermato; il sito ha due pagine e senza `prod.keys` la libreria non scandisce né crea reti | LDN |
| arduino-poke-gen2 | https://github.com/stevenchaulk/arduino-poke-gen2 | letto: adatta a Gen 2 la macchina a stati di `pepijndevos/arduino-boy`, e porta un fatto architetturale utile, cioè che in Gen 2 non serve memorizzare nulla perché rimandando indietro i byte ricevuti si ottiene la copia della squadra. Provato dall'autore su Cristallo, con schema di cablaggio incluso | BRI |
| pepijndevos/arduino-boy | https://github.com/pepijndevos/arduino-boy | letto il 2026-10-05 (già in `docs/mappa-fonti/arduino-boy.md`): origine di quella macchina a stati, per Gen 1; memorizza un solo Pokemon in EEPROM e lo scambia con un Game Boy, con codice preso da gameboy-spoof | BRI |
| MrCheeze/pokestadium-ace | https://github.com/MrCheeze/pokestadium-ace | letto: l'exploit sta nel sistema di scambio di Stadium, richiede due controller con Transfer Pak e presuppone di avere già l'esecuzione di codice su Rosso, Blu o Giallo. Documenta gli indirizzi in memoria N64 dove i box vengono convertiti dal formato Gen 1 al formato Stadium, che è un terzo esempio documentato di conversione fra formati oltre al Time Capsule | BRI |
| Goppier/GEN3PokemonDistributions | https://github.com/Goppier/GEN3PokemonDistributions | letto: non è un ponte ma una raccolta di cartucce di distribuzione per eventi Gen 3, e dà la procedura utente del multiboot che al progetto mancava, cioè accendere la console ricevente tenendo premuti start e select finché il logo Nintendo scompare, con il lato master del cavo, quello viola e più piccolo, inserito nella console che invia | BRI |
| Gen 3 ACE Pokemon Builder, sorgente e corpus | https://mankeymite.github.io/Gen3ACEPokemonBuilder/ | letto per intero il 2026-09-01, e il modo va dichiarato perché ne qualifica la portata: il sito non è impacchettato ma è un albero di sessantotto moduli serviti come file separati, quindi il codice arriva con i nomi originali, e insieme al codice porta un corpus di duecentodieci esemplari conservati con seme di origine, valore di personalità, valori individuali e sesso dell'allenatore. Quel corpus è il banco di prova su cui il progetto ha verificato le formule di generazione, con l'esito registrato in `recreate-pokemon-distributions-events/STUDIO-03-verifica-del-metodo-sul-corpus.md`: valori individuali riprodotti su duecentonove vettori su duecentonove, valore di personalità su duecentotto, sesso dell'allenatore su cento su cento per la derivazione a scorrimento di sette. Sono stati trovati due difetti, di cui uno con conseguenza operativa: la tabella dei caratteri colloca gli accentati nella fascia dei sillabari giapponesi e delle cifre, dichiarando di derivare dalla documentazione di dominio contro il sorgente del gioco, e la sua stessa tabella assegna due caratteri al medesimo byte; e una voce del corpus porta un valore di personalità che il proprio seme non produce. Lo strumento che esegue il confronto è `tools/confronta-ace-builder.py` | ACE, EVT, BRI |
| Gen 3 ACE Pokemon Builder, funzione dichiarata | https://mankeymite.github.io/Gen3ACEPokemonBuilder/ | la funzione dichiarata dal suo autore nel video del 26 agosto 2026, registrata prima che il sorgente fosse letto: la funzione dichiarata dal suo autore nel video del 26 agosto 2026 è costruire il dato completo di un esemplare di terza generazione, comprese le vecchie distribuzioni di evento, con informazioni dell'allenatore, statistiche e lucentezza a scelta, restituendo un codice da digitare nei nomi delle scatole ed eseguire con il glitch. L'autore dichiara le opzioni di generazione legale attive per difetto e dichiara di non poter garantire l'accettazione da parte di Pokemon Home. È il punto di convergenza con il track delle distribuzioni, perché produce lo stesso esemplare per una via opposta: quella scrive il risultato, l'altra fa rifare al gioco ciò che faceva allora | ACE, EVT |
| Sleipnir17, quattro elenchi di codici per Smeraldo | https://pastebin.com/kYfBzVE3 | letti il 2026-10-05 tre dei quattro elenchi (`kYfBzVE3` 8466 righe e 61 codici, `dFLaf2TB` 8791 righe e 69 codici, `7S63EDyL` 2643 righe e 18 codici, HTTP 200 su pastebin raw); il quarto, che il canale dava solo in copia d'archivio, non è stato ritrovato in questa corsa. Sono codici per Smeraldo da scrivere nei nomi delle scatole con l'esecuzione di codice, che richiedono le scatole 12, 13, 14 e l'ultima riga della 11 vuote. Per la collezione contano la riapparizione di Groudon, Kyogre, Regirock, Regice, Registeel, Rayquaza, Mew, Latios o Latias del sud, Deoxys, Ho-Oh e Lugia, la ripetizione dei regali (starter di Johto e Hoenn, Beldum, uovo di Wynaut, Castform), le isole di evento tramite Mystery Gift, un codice che rinvia a un altro incollaggio per completare il Pokedex (`6aciivBN`, non letto) e uno per incontrare un Pokemon arbitrario (`yCqdn6jF`, non letto); il terzo elenco contiene soprattutto effetti collaterali di gioco. Il dato che questa comunità vive su servizi di incollaggio che scompaiono resta valido | ACE |
| Mettrich, codici per Smeraldo e scrittore in base 64 | https://gist.github.com/claydolwithexplosion/017f1784deebcd118b61d3ad917edb3c | letto il 2026-10-05 (gist di 2329 righe, HTTP 200, e `Tgin3hvf` di 1662 righe): il gist elenca le specie ACE stabili (inglese 0x410E, tedesco 0x4130, giapponese 0x079D e 0x6789) e metastabili (inglese 0x4167, italiano 0x415E, spagnolo 0x0599, giapponese 0x0615 e 0x0A62, nessuna ARM per il francese), quelle Thumb per ogni lingua e i codici per creare la specie stabile in Box 10 Slot 19, che sblocca anche il biglietto Eon. `Tgin3hvf` (aggiornato il 2026-06-03) dà codici Base64 per 67 voci tra Jirachi WISHMKR, Celebi Ageto e JAA, Ditto e i leggendari di Kanto, Johto e Hoenn con quelli di Colosseum, tutti dichiarati legali e trasferibili a HOME ma di fatto esemplari costruiti, e rinvia al generatore `mankeymite.github.io/Gen3ACEPokemonBuilder` | ACE, EVT |
| ACE Code Generator | https://e-sh4rk.github.io/CodeGenerator/ | non eseguito. Genera la sequenza da digitare per ottenere l'esecuzione di codice, a partire da ciò che si vuole ottenere; esiste in variante generale e in variante per Rosso Fuoco e Verde Foglia all'indirizzo `index_frlg.html`. È il primo strumento della catena e quello che rende la tecnica accessibile senza scrivere assembly a mano Stato al 2026-10-05, strumento o sito generico: Generatore web di sequenze ACE per Gen 3 (variante FRLG in index_frlg.html); strumento non eseguito dal progetto, citato nel debito tecnico del 2026-10-01. | ACE |
| Hex to Base64 per Gen 3 | https://mankeymite.github.io/HexToBase64/ | non eseguito. Converte dati esadecimali nella forma digitabile che lo scrittore in base 64 accetta; serve al passo in cui i byte composti vanno immessi nel gioco Stato al 2026-10-05, strumento o sito generico: Convertitore web da esadecimale a base 64 per lo scrittore ACE di Gen 3; strumento non eseguito, nessun testo da leggere. | ACE |
| Gen3ItemToBoxNames | https://mankeymite.github.io/Gen3ItemToBoxNames/ | non eseguito. Converte la richiesta di un oggetto su Smeraldo in nomi di scatola da digitare, ed è il caso semplice della medesima tecnica: utile per capirla prima di applicarla a un esemplare Stato al 2026-10-05, strumento o sito generico: Convertitore web da oggetto a nomi di scatola per Smeraldo, caso semplice della tecnica ACE; strumento non eseguito. | ACE |
| PokeGlitzer | https://github.com/E-Sh4rk/PokeGlitzer | letto il 2026-10-05: editor di salvataggi per Smeraldo, Rubino e Zaffiro, Rosso Fuoco e Verde Foglia in qualsiasi lingua (.NET 8), che modifica squadra, scatole e nomi delle scatole, si sincronizza in diretta con BizHawk 2.7 o successivo (solo Windows, script Lua per Smeraldo US e JP) e simula il Glitzer Popping; il README rinvia a PKHeX per l'editing normale e chiede il backup del salvataggio. Complementare a PKHeX, che resta il riferimento sulle regole di legittimità | ACE, SME |
| Gen 3 ACE Archive | https://mankeymite.github.io/gen3-ace-archive/ | letto il 2026-08-31. Raccoglie codici cercabili per gioco, lingua e piattaforma, guide video, generatori e documentazione di allestimento. Va registrata una assenza perché è significativa: non contiene alcuna dichiarazione sulla legittimità degli esemplari prodotti, sulla loro accettazione da parte dei verificatori né sui rischi per l'account, e tratta la tecnica come problema di implementazione e non di conseguenze | ACE |
| ACE3, guida scritta | https://e-sh4rk.github.io/ACE3/ | letta il 2026-08-31 e risultata un indice di rimandi e non un testo: contiene i collegamenti alle guide per Smeraldo e per Rosso Fuoco e Verde Foglia, al generatore di codice e a un editor, senza spiegare la tecnica né dire nulla sulla legittimità. Le guide vere sono le due pagine collegate, non ancora aperte | ACE |
| Guida ACE per FR/LG | https://pomeg-letterbombers.github.io/pokemon-ace-notes/frlg-non-jpn-pre-e4-route/ | letta il 2026-10-05 (HTTP 200): la posta con il punto di domanda trasforma uno slot vuoto del PC (Box 3 Slot 1) nella specie glitch 0x0200 (HOCK), che con 8 HP Up, un EV di Pv e uno di Attacco e un secondo messaggio con due parole scambiate diventa 0x0351, la specie ACE standard di FireRed e LeafGreen non giapponesi; messaggi dati per inglese, francese, italiano, tedesco e spagnolo. È il percorso dichiarato più accessibile prima dei capi dei Quattro | ACE |
| Guida ACE per R/S | https://claydolwithexplosion.github.io/doguu-codex/getting-ace-rs/index.html | letta il 2026-10-05 (HTTP 200): ACE nativo senza scambio in Rubino e Zaffiro, che funziona sul 60 per cento dei salvataggi, cioè quelli il cui TID termina per 0, 1, 2, 3, 8 o 9, e richiede una manipolazione dell'RNG con finestre di uno e due frame, almeno 10 oggetti posta, un Pokemon con Ladro o Covet, un Pikachu del Safari e il Celebi finale con la configurazione dei nomi delle scatole. L'autore non conosce una via senza manipolazione per tutti i TID | ACE |
| DiscordChatExporter | https://github.com/Tyrrrz/DiscordChatExporter | letto il 2026-08-31 nel README e nelle pagine su token e riga di comando. Esporta la cronologia di un canale in HTML, testo, JSON o CSV, scarica gli allegati con `--media`, e ha comandi per un canale, un server intero o tutto ciò che è accessibile. Accetta entrambi i tipi di token, e la distinzione è il punto: con un bot token vede i soli canali in cui il bot è stato invitato, quindi ha la medesima portata di `tools/fetch-discord.py` e non aggira il consenso di chi amministra; con un token utente vede tutto ciò che vede l'account, ed è la via che l'autore stesso sconsiglia in due punti del proprio repository, scrivendo nel README che automatizzare un account utente è contro le condizioni d'uso e può portare al ban, e che se possibile si usi un bot. Il progetto lo adotta, e con quale token è deciso da ADR-019 il 2026-08-31: l'utente ha scelto il token personale sui server dove il bot non può essere invitato, accettando esplicitamente il rischio dopo che gli era stato esposto tre volte, con la cadenza di poche esportazioni all'anno. La catena è già in parte costruita perché `tools/read-chat-export.py` era stato scritto per digerire il suo JSON. Complementare e non alternativo al lettore proprio: DCE per l'esportazione grossa e i media, il lettore proprio per gli aggiornamenti incrementali con cursore dove il bot è dentro. La procedura d'uso completa, dai file da scaricare ai comandi, sta in `docs/22-strumenti.md` | BRI, LDN, EVT |
| PKHeX | https://github.com/kwsch/PKHeX | riferimento di fatto sul formato di salvataggio di tutte le generazioni e sulle regole di legalità | TUTTI |
| PKHeX web | https://pkhex-web.github.io/ | la stessa cosa nel browser, comoda per un'ispezione rapida senza installare Stato al 2026-10-05, strumento o sito generico: Versione in browser di PKHeX per ispezioni rapide; strumento, non una fonte. Citata nell'handoff HANDOFF_frlg-ldn-trade.md. | SME, 3DS |
| PKSav | https://github.com/ncorgan/pksav | letta il 2026-10-05: libreria C pura senza dipendenze, licenza MIT, solo salvataggi americani, con Gen 1, Gen 2 e GBA complete e Gen 4-7 in corso al README del 2018-03-25; base di pokerom-trader, archiviata in sola lettura dal 2023, quindi da leggere e non da cui dipendere | BRI, SME |
| HexManiacAdvance | https://github.com/haven1433/HexManiacAdvance | editor esadecimale con le mappe dei dati delle ROM GBA Stato al 2026-10-05, strumento o sito generico: Editor esadecimale per ROM GBA (Ruby, Sapphire, FireRed, LeafGreen, Emerald in inglese) con editor di mappe, pokedex e codice; README letto ora. Strumento catalogato, mai lanciato. | BRI, SME |
| rgen3 | https://github.com/crumblingstatue/rgen3 | libreria e utilità Rust per i salvataggi Gen 3, inclusa la codifica delle stringhe Stato al 2026-10-05, letta ora: README letto via API GitHub: suite Rust per Gen 3 con rgen3-save (libreria dei salvataggi) e rgen3-string (codifica delle stringhe proprietarie). Utile come terzo riscontro per la codifica dei testi. | BRI, SME |
| ads04r/Gen3Save | https://github.com/ads04r/Gen3Save | parser Python di un salvataggio Gen 3 Stato al 2026-10-05, letta ora: README letto via API GitHub: libreria Python che analizza un salvataggio Gen 3 da riga di comando o da codice; rinvia a una guida per copiare i salvataggi dalle cartucce GBA. Riscontro per la struttura del salvataggio. | BRI, SME |
| aarant/gen3tools | https://github.com/aarant/gen3tools | strutture dati Python ed editor grafico per Gen 3 Stato al 2026-10-05, letta ora: README letto via API GitHub: strumenti per TAS e analisi dati Gen 3, con editor grafico, libreria RNG in seed.py, strutture Python dei Pokemon e codici ACE per Smeraldo giapponese e inglese (us.md). | BRI, SME |
| RNGReporter | https://github.com/Admiral-Fish/RNGReporter | analisi del generatore pseudocasuale Stato al 2026-10-05, letta ora: README letto via API GitHub: l'autore dichiara che non lo mantiene più (ultimo push 2018-09) e rinvia a PokeFinder; offre conversioni PID-IV, seed 16 bit e frame IV per Gen 3. | BRI |
| Gen3-WCTool | https://github.com/projectpokemon/Gen3-WCTool | strumenti per le Wonder Card e gli eventi Gen 3 Stato al 2026-10-05, letta ora: Repository projectpokemon/Gen3-WCTool: il README non esiste (404); descrizione API 'Suloku's Gen 3 Wondercard Editor (Updated)', C#, solo la soluzione WC3Tool, ultimo push 2019-03-22. | BRI |
| gba-link-connection | https://github.com/afska/gba-link-connection | letto ed è molto più di quanto il nome suggerisca: libreria C++ con moduli separati per la modalità multiplayer a 16 bit, l'invio di software multiboot ad altre console, l'adattatore wireless, il protocollo Joybus verso Wii e GameCube, le carte e-Reader, il Mobile Adapter GB, e soprattutto `LinkSPI.hpp`, che collega la GBA a un PC o a un Raspberry Pi con il cavo del Game Boy Color fino a 2 Mbit al secondo | BRI |
| progetto REON | https://github.com/REONTeam | letto: ricostruisce l'infrastruttura di rete del Mobile Adapter GB, con libreria del protocollo, server, emulatore per BGB, adattatore su Arduino e una utilità per lo scambio nel Trade Corner | BRI |
| REONTeam/libmobile | https://github.com/REONTeam/libmobile | letto: implementazione in C del protocollo dell'adattatore, dichiarata la più completa esistente, basata sulla ricerca pubblicata su Dan Docs | BRI |
| REONTeam/trade-corner | https://github.com/REONTeam/trade-corner | letto: script in C# che esegue scambi in Pokemon Cristallo attraverso il Trade Corner del PokeCom Center, da eseguire come lavoro pianificato non più di una volta l'ora perché il gioco stesso non permette controlli più frequenti. Basato su una scoperta pubblicata sui forum di Glitch City. È un canale di scambio alternativo al cavo per la generazione 2 | BRI |
| Dan Docs | https://shonumi.github.io/dandocs.html | raccolta di documenti tecnici sui protocolli delle periferiche di Game Boy e Game Boy Advance, compresi il Mobile Adapter GB e l'adattatore a quattro giocatori DMG-07; è la fonte su cui `libmobile` dichiara di basarsi Stato al 2026-10-05, letta ora: Pagina unica Dan Docs letta ora: indice di hardware e accessori DMG, GBC e GBA, con sezioni sul Mobile Adapter GB (65 occorrenze), sul DMG-07 (40) e sul cavo Link. Fonte da cui dichiara di partire libmobile. | BRI |
| gba-link-cable-rom-sender | https://github.com/FIX94/gba-link-cable-rom-sender | letto: homebrew per GameCube e Wii, vuole una cartella `gba` sulla scheda con i file multiboot da 256 KB o meno, e li trasferisce alla console collegata alla porta 2 | BRI |
| usb-gba-multiboot | https://github.com/tangrs/usb-gba-multiboot | letto: firmware per Teensy più software su PC per caricare fino a 256 KB via USB, e spiega la scelta della modalità seriale normale perché è a 32 bit, riceve mentre invia ed è la più semplice da implementare, al prezzo di poter avviare una sola console per volta | BRI |
| BGB | https://bgb.bircd.org/ | emulatore Game Boy con cavo Link esposto su TCP e protocollo documentato, cioè il banco di collaudo del lato Game Boy Stato al 2026-10-05, strumento o sito generico: Emulatore Game Boy con cavo Link su TCP; banco di collaudo del lato Game Boy citato in docs/21-collaudo.md. Non lanciato. | BRI |
| mGBA | https://mgba.io/ | emulatore con supporto multiplayer locale, seconda via per il collaudo del lato Game Boy Stato al 2026-10-05, strumento o sito generico: Emulatore GBA e Game Boy con multiplayer locale, seconda via di collaudo; sito di uno strumento, non lanciato. | BRI |
| FlashGBX | https://github.com/lesserkuma/FlashGBX | lettura e scrittura di cartucce e salvataggi con il lettore GBxCart RW | SME, BRI |
| Checkpoint | https://github.com/BernardoGiordano/Checkpoint | gestore di backup dei salvataggi per 3DS e Switch, quello installato su questa console Stato al 2026-10-05, strumento o sito generico: Gestore di backup dei salvataggi per 3DS e Switch, installato sulla console del proprietario; usato nel track 3DS (STACK.md, sub-3ds-modding.md). | 3DS |
| MSET9 | https://github.com/hacks-guide/MSET9/releases/latest | exploit di ingresso usato per l'installazione del custom firmware Stato al 2026-10-05, strumento o sito generico: Pagina delle release di MSET9, exploit di ingresso usato per installare il custom firmware; vedi HANDOFF_progetto_3DS.md e step02_cfw_mset9.md. | 3DS |
| Luma3DS | https://wiki.hacks.guide/wiki/3DS:Luma3DS | firmware personalizzato installato sulla console Stato al 2026-10-05, strumento o sito generico: Pagina wiki di Luma3DS, firmware personalizzato installato sulla console; usato nel track 3DS (STACK.md, step02_cfw_mset9.md). | 3DS |
| SEEDconv | https://github.com/d0k3/SEEDconv/releases | conversione dei seed; produce materiale console-unico da trattare come segreto Stato al 2026-10-05, strumento o sito generico: Release di SEEDconv, strumento che produce materiale console-unico (segreto); usato nel track 3DS (step03_dump_cartucce.md). | 3DS |
| Azahar | https://azahar-emu.org/ | emulatore 3DS, per la verifica dei dump fuori dalla console Stato al 2026-10-05, strumento o sito generico: Sito dell'emulatore 3DS Azahar, per verificare i dump fuori dalla console. | 3DS |
| kinnay/LDN | https://github.com/kinnay/LDN | documentazione del protocollo di rete locale della Switch Stato al 2026-10-05, letta ora: README letto ora: pacchetto Python (pip install ldn) per scansionare, unirsi e ospitare reti LDN della Switch; richiede Linux e Python 3.12. Il protocollo è già letto in docs/mappa-fonti/kinnay-ldn.md. | LDN |
| frlg-ldn-trade | https://github.com/unlimitedcoder2/frlg-ldn-trade | letto il 2026-08-26: proof of concept dello scambio fra PC e Rosso Fuoco o Verde Foglia su Switch e Switch 2, AGPLv3. Richiede Linux, Python 3.12 o successivo, le chiavi della console, almeno due `.pk3` e il gioco portato fino allo sbloccio della sala degli scambi, stimato in venti o quaranta minuti. La tabella di compatibilità dichiara affidabili ALFA AWUS036ACHM su `mt76x0u` e Realtek RTL8821CE su `rtw88_8821ce`, inaffidabile AMD RZ616 su `mt7921e`, e problematiche Intel AX200 su `iwlwifi` e Atheros AR9271 su `ath9k_htc`, entrambe incapaci di ottenere un indirizzo. Nella procedura la console fa da capo sessione, si approva la richiesta di ingresso di EMU, e il secondo membro simulato è quello che viene consegnato | LDN |
| tornadus/frlg-ldn-trade | https://github.com/tornadus/frlg-ldn-trade | scambio fra Rosso Fuoco e Verde Foglia su Switch e un PC via LDN Stato al 2026-10-05, già letta: Stesso repository di docs/mappa-fonti/frlg-ldn-trade.md (letto: si), oggi sotto l'utente tornadus; README riletto: proof of concept Linux che scambia con FRLG su Switch via LDN e richiede prod.keys. | LDN |
| ldn_mitm | https://github.com/spacemeowx2/ldn_mitm | letto: sostituisce il servizio di rete locale del sistema ed emula la scansione delle console vicine usando UDP sulla rete locale, quindi si usa insieme a `switch-lan-play` | LDN |
| switch-lan-play | https://github.com/spacemeowx2/switch-lan-play | letto il 2026-10-05 (già in `docs/mappa-fonti/switch-lan-play.md`, letto il 2026-08-25): la controparte di `ldn_mitm` sul lato rete; un client su PC fa da ponte ARP e IPv4 fra la Switch e un server UDP, con proxy SOCKS5 opzionale, e PC e Switch devono stare sullo stesso router | LDN |
| ryu_ldn_nx | https://github.com/Ethiquema/ryu_ldn_nx | letto: sysmodule per Switch che porta il multiplayer sui server LDN di Ryujinx senza configurazione di rete, licenza GPL v2. L'autore dichiara che il progetto è in sviluppo e non pronto al rilascio | LDN |
| PKHeX, tabelle delle statistiche di base per titolo | https://github.com/kwsch/PKHeX | lette il 2026-09-02 in `PKHeX.Core/Resources/byte/personal`, con `PKHeX.Core/PersonalInfo/Info/` per il formato dei record, `PKHeX.Core/Legality/Tables/FormInfo.cs` per le forme di sola battaglia e quelle totemiche, `PKHeX.Core/Game/Enums/Species.cs` per i numeri, e `PKHeX.Core/Legality/Verifiers/TransferVerifier.cs` per la regola dei trasferimenti. Sono la fonte che ha risposto alla domanda su che cosa la chiusura della banca vincoli, e la risposta è zero specie e zero voci-forma: l'unione dei titoli a via diretta copre tutte e milleventicinque le specie, e le dodici voci che soltanto la via indiretta dichiara sono dieci forme totemiche e due di sola battaglia. La regola dei trasferimenti è il pezzo decisivo e non era nella ricerca consegnata: una forma totemica deve arrivare all'ottava generazione già riportata alla forma base, e quattro specie non si trasferiscono affatto, quindi quelle voci non sono in attesa di scadenza ma irraggiungibili per costruzione. Un limite va dichiarato: il contrassegno di presenza dice che una voce esiste nei dati, non che sia ottenibile né che la via che parte da quel titolo funzioni | PKD |
| Pokemon Showdown, base dati delle specie | https://play.pokemonshowdown.com/data/pokedex.json | letta il 2026-09-02 come controllo incrociato, ed è la terza ricostruzione indipendente che concorda sul numero delle specie: milleventicinque voci base con numero da uno a milleventicinque, nessuno mancante. Sulle forme non è confrontabile con le tabelle del verificatore, e la ragione va conosciuta perché altrimenti la discrepanza sembra un errore: questa base dati serve il gioco competitivo, quindi enumera le forme che contano in una battaglia e omette quelle puramente estetiche, mentre le tabelle del verificatore enumerano tutto ciò che esiste nei dati. Le sue trecentocinquantacinque forme non base, di cui centoquarantatre senza marca di non standard, non sono dunque un conteggio alternativo delle millecinquecentotrentacinque voci-forma ma il conteggio di un'altra cosa. Porta inoltre centotrentasette voci inventate dalla comunità competitiva, con numero non positivo, che vanno filtrate | PKD |
| Project Pokemon, collezione di riferimento di theSLAYER | https://projectpokemon.org/home/files/file/4968-home-compatible-living-dex-regular-and-shiny/ | letta il 2026-10-05 (HTTP 200, versione 3.1.3-0 del 25 maggio, aggiornata il 14 agosto, 53000 scaricamenti): file `pcdata.bin` con tutte le specie nelle scatole per Let's Go, Sword e Shield, BDSP, Legends Arceus, Scarlet e Violet e Legends Z-A, in versione regolare e cromatica, compatibili con HOME finché non si cambiano le statistiche; la versione regolare completa il Pokedex di origine per i regali Meltan, Keldeo, Manaphy, Enamorus, Meloetta e Volcanion cromatici (quest'ultimo richiede anche il Pokedex Mega Evoluzione, da completare con PKHeX). Regole dell'autore: non cambiare i valori immutabili, non toccare il tracciatore HOME, non usarli in Champions. Lacune dichiarate: Spinda manca perché in BDSP non si deposita in HOME per un difetto dell'implementazione, e i regali e reclutati di Champions non escono dal gioco; con tutti i set più uno Spinda ottenuto altrove si ottiene Magearna. FireRed e LeafGreen della Virtual Console sono pianificati e non inclusi. Il disclaimer del sito esclude responsabilità per ban e la legittimità è affermazione dell'autore, non verificata dal progetto | PKD |
| PKHeX-Plugins, generazione automatica di esemplari legali | https://github.com/architdate/PKHeX-Plugins | letto il 2026-10-05 nel README: è il plugin AutoLegality Mod di PKHeX, costruito su `PKHeX.Core` con .NET 8 e caricato dalla cartella `plugins` accanto all'eseguibile, con LiveHeX che scrive gli esemplari direttamente nella memoria di una Switch modificata attraverso sys-botbase o USB-Botbase, e con la galleria degli eventi di Project Pokémon come base. Il progetto usa lo stesso motore in `tools/pkhex-incontri-switch` e `tools/pkhex-eventi-switch`, quindi il plugin non aggiunge esemplari ma una via di consegna, LiveHeX, che vale solo per la Switch modificata tenuta fuori linea. Il suo scopo dichiarato è produrre un esemplare legale a partire da una descrizione competitiva, cercando fra gli incontri conosciuti uno che la soddisfi. Il rapporto con il lavoro di questo progetto va detto perché non è di sostituzione: quello strumento risolve il problema di ottenere un esemplare qualunque che sia legittimo, mentre il generatore di questo progetto risolve il problema di riprodurre un esemplare determinato, cioè quello che una distribuzione consegnò, con il suo seme e i suoi campi. Il primo problema ammette molte soluzioni e il secondo una sola. Resta interessante come controllo incrociato e come strumento per la parte del Pokedex che non ha vincoli di identità | PKD, EVT |
| Reddit, dex vivente completo con forme alternative | https://www.reddit.com/r/PokemonBDSP/comments/1hm21he/ | letta dagli screenshot dell'utente il 2026-09-02, ed è una testimonianza e non un dato. Vale come prova di esistenza dell'obiettivo, cioè che una collezione vivente completa con forme alternative sia stata effettivamente portata a termine, e la sua data di inizio è luglio 2018. Non vale come dato sulla necessità della via indiretta, e la ragione va scritta perché l'elenco dei giochi impiegati induce in errore: quell'elenco comprende titoli anteriori all'ottava generazione perché nel 2018 quella era la via naturale, non perché fosse necessaria. Il conto sulle tabelle dei dati è più forte di questa testimonianza e la contraddice sul punto | PKD |
| Reddit, come trattare le forme regionali in un dex vivente | https://www.reddit.com/r/pokemon/comments/1kd2k17/ | letta il 2026-10-05 con Arctic Shift (post e dieci commenti, HTTP 200; reddit.com risponde 403): il titolo reale è «Living dex enjoyers, what to do with regional forms?» e le risposte sono preferenze di ordinamento, in maggioranza forme in scatole proprie perché inserirle dopo l'originale obbliga a spostare tutto a ogni nuova ondata di forme regionali. Un commento ricorda che HOME controlla l'origine, con achievement per gioco e per espansione (trio Reshiram, Zekrom e Kyurem da Black 2 e White 2, Diancie da X e Y nascosto) e suggerisce un living dex per gioco oltre a quello generale | PKD |
| Pokemon Millennium e Pokedex ufficiale, esplorazione delle specie | https://pokemonmillennium.net/pokedex/dex | letti il 2026-10-05 (HTTP 200): sito italiano che elenca 1025 Pokemon, 24 serie e 18 tipi, con filtri per generazione e tipo e sezioni per mosse, abilità, strumenti, cromatici, natura e classifica VGC di Champions; conferma il conteggio di 1025 specie ma è consultazione, senza forme alternative né origine | PKD |
| Bulbapedia, distribuzioni di evento giapponesi di Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_Japanese_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-09-02 ed è la fonte della provenienza storica di quattordici gruppi di evento su trentasette. Documenta ciò che nessuna fonte di primo livello registra, cioè date, luoghi e modo di consegna: sono i tre fatti che spiegano la rarità di un esemplare, e nessun disassemblato sa in quali negozi un dono venne distribuito. Concorda con la tabella del verificatore su tutti gli identificativi di allenatore che è stato possibile confrontare, il che è una convalida incrociata fra due fonti indipendenti. Su una voce diverge, cioè il Jirachi della stella dei desideri, e la divergenza è registrata nella voce corrispondente di `recreate-pokemon-distributions-events/provenienze-eventi.json` con l'argomento per cui vale la tabella: gli identificativi di questo catalogo codificano la data, e il valore della tabella si legge come una data coerente con la manifestazione mentre l'altro no. Diverge anche sul nome dell'allenatore delle uova del PokéPark, e quella questione resta aperta | EVT |
| Bulbapedia, distribuzioni di evento inglesi di Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_English_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-09-02, fonte della provenienza di nove gruppi. Fra i fatti che porta e che il progetto non aveva, il più utile alla pianificazione è la durata delle finestre di distribuzione, che va dalle tre ore di un solo giorno per il Mew del mistero ai tre anni della correzione dell'orologio delle bacche: la rarità di un esemplare autentico è una funzione di quella durata, e conoscerla dice quali esemplari valga la pena cercare invece di ricreare. Tutti gli identificativi che dichiara concordano con la tabella del verificatore. Su un punto va usata con cautela e la cautela è registrata: associa il nome di allenatore del Jirachi occidentale a una manifestazione messicana, mentre la conoscenza comune lo associa al disco allegato al titolo per la console domestica, e finché una pagina dedicata non è letta la voce resta dichiarata incerta | EVT |
| Bulbapedia, distribuzioni di evento italiane di Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_Italian_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-09-02, ed è la fonte che riguarda più direttamente questo progetto, perché documenta la distribuzione che l'utente possiede su cartuccia: la campagna del decennale in edizione italiana, tenuta dal 23 al 25 giugno 2006 al parco di Mirabilandia. Porta anche un dato che nessuna fonte di primo livello contiene e che ha cambiato ciò che il generatore scrive: il Pikachu di quella distribuzione teneva una Sfera Luminosa. La tabella del verificatore non lo dichiara, e non lo pretende, perché un oggetto tenuto si può togliere o scambiare e non è un vincolo di legittimità; resta un tratto dell'esemplare originale, quindi la distinzione fra un esemplare accettato e uno fedele passa per fatti di questo genere | EVT |
| Bulbapedia, distribuzioni di evento giapponesi di Gen 3, lettura per sezioni | https://bulbapedia.bulbagarden.net/w/api.php?action=parse&page=List_of_Japanese_event_Pok%C3%A9mon_distributions_in_Generation_III&prop=wikitext&format=json | letta il 2026-09-23 una sezione alla volta con l'interfaccia di lettura del sito, perché la pagina intera supera ciò che una lettura sola restituisce e si ferma all'indice; `curl` riceve 403. Ha chiuso le date, i luoghi e il modo di sette gruppi: il Jirachi del film, dal 26 aprile al 31 luglio 2003 con i primi 200.000 biglietti in prevendita e le estrazioni del Pokémon Festa 2003; il Jirachi della festa delle stelle 2004, dal 1 luglio al 15 agosto 2004 con 25.500 vincitori; il Pikachu di All Nippon Airways all'aeroporto di Haneda dal 5 al 25 dicembre 2004; gli Zigzagoon giapponesi della correzione delle bacche, dal 29 dicembre 2003 al 31 marzo 2004; le uova del quinto anniversario dei Pokémon Center, dal 25 aprile al 18 maggio 2003; le uova Egg Pokémon Present, dal 21 marzo al 4 aprile 2004; e le due vie delle uova del PokéPark, DS Download Play e Dono Segreto, che scioglie la divergenza registrata il 2026-09-02 sul nome dell'allenatore | EVT |
| Bulbapedia, distribuzioni di evento inglesi di Gen 3, lettura per sezioni | https://bulbapedia.bulbagarden.net/w/api.php?action=parse&page=List_of_English_event_Pok%C3%A9mon_distributions_in_Generation_III&prop=wikitext&format=json | letta il 2026-09-23 per sezioni: la sezione Club Nintendo Jirachi Giveaway attribuisce `WISHMKR` 20043 all'Electronic Game Show 2004 di Città del Messico, dal 22 al 24 ottobre, con il disco bonus di Pokémon Colosseum e 156 esemplari consegnati, e chiude la divergenza che il catalogo teneva aperta | EVT |
| Bulbapedia, distribuzioni di evento tedesche di Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_German_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-09-23: la campagna del decennale `10JAHRE`, dal 24 settembre al 5 novembre 2006 nei McDonald's delle tappe del Pokémon Day, tre esemplari a testa | EVT |
| Bulbapedia, distribuzioni di evento spagnole di Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_Spanish_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-09-23: la campagna del decennale `10ANIV`, dal 27 giugno al 27 agosto 2006 sulle spiagge spagnole, un esemplare a testa | EVT |
| Bulbapedia, distribuzioni del Pokémon Center di New York in Gen 3 | https://bulbapedia.bulbagarden.net/wiki/List_of_PCNY_event_Pok%C3%A9mon_distributions_in_Generation_III | letta il 2026-09-23: le sei uova del desiderio, dal 16 dicembre 2004 al 2 gennaio 2005, carta meraviglia con il Dono Segreto di Rosso Fuoco e Verde Foglia, allenatore di chi schiude | EVT |
| Bulbapedia, Pokémon Box Rubino e Zaffiro | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Box_Ruby_%26_Sapphire | letta il 2026-09-23: le quattro uova del programma, Swablu all'inizio, Zigzagoon a 100 Pokémon depositati, Skitty a 500, Pichu a 1499, e le date di uscita, 30 maggio 2003, 14 maggio 2004 e 11 luglio 2004. Il blocco «Pokémon Box -- Recipient» della tabella di PKHeX le nomina senza provenienza | EVT, SME |
| Bulbapedia, Pokémon Journey Across America | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Journey_Across_America | letta il 2026-09-23: il tour del decennale negli Stati Uniti, ventidue città dal 25 febbraio al 22 luglio 2006, e la finale Party of the Decade dell'8 agosto 2006 a Bryant Park, cioè le due campagne `10 ANIV` con identificativo 10 e 6808 | EVT |
| Bulbapedia, Pokémon Channel | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Channel | letta il 2026-09-23: il Jirachi `CHANNEL` delle sole edizioni europea e australiana, con le condizioni di invio al Game Boy Advance | EVT |
| PKHeX, algoritmo di generazione degli eventi Gen 3 | https://github.com/kwsch/PKHeX | letta il 2026-09-01 in `PKHeX.Core/Legality/Encounters/Templates/Gen3/Gifts/EncounterGift3.cs`, `PKHeX.Core/Legality/RNG/ClassicEra/Gen3/CommonEvent3.cs`, `PCJPFifthAnniversary.cs`, `WeightedTable3.cs`, `MystryMew.cs` e `CommonEvent3Checker.cs`. È la lettura che ha chiuso i metodi di generazione e ha corretto il modello di questo progetto in un punto sostanziale: la lucentezza non è un vincolo da soddisfare cercando un seme fortunato ma un ramo dell'algoritmo, e i rami della composizione del valore di personalità sono quattro. Due di essi consumano un numero di estrazioni diverso, quindi spostano anche la provenienza dei valori individuali. Il ramo a lucentezza negata porta una mutazione additiva, cioè somma otto e azzera i tre bit bassi quando il valore ordinario sarebbe cromatico, e quella mutazione spiega il solo vettore del corpus che il progetto non riusciva a riprodurre. La tabella dei doni del quinto anniversario si è rivelata una funzione aritmetica e non un elenco: otto voci di peso uguale, con specie, mosse e lucentezza ricavate dividendo il peso estratto. Il solo dato non derivabile è l'elenco degli ottantasei semi dell'evento del topo, che è un fatto storico | EVT, BRI |
| PKHeX, tabella dei caratteri giapponese di Gen 3 | https://github.com/kwsch/PKHeX | letta il 2026-09-01 in `PKHeX.Core/PKM/Strings/StringConverter3.cs`, dove le due tabelle della terza generazione stanno una accanto all'altra. Documenta il fatto che rende necessaria una seconda tabella e che non è evidente: in questa generazione un byte non ha un carattere ma due, e quale dei due si veda dipende dalla lingua del gioco. Il caso più netto è il byte 0x52, che rende due sillabe katakana diverse nelle due lingue, e il più insidioso è che scrivere un nome giapponese con la tabella internazionale non produce un errore ma un nome plausibile e sbagliato. È la fonte da cui il progetto ha estratto `data/charmap-gen3-jp.json`, con provenienza dichiarata di rango diverso dalle altre tabelle secondo ADR-025: non un disassemblato, che per questa generazione il progetto possiede nella sola versione internazionale, ma il codice contro cui gli esemplari verranno misurati | EVT, BRI |
| PKHeX, tabella eventi Gen 3 e vocabolario dei metodi | https://github.com/kwsch/PKHeX | letta il 2026-08-29 in `PKHeX.Core/Legality/Encounters/Data/Gen3/EncountersWC3.cs` e `PKHeX.Core/Legality/RNG/PIDType.cs`, ed è la fonte che ha spostato il track degli eventi dalla congettura al dato. La tabella porta 177 voci, ciascuna con il proprio metodo di generazione dichiarato, e vive nel codice perché, come dice il suo commento, i dati di quella generazione non sono mai stati conservati in forma binaria uniforme. La sigla BACD nomina l'ordine invertito con cui le quattro estrazioni compongono valore di personalità e valori individuali, e quell'inversione è la firma di un esemplare da evento: 114 voci usano `BACD_R_A`, cioè seme di origine ristretto a 16 bit più codice anti-lucentezza additivo. Conferma per via indipendente quattro affermazioni dei video, cioè il seme a 16 bit, il codice anti-lucentezza, i 214 semi della correzione delle bacche, che documenta come somma delle cifre di ore, minuti e secondi in decimale binario letta dall'orologio, e la selezione a pesi che costa due estrazioni; conferma anche che la distribuzione da console domestica usa un generatore diverso, `XDRNG` invece di `LCRNG`. Chiude un punto che i video dichiaravano aperto: la derivazione del sesso dell'allenatore dei tre leggendari del film è uno scorrimento di 15 bit dopo l'oggetto tenuto, con due avanzamenti, e non la divisione per 0xCC0 congetturata. Porta infine il fatto più notevole, cioè che il gioco riceve un'interruzione di sincronismo verticale fra la generazione della personalità e quella dei valori individuali, e che rimuoverla con una modifica alla ROM produce la correlazione ordinaria: il metodo dipende da un'interruzione hardware e non soltanto dal codice | EVT, BRI, SME |
| gen-iii-event-patcher | https://github.com/superguideguy/gen-iii-event-patcher | letto il 2026-08-29: strumento Java che trasforma la ROM di un gioco Gen 3 in ROM di distribuzione e applica uno script di evento a un salvataggio, con un compilatore elementare per gli script e un costruttore di checksum. Documenta il secondo canale di distribuzione, che il primo studio del track confondeva con il multiboot: il Dono Segreto non attiva una bandiera ma scarica nel salvataggio uno script di un kilobyte eseguito più tardi, capace di qualunque istruzione valida compresa quella che porta all'esecuzione di codice arbitrario. È il medesimo meccanismo che il dev log dello strumento di trasferimento descrive dall'altro capo, scoperto in modo indipendente da due progetti con scopi opposti. Dichiara che Rubino e Zaffiro hanno il precedente Evento Mistero, cosa diversa, e che la carta meraviglia passa dall'adattatore senza fili e non dal cavo | EVT, BRI |
| Project Wonder, distribuzioni per differenze | https://github.com/Goppier/Gen3DistributionRoms | letto il 2026-08-29: dieci differenze da applicare a una ROM di distribuzione preservata, che producono distribuzioni degli oggetti di evento, cioè i biglietti, la mappa marina e la grotta alterna, più due eventi costruiti dalla comunità e tre distribuzioni di uova, con supporto dichiarato a sei lingue fra cui l'italiano. È la via più pronta all'uso per gli oggetti di evento, che sbloccano gli unici incontri legittimi di alcune specie. Il fabbisogno dichiarato è di due Game Boy Advance, due adattatori senza fili e una scheda riprogrammabile | EVT |
| Project Pokemon, Events Gallery | https://github.com/projectpokemon/EventsGallery | letto il 2026-10-05 (README e albero via API GitHub, 16397 file): archivio collettivo della conservazione delle informazioni sugli eventi, per tutte le generazioni. File in `Released` per generazione: Gen 1 432, Gen 2 79, Gen 3 3739, Gen 4 777, Gen 5 1476, Gen 6 884, Gen 7 3253, Gen 8 1626, Gen 9 2346; in `Unreleased`: 41, 252, 221, 1156, 26, 23, 50, 5, 2 (conteggi di file, non di eventi). Per Gen 8 e 9 gli eventi assenti dal salvataggio si esportano dai dati BCAT con JKSV; per Gen 4 mancano alcune carte meraviglia, sostituite da PGT convertiti con dati segnaposto, e i singoli Pokemon Gen 4 o successive non si accettano come contributi. Contribuire si può con issue, pull request o post sul forum. È la controparte documentale del catalogo che questo repository genera | EVT |
| awesome-gbadev | https://github.com/gbadev-org/awesome-gbadev | elenco curato di risorse per lo sviluppo GBA Stato al 2026-10-05, strumento o sito generico: Elenco curato di risorse per lo sviluppo GBA: indice di link, nessun testo da leggere come fonte. | BRI |
| awesome-gbdev | https://github.com/gbdev/awesome-gbdev | l'equivalente per il Game Boy, punto di ingresso a strumenti e documentazione Stato al 2026-10-05, strumento o sito generico: Elenco curato di risorse per lo sviluppo Game Boy: indice di link, nessun testo da leggere come fonte. | BRI |
| PokePC, dati statici | https://github.com/pokepc/dataset | dati in JSON su specie, giochi, Pokedex, preimpostazioni delle scatole e metadati del servizio. Dichiara di derivare da Pokemon Showdown, PokeAPI, Project Pokemon, Serebii e Bulbapedia, quindi è un aggregato e non una fonte primaria: va usato per confrontare la nostra enumerazione, mai per fondarla Stato al 2026-10-05, già letta: Letto: pokedex-home-completo/CONFRONTO-LIVINGDEX-POKEPC.md e docs/mappa-fonti/pokepc-dati.md; aggregato usato per confrontare l'enumerazione, mai per fondarla.; RILETTO il 2026-11-04 dopo l'avviso di `tools/controlla-fonti-vive.py`, clone portato al commit `3933759` del 2026-10-13: passaggio al modello di dati v8, che toglie i nomi localizzati delle forme, porta 13 disposizioni invece di 7 e i luoghi d'incontro; `CONFRONTO-LIVINGDEX-POKEPC.md` e `STUDIO-SWITCH.md` rigenerati (11 voci senza incontro permanente su Switch invece di 31), `LISTA-COMPLETA.md` invariato perché `tools/lista-completa.py` legge i nomi italiani dalla versione 7 | PKD |
| PokePC, tracciatore classico | https://github.com/pokepc/classic.pokepc.net | applicazione web di tracciamento del Pokedex e organizzazione delle scatole di un living dex; rimanda per i dati a supereffective, quindi la catena delle versioni va risolta prima di fidarsi di una delle due Stato al 2026-10-05, già letta: Nota docs/mappa-fonti/pokepc-dati.md (letto: si), con i dati del tracciatore confrontati in CONFRONTO-LIVINGDEX-POKEPC.md. | PKD |
| SuperEffective, cliente dei dati | https://github.com/itsjavi/supereffective/tree/main/src/lib/data-client | la sorgente dei dati che PokePC dichiara di usare, ed è il punto in cui verificare quale delle due sia la versione aggiornata Stato al 2026-10-05, letta ora: Pagina GitHub letta ora: sotto src/lib/data-client di pokepc/classic.pokepc.net stanno box-presets, game-sets, games, metadata, pokemon e migrations.ts. L'indirizzo itsjavi/supereffective rinvia ora al repository pokepc. | PKD |
| Monarium | https://github.com/kristopheles/monarium | applicazione di gestione di un living dex, indicata dalla community come la più completa; da valutare come strumento da ospitare in proprio dopo il confronto con la conoscenza costruita da questo progetto, non prima | PKD |
| PokePC, living dex in linea | https://pokepc.net/livingdex | l'istanza pubblica del tracciatore, utile per vedere che cosa uno strumento maturo consideri una voce da possedere Stato al 2026-10-05, strumento o sito generico: Applicazione interattiva senza testo statico; già tentata il 2026-10-01 (residuo-corpus.csv, «saltato»). Strumento da usare, non fonte da leggere. | PKD |
| PokePC, radice dell'organizzazione | https://github.com/pokepc | il contenitore da cui pendono il dataset e il tracciatore; si registra la radice e non i soli repository perché è il punto da cui accorgersi di un repository nuovo Stato al 2026-10-05, strumento o sito generico: Radice dell'organizzazione pokepc su GitHub; il contenuto utile (dataset e classic.pokepc.net) è già letto in docs/mappa-fonti/pokepc-dati.md. | PKD |
| Project Pokemon, radice dell'organizzazione | https://github.com/projectpokemon | il contenitore dei repository di conservazione già registrati singolarmente, fra cui la galleria degli eventi e gli strumenti per le Wonder Card di terza generazione Stato al 2026-10-05, strumento o sito generico: Radice dell'organizzazione projectpokemon su GitHub; i repository utili sono registrati e letti singolarmente (EventsGallery, Gen3-WCTool ora). | EVT, PKD |
| PokeOS, generatore di Spinda | https://www.pokeos.com/it/tools/spinda-generator | strumento in linea che visualizza la configurazione delle macchie a partire dal valore di personalità; serve come controprova visiva del nostro generatore quando lo scriveremo, non come sua sorgente Stato al 2026-10-05, strumento o sito generico: Generatore in linea di Spinda dal valore di personalità; strumento di controprova, nessun testo da leggere. | PKD |
| PokePC Classic, dati del tracciatore di catalogo vivente | https://github.com/pokepc/classic.pokepc.net | l'anagrafica di 1599 voci con i contrassegni che dicono che cosa ciascuna sia, e sette disposizioni in scatole per il deposito, sotto licenza MIT: è la terza enumerazione indipendente del catalogo vivente e l'unica leggibile dal dato invece che dall'interfaccia. Il confronto con la nostra sta in `pokedex-home-completo/CONFRONTO-LIVINGDEX-POKEPC.md` Stato al 2026-10-05, già letta: Nota docs/mappa-fonti/pokepc-dati.md (letto: si), repository classic.pokepc.net; confronto in pokedex-home-completo/CONFRONTO-LIVINGDEX-POKEPC.md. | PKD |
| Monarium, generatore di disposizioni con marchi | https://github.com/kristopheles/monarium | tracciatore da installare per conto proprio, con oltre quindici opzioni di disposizione e cinque contrassegni per esemplare, cioè allenatore proprio, cattura nel titolo o nella regione di origine, cromaticità, sfera giusta e provenienza dall'applicazione per telefono | PKD |

### Nota sulla categoria degli strumenti

Diverse voci del livello 3 sono strumenti eseguibili e non documenti. Su `PKHeX` la distinzione va rifatta, perché dal 2026-08-29 non è più soltanto uno strumento da eseguire: due suoi file sono stati letti come fonte, cioè la tabella degli eventi di terza generazione e l'enumerazione dei metodi di generazione, e la voce dedicata sopra dichiara che cosa documentano. Lo strumento resta da eseguire quando esisterà un dato reale su cui puntarlo; il suo sorgente è già una fonte letta. Le altre voci di questo genere sono `PKSav`, `HexManiacAdvance`, `rgen3`, `Gen3Save`, `gen3tools`, `RNGReporter`, `Gen3-WCTool`, `FlashGBX`, `BGB`, `mGBA`, `Checkpoint`, `MSET9`, `SEEDconv`, `Azahar`. Non sono state lette e non ha molto senso leggerle: si eseguono. La loro pagina aggiunge poco a ciò che questo registro dice già, e il momento in cui servono è quando esiste un dato reale su cui puntarle. Sono quindi catalogate come strumenti da eseguire, non come fonti non lette, ed è una categoria diversa: la prima si usa quando serve, la seconda è un debito.

Restano invece fonti non lette, cioè debito vero, i repository di codice del livello 3 che documentano una tecnica e che non sono stati aperti: `Phasip/PokemonLinkHack`, `arduino-poke-gen2`, `MrCheeze/pokestadium-ace`, `Goppier/GEN3PokemonDistributions`, `gba-link-connection`, `gba-link-cable-rom-sender`, `usb-gba-multiboot`, `ldn_mitm`, `ryu_ldn_nx`, `pokerom-trader` oltre alla pagina, e i quattro disassemblati pret non ancora clonati, cioè `pokeyellow`, `pokegold`, `pokeruby` e `pokefirered`.

## Livello 4: articoli, blog e ricerca applicata

Ottimi per capire il ragionamento e il contesto, non citabili per un offset.

| Fonte | URL | Che cosa spiega | Track |
|---|---|---|---|
| Project Pokemon, salvataggi 3DS dichiarati corrotti | https://projectpokemon.org/home/tutorials/save-editing/managing-3ds-saves/troubleshooting-corrupt-saves-r92/ | letto il 2026-09-04, ed è la guida del medesimo sito da cui provengono i salvataggi esterni della raccolta. Distingue due situazioni che vanno tenute separate perché hanno cause diverse: il gioco dichiara corrotto un file che il verificatore apre senza problemi, e allora il difetto non è nei dati; oppure nemmeno il verificatore lo apre, e allora il file è rotto davvero, tipicamente per un trasferimento fatto in modo testuale invece che binario. Per la prima situazione, che è la nostra, la guida dà due cause sole e entrambe banali: il file deve chiamarsi esattamente `main`, e nella cartella da cui si ripristina non deve esserci nessun altro file. Vale come fonte di quarto livello e non come documentazione dell'hardware, ma su questo sintomo è la più pertinente che il progetto abbia, ed è quella che sposta l'ipotesi del valore di sicurezza al secondo posto | 3DS, PKD |
| Dev log di Poke Transporter GB | https://www.austinthomasweber.com/poke-transporter-gb | indice della serie, letto, con i dieci URL delle parti | BRI |
| Dev log, parte 0, Introduction | https://www.austinthomasweber.com/poke-transporter-gb/part-0 | letto: l'autore si impone il vincolo di usare lo scambio come meccanismo di trasferimento invece dell'invio diretto, e dichiara di aver scritto un programma proprio perché quello di Lorenzooone non implementava lo scambio | BRI |
| Dev log, parte 1, The GameBoy Advance | https://www.austinthomasweber.com/poke-transporter-gb/part-1 | letto: il multiboot invia una piccola ROM sul cavo e la esegue in WRAM, e da là si accede a ROM e RAM di cartucce diverse | BRI |
| Dev log, parte 2, What's in a Save? | https://www.austinthomasweber.com/poke-transporter-gb/part-2 | letto: quattordici sezioni da 0x1000 byte che ruotano di posizione a ogni salvataggio, doppio file con contatore per riconoscere il più recente, checksum per gruppi di quattro byte, Sala d'Onore che si comporta diversamente. L'autore dichiara Bulbapedia come fonte | BRI, SME |
| Dev log, parte 3, A Link Between Worlds | https://www.austinthomasweber.com/poke-transporter-gb/part-3 | letto: il cavo è SPI con due linee dati, clock e massa; Game Boy a 5 volt e Game Boy Advance a 3.3 volt, e i test di Goppier confermano che la differenza non danneggia nessuno dei due; il clock non deve essere né troppo veloce né troppo lento, ed è stata la parte più frustrante dello sviluppo | BRI |
| Dev log, parte 4, Time for an Upgrade | https://www.austinthomasweber.com/poke-transporter-gb/part-4 | letto: tratta la conversione dei dati, valore di personalità, sezioni cifrate e checksum. Non tratta l'esecuzione di codice, contrariamente a quanto un vecchio handoff aveva ipotizzato dal titolo | BRI |
| Dev log, parte 5, A Quick Break for Creativity | https://www.austinthomasweber.com/poke-transporter-gb/part-5 | letto: grafica presa da altri giochi, font da generazione 1, riquadri di testo da Platino, palette a quattro verdi del Game Boy originale | BRI |
| Dev log, parte 6, Texts and Dexes | https://www.austinthomasweber.com/poke-transporter-gb/part-6 | letto: motore di dialogo a oggetti script, e il Pokedex del programma sta in 1936 byte inutilizzati nell'area della Sala d'Onore del salvataggio, con un flag per ciascuna delle 251 specie | BRI |
| Dev log, parte 7, The Main Event | https://www.austinthomasweber.com/poke-transporter-gb/part-7 | letto ed è la scoperta architetturale più importante: il Pokemon entra in generazione 3 iniettando un evento Dono Segreto nella sezione RAM Script del salvataggio, con 2 byte di checksum, 2 di riempimento e 1000 byte di script che usa CallASM per chiamare il codice del gioco. Quarantotto versioni fra release e lingue, gestite con un compilatore assembly scritto per l'occasione | BRI |
| Dev log, sprite e animazione | https://www.austinthomasweber.com/poke-transporter-gb/blog-post-title-three-r2cs2-y9gym-c5pxe | letto: sprite dei menu di generazione 1 e 2, gestione delle palette e uno script Python di conversione. È la parte titolata A Day-Long Detour, e non tratta l'orologio interno come un vecchio handoff aveva ipotizzato | BRI |
| Dev log, scoperta dell'esecuzione di codice | https://www.austinthomasweber.com/poke-transporter-gb/blog-post-title-three-r2cs2-y9gym-tx7bl | letto ed è la fonte della specifica esatta dell'exploit: una squadra di 352 Pokemon con ID interno 0xE3 seguita da un Pokemon con ID interno 0xFC corrompe lo stack e dirotta l'esecuzione. È la parte titolata The Power of a REALLY Big Party, dove la squadra grande è l'exploit | BRI |
| GBPlay, emulare uno scambio | https://blog.gbplay.io/2021/05/11/Emulating-a-Pokemon-Trade-with-Generated-Link-Cable-Data.html | negoziazione dei ruoli, selezione della modalità e sequenza dello scambio Gen 1 Stato al 2026-10-05, letta ora: Letto: post GBPlay del 2021-05-11 su come emulare uno scambio Gen 1 con dati generati. Il protocollo è simmetrico dopo pochi byte iniziali, quindi basta inoltrare i byte fra i due giochi; utile al ponte Gen 1/2. | BRI |
| nitwhiz, falsificare uno scambio | https://blog.nitwhiz.dev/posts/002-pokemon-red-trade/ | letto il 2026-10-05 (post del 2025-04-06, solo Pokemon Rosso, con SameBoy e un socket unix): i tre blocchi dello scambio e il preambolo 0xFD; seguace o guida dopo 90 frame, semi RNG con 10 byte 0xDF, blocco di scambio di 415 byte, due liste di patch da 190 byte che sostituiscono 0xFE con 0xFF, selezione con 0x60, rifiuto 0x61, accettazione 0x62. L'autore stesso non è sicuro dei dati fra il quarto e il quinto passo e giudica strani i byte 0xFD; sulle dimensioni non concorda con il disassemblato | BRI |
| vaguilar, ACE in Pokemon Rosso | https://vaguilar.com/2015/05/26/arbitrary-code-execution-in-pokemon-red/ | come una lista di specie senza terminatore porta all'esecuzione di codice, con indirizzi concreti Stato al 2026-10-05, letta ora: Letto: post del 2015 sul Cable Club di Pokemon Rosso. Una lista di specie senza terminatore (0xFF) scrive oltre il buffer video 0xC4A0 e permette l'esecuzione di codice, con indirizzi 0xD89C e 0xD98D. Base del ponte e di ACE. | BRI |
| vaguilar, Mew su hardware reale | https://vaguilar.com/2026/02/18/how-i-obtained-mew-in-pokemon-red-on-a-real-game-boy/ | la stessa tecnica portata a termine su console vera con un microcontrollore Stato al 2026-10-05, letta ora: Letto: post del 2026-02-18. Un dispositivo USB emula un Game Boy sul cavo Link e inietta un Mew valido in Rosso su hardware reale; scambio Gen 1 in tre blocchi (seme 10 byte, party 418 byte, patch list). | BRI |
| RetroReversing, Game Boy | https://www.retroreversing.com/gameboy | letto: da qui vengono `gbtoolsid` per identificare la toolchain di una ROM, `gb-save-states` per gli stati di salvataggio su hardware originale, gli schemi ricreati da Gekkio, e il protocollo della Game Boy Printer con i byte magici 0x88 e 0x33 | BRI |
| Hackaday, il ponte impossibile | https://hackaday.com/2021/12/07/bridging-game-worlds-with-the-impossible-pokemon-trade/ | letto: il ponte di Goppier è un PCB semplice con le porte per i due tipi di cavo e un microcontrollore ARM Cortex in mezzo che traduce le strutture; l'articolo non pubblica né schemi né sorgenti | BRI |
| RetroReversing, GBA | https://www.retroreversing.com/gba | hub di risorse di reverse engineering per Game Boy Advance Stato al 2026-10-05, strumento o sito generico: Hub di RetroReversing sul GBA: indice di articoli (leak Nintendo, netcard GBA cancellata, risorse di sviluppo); nessuna affermazione puntuale per il progetto. | BRI, SME |
| RetroReversing, Rosso e Blu | https://www.retroreversing.com/pokemonredblue | raccolta di strumenti e materiali su Gen 1 Stato al 2026-10-05, letta ora: Letta ora: pagina RetroReversing su Pokemon Rosso e Blu, aggiornata il 2026-08-09; presenta il disassemblato PRET (pokered), che si ricompila in una ROM identica. Già clonato dal progetto. | BRI |
| Helix Chamber | https://helixchamber.com/2019/02/16/what-dreams-may-come/ | materiale di prototipazione di Gen 1, contesto storico sui dati interni Stato al 2026-10-05, letta ora: Letta ora: articolo Helix Chamber del 2019-02-16 sui dati di prototipo di Rosso e Verde Gen 1 (Pokethon); contesto storico sui dati interni, nessun impatto su collezione o ponte. | BRI |
| Reverse engineering di FireRed | https://betterprogramming.pub/low-level-explorations-reverse-engineering-pokemon-firered-through-rom-hacking-54edfb4426 | racconto didattico di un primo approccio al ROM hacking su Gen 3 Stato al 2026-10-05, letta ora: Letto via Wayback (live 403): racconto didattico del 2022 di un primo ROM hacking su FireRed con VisualBoyAdvance, sulla formula della cromaticità Gen 3 (XOR). Nessun dato nuovo per il progetto. | BRI, LDN |
| Guida al trading locale su Switch | https://www.dtgre.com/2026/03/fire-red-leafgreen-switch-local-wireless-guide.html | come funziona lo scambio locale nella versione Switch di Rosso Fuoco e Verde Foglia Stato al 2026-10-05, letta ora: Letta ora: guida del 2026-03-02 allo scambio locale di FRLG su Switch, via Union Room e Link Corner nel Centro Pokemon, senza internet né HOME. Testo generico, da non citare senza riscontro. | LDN |
| Pokemon Rescue | https://pokemonrescue.com/ | servizio di recupero di salvataggi e cartucce dell'autore contattato per posta settimane prima; pertinente al track della batteria e a quello dello scambio fra GBA e Switch Stato al 2026-10-05, letta ora: Letta ora: progetto di fan che aiuta a portare Pokemon da generazioni vecchie a HOME e raccoglie eventi mancati; dichiara la chiusura di Bank il 25 febbraio 2027 (il progetto usa il 26). | BAT, LDN |
| Drew Works | https://www.drewworks.dev/ | sito dell'autore che lavora sull'adattatore fra GBA e console moderna; da tenere sotto osservazione perché il progetto è in evoluzione e non ancora documentato Stato al 2026-10-05, letta ora: Letta ora: sito di Drewworks con l'adattatore RetroSync, che collega un GBA originale in wireless a Switch per FireRed, LeafGreen ed Emerald; vende anche GC Force Multi Adapter. Prodotto, non ancora dettagliato. | LDN |
| ahenley17, profilo | https://x.com/ahenley17 | l'autore dell'adattatore che collega un Game Boy Advance originale all'emulatore ufficiale su console moderna, dimostrato con uno scambio riuscito su Rosso Fuoco e Verde Foglia Stato al 2026-10-05, letta ora: Letto via fxtwitter: account Drewworks (ahenley17, 2577 follower), sviluppatore di Launcher Heroes; è l'autore dell'adattatore GBA verso Switch. | LDN |
| ahenley17, dimostrazione dell'adattatore | https://x.com/ahenley17/status/2095628437457088727 | il messaggio originale con la dimostrazione dello scambio fra hardware originale e emulatore ufficiale; dispositivo e software di interfaccia dichiarati ancora in sviluppo Stato al 2026-10-05, letta ora: Letto via fxtwitter: dimostrazione di scambio fra GBA originale e Switch 2 con l'adattatore dell'autore; dichiara molto lavoro ancora da fare. Prova che la via GBA-Switch esiste su hardware reale. | LDN |
| Light_88, ripresa della dimostrazione | https://x.com/Light_88_/status/2095742903649816937 | ripresa della dimostrazione da parte di un account noto della community, con il dettaglio dei giochi coinvolti Stato al 2026-10-05, letta ora: Letto via fxtwitter: ripresa di Light_88 (53104 follower): GBA originale e Switch 2 scambiano in FRLG; adattatore ancora in sviluppo. | LDN |
| Charmi, ripresa della dimostrazione | https://x.com/Charmi/status/2095775258489798852 | seconda ripresa indipendente della medesima dimostrazione Stato al 2026-10-05, letta ora: Letto via fxtwitter: ripresa in spagnolo di Charmi: GBA originale scambia con Switch 2 tramite adattatore casero, ancora in sviluppo; seconda ripresa indipendente. | LDN |
| Nintendo Everything, l'elenco dei blocchi cromatici | https://nintendoeverything.com/every-shiny-locked-pokemon-in-2024/ | elenco divulgativo delle specie a cui il gioco impedisce di essere cromatiche, aggiornato al 2024; utile per il perché e per il contesto storico dei blocchi rimossi da distribuzioni successive, non citabile per una decisione senza il riscontro sul dato Stato al 2026-10-05, letta ora: Letta ora: elenco del 2024-04-20 dei Pokemon cromatici bloccati (Victini, Keldeo, Vivillon Poke Ball, Hoopa, Volcanion, Cosmog, Magearna, Marshadow e altri). Contesto, da riscontrare sul dato prima di citare. | PKD |

## Canali e video

Chiedere esplicitamente di battere questo terreno è stata una buona idea, perché alcuni di questi canali sono l'unica documentazione esistente di certe tecniche: gli autori pubblicano in video ciò che non hanno mai scritto. Il limite è l'ovvio, e va tenuto presente: un video non è citabile per un offset e non è diffabile.

La via di recupero è stata trovata e funziona, e va registrata perché non è quella ovvia. La pagina del video si scarica con `curl` locale e contiene il riferimento alla traccia dei sottotitoli automatici, ma l'endpoint che la serve restituisce zero byte a qualunque richiesta che non venga dal lettore vero, con o senza i parametri di formato. La via praticabile è `yt-dlp`, installato su questa macchina il 2026-08-25, che gestisce il token di origine e scarica i sottotitoli automatici senza toccare l'audio; il testo si ripulisce con `tools/vtt-to-text.py`, perché i sottotitoli a scorrimento ripetono ogni riga due o tre volte. Quando i sottotitoli automatici non esistono si passa al riconoscimento vocale locale di un progetto separato del proprietario, che costa molto più tempo e resta la seconda scelta.

Dieci video sono stati trascritti e letti per intero, sei il 2026-08-25 e quattro il 2026-08-28 per il track delle distribuzioni di eventi, e le righe che seguono dicono cosa hanno reso davvero, non che esistono. Vale la pena registrare il bilancio, perché è controintuitivo: due di questi video sono, su punti specifici, la migliore fonte che il progetto possiede, e uno degli altri non ha reso nulla. Il limite del formato resta quello noto, cioè che un video non è citabile per un offset e non è diffabile, quindi ciò che dicono va confermato sul sorgente prima di finire in codice.

| Canale o video | URL | Perché conta | Track |
|---|---|---|---|
| Goppier | https://www.youtube.com/@Goppier | primo a realizzare il ponte fra Gen 2 e Gen 3, con documentazione sulle due versioni del cavo Link Stato al 2026-10-05, strumento o sito generico: Canale YouTube di Goppier senza video specifico; il catalogo è in _notes/fonti/corpus-residuo/canali/@Goppier.json e il video del ponte in docs/mappa-fonti/video-goppier.md. | BRI |
| Goppier, aggiornamento di sviluppo | https://www.youtube.com/watch?v=Qcp4vxyaUJc | trascritto e letto per intero il 2026-08-25, ed è la sola documentazione esistente del suo ponte, oltre a essere la fonte più densa di tutto il livello 4. Documenta sette cose che nessun'altra fonte dice. La prima è il vincolo di sincronizzazione, che è il problema architetturale del ponte: Gen 3 invia la squadra a blocchi di 200 byte, due Pokemon per volta, tre volte, e non consegna i successivi finché non riceve i propri, mentre Gen 2 invia in tre sezioni separate, cioè i dati principali di tutti e sei, poi i nomi degli allenatori originali, poi i soprannomi. Ne segue uno stallo: il ponte non conosce la squadra Gen 3 completa quando Gen 2 gli chiede la propria, e Gen 2 una volta finito di inviare smette anche di ricevere. La sua soluzione è dichiaratamente imperfetta e va conosciuta perché è istruttiva, cioè inviare dati di riempimento che costringono il giocatore ad annullare e ripetere lo scambio, perché al secondo passaggio il dispositivo conosce entrambe le squadre. La seconda è il valore di personalità generato in modo pseudocasuale con i DV come seme, così che lo stesso Pokemon trasferito due volte ottenga lo stesso valore. La terza è il gioco di origine forzato a Rosso Fuoco, perché il valore personalizzato usato prima compariva in Gen 4 come una sequenza di punti di domanda. La quarta è la conferma sul campo che in direzione Gen 3 verso Gen 2 le due proprietà non si possono conservare insieme, perché entrambe derivano dai DV, e la scelta è esposta come una politica commutabile con un pulsante, verde per le statistiche e giallo per l'aspetto, cioè genere, lettera di Unown e lucentezza. La quinta è che le specie introdotte in Gen 3 vengono mostrate come Ditto, perché altrimenti l'indice va in overflow e Gen 2 mostra una specie arbitraria; mosse di Gen 3 e oggetti non convertibili vengono eliminati. La sesta è la verifica della catena completa, cioè Gen 2 verso Gen 3, poi Pal Park verso Gen 4 dopo aver cancellato le MN, poi il laboratorio di trasferimento sulla Via 15 in Gen 5 con il gioco in download play, e infine Bank e Home: tutti accettati tranne uno. La settima, e la più importante per le nostre opzioni implementative, è che ha scritto una ROM GBA personalizzata che parla direttamente con i giochi Gen 2 sul cavo originale, dimostrando che il protocollo si può rispettare da un GBA senza hardware in mezzo | BRI |
| Goppier, primo video del ponte | https://www.youtube.com/watch?v=inMbtwmVlKQ | TRASCRITTO IN LOCALE e letto per intero il 2026-10-05 (faster-whisper su CPU, `_notes/fonti/consegne/2026-10-05-video-locali/`): protocollo di scambio di seconda generazione in 458 byte e cinque sezioni, controllo di gioco e avanzamento di terza aggirato fingendosi un Rosso Fuoco con le due gemme, conversione IV = DV per 2 ed EV = radice della Stat Experience, luogo «scambio in gioco», e un gioco di origine nuovo «Oro, Argento o Cristallo» che nessun gioco ufficiale scrive, quindi, da verificare, esemplari non legali per Parco Amici, banca e HOME | BRI |
| Lorenzooone | https://www.youtube.com/@Lorenzooone | autore di Pokemon-Gen3-to-Gen-X e di PokemonGB_Online_Trades Stato al 2026-10-05, strumento o sito generico: Canale YouTube di Lorenzooone senza video specifico; catalogo in _notes/fonti/corpus-residuo/canali/@Lorenzooone.json; i suoi repository sono letti (gen3togenx, pokemongb-online). | BRI |
| im a blisy | https://www.youtube.com/c/imablisy | contributi comunitari citati dal progetto di riferimento Stato al 2026-10-05, strumento o sito generico: Canale YouTube di imablisy senza video specifico; residuo-corpus.csv lo dà «catalogo letto»: 434 video, 47 scelti e letti dalla trascrizione. | BRI |
| RETIRE | https://www.youtube.com/@RETIREglitch | ricerca sui glitch di Gen 1 e 2 Stato al 2026-10-05, strumento o sito generico: Canale YouTube RETIRE senza video specifico e senza catalogo scaricato; nessun testo da leggere come fonte. | BRI |
| TheZZAZZGlitch | https://www.youtube.com/@TheZZAZZGlitch | primo a rendere affidabile l'esecuzione di codice arbitrario in Gen 1 e 2, dal 2013 Stato al 2026-10-05, strumento o sito generico: Canale YouTube di TheZZAZZGlitch senza video specifico; catalogo in _notes/fonti/corpus-residuo/canali/@TheZZAZZGlitch.json. | BRI |
| Retro Game Mechanics Explained | https://www.youtube.com/@RGMechEx | spiegazioni al livello del bit di meccaniche interne di console e giochi Stato al 2026-10-05, strumento o sito generico: Canale YouTube Retro Game Mechanics Explained senza video specifico; catalogo in _notes/fonti/corpus-residuo/canali/@RGMechEx.json. | BRI, TUTTI |
| Displaced Gamers | https://www.youtube.com/channel/UCWoSKWs8h6lFdiEDAjuIfpA | la serie Behind the Code, analisi del codice originale dei giochi classici Stato al 2026-10-05, strumento o sito generico: Canale YouTube Displaced Gamers senza video specifico; catalogo in _notes/fonti/corpus-residuo/canali/@DisplacedGamers.json. | BRI, TUTTI |
| Poke Transporter GB, dimostrazione | https://www.youtube.com/watch?v=47A6p2hH2gU | trascritto con riconoscimento vocale il 2026-08-25 e risultato senza parlato: è una dimostrazione muta, quindi la fonte è visiva e non testuale | BRI |
| Poke Transporter GB, sviluppo | https://www.youtube.com/watch?v=9mSkGhEYBkg | trascritto e letto per intero il 2026-08-25, ed è il racconto in prima persona di come è stato costruito il ponte che oggi funziona meglio. Conferma dall'esterno la scelta del Dono Segreto invece della scrittura diretta del salvataggio, e ne spiega la meccanica: il codice assembly personalizzato viene scritto in una sezione non usata del salvataggio, che l'autore identifica come la sezione 30, e da là viene eseguito con il comando che chiama codice arbitrario, così che l'evento possa depositare fino a trenta Pokemon nel PC del giocatore. Aggiunge quattro dettagli operativi che valgono per il nostro codice. Il primo è un calcolatore che determina automaticamente quale lista di squadra e quali nomi servono a sovrascrivere lo stack, invece di trascrivere valori magici. Il secondo è che l'exploit è stato verificato su tutte le lingue con uno script Python appoggiato alla libreria gen-one-utils, e in ogni lingua è possibile in un modo o nell'altro. Il terzo è la differenza fra le generazioni: in Gen 1 l'exploit sfrutta l'assenza di un limite al numero di Pokemon in squadra, in Giallo è possibile ma più sporco perché manca un Pokemon glitch dal nome vuoto, e in Gen 2 il disegno dei nomi oltre il sesto è stato corretto ma non c'è alcun limite alla lunghezza del nome dell'allenatore, il che rende l'exploit più facile perché il contenuto è sotto controllo diretto. Il quarto è che ha scritto due compilatori dedicati, uno per gli eventi che copre le dodici versioni inglesi di Gen 3 e uno per l'assembly Z80, perché il payload cambia a seconda del gioco con cui si sta parlando. Da qui viene anche la genealogia del problema: Goppier per primo su hardware fisico ma senza schemi pubblicati, poi Lorenzooone con il solo hardware ufficiale via multiboot, e questo progetto nato per risolvere i due limiti di quello, cioè il trasferimento di grandi quantità e la sensazione di ufficialità | BRI |
| Dissezione di un salvataggio di Rosso | https://www.youtube.com/watch?v=VVbRe7wr3G4 | trascritto e letto per intero il 2026-08-25, ed è la conferma indipendente che serviva sul lato Gen 1, ottenuta per una via diversa dalla nostra, cioè il confronto fra due salvataggi che differiscono per un solo campo dentro un editor esadecimale. Conferma per differenza che il nome del giocatore è lungo sette byte e che la codifica non è ASCII, perché la lettera A vale 0x80 e la B vale 0x81, che è esattamente la tabella che il nostro generatore produce dal disassemblato. Conferma il checksum di generazione 1 nella forma che usiamo: si parte da 0xFF e si sottrae il valore di ogni byte da 0x2598 a 0x3522 compresi, e il risultato si scrive a 0x3523; se non torna il gioco dichiara il file distrutto. Documenta poi tre fatti sull'hardware che il progetto non aveva scritto da nessuna parte: la RAM della cartuccia è mappata da 0xA000 a 0xBFFF, cioè otto kilobyte per volta, e i giochi Pokemon ne usano quattro banchi commutati scrivendo due bit nell'area da 0x4000 a 0x5FFF, che appartiene alla ROM e viene riusata come registro di configurazione perché scrivere su una memoria di sola lettura non avrebbe altro significato; la RAM esterna si abilita e si disabilita scrivendo 0x0A oppure zero nell'area da 0x0000 a 0x1FFF, e il gioco la tiene abilitata solo il tempo del salvataggio, il che spiega perché in un debugger a volte appare vuota; il file `.sav` di un emulatore è esattamente un'immagine di quella RAM, quindi lavorare sul file e lavorare sulla cartuccia sono la stessa operazione su due supporti | BRI |
| Cavo Link negli emulatori | https://www.youtube.com/watch?v=jzLISDGrOWo | trascritto e letto il 2026-08-25, e ha reso poco perché mostra più di quanto spieghi: ottocento caratteri in tutto. Quel poco è comunque pertinente al collaudo e va registrato invece di essere buttato, cioè che su Game Boy Advance il cavo emulato funziona con un clic su mGBA e con qualche configurazione in più su VisualBoyAdvance, che entrambi permettono la connessione via rete con risultati variabili, e che sui giochi Game Boy il supporto di quei due è difettoso o assente, tanto che l'autore per quelli usa BGB. È una conferma per esperienza di terzi della scelta di collaudo che avevamo già fatto, cioè BGB per il lato Game Boy | BRI |
| Scambio locale su Switch in FRLG | https://www.youtube.com/watch?v=epCf87MTLnk | TRASCRITTO IN LOCALE il 2026-10-05: il video non ha parlato, letti titolo e descrizione: scambio solo locale fra due console nella stessa stanza, sbloccato nella Sala Unione di Smeraldopoli, salvataggi non trasferibili fra Switch e Switch 2 | LDN |
| Sostituzione della batteria di cartuccia | https://www.youtube.com/watch?v=vz05ZT63Jqc | trascritto e letto per intero il 2026-08-25, e documenta la tecnica che permette di sostituire la batteria di una cartuccia senza perdere il salvataggio, che è l'unico modo di farlo quando il salvataggio conta. Il principio è che la RAM della cartuccia è volatile e vive solo perché la batteria la alimenta, quindi la sostituzione si esegue a cartuccia inserita in una console accesa, che fornisce corrente al posto della batteria durante lo stacco: l'autore usa un Game Boy Advance perché lascia più spazio attorno alla cartuccia rispetto a un Game Boy Color, e la console resta accesa dal primo al secondo punto di saldatura. Servono un cacciavite a testa triangolare, una batteria di ricambio, per Giallo una CR2025, un saldatore e una pinzetta. Due avvertenze sono esplicite: la polarità va verificata sulla scheda perché non tutte le batterie di ricambio hanno la linguetta positiva sullo stesso lato, e le linguette nuove sono più grandi delle originali, quindi serve più stagno di quanto la piazzola ne porti. La verifica finale è un ciclo di alimentazione completo, cioè spegnere, estrarre, attendere e riaccendere: se la connessione non è buona il salvataggio si perde in quel momento e non prima. Da qui viene anche la distinzione che il track Smeraldo deve tenere presente: su Gen 1 e 2 il rischio è la batteria esaurita, su Gen 3 il salvataggio sta in memoria flash che non dipende dalla batteria, e la batteria serve solo all'orologio interno | SME |
| MankeyMite, non trasferire in Home prima di aver visto questo | https://www.youtube.com/watch?v=KtJGkd0Qvvg | trascritto e letto per intero il 2026-08-31, ed è la fonte più importante dei due track nuovi oltre che una correzione alla pianificazione dell'intero progetto. Tre cose. La prima è la catena ufficiale descritta passo per passo, che conferma quanto il progetto aveva già stabilito e aggiunge tre dettagli operativi: il Parco Amico richiede di avere battuto i capi dei Quattro e ottenuto il registro nazionale, sta sulla Via 221 nei primi tre giochi di quarta generazione e a Fucsiapoli negli altri due, e il passaggio verso la quinta generazione richiede il laboratorio sulla Via 15 dopo essere diventati campione. La seconda, che il progetto non aveva registrato, è che il trasferimento da Bank a Home richiede il piano a pagamento di Home, mentre Bank è gratuito, e che il piano gratuito di Home conserva trenta esemplari. La terza, e la più rilevante, è la risposta alla domanda sulla legittimità: Home conserva sul proprio lato l'informazione di quale via un esemplare abbia usato per entrare, quindi a parità di dati sottostanti non è garantito che un esemplare entrato dalla versione su console sia indistinguibile da uno passato per Bank, e i controlli che il servizio applicherà non sono noti perché la compatibilità non è ancora in funzione. Chiude con la raccomandazione che il progetto adotta: ciò che si può trasferire ora per la via ufficiale si trasferisce ora, senza attendere alcun aggiramento | ACE, EVT, 3DS, LDN |
| MankeyMite, un anno per il costruttore di esemplari Gen 3 | https://youtu.be/KvcmsxyHIX8 | trascritto e letto per intero il 2026-09-04, ed è la presentazione fatta dall'autore dello strumento che il progetto aveva già letto nel sorgente il 2026-09-01: non aggiunge nulla sul metodo di generazione, che avevamo verificato sul corpus, e aggiunge invece cinque fatti che il sorgente non dichiara. Il primo, e il più utile all'ambito, è che il costruttore non si limita alle distribuzioni ma espone anche gli incontri di Colosseum e XD, quelli selvatici e quelli da uovo, e che le mosse esclusive di XD sono selezionabili soltanto passando per quell'insieme: la portata dello strumento è dunque più larga della tabella delle carte meraviglia su cui il nostro asse degli eventi è costruito. Il secondo è che il giudizio di legittimità è reso da PKHeX Core eseguito nel browser e viene dato separatamente per la cartuccia e per la riedizione su console, e che sulla seconda cadono i nastri impossibili, gli incontri non scambiabili e gli oggetti non distribuiti: è la conferma pratica, su un caso mostrato, del marchio di origine che il track ACE aveva dedotto dal codice. Il terzo è la raccomandazione dell'autore, che coincide con il piano di questo progetto, cioè produrre sulla cartuccia e percorrere la catena, perché il deposito tratta l'esemplare come un trasferimento da Game Boy Advance. Il quarto è l'allestimento dello scrittore in base 64 attribuito a Mettrich, chiamato Weldr, con la specie stabile 0x410E, i tre codici in sequenza, le scatole da 11 a 14 come ambiente di esecuzione e un carico aggiuntivo che registra nel Pokedex l'esemplare creato. Il quinto è una dichiarazione dell'autore che vale come avvertenza sul corpus e non come critica: le centinaia di voci da evento sono nel costruttore ma non sono state provate tutte, quindi la concordanza che il nostro confronto ha misurato resta la misura migliore che abbiamo e non è garantita dall'autore | ACE, EVT |
| Regole del Parco Amici, consegnate dall'utente | https://nintendon.it/2026/02/28/30-anni-pokemon-guida-trasferimenti-generazioni-315363 | consegnate dall'utente il 2026-09-04 con quattro collegamenti di appoggio, di cui due su Reddit e uno su un video, non recuperabili dagli strumenti di sessione per la ragione già documentata. Confermano il fatto che il progetto aveva già registrato, cioè che in HeartGold e SoulSilver non esiste alcun limite giornaliero mentre Diamante, Perla e Platino ne hanno uno di un trasferimento ogni ventiquattro ore, e aggiungono quattro regole operative che il progetto non aveva e che entrano nei conti. La prima è che i gruppi sono esattamente di sei. La seconda, che è quella che decide il tempo di una sessione, è che i sei vanno catturati dentro il parco prima di potere avviare un trasferimento nuovo: la sessione non è quindi un'operazione di menu ma una caccia, e il suo costo va cronometrato. La terza è che un esemplare che conosca una macchina nascosta non si trasferisce e la mossa va tolta prima con l'Eliminamosse, ed è un vincolo che tocca cinque voci del nostro catalogo di terza generazione. La quarta è che serve un Nintendo DS o un DS Lite, perché occorre lo slot per le cartucce di Game Boy Advance | PKD, EVT |
| amiibodoctor, generare Pokemon per Champions | https://amiibodoctor.com/2025/08/25/how-to-generate-pokemon-to-use-in-pokemon-champions/ | letto per intero il 2026-09-01, recuperato con una richiesta locale al primo tentativo dopo essere stato catalogato come non letto per un giorno. Contro le attese ha reso molto più di una procedura, e la parte che vale è la descrizione del tracciatore di Pokemon Home: assegnato quando un esemplare tocca il servizio per la prima volta, permanente, invariante rispetto a ogni modifica successiva, ed è il modo in cui il servizio stabilisce da dove un esemplare provenga davvero. La fonte dichiara che è questo il tratto che distingue di più il controllo del servizio da quello dell'editor della comunità, e che un identificativo scritto a mano viene rilevato come falso perché il servizio non lo ha mai emesso: il tracciatore non è un campo del dato ma un riferimento a un archivio che sta dall'altra parte. Ne dichiara tre usi, cioè distinguere gli esemplari, rilevare i caricamenti duplicati da più account, e ricostruire lo stato di un esemplare gioco per gioco. Enuncia inoltre le cinque categorie che il servizio controlla, cioè compatibilità di gioco, legalità del contenitore che il servizio conserva e mostra, dati di evento che indica come causa tipica del rifiuto, sequenze di mosse conservate separatamente per ciascun gioco, e blocchi sulla lucentezza gestiti a mano dal titolare. Identifica infine il servizio di generazione che il track aveva registrato, dichiarando che non consente di scegliere il nome dell'allenatore e che ogni esemplare con quel nome è quindi riconoscibile. La sintesi sta in `generation-from-switch/generation-from-switch.md`. È una fonte di quarto livello e la sua concordanza con il server della comunità sul tracciatore, indipendente e a un anno di distanza, è il grado di fiducia massimo ottenibile su una materia che il titolare del servizio non documenta | GEN, ACE, EVT |
| Goppier, la ricreazione delle distribuzioni Gen 3 | https://www.youtube.com/watch?v=NKBb-YS34wg | trascritto e letto per intero il 2026-08-28, ed è la fonte tecnica principale del track EVT e la sola esistente sul formato interno di una ROM di distribuzione. Il multiboot si trova nella ROM confrontando i byte che passano sul cavo, e si decomprime chiamando la funzione di BIOS che la fonte indica con il numero 11, dopo aver letto metodo e dimensione dalle prime parole del blocco compresso; la difesa è un checksum additivo su tutti i byte della ROM confrontato con un valore precalcolato, e l'errore numero 5 è il suo fallimento. La scoperta più utile per chi ricrea è che il programma di distribuzione riusa il codice del gioco, dove ogni parametro dell'esemplare ha un indice: cambiando l'indice si imposta un parametro diverso, ed è così che è stato ottenuto il nastro nazionale riusando il codice del flag di obbedienza. Documenta poi il ciclo anti-lucentezza e la sua disattivazione, il gruppo di esperienza da dichiarare, il flag che fa scegliere l'abilità dal primo bit del valore di personalità, la sesta chiamata del generatore divisa per tre che decide la bacca tenuta, e la posta, che ha richiesto di leggere e riscrivere il salvataggio. Su quest'ultimo punto conferma per via indipendente le quattordici sezioni, la rotazione fra gli slot e la doppia copia che il progetto ha verificato sul disassemblato, e aggiunge che la posta sta nella sezione quattro, dato non ancora verificato. Chiude un caso indeterminato per ricerca esaustiva sui 65536 semi possibili, trovando l'unico compatibile, cioè 0x6065, e ne lascia due aperti dichiarando improbabile la propria ipotesi | EVT, BRI |
| im a blisy, eventi e-Reader su cartuccia vera | https://www.youtube.com/watch?v=fK-Actf6kME | trascritto e letto per intero il 2026-08-28, ed è la fonte operativa del track EVT. Distingue il Dono Segreto dall'Evento Mistero, che non sono la stessa funzione, e documenta che in Smeraldo la seconda è stata rimossa dai menu e si riapre soltanto ricevendo un programma attraverso la prima. Le vie di iniezione sono quattro: due istanze di mGBA collegate con l'e-Reader come giocatore due, che pretende il BIOS reale estratto dall'hardware perché la sua ricostruzione manda gli eventi in errore, e l'orologio interno spento; l'e-Reader reale con un salvataggio da 128 KiB, con il capo largo del cavo nell'e-Reader; la scheda riprogrammabile con un salvataggio da 64 KiB; e la stampa delle carte con il codice a punti, a seicento punti per pollice su carta lucida, dichiaratamente capricciosa fino al punto di richiedere il driver sbagliato della stampante. Resta la via dell'iniezione diretta nel salvataggio con un editor di carte meraviglia, che porta l'avvertimento adottato come regola del track: se una carta è già presente va esportata prima di scrivere, perché può essere un evento non ancora preservato. Cita GBxCart RW fra i lettori raccomandati | EVT, SME |
| Hard4Games, la macchina del Pokemon Center di New York | https://www.youtube.com/watch?v=AVhqlol6k9o | trascritto e letto per intero il 2026-08-28, ed è la fonte storica su un apparecchio che si credeva distrutto. Il negozio aprì il 16 novembre 2001 e chiuse per ristrutturazione nel gennaio 2005, con divieto di fotografie che spiega la scarsità della documentazione; le campagne di seconda generazione andarono dal 22 novembre 2001 al 7 marzo 2003 e quelle di terza dal 30 agosto 2003 al 16 dicembre 2004. Ciò che è stato preservato sono due dischi in un formato proprietario di sviluppo leggibile solo da lettori dedicati, quattro schede di campagna che dichiarano gli esemplari e la finestra temporale, e due schede che fanno da chiave. Due dettagli contano per la ricreazione: l'orologio interno del GameCube deve cadere dentro la finestra della campagna, e il trasferimento passa da uno scrittore dedicato collegato alla console, mentre il Game Boy Advance sul cavo è scenografico, cosa che la fonte dichiara di aver verificato. Gli esemplari portano il nome del negozio con la postazione come allenatore originale e un identificativo incrementato a ogni distribuzione | EVT |
| SuperrSonic, contenuti bonus dal Game Boy Player | https://www.youtube.com/watch?v=GBEMP2kEpPw | trascritto e letto per intero il 2026-08-28, e apre una via che nessuna delle altre fonti del track nomina: l'interfaccia alternativa del Game Boy Player invia un programma multiboot senza alcun cavo, perché il collegamento fra console e periferica è interno, ed estrae BIOS, ROM e salvataggio potendo poi ripristinare quest'ultimo. L'intero ciclo di modifica avviene quindi sulla console, senza calcolatore né lettore esterno. Il programma dell'autore trasferisce il Jirachi del disco bonus, il Celebi non utilizzato della versione giapponese, un Pikachu, il Mew dell'evento e le uova di Pokemon Box. Il contributo più utile all'obiettivo di collezione non è però un esemplare ma un oggetto, perché il quiz del disco bonus consegnava i biglietti degli eventi e, su un salvataggio di Smeraldo, la mappa marina che porta all'incontro con Mew. L'autore dichiara di aver implementato i checksum leggendo Bulbapedia, che è la fonte su cui questo registro documenta già un errore in quella materia | EVT |
| Checkpoint su 3DS | https://www.youtube.com/watch?v=aZMVFBRp1xI | trascritto e letto per intero il 2026-08-25, ed è la fonte operativa sul backup dei salvataggi per il track 3DS, con un confronto diretto fra i due gestori. Documenta il flusso che ci interessa da vicino: Checkpoint distingue nella schermata se il salvataggio viene dalla cartuccia o dalla scheda SD, permette il backup con un nome scelto sul momento e la selezione multipla per salvare più titoli in un colpo, e consente di ripristinare in una copia digitale il salvataggio letto dalla cartuccia, così che la cartuccia possa restare nella custodia. La sequenza completa che mostra è quella che il nostro track userebbe, cioè dump della cartuccia con GodMode9, installazione della copia con FBI, primo avvio per far creare il salvataggio, e poi ripristino del backup della cartuccia dentro la copia installata. Due limiti vanno registrati perché cambiano la scelta dello strumento: Checkpoint richiede il custom firmware e non basta l'homebrew, mentre JKSM funziona anche su una console con solo homebrew, ed è quindi l'unica via su un dispositivo non modificato del tutto. I percorsi sulla scheda SD sono `3ds/Checkpoint/saves/` per uno e `JKSV/saves/` per l'altro, e da là i file si copiano via FTP oppure estraendo la scheda. Documenta infine che esiste anche il backup dei dati extra, che sono quelli creati al primo avvio di un titolo e servono per alcuni exploit | 3DS |
| Gavin, That Wolf Wizard, eventi Gen 3 su hardware reale senza glitch | https://www.youtube.com/watch?v=aQWsNIWu3FQ | TRASCRITTO IN LOCALE e letto per intero il 2026-10-05: NDS Mystery Gift Tool 1.0 da una R4 su DS inietta l'evento nella cartuccia nello slot GBA, dopo lo sblocco del Dono Segreto («LINK TOGETHER WITH ALL») o dell'Evento Misterioso; mai su cartucce giapponesi; l'autore dichiara gli esemplari legittimi fino a HOME. Per Smeraldo vale ADR-083 | SME, EVT |

### Reddit, ricerche del 2026-08-26

Reddit non è raggiungibile né dal crawler del modello né da alcun motore alternativo provato, come documenta `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md`, quindi anche il solo ritrovamento degli indirizzi passa dall'utente. Le ricerche sono state concordate come filtri e consegnate come schermate. Il bilancio va scritto perché è istruttivo: la resa è stata molto inferiore a quella dei canali Discord, e la ragione è strutturale. Reddit è un forum di supporto generalista dove la ricerca a testo pieno pesca titoli di richieste di aiuto, mentre i canali letti il giorno prima sono luoghi dove si discute il codice. Su tre filtri su cinque la resa è stata nulla, e questo è a sua volta un dato.

| Fonte | Link | Cosa documenta in modo autorevole | Track |
|---|---|---|---|
| Reddit, sintesi con fonti su Poke Transporter GB | https://www.reddit.com/r/pokemon/ | l'unico blocco di questa passata con resa alta, prodotto dalla funzione di sintesi di Reddit su otto post di r/Games, r/pokemon, r/AnaloguePocket, r/PokemonHome e r/3dspiracy. Documenta che il tool modifica entrambi i salvataggi e lo dichiara all'utente, che va usato il file `.gba` della release e non il sorgente compilato, e che i dispositivi a FPGA come Analogue Pocket probabilmente non lo supportano perché la procedura richiede lo scambio a caldo della cartuccia mentre il programma gira. Sulla compatibilità conferma che gli offset di ROM e salvataggio vanno determinati per tipo, versione e lingua, che è l'origine delle quarantotto combinazioni. Il fatto più rilevante è che la rimozione del Pokemon dal salvataggio di partenza non c'era nelle prime versioni e vi è stata aggiunta proprio grazie all'esecuzione di codice arbitrario: è la risposta al perché quella tecnica serva, ed era la lamentela più comune. Sulla conversione delle statistiche la domanda è stata posta pubblicamente e non ha ricevuto risposta Stato al 2026-10-05, strumento o sito generico: Pagina principale della sottocomunità r/pokemon; il contenuto citato dalla riga (sintesi su Poke Transporter GB) è già riportato in SOURCES.md. | BRI |
| Reddit, r/Gameboy, ricerche sui salvataggi | https://www.reddit.com/r/Gameboy/ | filtri `save write failed` e `Flashrom Type not supported`. Il secondo riguarda le cartucce EZ Flash e non i giochi originali, quindi non serve. Il primo individua tre discussioni pertinenti al track Smeraldo, non ancora aperte: una sui salvataggi che GBxCart non scrive, una sul recupero di un salvataggio di vent'anni da una cartuccia contraffatta di Rosso Fuoco, e una su un backup di Pokemon Blu che non funziona negli emulatori Stato al 2026-10-05, strumento o sito generico: Pagina principale di r/Gameboy; le ricerche sui salvataggi sono descritte nella riga e i thread pertinenti restano voci a parte. | SME |

### Canali di community letti il 2026-08-26

Queste due voci sono state lette per la prima volta il 2026-08-26, con la ricerca interna al canale e la consegna manuale del contenuto, secondo la procedura di `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md`. Non sono più fra le fonti soltanto catalogate.

| Fonte | Link | Cosa documenta in modo autorevole | Track |
|---|---|---|---|
| Glitch City Research Institute, canali per generazione | https://discord.com/invite/EA7jxJ6 | letto con i filtri `TRAINER 4`, `0xFC` e `party overflow`. Ha portato tutto ciò che il progetto sa sull'esecuzione di codice in generazione 3, che prima non copriva: 0xFC introduce un codice di controllo e 0xFD la sostituzione di una variabile nel motore di stampa del testo, e in Rubino e Zaffiro quelle funzioni sono prelevate da una tabella di puntatori senza controllo dei limiti mentre nelle altre tre versioni passano da un costrutto di scelta multipla che rende inerte un indice fuori intervallo, quindi la via esiste solo in Rubino e Zaffiro. La catena documentata su Smeraldo parte da una posta rimossa fuori da un edificio, che lascia una stringa non terminata, e attraversa la struttura secondaria e le tendenze di una città fino ai dati della squadra, dove l'ordine dei campi letti conferma dall'esterno il layout della sezione 5 della referenza. Dal lato generazione 2 documenta che un identificativo dell'allenatore contenente il byte 0xFF impedisce il traboccamento della squadra, perché introduce un terminatore dove non era previsto, e che il traboccamento sfruttato dal cosiddetto virus è proprio la stampa dei nomi delle specie della squadra avversaria nella schermata di scambio | BRI |
| GBAtemp, correzione dei salvataggi in Virtual Console | https://gbatemp.net/threads/tutorial-fix-all-save-problems-for-pokemon-games-vc-gba.433266/ | letto il 2026-08-26 nella prima delle tre pagine. Va registrato per ciò che è: riguarda i giochi iniettati come Virtual Console su Nintendo 3DS e non le cartucce fisiche, quindi non risponde alla domanda del sottoprogetto Smeraldo per cui era stato cercato, e serve al track 3DS se un giorno si iniettassero ROM proprie. La prima parte modifica la ROM cercando la sequenza `D0 88 8D 83 42` e azzerando due byte fra quella e `24 10 49 10 68`; la seconda rimuove il messaggio di salvataggio corrotto con offset dichiarati per Rubino e Zaffiro americani e francesi e per Smeraldo. Il thread stesso ne mostra i limiti, perché un utente riporta che quella sequenza non esiste in Rubino e Zaffiro americani, dove al suo posto c'è `6C 08 83 42 00 00 00 00 24 10 49 10 68` a 0x1DFB5E e 0x1DFAEE con i byte da azzerare già nulli, e perché gli offset della seconda parte per Rosso Fuoco e Verde Foglia non sono mai stati trovati in undici mesi di richieste | 3DS |
| Le configurazioni delle macchie di Spinda | https://www.youtube.com/watch?v=g5nZTDaGH64&t=23 | non recuperabile dagli strumenti di sessione, che su questo dominio ricevono una pagina di consenso: è un luogo dove cercare e non una fonte letta. Documenta che la posizione delle quattro macchie discende dai quattro byte del valore di personalità, quindi lo spazio ha cardinalità due alla trentaduesima | PKD |
| I blocchi cromatici, panoramica | https://www.youtube.com/watch?v=v6Lq1Cac_jM&t=20 | non recuperabile, stessa ragione; nominata dall'utente come sorgente dell'elenco dei blocchi | PKD |
| I blocchi cromatici, sintesi breve | https://www.youtube.com/shorts/efoQSb4haOo | non recuperabile, stessa ragione | PKD |
| I blocchi cromatici, sintesi su TikTok | https://www.tiktok.com/@yokevdog/video/7342262356958825774 | non recuperabile dagli strumenti di sessione; nominata dall'utente accanto alle precedenti | PKD |

### Fonti consegnate dal proprietario il 2026-10-05

Due video consegnati dal proprietario, di cui ha salvato a mano la trascrizione dal browser perché YouTube rispondeva 429 ai sottotitoli, e le fonti citate nelle loro descrizioni. Le affermazioni estratte stanno in `_notes/fonti/corpus-residuo/canali/estratti/` e in `_notes/fonti/corpus-residuo/fonti-descrizioni-2026-10-05.md`, fuori da Git.

| Fonte | Link | Cosa documenta in modo autorevole | Track |
|---|---|---|---|
| Kolash, novità di HOME 4.1.0 (in spagnolo) | https://www.youtube.com/watch?v=AI1ZdVQ6DfU | letto per intero il 2026-10-05 dalla trascrizione: HOME 4.1.0 il 2026-10-07 con Rosso Fuoco e Verde Foglia per Switch, capienza da 6000 a 9000, Safari Ball di GO, manutenzione dalle 9 del 2026-10-07; un Celebi da evento legato al Pokédex di HOME e a Rosso Fuoco e Verde Foglia, da verificare sulla pagina ufficiale; una voce non confermata su porte di Rubino e Zaffiro per Switch l'8 ottobre | PKD |
| Papa Jefé, terza generazione online da qualsiasi dispositivo | https://www.youtube.com/watch?v=HumbRODFZyI | letto per intero il 2026-10-05 dalla trascrizione: GB-Link con Celio e una scheda ESP32 scambiano fra GBA, emulatori e Switch o Switch 2; per la Switch servono le `prod.keys`, che il conduttore estrae con Lockpick_RCM da una Switch modificata; scambio da Rubino su GBA verso Switch 2 riuscito, battaglia fra due Switch in crash | LDN, PKD |
| switch.gblink.io | https://switch.gblink.io | letto il 2026-10-05 con curl, HTTP 200: scambio e lotta con Rosso Fuoco e Verde Foglia per Switch da un GBA reale o da file `.pk3`, invio di carte di dono segreto al gioco per Switch, aggiramento del requisito del Pokédex Nazionale, quattro chiavi da `prod.keys` alla scheda via USB senza caricamento in rete | LDN, PKD, EVT |
| gblink.io e la pagina CrowdSupply | https://gblink.io | letti il 2026-10-05 (sintesi di WebFetch, non testo integrale): adattatore GB-Link USB V2 in prevendita su CrowdSupply, firmware aperto su GitHub, ponte verso il netplay di RetroArch; le sottopagine di CrowdSupply provate rispondono 404 | LDN |
| SuperPokeMaster | https://superpokemasteroficial.es/ | letto il 2026-10-05 (sintesi di WebFetch): venditore di esemplari generati per HOME, Pokédex complete, pacchetti di eventi e account; non dichiara né consegna né strumenti né elenco degli eventi, quindi non serve da catalogo | PKD |
| PkDexTrade | https://www.pkdextrade.com/ | letto il 2026-10-05 (sintesi di WebFetch), sottopagine non aperte: strumento di scambio con creazione di esemplari e consegna automatica, e un Pokédex di Leggende Z-A con gli incontri legali per specie, possibile riscontro per `STUDIO-SWITCH.md` | PKD |
| switch.hacks.guide | https://switch.hacks.guide | letta la sola pagina iniziale il 2026-10-05: tratta le Switch di prima generazione non corrette e con modchip fino ad Atmosphère; la Switch 2 non c'è | LDN |
| RetroArch | https://www.retroarch.com | letta la pagina iniziale il 2026-10-05: niente sul cavo link del GBA né sulla Switch | LDN |

Esclusi per scelta: i collegamenti di Etsy e Amazon nella descrizione del video di Papa Jefé, che sono acquisti, e il server Discord di GBLink, per ADR-093.

## Livello 5: forum e community

Rispondono a domande che non hanno una risposta scritta altrove. Una risposta in un thread non è una fonte finché non è verificata. La clausola che stava qui dal 2026-08-25, cioè che i thread su Reddit non fossero stati letti perché il dominio non è raggiungibile, non vale più dal 2026-09-07: la settima via della regola sulle fonti non recuperabili, cioè l'archivio pubblico Arctic Shift interrogato da `tools/fetch-reddit.py`, li rende leggibili senza credenziali. Le voci Reddit ancora marcate come non lette lo sono per debito di lettura e non per indisponibilità, che è una differenza sostanziale: si chiudono lanciando lo strumento.

| Luogo | URL | Ambito | Track |
|---|---|---|---|
| MankeyMite, Discord | https://discord.com/invite/rjQGPhG7e3 | esportato il 2026-09-01 con ventiquattro canali e centounomilaottocentodiciassette messaggi, e interrogato per le domande che il progetto aveva dichiarato aperte invece di essere letto: la sintesi con le attribuzioni sta in `poke-ace/poke-ace.md`. È la fonte che corregge la parte più importante dello Studio 01, perché stabilisce che i verificatori sono tre con severità decrescente, cioè lo strumento della comunità che pretende la corrispondenza fra valore di personalità e identificativi, il servizio che rileva i soli errori clamorosi come un luogo di incontro impossibile, e il gioco competitivo che squalifica. Porta inoltre quattro fatti che il progetto non aveva: il tracciatore univoco che il servizio assegna a ogni esemplare in ingresso, che rende l'esame permanente invece che istantaneo; la via composta per la terza generazione, che era un'inferenza marcata come tale e ora è attribuita al suo autore, e che non richiede lo scambio in rete perché l'esemplare si ricostruisce dentro la riedizione; il fatto che l'esecuzione di codice funzioni sulla riedizione per console moderna, con codici diversi da quelli su cartuccia per via del filtro sulle parole vietate; e la cifra di quattrocento esemplari da distribuzione, con la dichiarazione che non si finisce prima della chiusura del servizio. L'utente ne fa parte. È il server dedicato all'esecuzione di codice arbitrario in terza generazione, e il suo canale `ace-links` è la fonte dell'inventario degli strumenti registrato ai livelli superiori: l'elenco è stato consegnato dall'utente il 2026-08-31. Va corretta una valutazione mia del medesimo giorno: nell'inventario dei server accessibili avevo marcato questo come non valutato e presumibilmente personale, sulla base del solo nome, e non lo è. Il server è pertinente e va aggiunto alla tabella dei canali di `tools/export-discord.py` | ACE, EVT |
| berichandev, canale di trasmissione | https://www.twitch.tv/berichandev | letto il 2026-09-01 su consegna dell'utente come schermata del canale in diretta, che è la quarta via della regola sulle fonti non recuperabili ed è bastata perché i pannelli descrittivi contengono per esteso le quattro cose che si cercavano. Il servizio è attivo. Opera su cinque titoli, cioè i due dell'ottava generazione, le riedizioni della quarta, il primo titolo a mondo aperto, i due della nona e il titolo più recente, ciascuno con un comando di richiesta proprio e un'attesa dichiarata nell'ordine dei decimi di minuto. Dichiara di soddisfare gratuitamente qualunque richiesta di esemplare cromatico, e mostra fra i propri programmi automatici uno dedicato ai leggendari della nona generazione qualificati come conformi al deposito in rete. Il canale ospita insieme una seconda attività distinta, cioè incontri di gruppo a lucentezza forzata, dove l'esemplare lo si cattura da sé e la provenienza è quindi diversa. Due esiti vanno registrati come tali. Il primo è una correzione alla fonte di quarto livello che descriveva questo servizio al settembre 2025: il nome dell'allenatore non è più fisso, e i pannelli dichiarano che l'esemplare viene inviato con l'identificativo e il nome di allenatore del richiedente dove ciò sia possibile. Cade quindi il criterio di riconoscimento più economico che esistesse, mentre non cade nulla di ciò che riguarda la storia dell'esemplare. Il secondo è una tensione con la medesima fonte che il progetto non può risolvere leggendo: il servizio dichiara ogni richiesta conforme, mentre quella fonte afferma che un esemplare che non possa esistere senza essere passato dal deposito viene atteso con una storia di tracciatore che non c'è. Le due affermazioni non sono compatibili nel caso dei leggendari, e si risolvono con una misura e non con una terza fonte, cioè aprendo un esemplare ricevuto con il verificatore di conformità. La descrizione precedente, del 2026-08-31, resta qui per memoria di come la fonte era catalogata prima di essere letta. La fonte di quarto livello letta quel giorno lo identifica come il servizio di generazione gratuito più diffuso, e dichiara che non consente di scegliere il nome dell'allenatore di provenienza, il quale resta il proprio: ne segue che ogni esemplare così ottenuto è riconoscibile come costruito, e la fonte lo scrive senza attenuazioni. Quella descrizione è però al settembre 2025 e in questo dominio un anno è molto: ciò che manca e che soltanto la fonte diretta può dare è lo stato corrente, cioè se il servizio sia ancora attivo, su quali titoli operi oggi, se il nome dell'allenatore sia ancora fisso, e quali specie e forme copra. L'ultima delle quattro è la domanda che dice se il track serva all'obiettivo o soltanto lo tocchi | GEN |
| Pokemon HOME Checklist, Living Dex e marchi di origine | https://jacs720.github.io/Home-Checklist/ | letta il 2026-08-31, e il modo va dichiarato perché qualifica il grado di fiducia. La pagina è una applicazione a pagina singola e una richiesta HTTP ne restituisce il solo involucro: il contenuto è stato ricavato sondando per costanti il fascio JavaScript compilato, da cui enumerazioni, valori di configurazione ed etichette di interfaccia sono leggibili in chiaro anche dopo la minimizzazione. Ne è venuto il modello dei dati completo, cioè undici marchi di origine fra cui uno dedicato alla terza generazione e trattato nel codice come non ancora ottenibile, undici collezioni di provenienza speciale, quindici profili di collezione predefiniti, quattro livelli di reperibilità di cui uno esplicitamente ipotetico, e l'insieme dei ventitré mitici da evento. Il catalogo delle singole specie non è stato enumerato, perché non compare in chiaro e nessun servizio di dati esterno lo fornisce. La sintesi sta in `poke-ace/poke-ace.md` | ACE, GEN, EVT |
| PRET, Discord | https://discordapp.com/invite/vdTW48Q | la community dei disassemblati e delle decompilazioni, cioè gli autori delle fonti di livello 1 di questo progetto. La struttura dei canali, vista il 2026-08-26, ha una sezione per ciascun disassemblato, cioè pokered, pokecrystal, pokeruby, pokefirered, pokeemerald e i quattro di quarta generazione, più i canali di contribuzione asm2c e git e uno di risorse: ne segue che una domanda sui formati va nel canale del gioco pertinente e non in uno generico. La domanda che il progetto ha in sospeso per loro è la formula esatta di conversione da Stat Experience a Effort Value, che nessuna implementazione pubblica pubblica Stato al 2026-10-05, fuori perimetro: Discord fermo per decisione del proprietario: Invito al Discord PRET. | BRI, SME |
| Glitch City Research Institute, Discord | https://discord.com/invite/EA7jxJ6 | la community che studia i glitch e l'esecuzione di codice arbitrario in generazione 1 e 2, cioè esattamente la tecnica su cui poggia il trasferimento vero invece della clonazione. La domanda in sospeso per loro è se il vettore che PokeTransporter GB usa, cioè l'identificativo interno 0xFC in coda a una squadra di 352 Pokemon, coincida con il punto di ingresso noto come TRAINER 4: è una congettura del progetto e non è verificata | BRI |
| GBAdev, Discord | https://discord.gg/ctGSNxRkg2 | la community dello sviluppo homebrew su Game Boy Advance e della sua toolchain, citata dall'autore di PokeTransporter GB come una delle due risorse che gli hanno permesso di partire senza esperienza sulla piattaforma. La domanda in sospeso per loro è se qualcuno abbia già collaudato il protocollo del cavo contro BGB via TCP, perché è il collaudo che il progetto intende fare e vale sapere in anticipo dove si rompe Stato al 2026-10-05, fuori perimetro: Discord fermo per decisione del proprietario: Invito al Discord GBAdev. | BRI |
| Hex Maniac Advance, Discord | https://discord.com/invite/x9eQuBg | la community dell'editing di ROM di terza generazione, che serve ai due track che toccano Gen 3, cioè la correzione dello zaino di Smeraldo e il lato di destinazione del ponte Stato al 2026-10-05, fuori perimetro: Discord fermo per decisione del proprietario: Invito al Discord Hex Maniac Advance. | BRI, SME |
| Project Pokemon, protocollo Link Gen 1 | https://projectpokemon.org/home/forums/topic/58858-generation-1-link-protocol/ | letto: un gruppo ha costruito un dispositivo che fa da sorgente di clock per il protocollo, ha collaudato su BGB e ha completato scambi via internet fra due Game Boy reali nel 2021; da qui viene la scoperta dell'organizzazione CableClub | BRI |
| Project Pokemon, salvataggio Smeraldo corrotto | https://projectpokemon.org/home/forums/topic/61118-pok%C3%A9mon-emerald-gba-corrupt-save-file/ | letto: su cartuccia contraffatta entrambi gli slot contenevano un salvataggio d'inizio partita e i dati non erano corrotti ma assenti; insegna a distinguere corruzione da perdita, e che la dimensione dichiarata al software di dump cambia ciò che si legge | SME |
| Project Pokemon, algoritmo di generazione degli eventi Gen 3 | https://projectpokemon.org/home/forums/topic/39517-gen-3-event-generation-algorithm-research-10anniv-etc/ | letta il 2026-08-29 e utile per una cosa sola: dice come la conoscenza dei metodi è stata ottenuta, cioè per reverse engineering a partire da campioni raccolti e non da una specifica, il che spiega perché alcuni eventi restino non chiusi e perché la richiesta pubblica di campioni sia il modo in cui quella ricerca avanza. Riporta che il metodo di uno degli eventi dei negozi è stato risolto come variante a semi non ristretti in cui la metà alta del valore di personalità è in or esclusivo con la metà bassa, con l'identificativo dell'allenatore e con quello segreto. Sul dettaglio non è citabile: la forma consolidata della medesima conoscenza è la tabella di PKHeX | EVT |
| Project Pokemon, oggetti nella tasca sbagliata | https://projectpokemon.org/home/forums/topic/64794-pokemon-emerald-items-are-in-the-right-bag-using-the-app-but-when-i-load-it-into-a-cartridge-they-go-in-the-wrong-slots/ | letto, ed è la fonte più utile del livello 5: un editor aveva identificato un salvataggio di Smeraldo come Rubino o Zaffiro, e gli oggetti sono finiti negli slot sbagliati. Da qui il rilevamento automatico del gioco in `emerald_bag_decode.py` | SME |
| PokeCommunity, problema grave dello zaino in Smeraldo | https://www.pokecommunity.com/showthread.php?p=8992088 | letto dagli screenshot dell'utente e NON pertinente: il thread è del 2015 nella sezione di ROM hacking binario, e riguarda uno sprite corrotto della borsa in una modifica del gioco, che fa resettare la console quando si apre lo zaino in battaglia. Non ha nulla a che vedere con la corruzione di un inventario su un salvataggio reale. Era un falso positivo della mia ricerca, e la riga resta solo perché non venga ripescata | SME |
| GBAtemp, salvataggio Smeraldo non scrivibile | https://gbatemp.net/threads/save-failed-on-real-pokemon-emerald.645336/ | letto dagli screenshot dell'utente ed è il thread più importante per il track Smeraldo: su cartuccia genuina il messaggio di salvataggio fallito indica che la memoria di salvataggio sta cedendo, perché quella schermata compare quando vengono rilevati blocchi difettosi sul chip flash. Il consiglio dei rispondenti è dumpare subito il salvataggio finché si carica ancora, con un lettore USB o con l'homebrew GBA Backup Tool su Nintendo DS con flashcart, e ricostruirlo poi da un salvataggio funzionante | SME |
| GBAtemp, scrittura su cartuccia senza batteria | https://gbatemp.net/threads/gba-unlicensed-batteryless-sram-cart-pokemon-emerald-save-writing-issues.681601/ | letto dagli screenshot dell'utente: su una cartuccia di riproduzione senza batteria il salvataggio vive in SRAM da 64 KiB a 0xFC0000, e scriverci un salvataggio da 128 KiB fallisce sempre. La diagnosi che l'autore raggiunge da solo in due giorni è che la firma attesa 0x08012025 non compare nel dump, che è esattamente il controllo che il nostro strumento fa in una riga; PKHeX rifiuta quel dump per dimensione non supportata. Il rimedio indicato è usare una ROM con patch da 64 KiB e un salvataggio da 64 KiB coerente | SME |
| GBAtemp, LDN3 su console modificata | https://gbatemp.net/threads/ryujinx-adds-ldn3-feature-allowing-emulator-users-to-play-online-with-cfw-switch-consoles.622169/ | letto dagli screenshot dell'utente e ha reso poco: è il thread di commento a una notizia del novembre 2022, e la discussione riguarda il confronto fra emulatore e console originale, non l'allestimento. Nessuna testimonianza tecnica sulle schede Wi-Fi, che invece è arrivata dal Discord Pokemon Multiplayer Research | LDN |
| GBAtemp, tutorial sui problemi di salvataggio | https://gbatemp.net/threads/tutorial-fix-all-save-problems-for-pokemon-games-vc-gba.433266/ | letto il 2026-10-05 dalla copia della Wayback Machine (HTTP 200; il sito dal vivo risponde 403) e già in `docs/mappa-fonti/gbatemp-vc-save.md`: la prima parte modifica la ROM .gba per poter salvare nei CIA (stringa `D0 88 8D 83 42`), la seconda toglie il messaggio di salvataggio corrotto con offset per Rubino, Zaffiro e Smeraldo in inglese e francese; nei commenti si chiedono gli offset per Rosso Fuoco e Verde Foglia senza ricevere risposta | SME |
| insideGadgets | https://shop.insidegadgets.com/product/gbxcart-rw/ | il produttore del lettore usato dal track Smeraldo, con la documentazione del prodotto | SME, BRI, BAT |
| insideGadgets, canale di assistenza su Discord | https://discord.gg/YQ5Bkzy | esportato il 2026-08-31 e letto per filtri il 2026-09-01: cinquantaquattromilasettecentocinquantuno messaggi, dai quali sono state estratte le testimonianze su cui poggia il runbook della batteria. È la fonte di ciò che nessuna documentazione di prodotto scrive, perché nessun produttore documenta i modi in cui il proprio strumento distrugge un dato. Quattro risultati vanno nominati. Il trabocchetto di tensione: nella revisione in cui la tensione è controllata dal software l'interfaccia parte a tre virgola tre volt, e inserire una cartuccia di seconda generazione in quella condizione cancella il salvataggio anche senza premere il pulsante di connessione, con un rimedio che è una sequenza e non un'impostazione. La soglia di ritenzione della memoria, fra uno virgola otto e due volt, che trasforma la diagnosi da nozione in misura. La prova per sapere se la pila tenga ancora, cioè salvataggio nuovo, spegnimento, cinque minuti di attesa e riaccensione. E la sequenza in tre passi per rimettere in ordine l'orologio della seconda generazione dopo la sostituzione. Sul track Smeraldo risponde inoltre alla domanda aperta sui driver del convertitore seriale: su Windows sono inclusi soltanto in alcune versioni, e la firma del problema è il punto esclamativo giallo nella gestione dispositivi | BAT, SME, BRI |
| reddit r/Gameboy | https://www.reddit.com/r/Gameboy/ | hardware, riparazioni, lettori di cartucce; non leggibile automaticamente | SME, BRI |
| reddit r/3dshacks | https://www.reddit.com/r/3dshacks/ | modding del 3DS e problemi di installazione; non leggibile automaticamente Stato al 2026-10-05, strumento o sito generico: Pagina principale della sottocomunità r/3dshacks, nessun testo da leggere come fonte. | 3DS |
| reddit r/PokemonROMhacks | https://www.reddit.com/r/PokemonROMhacks/ | ROM hacking e strumenti su Gen 3; non leggibile automaticamente Stato al 2026-10-05, strumento o sito generico: Pagina principale della sottocomunità r/PokemonROMhacks, nessun testo da leggere come fonte. | BRI, SME |
| reddit r/PokemonHome, thread indicato dall'utente | https://www.reddit.com/r/PokemonHome/s/DrfatG6MJW | LETTO il 2026-09-07 con `tools/fetch-reddit.py`, dopo aver risolto il collegamento breve con un inseguimento dei reindirizzamenti che restituisce l'identificativo `1vynvjy`. Indicato il 2026-08-28 come contesto dell'obiettivo di collezione, e il contenuto lo conferma senza aggiungere tecnica: è l'annuncio di un utente che dichiara di avere portato tutte e milleventicinque le specie nel deposito, con ventotto commenti quasi tutti di congratulazioni. La sola cosa operativa che porta è il meccanismo con cui la comunità risolve una specie che non si può ottenere, cioè il prestito con restituzione fra due depositi, mostrato su Zarude: non riempie una casella in modo stabile e non sostituisce una via di produzione, ma è un canale che il progetto non aveva registrato. Il valore vero della corsa sta nei due post che questo rinvia, registrati nelle due righe seguenti | EVT |
| reddit r/PokemonHome, come si riconosce un esemplare costruito | https://www.reddit.com/r/PokemonHome/comments/12vvhbk/ | letto il 2026-09-07, raggiunto in due passi di rinvio dal thread precedente attraverso le regole del canale. È la fonte più utile della corsa e tocca direttamente il perimetro di questo progetto, perché descrive dal di fuori i criteri con cui la comunità giudica un esemplare. Quattro cose vanno registrate. La prima è che l'unica prova positiva di legittimità è il contrassegno del gioco in realtà aumentata o quello di provenienza recente dal deposito, mentre il marchio di origine non prova nulla: ne segue che nessun esemplare prodotto da noi potrà mai essere dimostrato legittimo, e che la domanda corretta non è se sembri legittimo ma se sia conforme. La seconda è un rilevatore che l'utente possiede già e non sapeva di avere: se il deposito rifiuta di far scambiare un esemplare, il deposito lo ha già classificato come costruito, quindi la scambiabilità è una misura gratuita e ripetibile. La terza è la caratterizzazione del rischio, che differisce da quella della politica ufficiale già registrata: secondo l'autore l'esito più probabile non è la sospensione ma la trasformazione in uovo guasto. La quarta è l'elenco dei segnali di allarme, che è una lista di spunta applicabile ai nostri lotti: sei valori individuali perfetti, identificativo nullo o nome di allenatore sospetto, fiocchi in eccesso o mancanti rispetto al gioco di origine, lucentezza dove era vietata, mosse o abilità impossibili, e luogo di primo incontro uguale al primo luogo indicizzato nei file del gioco | EVT, ACE, GEN |
| reddit r/PokemonHome, regole del canale | https://www.reddit.com/r/PokemonHome/comments/15o0lv6/ | letto il 2026-09-07 come nodo intermedio della corsa. Non porta contenuto tecnico ma è il raccoglitore che rinvia alla guida della riga precedente, ed è la prova sul campo della premessa dello strumento: il nodo di partenza non conteneva nulla di utile e il valore stava a due passi di distanza nel grafo dei rinvii | EVT |
| Arctic Shift, archivio pubblico di Reddit | https://arctic-shift.photon-reddit.com | la settima via della regola sulle fonti non recuperabili, adottata il 2026-09-07 e provata contro il servizio reale. Successore di Pushshift, conserva una copia dei contenuti pubblici di Reddit e ne espone di propria iniziativa un'interfaccia programmatica documentata, senza credenziali. Sblocca da sola tutte le voci Reddit di questo registro, che dal 2026-08-25 erano catalogate e non lette. Le due debolezze sono strutturali e dichiarate: ha latenza, quindi un post recente può mancare e la sua assenza non prova che non esista; e conserva ciò che su Reddit è stato cancellato, quindi l'identificativo dell'autore viaggia accanto al contenuto perché una richiesta di cancellazione mirata resti eseguibile. Lo strumento che la percorre è `tools/fetch-reddit.py` | tutti |
| tswann89, elenco dei produttori noti di esemplari costruiti | https://tswann89.github.io/PokemonSV/blacklist | letta il 2026-10-05: la pagina carica un foglio Google pubblico che esportato in CSV (HTTP 200) dà 2136 righe con nome dell'allenatore, identificativo e motivo (Hacking 1591, Cloning 293, Scammer 197, Illegitimate 52, Injected Raid 3) e un nome utente Discord, che non va copiato nel repository. Resta da fare il confronto con la coppia di identificativi scelta il 2026-09-04, che questa lettura non ha eseguito | EVT |

### Archivi di salvataggi contribuiti, letti il 2026-09-02

Questi archivi entrano nel registro perché ADR-024 lo prescrive: ogni salvataggio impiegato va registrato con la propria provenienza e il proprio livello, e la parola scaricato copre cose che non si somigliano. Stanno al livello cinque e non oltre, perché in tutti e quattro i casi il contenuto è caricato da singoli utenti senza revisione: la piattaforma che li ospita può essere autorevole su altro e non lo è su questi file, e la descrizione che accompagna un caricamento è una dichiarazione del suo autore, non un dato verificato.

Ciò che rende questi archivi utilizzabili non è la loro autorevolezza ma la verificabilità del loro contenuto, che è una proprietà diversa: un salvataggio si apre, si verificano le sue somme di controllo, si censisce il suo deposito e si giudica ciascun esemplare, e alla fine di quel percorso si sa che cosa si ha in mano indipendentemente da chi lo ha caricato. Lo strumento che esegue i primi tre passi è `tools/verifica-salvataggi.py` e l'esito sulla raccolta corrente sta in `pokedex-home-completo/CENSIMENTO-SALVATAGGI.md`; il quarto resta di PKHeX.

| Luogo | URL | Ambito | Track |
|---|---|---|---|
| Project Pokemon, salvataggi contribuiti dagli utenti | https://projectpokemon.org/home/files/category/195-user-contributed-saves/ | la categoria da cui viene la maggior parte della raccolta del 2026-09-02, cioè undici caricamenti fra salvataggi di Game Boy Advance, Nintendo DS, Nintendo 3DS e Pokemon Box su GameCube. Il caricamento più rilevante per questo progetto è un Pokedex cromatico completo di prima, seconda e terza generazione, dichiarato dal suo autore come ottenuto in emulazione con manipolazione del generatore pseudocasuale nel 2024: verificato il 2026-09-02 che i trecentonovanta esemplari sono tutti cromatici, tutti leggibili in forma canonica e coprono trecentottantacinque specie distinte. Il secondo per rilevanza è un salvataggio di Pokemon Box dichiarato contenere tutto ciò che in terza generazione si può ancora ottenere legittimamente, esemplari ombra e distribuzioni comprese: la sua somma di controllo torna, il censimento del suo deposito non è ancora fatto | PKD, EVT |
| Forum Community, salvataggi della serie principale | https://pokemon.forumcommunity.net/?t=63088833 | otto salvataggi in lingua italiana, da Rosso Fuoco a UltraSole, dichiarati con storia completata, Pokedex completo e valori massimizzati. Verificato il 2026-09-02 che tutti e otto sono integri e del gioco dichiarato; la dichiarazione sui valori massimizzati è coerente con esemplari costruiti e non ottenuti giocando, quindi questi salvataggi valgono come banco di prova dei formati e non come sorgente di esemplari | PKD |
| PokeWorld WiFi, salvataggi di quarta e quinta generazione | https://pokeworldwifi.forumfree.it/?t=64753881 | tre salvataggi italiani, due di Sinnoh e uno di Unima, con la descrizione di ciò che resta da catturare in ciascuno. Il salvataggio di Diamante dichiara Manaphy e il Jirachi del canale televisivo nella seconda scatola, che è interessante perché quel Jirachi è la sola voce del catalogo degli eventi che il nostro generatore dichiara fuori portata. Verificato il 2026-09-02 che i tre file sono integri e riconosciuti come Diamante o Perla i primi due e come i seguiti di Unima il terzo | PKD, EVT |
| Pokemon Chat, salvataggio di Rosso Fuoco | https://pokemonchat.forumcommunity.net/?t=56987893 | un solo salvataggio, dichiarato iniziato nel 2010 e completato senza trucchi tranne alcune eccezioni che il suo autore elenca, fra cui un esemplare con statistiche impossibili. Verificato il 2026-09-02: integro, Rosso Fuoco, allenatore con centosettantotto ore di gioco, duecentottantatre esemplari nel deposito di cui centonove cromatici e tredici uova. È il salvataggio della raccolta che più somiglia a una partita vera, e l'autore dichiara i propri interventi invece di tacerli, che è la ragione per cui è citabile | PKD |
| r/PokemonHome, il foglio del living dex | https://www.reddit.com/r/PokemonHome/s/1BqkNHm7xT | la discussione che indica il foglio di calcolo comunitario del living dex, ed è il livello di dettaglio che questo progetto vuole raggiungere fino alla specie 1025 Stato al 2026-10-05, letta ora: Il link breve porta al post 1eqm84y (Arctic Shift): guida con foglio Google del living dex di tutte le forme, revisione di quello di u/paperninja-, per regione, con colonne Box, Bank e Home; aggiornamenti futuri annunciati per versioni esclusive. | PKD |
| Foglio del living dex, in sola lettura | https://docs.google.com/spreadsheets/u/0/d/1fW_BE208ziLMgFlvS-k2XyLulo_GztxcznAfgElGSQ4/htmlview?pli=1 | il foglio comunitario che elenca le voci da possedere; scaricato in locale come `_notes/fonti/consegne/spreadsheets-home/LivingDex Spreadsheet.xlsx` | PKD |
| r/PokemonHome, discussione sul foglio | https://www.reddit.com/r/PokemonHome/s/A5mNdvHcE4 | la discussione da cui il foglio è stato raggiunto, consegnata come schermate dalla 43 alla 47 | PKD |
| r/PokemonHome, i Pokemon di N | https://www.reddit.com/r/PokemonHome/s/YDb38ZFGLJ | l'elenco dei Pokemon del personaggio N di quinta generazione, che sono una categoria a sé con identificativi propri; consegnata come schermate dalla 71 alla 75 | PKD, EVT |
| r/PokemonHome, monarium | https://www.reddit.com/r/PokemonHome/s/7y8hlCDBxZ | la discussione in cui l'autore presenta lo strumento di gestione del living dex; consegnata come schermate dalla 56 alla 69 | PKD |
| r/PokemonHome, informazioni tecniche | https://www.reddit.com/r/PokemonHome/s/00gpFvJHo4 | discussione tecnica sul deposito, consegnata come schermate dalla 76 alla 101, ancora da spogliare | PKD |
| r/PokemonHome, la chiusura della banca | https://www.reddit.com/r/PokemonHome/s/5KIb8SiyWK | discussione sulla chiusura del servizio con altri collegamenti nei commenti, consegnata come schermate dalla 102 alla 111; da spogliare, e i collegamenti nei commenti sono debito di lettura dichiarato | PKD, 3DS |
| Lista di controllo per la chiusura della banca, versione 0.5 | https://docs.google.com/spreadsheets/d/14QTf2q3rRFlaIqHxigfFyKiKZdL9o6uc_bQE-OtOTwk/edit?gid=1932480820 | foglio comunitario che elenca tutto ciò che va fatto prima della chiusura del servizio; scaricato in locale come `_notes/fonti/consegne/spreadsheets-home/Bank Closing all possible things checklist V0.5.xlsx` | PKD, 3DS |
| Foglio del living dex, scheda di lavoro | https://docs.google.com/spreadsheets/d/1fW_BE208ziLMgFlvS-k2XyLulo_GztxcznAfgElGSQ4/edit?gid=673849431 | la stessa cartella già registrata in sola lettura, aperta però su una scheda precisa; l'identificativo della scheda fa parte dell'indirizzo e va conservato, perché una cartella di calcolo con più schede non è un documento solo Stato al 2026-10-05, letta ora: Esportato in CSV il foglio con gid 673849431: è la scheda di Paldea, 135 righe (Dex 906-1025 più forme paldee), scatole 46-50, con colonne Sesso, GMax, Esclusiva, Bank, Home, Forma. | PKD |
| r/PokemonHome, dai giochi derivati a quelli principali | https://www.reddit.com/r/PokemonHome/s/2mcgR0kgev | consegnata come schermate dalla 122 alla 132 il 2026-09-07, e tocca precisamente la categoria su cui il censimento del medesimo giorno ci ha trovati ciechi, cioè le consegne che non lasciano una carta. Nomina come canali verso i giochi principali il Mondo dei Sogni, chiuso nel 2014, la serie Ranger con l'uovo di Manaphy, Colosseum e XD con il fiocco che si ottiene soltanto purificando un esemplare ombra, il cercatore in realtà aumentata, Battle Revolution con tre esemplari in omaggio, e i due programmi di deposito su console domestica. È materiale di community e vale come indicazione di dove guardare, non come fonte verificata: ciascun canale va poi confermato sul censimento o sulla base dei doni | EVT, PKD |
| r/PokemonHome, elenco degli eventi ancora disponibili | https://www.reddit.com/r/PokemonHome/comments/1i3ikns/list_of_still_available_event_and_unique_pok%C3%A9mon/ | consegnata come schermate dalla 136 alla 147 il 2026-09-07 e non ancora presente nel registro. È un elenco compilato dalla community degli eventi e degli esemplari unici tuttora ottenibili, quindi una fonte sulla ottenibilità e non sulla esistenza: serve al controllo incrociato opposto a quello di Serebii, che dice che cosa è esistito, perché questa dice che cosa è ancora raggiungibile. Da spogliare e confrontare con la partizione fra ciò che scade e ciò che non scade | EVT, PKD |
| Foglio del catalogo per coppia di sessi | https://www.reddit.com/r/PokemonHome/comments/1djbdm0/ | definisce operativamente il profilo detto dell'arca, cioè un esemplare per ciascuno dei due sessi di ogni specie e di ogni forma, e conferma per via indipendente le 63 configurazioni della specie il cui dolcetto non è un campo della forma | PKD |
| Foglio della collezione con sei tracciatori | https://www.reddit.com/r/PokemonHome/comments/xp1ise/ | tiene insieme catalogo vivente, esemplari di taglia massima, marchi di origine, marchi ordinari, fiocchi e sfere: è la prima fonte che enumeri gli assi nella stessa forma in cui il progetto li ha ricostruiti, e li enumera quattro anni prima | PKD |
| Doni di quarta e quinta generazione dal servizio ricostruito | https://www.reddit.com/r/wiimmfi/comments/fugd8l/ | l'elenco per titolo dei doni che l'autore dichiara di avere ricevuto cambiando i server dei nomi sulla console, con 1384 commenti che lo aggiornano e due testimonianze del 2026-09-07 che dichiarano il canale ancora attivo; comprende due doni mai distribuiti ufficialmente. Risponde in parte al primo dei quattro passi del capitolo sulla produzione dentro il gioco | PKD, EVT |

## Il corpus della collezione: centosettantuno fonti da un solo post di raccolta

Questa sezione ha una forma diversa dalle precedenti e la ragione va detta prima delle righe. Le altre sezioni sono ordinate per affidabilità, perché quello è il criterio con cui si decide chi ha ragione quando due fonti si contraddicono. Questa è ordinata per argomento, perché nasce da un corpus unico e la sua tassonomia esisteva già: le voci vengono tutte dal medesimo post di raccolta, e i cluster sono le intestazioni che il suo autore ha scelto. Conservarli invece di rifonderli nei cinque livelli ha due vantaggi che non sono di comodo. Il primo è che restano confrontabili con la fonte, quindi chi verifica risale a colpo d'occhio. Il secondo è che una tassonomia scritta da chi conosce il dominio è quasi sempre migliore di una inventata da chi lo sta imparando. Il livello di affidabilità non si perde, e sta nella seconda colonna di ogni riga.

La provenienza. È il post `https://www.reddit.com/r/PokemonHome/comments/1vtj5hf/`, seconda versione di una guida alle collezioni nel deposito scritta da El_Boosty il 2026-08-20, che l'utente ha consegnato il 2026-09-08 come radice da spogliare. Il post dichiara esso stesso di essere una raccolta di collegamenti e non un testo, il che lo rende il caso ideale per il lettore ricorsivo: leggere il solo nodo di partenza significherebbe leggere l'indice credendo di aver letto il libro. La corsa ha attraversato in ampiezza il grafo dei rinvii fino alla profondità uno, producendo ottocentodiciassette nodi e novecentosessantadue archi, di cui sessantacinque post scaricati e trentasei pagine esterne ridotte a testo; trecentoquarantasette elementi restano non raggiunti perché oltre il tetto di profondità, dichiarati come tali e ripresi da un rilancio senza rifare il resto.

Il censimento completo, con la corsa da cui viene e l'esito di ciascun collegamento, sta in `pokedex-home-completo/CENSIMENTO-FONTI-COLLEZIONE.md` e nella sua tabella `pokedex-home-completo/data/fonti-collezione.csv`, ed è generato da `tools/censimento-fonti-reddit.py`. Quel documento e questa sezione non sono ridondanti e vale dire in che cosa differiscono: là ogni riga porta l'esito tecnico della corsa, cioè se la fonte sia stata scaricata, catalogata con un motivo o non raggiunta; qui ogni riga porta il livello di affidabilità, che è un giudizio nostro e non un dato della corsa. Il primo si rigenera, il secondo si cura.

Il livello è assegnato per host da una tabella dichiarata dentro lo strumento invece che a mano riga per riga, e la scelta è deliberata: una classificazione fatta a mano su centosettantuno voci è incoerente per costruzione, perché la stessa fonte riceve livelli diversi a venti righe di distanza. Scritta in un posto solo la si può contestare, e una riga sbagliata si corregge una volta e il censimento si rigenera. Resta un limite dichiarato: il livello è una proprietà della fonte e non del suo contenuto, quindi un host che ospiti cose di natura diversa riceve il livello più prudente fra quelli plausibili e la sua voce va guardata a mano prima di essere citata.

Che cosa questo corpus aggiunge al progetto, detto senza gonfiarlo. La maggior parte delle voci riguarda il come ottenere giocando ciò che noi stiamo producendo, quindi non serve ai generatori ma serve alla domanda che li governa, cioè quali esemplari esistano e quali caselle vadano riempite. Tre cluster toccano invece direttamente il lavoro in corso: quello sulla chiusura della banca, che è il vincolo temporale dell'intero progetto; quello sulle liste trasversali, che porta enumerazioni da confrontare con le nostre; e quello sull'esecuzione di codice e la manipolazione del generatore, che è la stessa materia del track sulla generazione. Le voci di quei tre vanno lette per prime, e le altre restano catalogate finché una domanda non le chiama.

Due voci vanno segnalate a parte perché l'utente le aveva già procurate a mano prima che la corsa esistesse, e ritrovarle qui è una conferma della loro rilevanza e non una duplicazione. Il foglio di calcolo della sfida al catalogo padrone è salvato in locale come `_notes/fonti/consegne/spreadsheets-home/Pokémon Master Dex and Retro Dex Challenges.xlsx`. Il post sulla tabella della connettività compare nel corpus nella forma del collegamento di condivisione, e il suo identificativo canonico è `1siu40m`.

### Le fonti con un livello

| Cluster | Liv | Che cosa documenta | URL |
|---|---|---|---|
| Preambolo | 5 | post. Titolo della fonte: Guide on Pokemon Home Collections, di El_Boosty | https://www.reddit.com/r/PokemonHome/comments/1laqzce/guide_on_pokemon_home_collections/ |
| 1) Dex completions | 4 | LETTA il 2026-09-08 su consegna dell'utente come schermate, dopo che la corsa l'aveva mancata con un rifiuto della sfida anti-bot. È la definizione canonica dei quattro tipi di catalogo vivente, che il post di raccolta cita tre volte con tre ancore diverse e che è un solo documento. Il catalogo di forma vivente comprende forme regionali, pre-evoluzioni, differenze di forma e differenze di sesso; la sua versione ridotta toglie il sesso; il catalogo vivente semplice tiene le sole forme regionali e le pre-evoluzioni; il catalogo delle forme finali tiene le forme regionali e ogni specie alla sua ultima evoluzione. Il sesso è dunque l'asse che distingue il primo dal secondo, ed è la risposta alla domanda per cui la fonte era stata cercata. La pagina porta inoltre due dati che il progetto non aveva: il deposito è alla versione quattro e supporta i due titoli usciti dopo la nona generazione, e la decorazione di Alcremie vi è contata quarantasette e non nove né sessantatré | PKD |
| 1) Dex completions | 5 | Noah's Ark Dex - male/female of every pokemon. Titolo della fonte: I made a Noah's Ark Google Sheet Checklist so you don't have to!, di verified-skelly | https://www.reddit.com/r/PokemonHome/comments/1djbdm0/i_made_a_noahs_ark_google_sheet_checklist_so_you/ |
| 1) Dex completions | 5 | Origin Dex challenge - every pokemon from its original generation. Titolo della fonte: The Origin Living Dex challenge, di Faraknights | https://www.reddit.com/r/PokemonHome/comments/1h5p13d/the_origin_living_dex_challenge/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1&utm_content=share_button |
| 1) Dex completions / Reddit | 5 | My living Origin Dex: Every Pokemon from its original game, plus oddities and events. Cloned Giveaway at the end!, di IzzybearThebestdog | https://www.reddit.com/r/PokemonHome/comments/1jmep9q/my_living_origin_dex_every_pokemon_from_its/ |
| 1) Dex completions / Pokemon Collection Trackers | 5 | Pokemon Home living dex list. Titolo della fonte: Pokemon Home COMPLETE Living Dex List, di rquinain | https://www.reddit.com/r/PokemonHome/comments/f3uaxj/pokemon_home_complete_living_dex_list/ |
| 1) Dex completions / Pokemon Collection Trackers | 3 | Suppereffective now different URL. Titolo della fonte: SuperEffective - Pokédex Tracker, News & more | https://classic.pokepc.net/ |
| 1) Dex completions / Pokemon Collection Trackers | 3 | Pokedextracker | https://pokedextracker.com/ |
| 1) Dex completions / Pokemon Collection Trackers | 4 | Austin John's tracker. Titolo della fonte: Pokemon Home Organizer - Austin John Plays | https://www.austinjohnplays.com/pokemonhome |
| 1) Dex completions / Pokemon Collection Trackers | 5 | Reddit user xtokri's customizable tracker. Titolo della fonte: Got frustrated with existing living-dex trackers, so I built one, di xtokri | https://www.reddit.com/r/PokemonHome/comments/1st10p1/got_frustrated_with_existing_livingdex_trackers/ |
| 1) Dex completions / Pokemon Collection Trackers | 5 | Reddit user Thundrosaur's Pokemon collection spreadsheet. Titolo della fonte: Pokémon Collection Spreadsheet, di Thundrosaur | https://www.reddit.com/r/PokemonHome/comments/xp1ise/pok%C3%A9mon_collection_spreadsheet/ |
| 1) Dex completions / Pokemon Collection Trackers | 3 | Up to date GO Dex tracker | https://godex.site/collection/90977 |
| 1) Dex completions / Gen 1 | 5 | Original Region Guides: Gen 1, di electroswingmix | https://www.reddit.com/r/PokemonHome/comments/1p0hzxn/original_region_guides_gen_1/ |
| 1) Dex completions / Gen 1 | 5 | Flying trainer glitch for all Gen 1 Pokemon with your OT. Titolo della fonte: [Guide] Getting ANY Pokémon you want in generations 1 through 3: Generation 1 (Part 1 of 3), di UW_Unknown_Warrior | https://www.reddit.com/r/pokemon/comments/49r66o/guide_getting_any_pok%C3%A9mon_you_want_in_generations/ |
| 1) Dex completions / Gen 1 | 5 | Map of possible encounters with flying trainer glitch. Titolo della fonte: This is a map of all the different pokemon you can encounter using the Mew glitch in R/B/Y., di LanAkou | https://www.reddit.com/r/pokemon/comments/48bflq/this_is_a_map_of_all_the_different_pokemon_you/ |
| 1) Dex completions / Gen 2 | 5 | Original Region Guides: Gen 2, di electroswingmix | https://www.reddit.com/r/PokemonHome/comments/1p362dn/original_region_guides_gen_2/ |
| 1) Dex completions / Gen 2 | 5 | Swarm manipulation GSC. Titolo della fonte: How to find Swarms, di Chamale | https://www.reddit.com/r/Pokemonguide/comments/7b07f6/how_to_find_swarms/ |
| 1) Dex completions / Gen 2 | 5 | Roamers GSC. Titolo della fonte: How to find Raikou, Suicune, and Entei: A mathematically optimal guide, updated and corrected, di Chamale | https://www.reddit.com/r/Pokemonguide/comments/7c2kcf/how_to_find_raikou_suicune_and_entei_a/ |
| 1) Dex completions / Gen 2 | 5 | Headbutt calculator GSC. Titolo della fonte: A tool for finding the right Headbutt Tree when looking for rare encounters, di TShadowKnight | https://www.reddit.com/r/pokemon/comments/72tbz7/a_tool_for_finding_the_right_headbutt_tree_when/ |
| 1) Dex completions / Gen 2 | 5 | Unown's last appearance and how to find all 28 forms, di TechnoTrainer | https://www.reddit.com/r/pokemon/comments/odmwcb/unowns_last_appearance_and_how_to_find_all_28/ |
| 1) Dex completions / Gen 3 | 5 | Original Region Guides: Gen 3, di electroswingmix | https://www.reddit.com/r/PokemonHome/comments/1vphi1w/original_region_guides_gen_3/ |
| 1) Dex completions / Gen 3 | 5 | National Dex Guide for RSE. Titolo della fonte: How to complete your Pokédex in generation 3 (Ruby/Sapphire/Fire Red/Leaf Green/Emerald), di Poison-Powder | https://www.reddit.com/r/Pokemonguide/comments/l0bwym/how_to_complete_your_pok%C3%A9dex_in_generation_3/ |
| 1) Dex completions / Gen 3 | 5 | Generation 3 Feebas Guide (also applies to Gen 4), di flipflipshift | https://www.reddit.com/r/pokemon/comments/lettfp/generation_3_feebas_guide_also_applies_to_gen_4/?utm_source=share&utm_medium=ios_app&utm_name=iossmf |
| 1) Dex completions / Gen 3 | 2 | Berry glitch Zigzagoon | https://bulbapedia.bulbagarden.net/wiki/Berry_glitch |
| 1) Dex completions / Gen 3 | 5 | Gen 3 Check: Pokémon you need to have in Pokémon HOME, di Dararakz | https://www.reddit.com/r/PokemonHome/comments/1p06clm/gen_3_check_pok%C3%A9mon_you_need_to_have_in_pok%C3%A9mon/ |
| 1) Dex completions / Gen 3 | 3 | Arbitrary Code Execution RSE for past events. Titolo della fonte: Pokemon Emerald ACE · GitHub | https://gist.github.com/claydolwithexplosion/017f1784deebcd118b61d3ad917edb3c |
| 1) Dex completions / Gen 4 | 5 | National Dex Guide for Platinum. Titolo della fonte: I've written the most comprehensive guide ever to completing the National Dex in Platinum, di big_bill_wilson | https://www.reddit.com/r/pokemon/comments/oyjuy7/ive_written_the_most_comprehensive_guide_ever_to/ |
| 1) Dex completions / Gen 4 | 2 | HGSS bug catching contest | https://bulbapedia.bulbagarden.net/wiki/Bug-Catching_Contest |
| 1) Dex completions / Gen 4 | 5 | Gen 4 Check: Pokémon you need to have in Pokémon HOME, di Dararakz | https://www.reddit.com/r/PokemonHome/comments/1pd8ve9/gen_4_check_pok%C3%A9mon_you_need_to_have_in_pok%C3%A9mon/ |
| 1) Dex completions / Gen 4 | 5 | Level 1 (shiny) Sinjoh ruins legendaries. Titolo della fonte: How did I get a low level Giritina? Here is a step by step guide so you too can get all the gen 4 and gen 5 event Pokemon! , di BoxLongjumping1067 | https://www.reddit.com/r/PokemonHGSS/comments/1hy3b12/how_did_i_get_a_low_level_giritina_here_is_a_step/ |
| 1) Dex completions / Gen 4 | 5 | HGSS Slugma, Mareep & Wooper special eggs. Titolo della fonte: TIL you can get a Slugma, Wooper and Mareep egg in Violet City right at the start of HGSS, di Merman101 | https://www.reddit.com/r/pokemon/comments/lwdw9o/til_you_can_get_a_slugma_wooper_and_mareep_egg_in/ |
| 1) Dex completions / Gen 5 | 2 | Dream radar Pokemon | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Dream_Radar |
| 1) Dex completions / Gen 5 | 2 | Hidden Grotto | https://bulbapedia.bulbagarden.net/wiki/Hidden_Grotto |
| 1) Dex completions / Gen 5 | 2 | B2W2 Pass Power | https://bulbapedia.bulbagarden.net/wiki/Entralink#Pass_Powers |
| 1) Dex completions / Gen 5 | 2 | N's Pokemon | https://bulbapedia.bulbagarden.net/wiki/N%27s_Pok%C3%A9mon |
| 1) Dex completions / Gen 6 | 5 | Vivillon Pattern 3DS Guide. Titolo della fonte: Reminder: You can set the Vivillon pattern of your game by changing your region before start!, di Starfighter-Suicune | https://www.reddit.com/r/pokemon/comments/7blfqr/reminder_you_can_set_the_vivillon_pattern_of_your/ |
| 1) Dex completions / Gen 7 | 2 | Totem Pokemon | https://bulbapedia.bulbagarden.net/wiki/Totem_Pok%C3%A9mon |
| 1) Dex completions / Gen 7 | 2 | Island scan | https://bulbapedia.bulbagarden.net/wiki/QR_Scanner#Island_Scan |
| 1) Dex completions / Gen 7 | 2 | Surf Pikachu - can be shiny hunted | https://bulbapedia.bulbagarden.net/wiki/Surfing_Pikachu#Pok%C3%A9mon_Ultra_Sun_and_Ultra_Moon |
| 1) Dex completions / Gen 8 | 2 | GMax Pokemon. Titolo della fonte: Pokémon Sword & Shield - Gigantamax Forms | https://www.serebii.net/swordshield/gigantamax.shtml |
| 1) Dex completions / Gen 8 | 5 | Alcremie Guide. Titolo della fonte: Guide for Alcremie in Scarlet/Violet., di Far-Board8733 | https://www.reddit.com/r/PokemonScarletViolet/comments/18p237c/guide_for_alcremie_in_scarletviolet/ |
| 1) Dex completions / Gen 9 | 2 | Titan mark Pokemon. Titolo della fonte: Pokémon Scarlet & Violet - Titan Pokémon | https://www.serebii.net/scarletviolet/titanpokemon.shtml |
| 1) Dex completions / Gen 9 | 2 | Mighty mark Pokemon. Titolo della fonte: Pokémon Scarlet & Violet - Tera Raid Battle Events | https://serebii.net/scarletviolet/teraraidbattleevents.shtml |
| 1) Dex completions / Gen 9 | 3 | SV sandwich simulator | https://cecilbowen.github.io/pokemon-sandwich-simulator/ |
| 1) Dex completions / Spinoffs | 2 | List of purfified shadow Pokemon from XD/Colosseum | https://bulbapedia.bulbagarden.net/wiki/List_of_Shadow_Pok%C3%A9mon |
| 1) Dex completions / Spinoffs | 5 | AlphaDex Pokemon. Titolo della fonte: AlphaDex, part 3, di Roval3 | https://www.reddit.com/r/PokemonHome/comments/1py3n1f/alphadex_part_3/ |
| 1) Dex completions / Spinoffs | 2 | Overview of possible titles for Pokemon Champions. Titolo della fonte: Pokémon Champions - Pokémon Titles | https://www.serebii.net/pokemonchampions/pokemontitles.shtml |
| 1) Dex completions / Overall lists for multiple generations | 5 | LETTA il 2026-09-08, e la cartella di calcolo che il post rende pubblica è stata scaricata con una richiesta locale in `_notes/fonti/consegne/2026-09-08-foglio-scambi-e-doni-greenpangolin17.xlsx`. Autorevole su che cosa esista come scambio in gioco, dono, uovo ed esemplare interagibile, con allenatore e soprannome di ciascuno: ottocentouno voci su quattro schede, di cui settantaquattro sui giochi derivati e cinquantasei sui giochi di deposito, che sono la parte a via chiusa e la materia del controllo all'indietro di ADR-049. La sintesi è in `pokedex-home-completo/STUDIO-06-le-enumerazioni-trasversali.md`. Titolo della fonte: I made a spreadsheet/checklist of all the in-game trades/gift pokemon/interactable pokemon in all the games, di greenpangolin17 | https://www.reddit.com/r/PokemonHome/comments/17rt8yo/i_made_a_spreadsheetchecklist_of_all_the_ingame/ |
| 1) Dex completions / Overall lists for multiple generations | 5 | LETTA il 2026-09-08, con la cartella di calcolo scaricata in `_notes/fonti/consegne/2026-09-08-foglio-ingame-events-chaboijish.xlsx`. Autorevole sull'enumerazione degli esemplari da evento interno al gioco, cioè millequattrocentocinquantotto voci più duecentotrentotto scambi, di cui novecentottantasei da titoli la cui via verso il deposito passa dalla banca. Sono in grandissima parte incontri ordinari, che per ADR-049 non si producono: entrano nella lista di spunta e non nella coda. Titolo della fonte: New checklist for Collectors! Every In-Game Event Pokemon!, di ChaBoiJish | https://www.reddit.com/r/pokemontrades/comments/18y648l/new_checklist_for_collectors_every_ingame_event/ |
| 1) Dex completions / Overall lists for multiple generations | 5 | LETTA il 2026-09-08. Non porta una enumerazione ma una conferma indipendente di quali classi la comunità riconosca come rare, e sono le due che il progetto ha in coda: i leggendari al livello cinque del sondatore dei sogni e i tre del tempo e dello spazio al livello uno dalle rovine di Sinjoh. Titolo della fonte: Rarest pokemon to have, di Dependent_Relief_652 | https://www.reddit.com/r/PokemonHome/comments/1flidyg/rarest_pokemon_to_have/ |
| 1) Dex completions / Overall lists for multiple generations | 2 | LETTA il 2026-09-08 con una richiesta locale, e salvata in `_notes/fonti/consegne/2026-09-08-bulbapedia-differenze-di-sesso.html`. È la fonte che enumera una per una le centodue specie con differenze di sesso visibili, più la forma di Hisui di Sneasel che sta fuori tabella: chiude la voce aperta il 2026-09-07 su quale fonte usare, e concorda con il foglio comunitario senza alcuna divergenza nei due versi. Lo strumento è `tools/enumera-differenze-sesso.py` e il documento `pokedex-home-completo/DIFFERENZE-DI-SESSO.md` | https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_with_gender_differences |
| 1) Dex completions / Overall lists for multiple generations | 5 | LETTA il 2026-09-08 nel corpo e non nella guida collegata. È la fonte da cui discende la scheda dei sottolivellati della lista di controllo che l'utente ha su disco, che la accredita per nome, ed è autorevole su quali esemplari sottolivellati esistano e con quale probabilità: un livello inferiore a quello di evoluzione non si ricrea in un altro titolo, quindi quell'asse si perde con la via che lo produceva. Titolo della fonte: A guide to underleveled Pokemon, di Pikmin34 | https://www.reddit.com/r/pokemon/comments/hhlm8k/a_guide_to_underleveled_pokemon/ |
| 1) Dex completions / Overall lists for multiple generations | 5 | Overview DNS glitch Gen 4&5. Titolo della fonte: [DNS] Gen IV & V events (list inside), di JoseGamer33 | https://www.reddit.com/r/wiimmfi/comments/fugd8l/dns_gen_iv_v_events_list_inside/?show=original |
| 1) Dex completions / Overall lists for multiple generations | 4 | List of obtainable DNS pokemon. Titolo della fonte: How to unlock Gen 4 and 5 Pokemon Mystery Events in 2018 / Shacknews | https://www.shacknews.com/article/108512/how-to-unlock-gen-4-and-5-pokemon-mystery-events-in-2018 |
| 1) Dex completions / Overall lists for multiple generations | 3 | DNS online trading Gen 4&5. Titolo della fonte: Poké Classic Network | https://pkmnclassic.net/ |
| 1) Dex completions / Overall lists for multiple generations | 5 | LETTA il 2026-09-08. Autorevole, con la cautela del livello, sulla meccanica dei timbri di provenienza: quelli dei titoli per console corrente restano, mentre il timbro della banca e quello del deposito vengono rimossi in modo permanente quando l'esemplare esce dal deposito e quello del gioco per telefono resta. Se confermato distingue la provenienza conservata internamente dal segno visibile su di essa, che sono due affermazioni diverse, e il progetto ne usava una sola. DA VERIFICARE su fonte migliore di una discussione. Titolo della fonte: Special Text About Many Pretty Symbols (STAMPS 6.0), di TwistedTextures | https://www.reddit.com/r/PokemonHome/comments/145ylee/special_text_about_many_pretty_symbols_stamps_60/ |
| 1) Dex completions / Overall lists for multiple generations | 2 | LETTA il 2026-09-08 nella sola parte sugli esemplari cromatici garantiti in gioco, che sono sette voci con il loro luogo, di cui tre nei titoli sotto scadenza. Va dichiarato un difetto nostro e non della fonte: l'estrattore che ha ridotto la pagina a testo ha perso i nomi delle specie conservando i luoghi, e il grezzo accanto al derivato permette una seconda passata senza ri-scaricare. Titolo della fonte: Serebii.net Games - Shiny Pokémon | https://www.serebii.net/games/shiny.shtml |
| 1) Dex completions / Overall lists for multiple generations | 5 | Scaricata il 2026-09-08 in `_notes/fonti/consegne/2026-09-08-foglio-scambi-e-doni-greenpangolin17.xlsx`. È l'indirizzo di pubblicazione della cartella di calcolo del post di greenpangolin17, distinto dal post che la annuncia, ed è quello da cui si riscarica una versione aggiornata | https://docs.google.com/spreadsheets/d/e/2PACX-1vTusrkjjQVxfqANVboZbw-VplOUBioFRDcHi5yEz4tXupmNvs9s2MHDBPA0jBzS38Ic9UT6Xulr0Sko/pubhtml |
| 1) Dex completions / Overall lists for multiple generations | 5 | Scaricata il 2026-09-08 in `_notes/fonti/consegne/2026-09-08-foglio-ingame-events-chaboijish.xlsx`. È la cartella di calcolo del post di ChaBoiJish, con la scheda degli eventi interni, quella degli scambi e una tabella di supporto sulle specie | https://docs.google.com/spreadsheets/d/1Np71tQe_CLWfVEHNY6158twKeGSq3lUdAJTxlRjuRAw/edit |
| 2) What are we loosing with Pokemon Bank | 5 | Scaricata il 2026-09-08. È la lista di controllo che SteelOfSpeed ha derivato dal post sulle sfide che la chiusura rende impossibili, e ne porta le trentasette esplicite in forma tabellare con la nota che le due di Rosso Fuoco e Verde Foglia torneranno possibili a ottobre. La fonte primaria su questo asse resta però l'applicazione, che porta anche le sfide che nessuna delle due elenca | https://docs.google.com/spreadsheets/d/11lZYY9qUE3I1d7_Kc3M3q03KIuYGFBaWvWqN2X_qSOk/edit |
| 2) What are we loosing with Pokemon Bank | 5 | The one and only Gigachad - Pokémon Bank Exclusives Masterpost. Titolo della fonte: Pokémon Bank Exclusives Masterpost, di electroswingmix | https://www.reddit.com/r/PokemonHome/comments/1apiuee/pok%C3%A9mon_bank_exclusives_masterpost/ |
| 2) What are we loosing with Pokemon Bank | 5 | Pokemon to transfer before Bank shuts down, di YuiAmon | https://www.reddit.com/r/PokemonHome/comments/175qgyy/pokemon_to_transfer_before_bank_shuts_down/ |
| 2) What are we loosing with Pokemon Bank | 5 | Summary of what will be lost across generations due to Bank closure, di dungeonrpg | https://www.reddit.com/r/PokemonHome/comments/1vog8zg/summary_of_what_will_be_lost_across_generations/ |
| 2) What are we loosing with Pokemon Bank | 5 | All Pokemon Home challenges that will become impossible after bank closes, di WillowOfWisps | https://www.reddit.com/r/PokemonHome/comments/1voa411/all_pokemon_home_challenges_that_will_become/ |
| 2) What are we loosing with Pokemon Bank | 5 | Unique or event pokemon to send. Titolo della fonte: PSA Lots and Lots of Unique or Event Mons to send up from Bank, di Fatalframe4 | https://www.reddit.com/r/PokemonHome/comments/1vrbbom/psa_lots_and_lots_of_unique_or_event_mons_to_send/ |
| 2) What are we loosing with Pokemon Bank | 5 | Every (shiny) pokemon that must be transferred Pre-Gen 8. Titolo della fonte: Every pokemon that must be transferred / obtained pre-gen 8, di EpiclyEpicGamerE | https://www.reddit.com/r/PokemonHome/comments/1vnlh42/every_pokemon_that_must_be_transferred_obtained/ |
| 3) Collections of one Pokemon species | 2 | Pikachu event dex. Titolo della fonte: Serebii.net Eventdex - #0025 Pikachu | https://www.serebii.net/events/dex/025.shtml |
| 3) Collections of one Pokemon species | 2 | Mark overview. Titolo della fonte: Pokémon Scarlet & Violet - Marks | https://www.serebii.net/scarletviolet/marks.shtml |
| 3) Collections of one Pokemon species | 3 | Curry mark | https://projectpokemon.org/home/forums/topic/57870-swsh-camp-encounters-after-making-curry/ |
| 3) Collections of one Pokemon species | 2 | Weather marks SWSH. Titolo della fonte: Pokémon Sword & Shield - Weather | https://www.serebii.net/swordshield/weather.shtml |
| 3) Collections of one Pokemon species | 2 | guide to all possible Pokemon, lvl, ball combination. Titolo della fonte: Serebii.net Games - PokéBall Details - Generation I | https://www.serebii.net/games/geniball.shtml |
| 4) Ribbon Master | 5 | Athis ribbon master guide. Titolo della fonte: My guide on the Ribbon Master Challenge, di Athis_891 | https://www.reddit.com/r/pokemonribbons/comments/pzzqt4/my_guide_on_the_ribbon_master_challenge/ |
| 4) Ribbon Master | 5 | In celebration of LGPE, here's a Pikachu Ribbon Master, di SatoSmogonFrog | https://www.reddit.com/r/pokemonribbons/comments/9xj21t/in_celebration_of_lgpe_heres_a_pikachu_ribbon/ |
| 4) Ribbon Master | 3 | u/10Sly10 ribbon guide website. Titolo della fonte: Ribbons.Guide - Ribbon Tracking and Guidance | https://ribbons.guide/ |
| 5) Other lists and spreadsheets | 5 | Spreadsheet of matching Pokemon-Ball colours. Titolo della fonte: Legal Matching Pokéballs 2.0 spreadsheet, di OracleLink | https://www.reddit.com/r/pokemon/comments/zi89xa/legal_matching_pok%C3%A9balls_20_spreadsheet/ |
| 5) Other lists and spreadsheets | 2 | List of all unique NPC and gift TIDs | https://bulbapedia.bulbagarden.net/wiki/List_of_notable_ID_numbers |
| 5) Other lists and spreadsheets | 2 | List of crossgen evolutions | https://bulbapedia.bulbagarden.net/wiki/List_of_cross-generational_evolutionary_lines |
| 5) Other lists and spreadsheets | 2 | List of Events | https://m.bulbapedia.bulbagarden.net/wiki/List_of_event_Pok%C3%A9mon_distributions |
| 5) Other lists and spreadsheets | 3 | Event gallery | https://projectpokemon.org/home/files/category/2-event-gallery/ |
| 6) How to still get Bank and other games/ 3DS modding | 5 | Creating the ultimate Pokemon machine. Titolo della fonte: Creating the Ultimate Pokémon Machine - Nintendo 3DS (v4), di SteveW_MC | https://www.reddit.com/r/pokemon/comments/1spdhic/creating_the_ultimate_pok%C3%A9mon_machine_nintendo/ |
| 6) How to still get Bank and other games/ 3DS modding | 3 | Modding your 3DS. Titolo della fonte: 3DS Hacks Guide | https://3ds.hacks.guide/ |
| 6) How to still get Bank and other games/ 3DS modding | 5 | [PSA] Pokémon Home & Bank Connectivity, the "Home Tracker," and 3rd-Party Tools, di javuier_himura | https://www.reddit.com/r/PokemonHome/comments/1vqrxf4/psa_pok%C3%A9mon_home_bank_connectivity_the_home/ |
| 6) How to still get Bank and other games/ 3DS modding | 5 | u/Muddy0258 connectivity chart 2026. Titolo della fonte: Pokemon Connectivity Chart Update - LINK TO HI RES IN TEXT, di Muddy0258 | https://www.reddit.com/r/PokemonHome/comments/1sazzdv/pokemon_connectivity_chart_update_link_to_hi_res/ |
| 7) General tools | 3 | Dragonfly calculators. Titolo della fonte: Calculators / The Cave of Dragonflies | https://www.dragonflycave.com/calculators |
| 7) General tools | 3 | Rotomlabs calculators. Titolo della fonte: Catch Rate Calculator for Pokémon Scarlet and Violet (Gen 9) - RotomLabs | https://rotomlabs.net/scarlet-violet/catch-calculator |
| 7) General tools | 3 | Blisy.net | https://blisy.net/ |
| 8) Shiny Hunting | 5 | Overview on shiny hunting methods with odds of every game. Titolo della fonte: These are all the Hunting Methods of every Game with their Shiny Odds!!, di NewAgeHydreigons | https://www.reddit.com/r/pokemon/comments/10wzzt9/these_are_all_the_hunting_methods_of_every_game/?show=original |
| 8) Shiny Hunting / Gen 1 | 3 | How to shiny hunt in Gen 1. Titolo della fonte: Generation 1 Shiny Hunting - Blue Moon Falls | https://bluemoonfalls.com/pages/shinies/gen-1-shiny-hunting |
| 8) Shiny Hunting / Gen 2 | 3 | Gen 1 and 2 shiny hunting guide. Titolo della fonte: Old-Gen Shiny hunter manual (Generations 1 & 2) - Buried Relic | https://buriedrelic.neocities.org/pages/manual/generations_1_2 |
| 8) Shiny Hunting / Gen 2 | 5 | Gen 2 chain breeding. Titolo della fonte: How to breed an army of Shinies with Red Gyarados, di Chamale | https://www.reddit.com/r/Pokemonguide/comments/8w0x5i/how_to_breed_an_army_of_shinies_with_red_gyarados/ |
| 8) Shiny Hunting / Gen 2 | 2 | Pokemon Crystal Odd Egg | https://bulbapedia.bulbagarden.net/wiki/Odd_Egg |
| 8) Shiny Hunting / Gen 2 | 3 | Shiny Gene Ditto. Titolo della fonte: DV Breeding For Shinies - Blue Moon Falls | https://bluemoonfalls.com/pages/shinies/dv-breeding |
| 8) Shiny Hunting / Gen 3 | 3 | Gen 3 shiny hunting guide. Titolo della fonte: Old-Gen Shiny hunter manual (Generation 3) - Buried Relic | https://buriedrelic.neocities.org/pages/manual/generation_3 |
| 8) Shiny Hunting / Gen 3 | 5 | Overview shiny hunting in Gen 3. Titolo della fonte: Long Shiny hunting guide for gen 3, di Octavius566 | https://www.reddit.com/r/pokemon/comments/6l20ef/long_shiny_hunting_guide_for_gen_3/?show=original |
| 8) Shiny Hunting / Gen 4 | 3 | Gen 4 shiny hunting guide. Titolo della fonte: Old-Gen Shiny hunter manual (Generation 4) - Buried Relic | https://buriedrelic.neocities.org/pages/manual/generation_4 |
| 8) Shiny Hunting / Gen 4 | 2 | Introduction to Masuda Method | https://bulbapedia.bulbagarden.net/wiki/Masuda_method |
| 8) Shiny Hunting / Gen 4 | 5 | How to shiny hunt Manaphy - only for complete maniacs. Titolo della fonte: [Discuss] A guide to shiny hunting Manaphy optimally, di pup_pup_pass | https://www.reddit.com/r/ShinyPokemon/comments/fdowih/discuss_a_guide_to_shiny_hunting_manaphy_optimally/ |
| 8) Shiny Hunting / Gen 5 | 3 | Gen 5 shiny hunting guide. Titolo della fonte: Old-Gen Shiny hunter manual (Generation 5) - Buried Relic | https://buriedrelic.neocities.org/pages/manual/generation_5 |
| 8) Shiny Hunting / Gen 5 | 2 | Introduction of the Shiny Charm in B2W2 | https://bulbapedia.bulbagarden.net/wiki/Shiny_Charm |
| 8) Shiny Hunting / Gen 5 | 2 | Increasing shiny odds with lucky pass power - french. Titolo della fonte: Dossier Shasse > Le secret des Auras Porte-Bonheur - Pokébip.com | https://www.pokebip.com/page/jeux-video/dossier-shasse/auras-porte-bonheur |
| 8) Shiny Hunting / Gen 6 | 5 | [talk] ORAS DexNav Survival Guide - How to chain, what the search level does, and more, di HuntaHuntaHunta | https://www.reddit.com/r/ShinyPokemon/comments/1i8rjzm/talk_oras_dexnav_survival_guide_how_to_chain_what/?show=original |
| 8) Shiny Hunting / Gen 7 | 5 | [Guide] Efficient Breeding in Generation 7, di jman100 | https://www.reddit.com/r/pokemon/comments/5iyoe1/guide_efficient_breeding_in_generation_7/ |
| 8) Shiny Hunting / Gen 7 | 3 | Ultra Wormhole shiny hunting in USUM. Titolo della fonte: Guide to Ultra Space in Pokémon Ultra Sun and Moon - Smogon University | https://www.smogon.com/ingame/guides/ultra_space_guide |
| 8) Shiny Hunting / Gen 8 | 5 | Information on Shiny Hunting in Gen 8. Titolo della fonte: [Gen 8] Updated Shiny Hunting Information, di thackattack42 | https://www.reddit.com/r/ShinyPokemon/comments/e06xqd/gen_8_updated_shiny_hunting_information/ |
| 8) Shiny Hunting / Gen 9 | 5 | Most Efficient Way to Shiny Hunt Mass Outbreak Pokemon in SV. Titolo della fonte: [9] [Guide] Most Efficient Way to Shiny Hunt Mass Outbreak Pokemon in Scarlet and Violet, di kyuuuuuuuuuuute | https://www.reddit.com/r/ShinyPokemon/comments/yzm2sq/9_guide_most_efficient_way_to_shiny_hunt_mass/ |
| 8) Shiny Hunting / Gen 9 | 5 | [Spoilers] Guide to Hunting Shiny Mass Outbreak Pokemon in Scarlet and Violet as Efficiently as Possible, di kyuuuuuuuuuuute | https://www.reddit.com/r/pokemon/comments/yzlk7z/spoilers_guide_to_hunting_shiny_mass_outbreak/ |
| 8) Shiny Hunting / Gen 9 | 5 | Sparkling Power sandwiches. Titolo della fonte: [IX] NEW SHINY SANDWICH GUIDE! Made by Myself!, di Scyfer1 | https://www.reddit.com/r/ShinyPokemon/comments/zsfv1n/ix_new_shiny_sandwich_guide_made_by_myself/?show=original |
| 8) Shiny Hunting / Spinoffs | 3 | Shadow shiny hunting in Pokemon Colosseum. Titolo della fonte: Shiny shadow hunting guide - Buried Relic | https://buriedrelic.neocities.org/pages/shadow_guide |
| 8) Shiny Hunting / Spinoffs | 3 | Shadow shiny hunting in Pokemon XD: Gale of Darkness. Titolo della fonte: Shiny hunting in Gale of Darkness - Buried Relic | https://buriedrelic.neocities.org/pages/GoD_shiny_guide |
| 8) Shiny Hunting / Spinoffs | 5 | Guide on shiny hunting in Pokemons Let's Go with Chain Catching. Titolo della fonte: Pokemon Lets Go Guide for Shiny Hunting, Tracking, and Builds, di Kipter76 | https://www.reddit.com/r/PokemonLetsGo/comments/1fendma/pokemon_lets_go_guide_for_shiny_hunting_tracking/ |
| 8) Shiny Hunting / Spinoffs | 5 | Pokeradar guide BDSP. Titolo della fonte: [BDSP] Poke Radar Guide, di Ephenia | https://www.reddit.com/r/PokeLeaks/comments/qsr6ze/bdsp_poke_radar_guide/ |
| 8) Shiny Hunting / Spinoffs | 3 | Overview on Massive Mass Outbreaks with Permutation hunting in PLA. Titolo della fonte: Shiny Hunting Massive Mass Outbreaks in Pokémon Legends: Arceus | https://rotomlabs.net/guide/shiny-hunting-massive-mass-outbreaks-legends-arceus |
| 8) Shiny Hunting / Spinoffs | 5 | Best shiny hunting locations in PLZA. Titolo della fonte: Best Shiny Hunting Locations/Methods, di -SpinSanity- | https://www.reddit.com/r/PokemonZA/comments/1of201i/best_shiny_hunting_locationsmethods/ |
| 8) Shiny Hunting / Spinoffs | 5 | Guide: How to effectively farm and use Hyper Berries, di SonGouki | https://www.reddit.com/r/PokemonZA/comments/1q2uxey/guide_how_to_effectively_farm_and_use_hyper/ |
| 8) Shiny Hunting / General tips | 5 | r/ShinyPokemon Introduction to Shiny Hunting | https://www.reddit.com/r/ShinyPokemon/wiki/index/#wiki_game_faq |
| 8) Shiny Hunting / General tips | 3 | Overview on utility pokemon for catching. Titolo della fonte: Utility Pokémon - Buried Relic | https://buriedrelic.neocities.org/pages/utility_pokemon |
| 8) Shiny Hunting / General tips | 2 | Shiny locked encounters | https://bulbapedia.bulbagarden.net/wiki/List_of_unobtainable_Shiny_Pok%C3%A9mon |
| 9) RNG Manipulation and Glitches / RNG Manipulation - the best sources to start | 3 | Pokemonrng.com. Titolo della fonte: Retail Emerald Egg RNG | https://www.pokemonrng.com/retail-emerald-egg/ |
| 9) RNG Manipulation and Glitches / RNG Manipulation - the best sources to start | 3 | RNG on retail overview. Titolo della fonte: Retail Pokémon RNG / Tutorials for Pokémon RNG Manipulation | https://retailrng.com/ |
| 9) RNG Manipulation and Glitches / RNG Manipulation - the best sources to start | 3 | Smogon RNG overview. Titolo della fonte: RNG Mechanics - Smogon University | https://www.smogon.com/ingame/rng/ |
| 9) RNG Manipulation and Glitches / Item Printer Gen 9 | 5 | Apriball RNG manip SV. Titolo della fonte: The Item Printer Trick: A Guide to Apriball Hoarding, di MaryHadALittleDog | https://www.reddit.com/r/PokePortal/comments/1c3c0n8/the_item_printer_trick_a_guide_to_apriball/ |
| 9) RNG Manipulation and Glitches / Item Printer Gen 9 | 5 | Pokeball RNG manip SV. Titolo della fonte: Item Printer Cheatsheet: Pokeball Edition, di Gimikyu_ | https://www.reddit.com/r/PokePortal/comments/1e3ga7e/item_printer_cheatsheet_pokeball_edition/ |
| 9) RNG Manipulation and Glitches / 8F for Gen 1 games | 5 | 8F glitch in Gen 1. Titolo della fonte: How to trick Pokebank into thinking your Gen 1 Mew is the "legit" one from the event via arbitrary code execution with 8F., di TransgenderPride | https://www.reddit.com/r/pokemon/comments/5q4meg/how_to_trick_pokebank_into_thinking_your_gen_1/ |
| 9) RNG Manipulation and Glitches / Coin Case Glitch for Gen 2 games | 2 | Coin Case glitch Gen 2. Titolo della fonte: Coin Case glitches - Glitch City Wiki | https://glitchcity.wiki/wiki/Coin_Case_glitches |
| 9) RNG Manipulation and Glitches / ACE coding in Gen 2 & Gen 3 | 5 | ACE whole Thread + comments. Titolo della fonte: Step by step guides on using ACE to break Gold, Silver and Crystal, applicable for all language releases, di TimoVM | https://www.reddit.com/r/pokemon/comments/17ldkt1/step_by_step_guides_on_using_ace_to_break_gold/ |
| 9) RNG Manipulation and Glitches / ACE coding in Gen 2 & Gen 3 | 5 | ACE Gen 2. Titolo della fonte: 8F + Coincase = Shiny Mew and Shiny Celebi - First Time Using a Pokemon Glitch outside Missingno!, di Hour_Training_832 | https://www.reddit.com/r/PokemonGlitches/comments/1cutdr9/comment/l4lckny/?utm_source=share&utm_medium=web3x&utm_name=web3xcss&utm_term=1 |
| 9) RNG Manipulation and Glitches / ACE coding in Gen 2 & Gen 3 | 3 | ACE Gen 3. Titolo della fonte: ACE3 / Tutorial for gen3 ACE | https://e-sh4rk.github.io/ACE3/ |
| Commenti al post | 5 | here Stato al 2026-10-05, già letta: Il link breve porta al post 15o0lv6 (regole di r/PokemonHome), già letto: SOURCES.md riga 835 e copia in _notes/fonti/reddit/reddit-pokemonhome-1vtj5hf-2026-09-08/. | https://www.reddit.com/r/PokemonHome/s/eAV1QP76Dh |
| Commenti al post | 2 | Serebii.net Event Database | https://www.serebii.net/events/ |
| Commenti al post | 5 | senza descrizione Stato al 2026-10-05, già letta: Il link breve porta al post 1siu40m (tabella di connettività aggiornata di Muddy0258), già letto: pokedex-home-completo/LETTURA-DEL-CORPUS.md riga 365. | https://www.reddit.com/r/PokemonHome/s/EluL4buXeT |

### Le fonti che un livello non lo hanno

Non sono di qualità inferiore: sono di natura tale che il criterio dei livelli non si applica, e la colonna dice perché. Un video non è citabile finché non esiste la sua trascrizione, un foglio di calcolo va esportato per essere letto, un'immagine non è testo, e una pagina che pretende l'autenticazione non è raggiungibile dagli strumenti di sessione. Restano qui perché sapere che esistono ha valore e perché ciascuna diventa citabile appena qualcuno paga il suo costo di conversione.

| Cluster | Perché non ha un livello | Che cosa documenta | URL |
|---|---|---|---|
| 1) Dex completions | canale o video: la fonte citabile è la trascrizione, non la pagina | Master Dex challenge - a unique challenge of fulling every spot with special pokemon by Lore Keeper Toby | https://www.youtube.com/watch?v=dKOjYQ5fhQQ |
| 1) Dex completions / Youtube | canale o video: la fonte citabile è la trascrizione, non la pagina | Austin John's Dex video | https://youtu.be/ISPbxFiZkNg?si=0rJM1QCSSX8Mpf4v |
| 1) Dex completions / Youtube | canale o video: la fonte citabile è la trascrizione, non la pagina | LEOsMIND Project OriginDex - German | https://www.youtube.com/watch?v=nhPcPZR9JRk&list=PLNPYWte3HzIUEkeSBiR3DS2H_7d-u3OZ0&pp=0gcJCf4COCosWNin |
| 1) Dex completions / Youtube | canale o video: la fonte citabile è la trascrizione, non la pagina | The domiNATION's Full Living Origin Dex | https://www.youtube.com/watch?v=NByMz7VUCr4&list=PLDaB1K5aJh3p7kkrJ4EpczZsIg_275Edp |
| 1) Dex completions / Youtube | canale o video: la fonte citabile è la trascrizione, non la pagina | Wolf Duckworth's A reasonable Living Pokedex | https://www.youtube.com/watch?v=-QhFxVzxc-0 |
| 1) Dex completions / Youtube | canale o video: la fonte citabile è la trascrizione, non la pagina | Lore Keeper Toby's The most ridiculous Pokedex challenge | https://www.youtube.com/watch?v=ni5DpLjidK8&t=1s |
| 1) Dex completions / Gen 3 | canale o video: la fonte citabile è la trascrizione, non la pagina | FRLG Safari Zone Research | https://www.youtube.com/watch?v=y81nojEHKh8 |
| 1) Dex completions / Gen 3 | canale o video: la fonte citabile è la trascrizione, non la pagina | Arbitrary Code Execution FRLG for past events | https://www.youtube.com/watch?v=fK4jxsuvAsk&t=2512s |
| 1) Dex completions / Gen 4 | canale o video: la fonte citabile è la trascrizione, non la pagina | HGSS ingame trades | https://www.youtube.com/watch?v=xOBSFSiK2R0 |
| 1) Dex completions / Gen 4 | canale o video: la fonte citabile è la trascrizione, non la pagina | HGSS Anti-softlock Tentacool | https://www.youtube.com/watch?v=H73ESn6VYvI |
| 1) Dex completions / Gen 5 | canale o video: la fonte citabile è la trascrizione, non la pagina | B2W2 Yancy/Curtis trades | https://www.youtube.com/watch?v=tb0eeLjTMOo |
| 1) Dex completions / Gen 6 | canale o video: la fonte citabile è la trascrizione, non la pagina | Transfer demo Glalie/Steelix | https://www.youtube.com/watch?v=0jePe3SyuOo |
| 1) Dex completions / Gen 7 | canale o video: la fonte citabile è la trascrizione, non la pagina | Shiny Cap Pikachu | https://www.youtube.com/watch?v=d-2mHUdbn8k |
| 1) Dex completions / Gen 7 | canale o video: la fonte citabile è la trascrizione, non la pagina | Transfer Ash Greninja | https://www.youtube.com/watch?v=o3TWbBsOv8I |
| 1) Dex completions / Gen 7 | canale o video: la fonte citabile è la trascrizione, non la pagina | Zygarde 100% Guide | https://www.youtube.com/watch?v=65OcoKMBK_o |
| 1) Dex completions / Gen 9 | immagine o galleria, non testo | SV sandwich overview | https://imgur.com/a/scarlet-violet-shiny-sandwich-recipes-by-papa-jef-BTuymY3#KpYAPbg |
| 1) Dex completions / Gen 9 | canale o video: la fonte citabile è la trascrizione, non la pagina | How to get all 19 Vivillon patterns in Pokemon Scarlet and Violet | https://www.youtube.com/watch?v=L27WJgiAfAE |
| 1) Dex completions / Spinoffs | richiede autenticazione: non recuperabile dagli strumenti di sessione | Current GO Home dex | https://x.com/gohomedex |
| 3) Collections of one Pokemon species | richiede autenticazione: non recuperabile dagli strumenti di sessione | Misty mark in SV | https://x.com/Sibun4a_Switch/status/1930459094202163632 |
| 5) Other lists and spreadsheets | canale o video: la fonte citabile è la trascrizione, non la pagina | Cherish ball dex Stato al 2026-10-05, già letta: Video mGM_nNGAEgU (Cherish ball dex) già trascritto: residuo-corpus.csv lo dà «trascritto», estratto con 13 affermazioni verificate. | https://www.youtube.com/watch?app=desktop&v=mGM_nNGAEgU |
| 8) Shiny Hunting / Gen 4 | canale o video: la fonte citabile è la trascrizione, non la pagina | Gen 4 Pokeradar | https://youtu.be/AIslziEvNIU?si=ztdU_rYWgxwSsQuH |
| 8) Shiny Hunting / Gen 6 | canale o video: la fonte citabile è la trascrizione, non la pagina | Horde Hunting | https://www.youtube.com/watch?v=fMf-n-MbkuU |
| 8) Shiny Hunting / Gen 6 | canale o video: la fonte citabile è la trascrizione, non la pagina | Chain Fishing | https://www.youtube.com/watch?v=JgvW8fha7k4 |
| 8) Shiny Hunting / Gen 6 | canale o video: la fonte citabile è la trascrizione, non la pagina | A guide to Gen 6 Pokeradar | https://www.youtube.com/watch?v=tDwUBZP5llk&t=63s |
| 8) Shiny Hunting / Gen 6 | canale o video: la fonte citabile è la trascrizione, non la pagina | Friend Safari with all-friend-safari-patch | https://www.youtube.com/watch?v=_pvOsA7Q0KY |
| 8) Shiny Hunting / Gen 7 | canale o video: la fonte citabile è la trascrizione, non la pagina | SOS chaining method | https://www.youtube.com/watch?v=rt94JqpBm5s |
| 8) Shiny Hunting / Gen 8 | canale o video: la fonte citabile è la trascrizione, non la pagina | Shiny hunting in Dynamax adventures | https://www.youtube.com/watch?v=uAIxIe-IsDk |
| 8) Shiny Hunting / Spinoffs | canale o video: la fonte citabile è la trascrizione, non la pagina | Grand underground shiny hunting BDSP | https://www.youtube.com/watch?v=Ab7CrjKRdco |
| 8) Shiny Hunting / Spinoffs | canale o video: la fonte citabile è la trascrizione, non la pagina | Shiny hunting with donuts in Mega Dimensions in PLZA | https://www.youtube.com/watch?v=P1fxsWWvX6c |
| 9) RNG Manipulation and Glitches / RNG Manipulation - the best sources to start | canale o video: la fonte citabile è la trascrizione, non la pagina | YT I'm a blisy | https://www.youtube.com/@imablisy |
| 9) RNG Manipulation and Glitches / RNG Manipulation - the best sources to start | canale o video: la fonte citabile è la trascrizione, non la pagina | Cute Charm Glitch | https://www.youtube.com/watch?v=os0AOt1VMi0 |
| 9) RNG Manipulation and Glitches / Item Printer Gen 9 | canale o video: la fonte citabile è la trascrizione, non la pagina | Item RNG manip SV | https://www.youtube.com/watch?v=RvCZ_tHfsMA&list=LL&index=91&t=288s&pp=gAQBiAQB0gcJCd4JAYcqIYzv |
| 9) RNG Manipulation and Glitches / Glitches | canale o video: la fonte citabile è la trascrizione, non la pagina | YT Pape Jefe | https://www.youtube.com/@PapaJefeYT/videos |
| 9) RNG Manipulation and Glitches / ACE coding in Gen 2 & Gen 3 | canale o video: la fonte citabile è la trascrizione, non la pagina | ACE Gen 4 | https://www.youtube.com/watch?v=tmPzFAuKMA8&pp=ygUQcmV0aXJlIGFjZSBnZW4gNA%3D%3D |
| 10) Lastly, a shootout the YT channels I follow closely on the topic of collecting | canale o video: la fonte citabile è la trascrizione, non la pagina | https://www.youtube.com/@LEOsMINDgames | https://www.youtube.com/@LEOsMINDgames |
| 10) Lastly, a shootout the YT channels I follow closely on the topic of collecting | canale o video: la fonte citabile è la trascrizione, non la pagina | https://www.youtube.com/@AustinJohnPlays | https://www.youtube.com/@AustinJohnPlays |
| 10) Lastly, a shootout the YT channels I follow closely on the topic of collecting | canale o video: la fonte citabile è la trascrizione, non la pagina | https://www.youtube.com/@trailspokemon | https://www.youtube.com/@trailspokemon |
| 10) Lastly, a shootout the YT channels I follow closely on the topic of collecting | canale o video: la fonte citabile è la trascrizione, non la pagina | https://www.youtube.com/@ThedomiNATION | https://www.youtube.com/@ThedomiNATION |
| 10) Lastly, a shootout the YT channels I follow closely on the topic of collecting | canale o video: la fonte citabile è la trascrizione, non la pagina | https://www.youtube.com/@JohnstoneYT | https://www.youtube.com/@JohnstoneYT |
| 10) Lastly, a shootout the YT channels I follow closely on the topic of collecting | canale o video: la fonte citabile è la trascrizione, non la pagina | https://www.youtube.com/@PapaJefeYT | https://www.youtube.com/@PapaJefeYT |
| Commenti al post | foglio di calcolo: va esportato e conservato in locale per essere letto | https://docs.google.com/spreadsheets/d/1BL\_YM5paxN67KPik8Z6PLHdYFvGpcrO8Kp58EXGO8yI/edit?gid=1743142233#gid=1743142233 | https://docs.google.com/spreadsheets/d/1BL_YM5paxN67KPik8Z6PLHdYFvGpcrO8Kp58EXGO8yI/edit?gid=1743142233#gid=1743142233 |
| Commenti al post | canale o video: la fonte citabile è la trascrizione, non la pagina | https://www.youtube.com/watch?v=ni5DpLjidK8 | https://www.youtube.com/watch?v=ni5DpLjidK8 |

### Le fonti che il post non cita, ma che il grafo ha trovato

Le centosettantuno righe qui sopra sono i collegamenti che il post di raccolta cita direttamente. Il grafo che ne discende ne contiene molti di più, trovati dentro il corpo dei post che il primo rinviava, e per un giorno sono esistiti soltanto nella cartella grezza sotto `_notes/`, che git ignora e che un giorno sparirà. Questa sottosezione li porta nel registro, perché la frase scritta in testa a questo file, cioè che nessuna informazione su una fonte viva soltanto altrove, o è vera per tutte o non è una regola.

Sono millecentoventotto fonti su duecento host distinti. Il raggruppamento è per host e non per cluster, e la ragione non è di comodo: un cluster queste voci non ce l'hanno, perché nessuna intestazione le governa, e l'host è l'unico raggruppamento che non sia inventato da noi.

Vanno lette per quello che sono, e la distinzione con la sottosezione precedente è netta. Quelle hanno un livello di affidabilità e una descrizione che dice a che cosa servono secondo chi le cita. Queste hanno il titolo che la corsa ha recuperato e la profondità a cui stanno nel grafo, e nient'altro: nessuno le ha lette e nessuno le ha classificate. Una voce migra verso l'alto quando qualcuno la legge e ne ricava qualcosa da citare, e in quel momento prende un livello e una riga propria. Finché resta qui, è un indirizzo che sappiamo esistere e a quale argomento appartiene, il che è molto meno di una fonte e molto più di niente.

La colonna della profondità è il solo indizio di pertinenza che questa sottosezione porta, e conviene usarla: uno è citato dal post di raccolta, due da un post che esso rinvia, tre da un post che quest'ultimo rinvia. Più il numero cresce, più la voce è lontana dalla domanda che ha aperto la corsa.

### reddit.com (169)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 0 | Guide on Pokemon Home Collections - Updated Version, di El_Boosty | scaricato | https://www.reddit.com/r/PokemonHome/comments/1vtj5hf/ |
| 1 | [BDSP] Poke Radar Guide, di Ephenia | scaricato | https://www.reddit.com/r/PokeLeaks/comments/qsr6ze/ |
| 1 | The Item Printer Trick: A Guide to Apriball Hoarding, di MaryHadALittleDog | scaricato | https://www.reddit.com/r/PokePortal/comments/1c3c0n8/ |
| 1 | Item Printer Cheatsheet: Pokeball Edition, di Gimikyu_ | scaricato | https://www.reddit.com/r/PokePortal/comments/1e3ga7e/ |
| 1 | 8F + Coincase = Shiny Mew and Shiny Celebi - First Time Using a Pokemon Glitch outside Missingno!, di Hour_Training_832 | scaricato | https://www.reddit.com/r/PokemonGlitches/comments/1cutdr9/ |
| 1 | How did I get a low level Giritina? Here is a step by step guide so you too can get all the gen 4 and gen 5 event Pokemon! , di BoxLongjumping1067 | scaricato | https://www.reddit.com/r/PokemonHGSS/comments/1hy3b12/ |
| 1 | Special Text About Many Pretty Symbols (STAMPS 6.0), di TwistedTextures | scaricato | https://www.reddit.com/r/PokemonHome/comments/145ylee/ |
| 1 | RULES: READ BEFORE POSTING, di DrTallFuck | scaricato | https://www.reddit.com/r/PokemonHome/comments/15o0lv6/ |
| 1 | Pokemon to transfer before Bank shuts down, di YuiAmon | scaricato | https://www.reddit.com/r/PokemonHome/comments/175qgyy/ |
| 1 | I made a spreadsheet/checklist of all the in-game trades/gift pokemon/interactable pokemon in all the games. This might not be useful to almost anyone, but if there’s someone out there collecting them | scaricato | https://www.reddit.com/r/PokemonHome/comments/17rt8yo/ |
| 1 | Pokémon Bank Exclusives Masterpost, di electroswingmix | scaricato | https://www.reddit.com/r/PokemonHome/comments/1apiuee/ |
| 1 | I made a Noah's Ark Google Sheet Checklist so you don't have to!, di verified-skelly | scaricato | https://www.reddit.com/r/PokemonHome/comments/1djbdm0/ |
| 1 | Rarest pokemon to have, di Dependent_Relief_652 | scaricato | https://www.reddit.com/r/PokemonHome/comments/1flidyg/ |
| 1 | The Origin Living Dex challenge, di Faraknights | scaricato | https://www.reddit.com/r/PokemonHome/comments/1h5p13d/ |
| 1 | My living Origin Dex: Every Pokemon from its original game, plus oddities and events. Cloned Giveaway at the end!, di IzzybearThebestdog | scaricato | https://www.reddit.com/r/PokemonHome/comments/1jmep9q/ |
| 1 | Guide on Pokemon Home Collections, di El_Boosty | scaricato | https://www.reddit.com/r/PokemonHome/comments/1laqzce/ |
| 1 | Gen 3 Check: Pokémon you need to have in Pokémon HOME, di Dararakz | scaricato | https://www.reddit.com/r/PokemonHome/comments/1p06clm/ |
| 1 | Original Region Guides: Gen 1, di electroswingmix | scaricato | https://www.reddit.com/r/PokemonHome/comments/1p0hzxn/ |
| 1 | Original Region Guides: Gen 2, di electroswingmix | scaricato | https://www.reddit.com/r/PokemonHome/comments/1p362dn/ |
| 1 | Gen 4 Check: Pokémon you need to have in Pokémon HOME, di Dararakz | scaricato | https://www.reddit.com/r/PokemonHome/comments/1pd8ve9/ |
| 1 | AlphaDex, part 3, di Roval3 | scaricato | https://www.reddit.com/r/PokemonHome/comments/1py3n1f/ |
| 1 | Pokemon Connectivity Chart Update - LINK TO HI RES IN TEXT, di Muddy0258 | scaricato | https://www.reddit.com/r/PokemonHome/comments/1sazzdv/ |
| 1 | Got frustrated with existing living-dex trackers, so I built one, di xtokri | scaricato | https://www.reddit.com/r/PokemonHome/comments/1st10p1/ |
| 1 | Every pokemon that must be transferred / obtained pre-gen 8, di EpiclyEpicGamerE | scaricato | https://www.reddit.com/r/PokemonHome/comments/1vnlh42/ |
| 1 | All Pokemon Home challenges that will become impossible after bank closes, di WillowOfWisps | scaricato | https://www.reddit.com/r/PokemonHome/comments/1voa411/ |
| 1 | Summary of what will be lost across generations due to Bank closure, di dungeonrpg | scaricato | https://www.reddit.com/r/PokemonHome/comments/1vog8zg/ |
| 1 | Original Region Guides: Gen 3, di electroswingmix | scaricato | https://www.reddit.com/r/PokemonHome/comments/1vphi1w/ |
| 1 | [PSA] Pokémon Home & Bank Connectivity, the "Home Tracker," and 3rd-Party Tools, di javuier_himura | scaricato | https://www.reddit.com/r/PokemonHome/comments/1vqrxf4/ |
| 1 | PSA Lots and Lots of Unique or Event Mons to send up from Bank, di Fatalframe4 | scaricato | https://www.reddit.com/r/PokemonHome/comments/1vrbbom/ |
| 1 | Pokemon Home COMPLETE Living Dex List, di rquinain | scaricato | https://www.reddit.com/r/PokemonHome/comments/f3uaxj/ |
| 1 | Pokémon Collection Spreadsheet, di Thundrosaur | scaricato | https://www.reddit.com/r/PokemonHome/comments/xp1ise/ |
| 1 | Pokemon Lets Go Guide for Shiny Hunting, Tracking, and Builds, di Kipter76 | scaricato | https://www.reddit.com/r/PokemonLetsGo/comments/1fendma/ |
| 1 | Guide for Alcremie in Scarlet/Violet., di Far-Board8733 | scaricato | https://www.reddit.com/r/PokemonScarletViolet/comments/18p237c/ |
| 1 | Best Shiny Hunting Locations/Methods, di -SpinSanity- | scaricato | https://www.reddit.com/r/PokemonZA/comments/1of201i/ |
| 1 | Guide: How to effectively farm and use Hyper Berries, di SonGouki | scaricato | https://www.reddit.com/r/PokemonZA/comments/1q2uxey/ |
| 1 | How to find Swarms, di Chamale | scaricato | https://www.reddit.com/r/Pokemonguide/comments/7b07f6/ |
| 1 | How to find Raikou, Suicune, and Entei: A mathematically optimal guide, updated and corrected, di Chamale | scaricato | https://www.reddit.com/r/Pokemonguide/comments/7c2kcf/ |
| 1 | How to breed an army of Shinies with Red Gyarados, di Chamale | scaricato | https://www.reddit.com/r/Pokemonguide/comments/8w0x5i/ |
| 1 | How to complete your Pokédex in generation 3 (Ruby/Sapphire/Fire Red/Leaf Green/Emerald), di Poison-Powder | scaricato | https://www.reddit.com/r/Pokemonguide/comments/l0bwym/ |
| 1 | [talk] ORAS DexNav Survival Guide - How to chain, what the search level does, and more, di HuntaHuntaHunta | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/1i8rjzm/ |
| 1 | [Gen 8] Updated Shiny Hunting Information, di thackattack42 | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/e06xqd/ |
| 1 | [Discuss] A guide to shiny hunting Manaphy optimally, di pup_pup_pass | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/fdowih/ |
| 1 | [9] [Guide] Most Efficient Way to Shiny Hunt Mass Outbreak Pokemon in Scarlet and Violet, di kyuuuuuuuuuuute | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/yzm2sq/ |
| 1 | [IX] NEW SHINY SANDWICH GUIDE! Made by Myself!, di Scyfer1 | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/zsfv1n/ |
| 1 | These are all the Hunting Methods of every Game with their Shiny Odds!!, di NewAgeHydreigons | scaricato | https://www.reddit.com/r/pokemon/comments/10wzzt9/ |
| 1 | Step by step guides on using ACE to break Gold, Silver and Crystal, applicable for all language releases, di TimoVM | scaricato | https://www.reddit.com/r/pokemon/comments/17ldkt1/ |
| 1 | Creating the Ultimate Pokémon Machine - Nintendo 3DS (v4), di SteveW_MC | scaricato | https://www.reddit.com/r/pokemon/comments/1spdhic/ |
| 1 | This is a map of all the different pokemon you can encounter using the Mew glitch in R/B/Y., di LanAkou | scaricato | https://www.reddit.com/r/pokemon/comments/48bflq/ |
| 1 | [Guide] Getting ANY Pokémon you want in generations 1 through 3: Generation 1 (Part 1 of 3), di UW_Unknown_Warrior | scaricato | https://www.reddit.com/r/pokemon/comments/49r66o/ |
| 1 | [Guide] Efficient Breeding in Generation 7, di jman100 | scaricato | https://www.reddit.com/r/pokemon/comments/5iyoe1/ |
| 1 | How to trick Pokebank into thinking your Gen 1 Mew is the "legit" one from the event via arbitrary code execution with 8F., di TransgenderPride | scaricato | https://www.reddit.com/r/pokemon/comments/5q4meg/ |
| 1 | Long Shiny hunting guide for gen 3, di Octavius566 | scaricato | https://www.reddit.com/r/pokemon/comments/6l20ef/ |
| 1 | A tool for finding the right Headbutt Tree when looking for rare encounters, di TShadowKnight | scaricato | https://www.reddit.com/r/pokemon/comments/72tbz7/ |
| 1 | Reminder: You can set the Vivillon pattern of your game by changing your region before start!, di Starfighter-Suicune | scaricato | https://www.reddit.com/r/pokemon/comments/7blfqr/ |
| 1 | A guide to underleveled Pokemon., di Pikmin34 | scaricato | https://www.reddit.com/r/pokemon/comments/hhlm8k/ |
| 1 | Generation 3 Feebas Guide (also applies to Gen 4), di flipflipshift | scaricato | https://www.reddit.com/r/pokemon/comments/lettfp/ |
| 1 | TIL you can get a Slugma, Wooper and Mareep egg in Violet City right at the start of HGSS, di Merman101 | scaricato | https://www.reddit.com/r/pokemon/comments/lwdw9o/ |
| 1 | Unown's last appearance and how to find all 28 forms, di TechnoTrainer | scaricato | https://www.reddit.com/r/pokemon/comments/odmwcb/ |
| 1 | I've written the most comprehensive guide ever to completing the National Dex in Platinum, di big_bill_wilson | scaricato | https://www.reddit.com/r/pokemon/comments/oyjuy7/ |
| 1 | [Spoilers] Guide to Hunting Shiny Mass Outbreak Pokemon in Scarlet and Violet as Efficiently as Possible, di kyuuuuuuuuuuute | scaricato | https://www.reddit.com/r/pokemon/comments/yzlk7z/ |
| 1 | Legal Matching Pokéballs 2.0 spreadsheet, di OracleLink | scaricato | https://www.reddit.com/r/pokemon/comments/zi89xa/ |
| 1 | In celebration of LGPE, here's a Pikachu Ribbon Master, di SatoSmogonFrog | scaricato | https://www.reddit.com/r/pokemonribbons/comments/9xj21t/ |
| 1 | My guide on the Ribbon Master Challenge, di Athis_891 | scaricato | https://www.reddit.com/r/pokemonribbons/comments/pzzqt4/ |
| 1 | New checklist for Collectors! Every In-Game Event Pokemon! Finish before pokebank goes away forever, di ChaBoiJish | scaricato | https://www.reddit.com/r/pokemontrades/comments/18y648l/ |
| 1 | [DNS] Gen IV & V events (list inside), di JoseGamer33 | scaricato | https://www.reddit.com/r/wiimmfi/comments/fugd8l/ |
| 2 | collegamento del post | letto: estratto con 12 affermazioni, verificate | https://www.reddit.com/gallery/145ylee |
| 2 | Nearly 13 years ago, I bred a Porygon2 for competitive use in BW during college. Now this digital duck has become one of my most treasured partners in every game since then up to this point. | letto: estratto senza affermazioni pertinenti | https://www.reddit.com/gallery/18n6upy |
| 2 | collegamento del post | letto: estratto con 35 affermazioni, verificate | https://www.reddit.com/gallery/1hy3b12 |
| 2 | collegamento del post | letto: estratto con 15 affermazioni, verificate | https://www.reddit.com/gallery/1p06clm |
| 2 | On a retro Pokémans trip atm and was surprised to find that outside of Zaksabeast’s VC patch, I haven’t been able to find any means of increasing emulator speeds / using Turbo similar to VBA or other  | scaricato | https://www.reddit.com/r/3dshacks/comments/8od01i/ |
| 2 | Creating the Ultimate Pokémon Machine, and more! (v2.0), di SteveW_MC | scaricato | https://www.reddit.com/r/3dspiracy/comments/143tqdv/ |
| 2 | Updated my overview: Transfer Pokémon from 2002 to 2024, di CengizMan | scaricato | https://www.reddit.com/r/NintendoSwitch/comments/1997g3p/ |
| 2 | Clip of Poke Radar Shiny Patch, di Ephenia | scaricato | https://www.reddit.com/r/PokeLeaks/comments/qspevp/ |
| 2 | START HERE - YOUR NEW POKÉMON JOURNEY NOW BEGINS!, di madebypeppers | scaricato | https://www.reddit.com/r/PokePortal/comments/14a0wdd/ |
| 2 | User Flair Guide, di ChrisReturns | scaricato | https://www.reddit.com/r/PokePortal/comments/16mtka4/ |
| 2 | Trading Megathread, di AutoModerator | scaricato | https://www.reddit.com/r/PokePortal/comments/182zyzt/ |
| 2 | Blueberry Quest Matchmaking & Guide: 4-Star Sandwich, Dittos, Locations, and More, di Gimikyu_ | scaricato | https://www.reddit.com/r/PokePortal/comments/1c2xfg9/ |
| 2 | Item Printer Cheatsheet: Items Edition, di Gimikyu_ | scaricato | https://www.reddit.com/r/PokePortal/comments/1ctvivd/ |
| 2 | Rui said we had to save all the Shadow Pokemon, so we did!, di awestom | scaricato | https://www.reddit.com/r/PokemonColosseum/comments/1llibtk/ |
| 2 | A new project allows trading directly from your PC to an unmodified switch!, di MineOSaurus_Rex | scaricato | https://www.reddit.com/r/PokemonFireRed/comments/1ugck29/ |
| 2 | My new favorite Pokémon, di ccSleepy | scaricato | https://www.reddit.com/r/PokemonGlitches/comments/w0xt9y/ |
| 2 | Guide with Pictures: How to tell if a pokemon is legit or if it's hacked/genned/fake, di Maeno-san | scaricato | https://www.reddit.com/r/PokemonHome/comments/12vvhbk/ |
| 2 | Here's a Checklist to 100% Complete Pokémon HOME, di luuchuu808 | scaricato | https://www.reddit.com/r/PokemonHome/comments/1bwr0l1/ |
| 2 | Excitedly sitting at 95% completion after more than a decade of playing., di thezemekis | scaricato | https://www.reddit.com/r/PokemonHome/comments/1l8oz88/ |
| 2 | Pokemon Connectivity Chart Update - LINK TO HI-RES IN TEXT, di Muddy0258 | scaricato | https://www.reddit.com/r/PokemonHome/comments/1siu40m/ |
| 2 | Pokemon Home COMPLETE Living Dex List, Spreadsheet Edition, di tjdavis41 | scaricato | https://www.reddit.com/r/PokemonHome/comments/f3yj34/ |
| 2 | Shiny Chances - An Update, di SerebiiNet | scaricato | https://www.reddit.com/r/PokemonLetsGo/comments/a48ruf/ |
| 2 | [Megathread] Trade/Battle Hub, di MagnusRune | scaricato | https://www.reddit.com/r/PokemonLetsGo/comments/e5hyk7/ |
| 2 | Maxed Shiny Living Dex - Max AVs and IVs with (mostly) competitive natures and movesets, di Kipter76 | scaricato | https://www.reddit.com/r/PokemonLetsGo/comments/uxe12w/ |
| 2 | After 2 playthroughs, 3 Mt Battle climbs and a bunch of PokeSpot encounters, I completed and moved my XD living dex into HOME. I just couldn't leave any Pokemon behind with Cipher., di awestom | scaricato | https://www.reddit.com/r/PokemonXD/comments/1m55ms3/ |
| 2 | [Emerald] Officially dons with my Hoenn Pokédex!, di Dianecite | scaricato | https://www.reddit.com/r/ProfessorOak/comments/irslpt/ |
| 2 | RemindMeBot Info v2.1, di Watchful1 | scaricato | https://www.reddit.com/r/RemindMeBot/comments/e1bko7/ |
| 2 | After some tinkering I got Pokemon trading working on the TrimUI Smart Pro. Now I can make a living dex the good old fashioned way!, di TormentedSpirit | scaricato | https://www.reddit.com/r/SBCGaming/comments/1bygkqx/ |
| 2 | Tutorial GBA Multiplayer Online And Local, di PalacioGamer | scaricato | https://www.reddit.com/r/SBCGaming/comments/1d44nn6/ |
| 2 | Trading pokemon between two completely different devices is wild!, di villazeros | scaricato | https://www.reddit.com/r/SBCGaming/comments/1r8erdj/ |
| 2 | [gen2] How to breed an army of Shinies with Red Gyarados, di Chamale | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/8w0ypo/ |
| 2 | [1] [2] Speed up gameplay (and egg hatching) in Virtual Console, di toddwithoned | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/xpwue8/ |
| 2 | [IX] Shiny Sandwich Guide Revisions! I had some issues with my last one that I found, so I went through the calculator and found everything wrong with my recipe, in addition to the Cucumber/Pickle AND | scaricato | https://www.reddit.com/r/ShinyPokemon/comments/zt00q3/ |
| 2 | Wanna complete B2W2? ULTIMATE To-Do List of B2W2!!, di NewAgeHydreigons | scaricato | https://www.reddit.com/r/pokemon/comments/10ttogh/ |
| 2 | r/pokemon is looking for new moderators! Apply within, di DavidLuizshair | scaricato | https://www.reddit.com/r/pokemon/comments/1afr6fn/ |
| 2 | /r/Pokemon is looking for moderators! Apply within!, di Ferretsroq | scaricato | https://www.reddit.com/r/pokemon/comments/1mznkh2/ |
| 2 | Gen I Yellow - List of modified trainers and their spawned Pokémon when using the Trainer Fly glitch, di Kyphis | scaricato | https://www.reddit.com/r/pokemon/comments/1n164g4/ |
| 2 | Gen I R/B & Y - Map of Pokémon spawnable with the Trainer Fly Glitch, di Kyphis | scaricato | https://www.reddit.com/r/pokemon/comments/1n7627e/ |
| 2 | Pokémon Day Presents 2026 Hype Megathread, di pokemon-trainer-blue | scaricato | https://www.reddit.com/r/pokemon/comments/1rg7686/ |
| 2 | Japanese Pokewalker connect with North American HG/SS game?, di sourpickle28 | scaricato | https://www.reddit.com/r/pokemon/comments/2vmvwv/ |
| 2 | [Guide] Getting ANY Pokémon you want in Gold & Silver!, di UW_Unknown_Warrior | scaricato | https://www.reddit.com/r/pokemon/comments/4a6abq/ |
| 2 | Shiny Breeding Exploit., di anon14118 | scaricato | https://www.reddit.com/r/pokemon/comments/5iugaw/ |
| 2 | Step by step guide on how to obtain a Pokebank-compatible Mew in Red/Blue UE, with working 8F ACE setup, di Crystal__ | scaricato | https://www.reddit.com/r/pokemon/comments/5q6zyq/ |
| 2 | Getting gen 1 Mew in Yellow guide (Does not work on R/B and vice versa), di Masked_koopa | scaricato | https://www.reddit.com/r/pokemon/comments/5q8zlg/ |
| 2 | Guide to shiny breeding mechanics in Gen 2, di Nishi7 | scaricato | https://www.reddit.com/r/pokemon/comments/8hf859/ |
| 2 | DNS Exploit Gen 4 Checklist, di TLBidoof | scaricato | https://www.reddit.com/r/pokemon/comments/cs84d1/ |
| 2 | Complete list of Pokémon and shiny forms with matching Pokéballs, di OracleLink | scaricato | https://www.reddit.com/r/pokemon/comments/eey41z/ |
| 2 | Nearly 13 years ago, I bred a Porygon2 for competitive use in BW during college. Now this digital duck has become one of my most treasured partners in every game since then up to this point., di Noaxz | scaricato | https://www.reddit.com/r/pokemonribbons/comments/18n6upy/ |
| 2 | Any advice for the battle tree I'm about to give up, di LadyCiel97 | scaricato | https://www.reddit.com/r/pokemonribbons/comments/18sbp6k/ |
| 2 | Updated my overview: Transfer Pokémon from 2002 to 2024, di CengizMan | scaricato | https://www.reddit.com/r/pokemonribbons/comments/1997e0q/ |
| 2 | Poké Pelago: Shiny Hunting on Isle Abeens, di Asura_Ronin | scaricato | https://www.reddit.com/r/pokemontrades/comments/5o4skp/ |
| 2 | Rule 10B | letto: estratto senza affermazioni pertinenti | https://www.reddit.com/r/pokemontrades/wiki/rules |
| 2 | blacklist IX, di sneakpeekbot | scaricato | https://www.reddit.com/r/sneakpeekbot/comments/o8wk1r/ |
| 2 | Pokemon Diamond and Pearl mystery gifts not working?, di DazzlingExcitement | scaricato | https://www.reddit.com/r/wiimmfi/comments/ezoj8f/ |
| 2 | HGSS Mystery Gift, di Euphoric_Dealer_4841 | scaricato | https://www.reddit.com/r/wiimmfi/comments/skwg3j/ |
| 2 | Pokemon BW2 Mystery Gift Dates, di _TanMan | scaricato | https://www.reddit.com/r/wiimmfi/comments/wv6nsp/ |
| 3 | collegamento del post | letto: estratto con 2 affermazioni, verificate | https://www.reddit.com/gallery/1n7627e |
| 3 | collegamento del post | letto: estratto con 2 affermazioni, verificate | https://www.reddit.com/gallery/irslpt |
| 3 | rules | letto: estratto con 1 affermazioni, verificate | https://www.reddit.com/r/PokePortal/wiki/index/rules |
| 3 | Quick Start Guide | letto: estratto senza affermazioni pertinenti | https://www.reddit.com/r/pokemontrades/wiki/quickstart |

### preview.redd.it (125)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/0qlsadv2mkcd1.png?width=2100&format=png&auto=webp&s=54da3f6f2975392777e4cbcf7f68eb605a2269f6 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/13bpdgsj7buc1.png?width=1137&format=png&auto=webp&s=fafbf21a41e2fc884059f3b2874ca54e2f8b6a1d |
| 2 | senza descrizione | letto a vista: divisore di pagina o icona: nessun contenuto | https://preview.redd.it/1j339kogz9uc1.png?width=1920&format=png&auto=webp&s=fa705f284a58be96df17bd82e155d818a520575c |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/1v4zx2q2nxre1.png?width=1080&format=png&auto=webp&s=febec097ea6e4acc6dac9f0868980ca3abf3a42d |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/2qhl43sfwauc1.png?width=1855&format=png&auto=webp&s=07e65c8eaa04c2cf90be882470a8c64ee24d4fff |
| 2 | Image credit to u\/MaryHadALittleDog and u\/Gimikyu\_ | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/2y458ygw57uc1.png?width=1137&format=png&auto=webp&s=28962b87d70e88ffb9a06231f44bbed64f7b020e |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/3378nifdtxre1.jpeg?width=1284&format=pjpg&auto=webp&s=867aca36b663a9e9fdcfa66b07cbb067beab896f |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/34jwf022skre1.jpeg?width=1179&format=pjpg&auto=webp&s=394e2e36839a0304bc99255d97627f7c850ea8dd |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/3b60vobwt3se1.jpeg?width=1284&format=pjpg&auto=webp&s=27e9e882d0d1e66c3b2ba44edd9bd590d0837ee6 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/3s6fqzn81v1c1.jpeg?width=1170&format=pjpg&auto=webp&s=b91d128d66651813227517f6bd8c7355e1aa3eea |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/48tg1cz70edd1.jpeg?width=1170&format=pjpg&auto=webp&s=13e9469d448ecb33276230d1432b4089a5b2ce8a |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/4ebywpxvdase1.jpeg?width=931&format=pjpg&auto=webp&s=becc385fe48ca916192598a92b85045487f6158a |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/4hmzwmyofwre1.png?width=1080&format=png&auto=webp&s=c793286c11ca75c9d176b964dc58baa342969440 |
| 2 | Image credit to u\/MaryHadALittleDog and u\/Gimikyu\_ | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/5p5xjjlqsauc1.png?width=938&format=png&auto=webp&s=c1943b60bb7680e882eb80a2cd77ac003303d5c9 |
| 2 | senza descrizione | letto a vista: schermata di gioco (Heracross dalla capocciata in Console Virtuale, erba di Diamante Lucente): incontro già noto | https://preview.redd.it/647jcdzdauce1.jpeg?width=3024&format=pjpg&auto=webp&s=a0faa7797bd6b2b2ca6444d1e86be9a7d90445bf |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/67d3fhvm67uc1.png?width=1128&format=png&auto=webp&s=0a5acab3f22b878b2bc03978ecb413e5c8a68f9c |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/6keotrncuxjh1.jpeg?width=1080&format=pjpg&auto=webp&s=c8dd757a922794ca1fcdb2eae5ad1d31f034c7a2 |
| 2 | senza descrizione | letto con OCR: estratto con 1 affermazioni, verificate | https://preview.redd.it/6s67ltsbiihg1.jpeg?width=1170&format=pjpg&auto=webp&s=56a75c4181764ef9449097ba9f1ad0b85cf109fc |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/7iaikg5z27uc1.png?width=855&format=png&auto=webp&s=c5653a78d2c50d695962ab1eb498b7be8e96da37 |
| 2 | Image credit to u\/MaryHadALittleDog | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/7o7oyvgv7buc1.png?width=1920&format=png&auto=webp&s=0955ed6fabe258f865364fad65edee12b8014147 |
| 2 | senza descrizione | letto a vista: frammento d'interfaccia (Reddit, profilo di HOME, FBI sul 3DS, menu del 3DS): nessun contenuto sulla collezione | https://preview.redd.it/89n2j4udcwre1.jpeg?width=1080&format=pjpg&auto=webp&s=4a0466749e8a2fc5b2a97deff042da88871f5a46 |
| 2 | senza descrizione | letto a vista: schermata di un deposito di Pokémon: nessuna voce nuova | https://preview.redd.it/8ph5hib8bz1g1.jpeg?width=4032&format=pjpg&auto=webp&s=931bc98c319e5e90d211d8be4c4ce320d067f658 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/a0s6uftttxre1.jpeg?width=1179&format=pjpg&auto=webp&s=d63aa0d5f3b235778138db4c71ac60198d78c389 |
| 2 | Image credit to u\/MaryHadALittleDog and u\/Gimikyu\_ | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/blb1dsfd67uc1.png?width=1126&format=png&auto=webp&s=f9b33de169d69b1fa78ee94aa7f33a616d962fa5 |
| 2 | senza descrizione | letto con OCR: estratto con 3 affermazioni, verificate | https://preview.redd.it/bzpd5bgqourg1.jpeg?width=2160&format=pjpg&auto=webp&s=b3abe958cade57264edc09b42308f148d258564f |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/cswslruf90qd1.jpeg?width=1170&format=pjpg&auto=webp&s=de82c2a0f79ffea04c36fc1d0d7f4b408ffda093 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/dadfqc6hkn2g1.jpeg?width=1080&format=pjpg&auto=webp&s=0df4deeb36b7b50bfc5bc83ee2512bb4716673fa |
| 2 | senza descrizione | letto con OCR: estratto con 10 affermazioni, verificate | https://preview.redd.it/e2hzc17kbxjh1.jpeg?width=1228&format=pjpg&auto=webp&s=c1b8f6e575f77434f1cae8bad983d459752e3220 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ehpi5i4hagtc1.jpeg?width=1170&format=pjpg&auto=webp&s=1186e79995853b53dc1b91c00218521b7a3067d5 |
| 2 | senza descrizione | letto con OCR: estratto con 9 affermazioni, verificate | https://preview.redd.it/f8qiq56cn0tg1.png?width=9600&format=png&auto=webp&s=2d532960dbec74530c85a96402b76da961ff4a6c |
| 2 | Image credit to u\/MaryHadALittleDog and u\/Gimikyu\_ | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/iarrgyop67uc1.png?width=1126&format=png&auto=webp&s=ee639852fca1dee425601d63eebca7598739f965 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ivsm9yz75lcd1.png?width=842&format=png&auto=webp&s=5fbfd4fa859d79b8665e5d19782b0416f71d86db |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/kepgsj98wxre1.jpeg?width=1200&format=pjpg&auto=webp&s=308ae6a93565bf9b3f6f4c16e2aeec3aad965425 |
| 2 | senza descrizione | letto a vista: divisore di pagina o icona: nessun contenuto | https://preview.redd.it/kiuku56nz9uc1.png?width=1920&format=png&auto=webp&s=776e099d90293fb8d0825902cf168db590d5faa6 |
| 2 | senza descrizione | letto a vista: foto di console o schermata del titolo: nessun contenuto sulla collezione | https://preview.redd.it/klo8eykgm0se1.jpeg?width=1284&format=pjpg&auto=webp&s=c85a877fcfe058e4bc0fd284bcf3e4cfb887a4f5 |
| 2 | They look like this and they really stand out well | letto a vista: schermata di gioco (Heracross dalla capocciata in Console Virtuale, erba di Diamante Lucente): incontro già noto | https://preview.redd.it/l33l6z6oz6z71.png?width=1280&format=png&auto=webp&s=b10c04f546a000eec3a462b7aaa7f160bd7eb71f |
| 2 | senza descrizione | letto con OCR: estratto con 1 affermazioni, verificate | https://preview.redd.it/le65449qo4qd1.jpeg?width=1125&format=pjpg&auto=webp&s=59549e9ccf7dd42de3766e03716bbdf8ad3d6c63 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/lehsgj0hrxwg1.png?width=1080&format=png&auto=webp&s=7625aaa182e302ccde84720bde2e80a79bb80c4e |
| 2 | senza descrizione | letto con OCR: estratto con 3 affermazioni, verificate | https://preview.redd.it/lynmpk1wq5qe1.jpeg?width=1284&format=pjpg&auto=webp&s=4383c8ee86154a59e577c30e9e253c1d7fcd1ad3 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/m814c6xhcz1g1.png?width=1822&format=png&auto=webp&s=dad2b1a8fba3d92f8a25e2a619b897d4b9ddda31 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/mxmfnoesjwre1.png?width=1080&format=png&auto=webp&s=7cd5f015f69edf6414945eeeda2562f2b064d335 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/mxtgktc647uc1.png?width=1137&format=png&auto=webp&s=250512917b6947f60f1fb9790d46032b2085cde2 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/nx482vcs0xre1.jpeg?width=1080&format=pjpg&auto=webp&s=217a4cb73403d9d365cb6b1436b5307646e123a5 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/o5saweh9yc5b1.jpeg?width=1124&format=pjpg&auto=webp&v=enabled&s=ad81c1f09d9586d49cca2eb161d681c5ac70c2de |
| 2 | senza descrizione | letto a vista: frammento d'interfaccia (Reddit, profilo di HOME, FBI sul 3DS, menu del 3DS): nessun contenuto sulla collezione | https://preview.redd.it/ojd7oo3vtxre1.jpeg?width=1178&format=pjpg&auto=webp&s=4f012221753d3a382cb8758fe5f773d32b3bbdc8 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ossm8jdri0qd1.png?width=1080&format=pjpg&auto=webp&s=0e5b77eb746f17b1d6586fbe8cd4abb6af108904 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/pv7t5lw9gyjh1.jpeg?width=1125&format=pjpg&auto=webp&s=16764fba108f3caf9412bfb516db9f9ac58d8619 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/q2k9m6epn0se1.jpeg?width=1284&format=pjpg&auto=webp&s=e98283436c0c2e4416aa334c5c01d3a4252f814b |
| 2 | senza descrizione | letto a vista: meme: nessun contenuto | https://preview.redd.it/ql9lmusiuxuc1.jpeg?width=1280&format=pjpg&auto=webp&s=b7ecdabcb1f29984036e45e00d51f2e6a1b1faf3 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/qn0u9pk8f85b1.jpeg?width=556&format=pjpg&auto=webp&v=enabled&s=0755b4f24b3241b871848bf9f9ca407adc833cdd |
| 2 | senza descrizione | letto con OCR: estratto con 3 affermazioni, verificate | https://preview.redd.it/r1lkhh4tq8mh1.png?width=700&format=png&auto=webp&s=5f78f8c4748a8551826933975a71cb864eab1991 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/r5cvteio67uc1.png?width=1128&format=png&auto=webp&s=1770e0b9b2f313a1b97ca156ffe0eb78a0e36708 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/rfide9mu57uc1.png?width=1138&format=png&auto=webp&s=fa2b6cdad5bea0503822323fba89302b800be237 |
| 2 | senza descrizione | letto a vista: divisore di pagina o icona: nessun contenuto | https://preview.redd.it/t8wb1hihz9uc1.png?width=1920&format=png&auto=webp&s=b00e7167e2ef8939b7487f71a73acefbb48a1d6a |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/tapf38lep0qd1.jpeg?width=828&format=pjpg&auto=webp&s=856c4e0d3ec5907d5b7affb24094e3829d675c5a |
| 2 | senza descrizione | letto a vista: riga di tabella delle catene SOS (Toucannon): contenuto già nella guida ai sottolivellati letta | https://preview.redd.it/tk48jp7komje1.png?width=726&format=png&auto=webp&s=635ad7d5ede1bf28cbffc70526657d8bad4d1739 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/tzc70ywpvxre1.jpeg?width=1080&format=pjpg&auto=webp&s=cbd6ae14860f9776c3dc181404a8e1021de1b407 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/uaj39cuudywg1.png?width=1074&format=png&auto=webp&s=d52740ab5de1c02745484e416cd56d12cf7ec2f2 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ulqlelparpre1.jpeg?width=1284&format=pjpg&auto=webp&s=d4dbeab70e1d38cb23a865402b068a8a7a599432 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/uztq02p8wauc1.png?width=1885&format=png&auto=webp&s=6906a462565fbacddaf71bf771e300fce1345ebe |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/vzyv7yxcp0se1.jpeg?width=1284&format=pjpg&auto=webp&s=69c93802b5823217b5257a0c8cee34770f3f25cd |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/w3n4tpysqhjh1.jpeg?width=1920&format=pjpg&auto=webp&s=e356229bae933ba04f8c9b8e5207133ffbfcfc7b |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/wqwppuahpxre1.png?width=1080&format=png&auto=webp&s=f0385fec7b5e7459cc20d131002475a1adb63b2d |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/x1rvwuxbp0se1.jpeg?width=1284&format=pjpg&auto=webp&s=f99f465058b96bda49609a815d39311029c8f97b |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/x8wru35hvauc1.png?width=1487&format=png&auto=webp&s=e03c18b975b235cee1801e786e795ef3ece7ff26 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/xiyliezrzt6f1.png?width=1440&format=png&auto=webp&s=5303f0e58aca8ed5d204555bed3bad3efe415aa5 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/xy062jdv8buc1.png?width=1920&format=png&auto=webp&s=59760fdfb92d1c3a918e00829b1d5f911e8f01ea |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ydu58lg1l2qd1.jpeg?width=3468&format=pjpg&auto=webp&s=277958d83bff24bab568d90dde378ab0eca47418 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/yj09gqatdrlb1.jpeg?width=4032&format=pjpg&auto=webp&s=9044e06e72dad0ec9bc77cabfa2ffe25b4a45156 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ymngby1w05bg1.jpg?width=1867&format=pjpg&auto=webp&s=6aed42649cf0af96bb23950ad4f576103075302d |
| 2 | senza descrizione | letto a vista: divisore di pagina o icona: nessun contenuto | https://preview.redd.it/ypn1gsalz9uc1.png?width=1920&format=png&auto=webp&s=5a2f8511cba290c6045c6e6a91c598f38677d1b2 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/yt5puzzco12g1.png?width=1080&format=png&auto=webp&s=91b9035a160566ef3e8719e5f0fa95c870214af6 |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/zazewpl611qd1.jpeg?width=552&format=pjpg&auto=webp&s=73593f3c5e2bb6c2869660ede0032b65a6d81b83 |
| 2 | senza descrizione | letto a vista: divisore di pagina o icona: nessun contenuto | https://preview.redd.it/zq52r8bjz9uc1.png?width=1920&format=png&auto=webp&s=017e5037961e9c8ae757adc4c6970fd9ee748fc1 |
| 3 | Poke Portal Menu in Pokemon Scarlet \/ Violet | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/2ze550pgb66b1.jpg?width=1280&format=pjpg&auto=webp&s=e733298a2f4b6ea6234dd9880f43d92ae550fff7 |
| 3 | senza descrizione | letto a vista: foto di console o schermata del titolo: nessun contenuto sulla collezione | https://preview.redd.it/37fwjuc9hgkg1.jpeg?width=3000&format=pjpg&auto=webp&s=c74ca0103fc3e87bb9891209e1ba061c06c65345 |
| 3 | DNS Exploited Larvitar from VGE 2012 Event | letto con OCR: estratto con 1 affermazioni, verificate | https://preview.redd.it/431czr856kva1.png?width=1080&format=png&auto=webp&s=f3f972fcb3cbba2774e2b4875f81f063f9db4810 |
| 3 | Megathread Sidebar Widget located on the right side of r\/PokePortal page | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/4tnw0w65c2hb1.png?width=331&format=png&auto=webp&s=d9718dcec855d00acea42a47430de42c9d2583ba |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/4zfj0fz6hgjg1.jpeg?width=1080&format=pjpg&auto=webp&s=51daf319ce7f423ac9c4dd7ab63833909ac08ab0 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/5tq8ukwc6j6g1.jpeg?width=1179&format=pjpg&auto=webp&s=62e1cff17b05a88ebed239090ef349e188e72fb2 |
| 3 | senza descrizione | letto con OCR: estratto con 1 affermazioni, verificate | https://preview.redd.it/66p7ztgcsova1.png?width=2300&format=png&auto=webp&v=enabled&s=d8d16c0d2ca024702e2f9d48b1a2055b7f5dc8ae |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/6eow3crcvsmg1.jpeg?width=3024&format=pjpg&auto=webp&s=0860c0773426e61342bdbbcf49b05410e7a975c3 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/72oyhufvp01d1.png?width=2100&format=png&auto=webp&s=f532b82f90302ca8fdec0fc3ce4f07e0f0013124 |
| 3 | We choose YOU! | letto a vista: meme: nessun contenuto | https://preview.redd.it/7gm1jy8a15g91.png?width=1800&format=png&auto=webp&s=4dfac5eed2824f36b105d6d2ae195a92969f5cb8 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/8938p2z71i3f1.jpeg?width=3072&format=pjpg&auto=webp&s=2cf9f0f220b035a72df983323bfa4cca67e3357e |
| 3 | senza descrizione | letto con OCR: estratto con 11 affermazioni, verificate | https://preview.redd.it/9yokzoynfmug1.png?width=9600&format=png&auto=webp&s=7fe7a48aaca35e569a9d1f7393977ca3e7018970 |
| 3 | senza descrizione | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | https://preview.redd.it/b2e86br8nhq91.jpg?width=4032&format=pjpg&auto=webp&s=cae260fad4fb2e4870189c52af093f73c9671113 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/bfd0iqminskd1.jpeg?width=1235&format=pjpg&auto=webp&s=96f649c8ec54377bd3a3f6ae7f77bb84f34a8ede |
| 3 | Ditto Blocks Map + Tips | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/cgk1hulrm7uc1.png?width=2048&format=png&auto=webp&s=3c9bfd54df3aaafc9a3e116ede12c0fc0cf01a1e |
| 3 | senza descrizione | letto a vista: frammento d'interfaccia (Reddit, profilo di HOME, FBI sul 3DS, menu del 3DS): nessun contenuto sulla collezione | https://preview.redd.it/cyxggbukdxyf1.jpeg?width=3024&format=pjpg&auto=webp&s=a3c15ed64488a80ed410abf1d78d49f4a18fb3a5 |
| 3 | Courtesy of u\/Gimikyu\_ | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/e7y5vrf2kkzb1.png?width=1800&format=png&auto=webp&s=0176f17405efad3e27438dccdac3738dcba3dca8 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/et3i2y4evsmg1.jpeg?width=3024&format=pjpg&auto=webp&s=c89b93d5f2b721c2bded02afa36dfc5df78957f0 |
| 3 | senza descrizione | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | https://preview.redd.it/g9sh9br8nhq91.jpg?width=4032&format=pjpg&auto=webp&s=de5cf5d49cfeff82c81cff6115a952df98bf4ca2 |
| 3 | BBQs Cheatsheet: 4-Star Sandwich, Wild Tera Pokemon, Locations, and Tips | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/gdzyj0zlm7uc1.png?width=2048&format=png&auto=webp&s=1355d40d2877da70a880de71a3cc33f331a7d8c4 |
| 3 | This Phanpy has a natural IV distribution and looks good at first, until you notice that the OTID is 00000, which means it's very likely fake. | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/gxyiazrr2kva1.jpg?width=1080&format=pjpg&auto=webp&s=a1d8890abfbc95e99596004a3e048d9899d2fa02 |
| 3 | senza descrizione | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | https://preview.redd.it/hehwq0dfupmf1.png?width=941&format=png&auto=webp&s=6daa9b5974178fe30546ed1ba925143aaa8927c9 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ipeiqvefvsmg1.jpeg?width=3024&format=pjpg&auto=webp&s=277b0a73d1dd048f3a98427ccca4260e2ff7c416 |
| 3 | senza descrizione | letto a vista: foto di console o schermata del titolo: nessun contenuto sulla collezione | https://preview.redd.it/j13lpz9259mg1.jpeg?width=1440&format=pjpg&auto=webp&s=98272860b2a122699e3cb75e2257667ffe5220ef |
| 3 | This Bulbasaur is obviously fake because it has 6 perfect IVs and the OT is BlainesYT, a youtuber and known genner. | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/jnmwa86c2kva1.jpg?width=1080&format=pjpg&auto=webp&s=bf8df85c3d982d665ac3ab3320bbd2245bbb1f22 |
| 3 | Infographic by u\/MaryHadALittleDog | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/knyo9yde98pb1.png?width=960&format=png&auto=webp&s=23514c3f9eff0d0a63cb25b1d9fed5474bf30cae |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/o0zs38z8tvpd1.jpeg?width=710&format=pjpg&auto=webp&s=fdc568d13e3c8f4d2e84addcf2aec6325c67e7e7 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/po955zpgvsmg1.jpeg?width=3024&format=pjpg&auto=webp&s=2ec04da33bbc89c4140ed823185f4819c82d161e |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/pwrs9gti0cqb1.png?width=1080&format=pjpg&auto=webp&s=1cbfd7d7a85510f41758b85d05c31fd529803d21 |
| 3 | Top Menu Bar, clicking the down arrow shows each individual Live Megathread | letto a vista: frammento d'interfaccia (Reddit, profilo di HOME, FBI sul 3DS, menu del 3DS): nessun contenuto sulla collezione | https://preview.redd.it/q9bh6zrwe66b1.png?width=365&format=png&auto=webp&s=c0725a748ddd1a5e265f0b06e77822e94ae7dbfd |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/sl3kspdcz30c1.png?width=3024&format=png&auto=webp&s=9d9023919693770caab400bcea52a439b2afa7eb |
| 3 | Do you have a Link Code? | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/slqj5o6xjkzb1.jpg?width=1280&format=pjpg&auto=webp&s=ff251068f225aaff557045d54e44800b4283291f |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/ucfxhdphvsmg1.jpeg?width=3024&format=pjpg&auto=webp&s=3c46be2315277bb2cc086f3373f34324b6ce42e7 |
| 3 | Live Megathreads located at the left side of this post as a list | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/v6iy6hf1c2hb1.png?width=1260&format=png&auto=webp&s=df9484c2a53fce413e2d757ee40afdcb59cb9c75 |
| 3 | senza descrizione | letto con OCR: estratto con 2 affermazioni, verificate | https://preview.redd.it/v888sbhatvpd1.jpeg?width=788&format=pjpg&auto=webp&s=53369d55213d182394d18003bdf0c94ac0bd85d7 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/vvcinxvjzjva1.jpg?width=1080&format=pjpg&auto=webp&s=27c8cf33670cf3555efebfc0720b5231f4e06ee2 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://preview.redd.it/wb5auf4ubvne1.jpeg?width=3000&format=pjpg&auto=webp&s=a9fc970120eeb24539c67ef2f926dc3b3d88a918 |

### youtube.com (81)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 1 | Cherish ball dex | trascritto: estratto con 13 affermazioni, verificate | https://www.youtube.com/watch?v=mGM_nNGAEgU |
| 2 | Super Mario World -- Credits Warp in 5:59.6 (First Time Ever on Console) | trascritto: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=14wqBA5Q1yc |
| 2 | Pokemon Sun and Moon PokeBank: How to transfer shiny Pokemon from Gen 1 (100% WORKS!!!) | trascritto: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=5uDQLUi0ZEo |
| 2 | vegeta throws dog bones at guildo | trascritto: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=6XX5nIQqjrQ |
| 2 | TasBlock at AGDQ 2017: TASBot | trascritto: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=7CgXvIuZR40&t=2s |
| 2 | Pokemon Blue: "Jailbreaking" the Gameboy with 8F (no TASing needed) | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=D3EvpRHL_vk |
| 2 | TFS Cell - I HAVE SO MANY QUESTIONS | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=NsEIu6-lciA |
| 2 | Tasbot does Tasblock - Awesome Games Done Quick 2017 - Part 170 | trascritto: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=Ukq29ePnTqI&t=1740s |
| 2 | Using 8F to turn Pallet Town into "Twinleaf Town", 'permanently' (Red/Blue) | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=ddSHGg4-qSY |
| 2 | SNES Code Injection -- Flappy Bird in SMW | trascritto: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=hB6eY73sLV0 |
| 2 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=14wqBA5Q1yc |
| 2 | Pomeg Glitch | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=1cEm84fUmE4&t=0s |
| 2 | Professor Oak | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=1nC7gAAdSPo&list=PLWQDwiGdrVjkPMnCe9P73FPzeDWUrgT6V&pp=iAQB |
| 2 | Here's | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=5CtLqTc8IaM |
| 2 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=5uDQLUi0ZEo&lc= |
| 2 | Have a biscuit! | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=6XX5nIQqjrQ |
| 2 | Catch 'em All | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=7dcg_XMBUTI&list=PLWQDwiGdrVjnvvVbFq9bM4nGc4mCx3_5-&pp=iAQB |
| 2 | here | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=CL3xn_Miai0 |
| 2 | here | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=Csq0y-npQhI |
| 2 | https://www.youtube.com/watch?v=Es6Lg0yCEZ4 | trascritto: estratto con 57 affermazioni, verificate | https://www.youtube.com/watch?v=Es6Lg0yCEZ4 |
| 2 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=EvFSPUr6GFY |
| 2 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto con 13 affermazioni, verificate | https://www.youtube.com/watch?v=H8AgGp5cqPI |
| 2 | here | trascritto: estratto con 70 affermazioni, verificate | https://www.youtube.com/watch?v=ISPbxFiZkNg |
| 2 | This video details it out and has the QR Codes. | trascritto: estratto con 12 affermazioni, verificate | https://www.youtube.com/watch?v=IdlKn5oJyxI |
| 2 | https://www.youtube.com/watch?v=Ld2YphF-HVI&t=1s | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=Ld2YphF-HVI&t=1s |
| 2 | The domiNATION's Origin Dex Challenge | trascritto: estratto con 83 affermazioni, verificate | https://www.youtube.com/watch?v=NByMz7VUCr4 |
| 2 | here | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=NeJeWOcWS5Y |
| 2 | Semi-Perfect Cell is that you? | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=NsEIu6-lciA |
| 2 | this TAS | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=OPcV9uIY5i4 |
| 2 | original video | trascritto: estratto con 17 affermazioni, verificate | https://www.youtube.com/watch?v=Om0Wljzq5Oc |
| 2 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=P28kp66XMw4 |
| 2 | here | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=PRq7rJ7E7hU |
| 2 | CandyEvie's "How to Clone Pokemon & Items WITHOUT a Cheating Device!" Guide | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=PRq7rJ7E7hU&pp=ygUUZW1lcmFsZCBjbG9uZSBnbGl0Y2g%3D |
| 2 | Youtube link | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=PsIb3OZaYAs |
| 2 | The domiNATION's Gen 2 Origin Dex Challenge | trascritto: estratto con 49 affermazioni, verificate | https://www.youtube.com/watch?v=QyK6gKosVnk |
| 2 | Reshiram's Trainer's Switch-only HOME Dex Guide | trascritto: estratto con 13 affermazioni, verificate | https://www.youtube.com/watch?v=RHybpfl1Cgo |
| 2 | The domiNATION's Gen 3 Origin Dex Challenge | trascritto: estratto con 73 affermazioni, verificate | https://www.youtube.com/watch?v=UPgq1is8MNg |
| 2 | what they did this year | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=Ukq29ePnTqI&t=29m |
| 2 | Cute Charm Glitch | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=XjBAf0E8Zv8 |
| 2 | lv23 Kingambits | letto: video senza parlato, letti titolo e descrizione: estratto con 1 affermazioni, verificate | https://www.youtube.com/watch?v=alqy1Truez8 |
| 2 | this | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=ddSHGg4-qSY |
| 2 | here | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=g9rq5c8Lh7k |
| 2 | All Three Starters | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=g9rq5c8Lh7k&pp=ygUUc3RhcnRlcnMgZ2VuIDIgY2xvbmU%3D |
| 2 | Additional Video Guide | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=grQLseuc4YE |
| 2 | this guy | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=hB6eY73sLV0 |
| 2 | here | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=p9IhBTcTw9w |
| 2 | 8F Mew Guide | trascritto: estratto con 19 affermazioni, verificate | https://www.youtube.com/watch?v=rvhuJsS4EhE |
| 2 | here | trascritto: estratto con 19 affermazioni, verificate | https://www.youtube.com/watch?v=rvhuJsS4EhE&t=2259s&pp=ygUVYXVzdGluIGpvaG4gcGxheXMgbWV3 |
| 2 | here | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=ubPS74aiMRo |
| 2 | one | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=wQ39NwjFwfE |
| 2 | follow up | trascritto: estratto con 29 affermazioni, verificate | https://www.youtube.com/watch?v=yyIa9611uZk |
| 2 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://youtube.com/shorts/MC8UcAATaE4 |
| 3 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | http://www.youtube.com/watch?v=Sw0h7ImFsAs |
| 3 | *^jelome1989* | catalogo letto: 110 video in catalogo, 5 scelti per tema: 5 letti dalla trascrizione, 0 senza testo ricavabile (canali/senza-testo.json) | https://www.youtube.com/channel/UCJ6244ZF0wybrxZxUNS--AA |
| 3 | *^TheZZAZZGlitch* | catalogo letto: 143 video in catalogo, 12 scelti per tema: 12 letti dalla trascrizione, 0 senza testo ricavabile (canali/senza-testo.json) | https://www.youtube.com/channel/UCKlA7qF9XKwu79ULYmVu28w |
| 3 | ReneaCollects | catalogo letto: 526 video in catalogo, 77 scelti per tema: 75 letti dalla trascrizione, 2 senza testo ricavabile (canali/senza-testo.json) | https://www.youtube.com/channel/UCNOJh-R1C9OBC4TqNwEAMMg |
| 3 | *^Crystal_* | catalogo letto: 150 video in catalogo, 13 scelti per tema: 13 letti dalla trascrizione, 0 senza testo ricavabile (canali/senza-testo.json) | https://www.youtube.com/channel/UCQcizw_rc-q55lmwU3w6-wA |
| 3 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=98_azamLeh4 |
| 3 | Video Proof of Isle Abeens Shiny Hunting | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=9EKfcIpYS2w&t=1s%2F |
| 3 | Youtube | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=Dh2WcRJOVPU |
| 3 | collegamento del post | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=GWWCicAWpNY |
| 3 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto con 13 affermazioni, verificate | https://www.youtube.com/watch?v=H8AgGp5cqPI&t=32s |
| 3 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto con 13 affermazioni, verificate | https://www.youtube.com/watch?v=H8AgGp5cqPI&t=9m47s |
| 3 | https://www.youtube.com/watch?v=KlxO\_Ge\_BdI&t=72s | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=KlxO_Ge_BdI&t=72s |
| 3 | https://www.youtube.com/watch?v=NeJeWOcWS5Y&t=52s | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=NeJeWOcWS5Y&t=52s |
| 3 | https://www.youtube.com/watch?v=Qcp4vxyaUJc | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=Qcp4vxyaUJc |
| 3 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=WD_GVaQwn8o |
| 3 | link | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=fKiRIMDNj4A |
| 3 | Here's | letto: video senza parlato, letti titolo e descrizione: estratto con 7 affermazioni, verificate | https://www.youtube.com/watch?v=jR5rov2e6PU |
| 3 | https://www.youtube.com/watch?v=k0HFRpqvSk4&t=3s&ab\_channel=Voltzo%28Manectric77%29 | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=k0HFRpqvSk4&t=3s&ab_channel=Voltzo%28Manectric77%29 |
| 3 | link | trascritto: estratto senza affermazioni pertinenti | https://www.youtube.com/watch?v=mQLkeK3ETP4 |
| 3 | Glitzer Popping | trascritto: estratto con 6 affermazioni, verificate | https://www.youtube.com/watch?v=nOEwPnv2TFM |
| 3 | Odd Tinkering | catalogo letto: 164 video in catalogo, 3 scelti per tema: 3 letti dalla trascrizione, 0 senza testo ricavabile (canali/senza-testo.json) | https://youtube.com/@OddTinkering |
| 3 | Retro Game Corps | catalogo letto: 946 video in catalogo, 2 scelti per tema: 2 letti dalla trascrizione, 0 senza testo ricavabile (canali/senza-testo.json) | https://youtube.com/@RetroGameCorps |
| 3 | Scott the Woz | catalogo letto: 292 video in catalogo, 0 scelti per tema: 0 letti dalla trascrizione, 0 senza testo ricavabile (canali/senza-testo.json) | https://youtube.com/@ScottTheWoz |
| 3 | The Retro Future | catalogo letto: 628 video in catalogo, 1 scelti per tema: 1 letti dalla trascrizione, 0 senza testo ricavabile (canali/senza-testo.json) | https://youtube.com/@TheRetroFuture |
| 3 | Wulff Den | catalogo letto: 1300 video in catalogo, 10 scelti per tema: 9 letti dalla trascrizione, 1 senza testo ricavabile (canali/senza-testo.json) | https://youtube.com/@WulffDen |

### bulbapedia.bulbagarden.net (77)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | experience underflow glitch, enabling it to jump to level 100 immediately | letto: estratto con 2 affermazioni, verificate | http://bulbapedia.bulbagarden.net/wiki/Experience |
| 2 | This list | letto: estratto con 2 affermazioni, verificate | http://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_index_number_%28Generation_I%29 |
| 2 | looked up here | letto: estratto senza affermazioni pertinenti | http://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_index_number_(Generation_I\ |
| 2 | Bulbapedia article | letto il 2026-10-05 dalla Wayback Machine (il sito risponde 403): il glitch dell'allenatore a lunga portata (2002) cattura Mew e quasi ogni altro Pokemon in Gen 1, funziona sulla Virtual Console ma un Mew così ottenuto passa Poke Transporter solo con OT GF e TID 22796 | http://bulbapedia.bulbagarden.net/wiki/Mew_glitch |
| 2 | Alpha Pokemon | letto: estratto con 5 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Alpha_Pok%C3%A9mon |
| 2 | Birth Island | letto: estratto con 4 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Birth_Island |
| 2 | senza descrizione | letto: estratto con 1 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Catch_Combo |
| 2 | Celebi and Bellsprout are in the same group | letto: estratto senza affermazioni pertinenti | https://bulbapedia.bulbagarden.net/wiki/Category:Pok%C3%A9mon_in_the_Medium_Slow_experience_group |
| 2 | Coin Case Glitch | letto: estratto con 4 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Coin_Case_glitches |
| 2 | Curtis | letto: estratto con 3 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Curtis |
| 2 | Cute Charm Glitch | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Cute_Charm_(Ability |
| 2 | https://bulbapedia.bulbagarden.net/wiki/DexNav#Calculated\_rates | letto: estratto con 3 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/DexNav |
| 2 | Dongle Method | letto: estratto con 8 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Dual-slot_mode |
| 2 | GBA eReader | letto: estratto con 3 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/E-Reader |
| 2 | here | letto: estratto con 3 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Fight_Safari_Zone_Pok%C3%A9mon_trick |
| 2 | https://bulbapedia.bulbagarden.net/wiki/Gender#Generation\_I | letto: estratto con 5 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Gender |
| 2 | GTS | letto: estratto con 9 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Global_Trade_System |
| 2 | Hayley ones | letto: estratto con 3 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Hayley |
| 2 | Hayley's Trades from | letto: estratto con 6 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Hayley%27s_trades |
| 2 | here | letto: estratto con 3 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Headbutt_tree |
| 2 | here | letto: estratto con 27 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/In-game_trade |
| 2 | here | letto: estratto con 4 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Item_duplication_glitch |
| 2 | trade with Jasmine in HeartGold/SoulSilver. | letto: estratto con 3 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Jasmine%27s_Steelix |
| 2 | senza descrizione | letto: estratto con 10 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/List\_of\_Wi-Fi\_English\_event\_Pok%C3%A9mon\_distributions\_(Generation\_V |
| 2 | senza descrizione | letto: estratto con 86 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/List\_of\_local\_English\_event\_Pok%C3%A9mon\_distributions\_(Generation\_IV |
| 2 | senza descrizione | letto: estratto con 106 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/List\_of\_local\_English\_event\_Pok%C3%A9mon\_distributions\_(Generation\_V |
| 2 | This bulbapedia list | letto: estratto con 51 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/List_of_local_Japanese_event_Pokémon_distributions_in_Generation_IV |
| 2 | senza descrizione | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Mew\_glitch |
| 2 | You can also get Mew from My Pokemon Ranch | letto: estratto con 6 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/My_Pok%C3%A9mon_Ranch |
| 2 | My Pokémon Ranch | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/My_Pokémon_Ranch |
| 2 | Pal Park | letto: estratto con 11 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pal_Park |
| 2 | Gen VIII | letto: estratto con 7 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pikachu_in_a_cap |
| 2 | Poké Radar Shiny Odds | letto: estratto con 5 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9_Radar |
| 2 | *Pokémon Battle Revolution* | letto: estratto con 8 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Battle_Revolution |
| 2 | *Pokémon Box Ruby & Sapphire* | letto: estratto con 4 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Box_Ruby_%26_Sapphire |
| 2 | *Pokémon Channel* | letto: estratto con 9 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Channel |
| 2 | *Pokémon Colosseum* | letto: estratto con 14 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Colosseum |
| 2 | WISHMKR Jirachi | letto: estratto con 9 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Colosseum_Bonus_Disc |
| 2 | *XD: Gale of Darkness* | letto: estratto con 11 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_XD:_Gale_of_Darkness |
| 2 | Poke-Transfer | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Poké_Transfer |
| 2 | Pokémon Battle Revolution | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Battle_Revolution |
| 2 | Pokémon Box: Ruby & Sapphire | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Box_Ruby_%26_Sapphire |
| 2 | Pokémon Channel | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Channel |
| 2 | Pokémon Colosseum | letto: estratto con 12 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Colosseum |
| 2 | Pokémon Dream RADAR | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Dream_Radar |
| 2 | Pokémon Dream World | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Dream_World |
| 2 | Pokémon Global Link | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Global_Link |
| 2 | Pokémon Ranger | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_Ranger_series |
| 2 | Pokémon Gale of Darkness XD | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Pokémon_XD:_Gale_of_Darkness |
| 2 | You can get Darkrai by loading a save file with Darkrai (or the mission) in Shadows of Almia | letto: estratto con 21 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Ranger_Net |
| 2 | https://bulbapedia.bulbagarden.net/wiki/Record\_mixing#Feebas\_factor | letto: estratto con 12 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Record_mixing |
| 2 | Bulbapedia | letto: estratto con 15 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Roaming_Pok%C3%A9mon |
| 2 | More details on Bulbapedia. | letto: estratto con 8 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Sinjoh_Ruins |
| 2 | Time Capsule Exploit | letto: estratto con 8 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Time_Capsule_exploit |
| 2 | https://bulbapedia.bulbagarden.net/wiki/Turnback\_Cave#Before\_encountering\_a\_pillar | letto: estratto con 10 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Turnback_Cave |
| 2 | level 63 in Sw/Sh | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | https://bulbapedia.bulbagarden.net/wiki/Victini_(Pok%C3%A9mon |
| 2 | Yancy | letto: estratto con 9 affermazioni, verificate | https://bulbapedia.bulbagarden.net/wiki/Yancy |
| 3 | senza descrizione | non raggiunto | http://bulbapedia.bulbagarden.net/wiki/List_of_Japanese_event_Pokémon_distributions_in_Generation_I |
| 3 | This list of Pokémon by index number | non raggiunto | http://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_by_index_number_%28Generation_II%29 |
| 3 | see here | non raggiunto | http://bulbapedia.bulbagarden.net/wiki/List_of_items_by_index_number_%28Generation_II%29 |
| 3 | senza descrizione | non raggiunto | http://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_breeding |
| 3 | here | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Anville_Town |
| 3 | Black City (Bulbapedia) | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Black_City |
| 3 | here | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Black_Tower |
| 3 | Honey Tree (Bulbapedia) | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Honey_Tree |
| 3 | senza descrizione | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/List_of_Transform_glitches |
| 3 | here is a wifi events | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/List_of_Wi-Fi_English_event_Pokémon_distributions_(Generation_IV |
| 3 | here | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/List_of_glitches_(Generation_V |
| 3 | here is local events | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/List_of_local_English_event_Pokémon_distributions_(Generation_IV |
| 3 | the full list of locations in each game by index number. | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/List_of_locations_by_index_number |
| 3 | senza descrizione | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Obedience |
| 3 | Pokémon: Let's Go, Pikachu! and Let's Go, Eevee! | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon:_Let%27s_Go,_Pikachu!_and_Let%27s_Go,_Eevee |
| 3 | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon\_HOME#Compatibility\_with\_Let.27s\_Go.2C\_Pikachu.21\_and\_Let.27s\_Go.2C\_Eevee.21 | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_HOME |
| 3 | here | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Prop |
| 3 | here | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/Union_Room |
| 3 | White Forest (Bulbapedia) | non raggiunto | https://bulbapedia.bulbagarden.net/wiki/White_Forest |

### github.com (66)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Releases · Ajarmar/universal-pokemon-randomizer-zx · GitHub | scaricato | https://github.com/Ajarmar/universal-pokemon-randomizer-zx/releases |
| 2 | Home · Ajarmar/universal-pokemon-randomizer-zx Wiki · GitHub | scaricato | https://github.com/Ajarmar/universal-pokemon-randomizer-zx/wiki |
| 2 | GitHub - DS-Homebrew/GodMode9i: GodMode9i Explorer - A full access file browser for the Nintendo DS and DSi consoles :godmode: · GitHub | scaricato | https://github.com/DS-Homebrew/GodMode9i |
| 2 | Pokemon DPPt & HGSS stops finding Wii after connecting to Pokemon Battle Revolution & My Pokemon Ranch (Wii) · Issue #415 · DS-Homebrew/nds-bootstrap · GitHub | scaricato | https://github.com/DS-Homebrew/nds-bootstrap/issues/415 |
| 2 | GitHub - FlagBrew/PKSM: Gen I to GenVIII save manager. · GitHub | scaricato | https://github.com/FlagBrew/PKSM |
| 2 | Home · FlagBrew/PKSM Wiki · GitHub | scaricato | https://github.com/FlagBrew/PKSM/wiki |
| 2 | Basics · FlagBrew/PKSM Wiki · GitHub | scaricato | https://github.com/FlagBrew/PKSM/wiki/Basics |
| 2 | Settings · FlagBrew/PKSM Wiki · GitHub | scaricato | https://github.com/FlagBrew/PKSM/wiki/Settings |
| 2 | DLS1-Files/IRAO/_list.txt at master · InternalLoss/DLS1-Files · GitHub | scaricato | https://github.com/InternalLoss/DLS1-Files/blob/master/IRAO/_list.txt |
| 2 | 8F-Helper/README.md at master · KernelEquinox/8F-Helper · GitHub | scaricato | https://github.com/KernelEquinox/8F-Helper/blob/master/README.md |
| 2 | Cheat Engine · LumaTeam/Luma3DS Wiki · GitHub | scaricato | https://github.com/LumaTeam/Luma3DS/wiki/Cheat-Engine |
| 2 | GitHub - MechanicalDragon0687/ndsForwarder: Generate and Install NDS Forwarders · GitHub | scaricato | https://github.com/MechanicalDragon0687/NDSForwarder |
| 2 | GitHub - MechanicalDragon0687/ndsForwarder: Generate and Install NDS Forwarders · GitHub | scaricato | https://github.com/MechanicalDragon0687/ndsForwarder |
| 2 | GitHub - RiiConnect24/DNS-Server: This server will allow you to connect to RiiConnect24 Servers when your Internet Service Provider does not work allow using Custom DNS. · GitHub | scaricato | https://github.com/RiiConnect24/DNS-Server |
| 2 | GitHub - TurdPooCharger/GBAVCSM: A GodMode9 script dedicated to handling GBA VC saves. · GitHub | scaricato | https://github.com/TurdPooCharger/GBAVCSM |
| 2 | GitHub - TuxSH/TWLSaveTool: 3DS homebrew app that allows you to read, write, and erase save files from NDS cartridges (2015-2016) · GitHub | scaricato | https://github.com/TuxSH/TWLSaveTool |
| 2 | GitHub - andrewbenington/OpenHome: Application for importing and transferring Pokémon between save files · GitHub | scaricato | https://github.com/andrewbenington/OpenHome |
| 2 | Release Citra save support · concreted/3DSync · GitHub | scaricato | https://github.com/concreted/3DSync/releases/tag/citra-sync |
| 2 | GitHub - francesco265/RtcPwalker: Patch for Pokemon HG/SS that allows the game to communicate with the Pokéwalker by using the 3DS built-in IR transceiver. · GitHub | scaricato | https://github.com/francesco265/RtcPwalker |
| 2 | GitHub - ghnr/sneakpeekbot: sneakpeekbot from reddit · GitHub | scaricato | https://github.com/ghnr/sneakpeekbot |
| 2 | GitHub - kristopheles/monarium: Customizable Pokédex generator and tracker. Self-hosted, offline-first, 11 languages. · GitHub | scaricato | https://github.com/kristopheles/monarium |
| 2 | GitHub - kuroppoi/entralinked: A standalone Game Sync emulator for Pokémon Black & White. · GitHub | scaricato | https://github.com/kuroppoi/entralinked |
| 2 | GitHub - mtheall/ftpd: FTP Server for 3DS/Switch · GitHub | scaricato | https://github.com/mtheall/ftpd |
| 2 | GitHub - semaj14/Multi-PokemonFramework: A CTRPF plugin for the Nintendo 3DS Pokémon games that supports both the 6th and 7th generations. · GitHub | scaricato | https://github.com/semaj14/Multi-PokemonFramework |
| 2 | GitHub - suloku/BW_tool: Tool to modify Pokémon generation V savegames · GitHub | scaricato | https://github.com/suloku/BW_tool |
| 2 | GitHub - yuhasem/FeebasFinder: A tool to find which tiles you can get Feebas from · GitHub | scaricato | https://github.com/yuhasem/FeebasFinder |
| 2 | poc_utils/tas/notes.md at master · yuhasem/poc_utils · GitHub | scaricato | https://github.com/yuhasem/poc_utils/blob/master/tas/notes.md |
| 2 | GitHub - zaksabeast/DreamRadarCartRedirect: A patch for dream radar redirecting nds cart reading/writing to a file on the SD · GitHub | scaricato | https://github.com/zaksabeast/DreamRadarCartRedirect |
| 3 | second menu | non raggiunto | https://github.com/DS-Homebrew/TWiLightMenu |
| 3 | here | non raggiunto | https://github.com/DS-Homebrew/TWiLightMenu/releases |
| 3 | nds-bootstrap | non raggiunto | https://github.com/DS-Homebrew/nds-bootstrap |
| 3 | PC client | non raggiunto | https://github.com/FlagBrew/PKSM-Scripts/blob/master/sendScript.py |
| 3 | senza descrizione | non raggiunto | https://github.com/FlagBrew/PKSM.git |
| 3 | Source | non raggiunto | https://github.com/FlagBrew/PKSM/issues/1055 |
| 3 | senza descrizione | non raggiunto | https://github.com/FlagBrew/PKSM/releases |
| 3 | senza descrizione | non raggiunto | https://github.com/FlagBrew/PKSM/wiki/Built-In-Scripts |
| 3 | Edit the Pokémon to make it legal | non raggiunto | https://github.com/FlagBrew/PKSM/wiki/Editor |
| 3 | senza descrizione | non raggiunto | https://github.com/FlagBrew/PKSM/wiki/Hex-Editor |
| 3 | senza descrizione | non raggiunto | https://github.com/Gericom/GBARunner2/releases/tag/v20200217-194452_0b8bbe3 |
| 3 | the Japanese do, I just havent been able to decipher it | non raggiunto | https://github.com/MersenneTwister-Lab/TinyMT/blob/master/jump/sample.c |
| 3 | senza descrizione | non raggiunto | https://github.com/Olmectron/Simple-Web-App-GUI-for-YANBF-Generator |
| 3 | senza descrizione | non raggiunto | https://github.com/RocketRobz/NTR_Forwarder/releases |
| 3 | senza descrizione | non raggiunto | https://github.com/TheLevelUp/pos-tls-patcher |
| 3 | senza descrizione | non raggiunto | https://github.com/Universal-Team/Universal-Updater/releases |
| 3 | senza descrizione | non raggiunto | https://github.com/Watchful1/RemindMeBot |
| 3 | senza descrizione | non raggiunto | https://github.com/YANBForwarder/YANBF/issues |
| 3 | senza descrizione | non raggiunto | https://github.com/YANBForwarder/YANBF/releases |
| 3 | senza descrizione | non raggiunto | https://github.com/YANBForwarder/assets |
| 3 | senza descrizione | non raggiunto | https://github.com/christianhaitian/retroarch-cores/tree/master |
| 3 | senza descrizione | non raggiunto | https://github.com/concreted/3DSync/commits/citra-sync |
| 3 | senza descrizione | non raggiunto | https://github.com/gdkchan/Ohana3DS-Rebirth |
| 3 | Wumiibo | non raggiunto | https://github.com/hax0kartik/wumiibo |
| 3 | senza descrizione | non raggiunto | https://github.com/joel16/3DShell |
| 3 | senza descrizione | non raggiunto | https://github.com/kuroppoi/entralinked.git |
| 3 | senza descrizione | non raggiunto | https://github.com/kwsch/PKHeX |
| 3 | senza descrizione | non raggiunto | https://github.com/lifehackerhansol/YANBF/releases/tag/v1.0.1 |
| 3 | senza descrizione | non raggiunto | https://github.com/lifehackerhansol/YANBF/releases/tag/v1.1.0 |
| 3 | 1 | non raggiunto | https://github.com/mamba2410/reverse-pokewalker |
| 3 | DaedalusX64 for 3DS | non raggiunto | https://github.com/masterfeizz/DaedalusX64-3DS/releases |
| 3 | senza descrizione | non raggiunto | https://github.com/polaris-/dwc_network_server_emulator/wiki/Nintendo-DS-Download-Content |
| 3 | pokered disassembly | non raggiunto | https://github.com/pret/pokered |
| 3 | EventsGallery (GitHub) | non raggiunto | https://github.com/projectpokemon/EventsGallery/tree/master/Released/Gen%205/C-Gear%20Backgrounds |
| 3 | EventsGallery (GitHub) | non raggiunto | https://github.com/projectpokemon/EventsGallery/tree/master/Released/Gen%205/Musicals |
| 3 | EventsGallery (GitHub) | non raggiunto | https://github.com/projectpokemon/EventsGallery/tree/master/Released/Gen%205/Pokedex%20Skins |
| 3 | EventsGallery (GitHub) | non raggiunto | https://github.com/projectpokemon/EventsGallery/tree/master/Released/Gen%205/World%20Tournaments |

### i.imgur.com (54)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | In this example, I’ve raised a Kadabra to 188 Special | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/110bWGX.png?1= |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/54YGQqv.png |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/6wT4Pks.png |
| 2 | fight a trainer | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/7KUidYJ.png?1= |
| 2 | there is the Pokémon you were looking for | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/7cg3AYx.png?1= |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/8LMkJ0T.jpg |
| 2 | you should see the exclamation mark on the LD trainer | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/B2UYqLi.png?1= |
| 2 | re-access SS. Anne and the truck | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/DNIUIRu.png?1= |
| 2 | right before you fly off | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/FnbFZNl.png?1= |
| 2 | Stand here | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/LUTduWI.png?1= |
| 2 | gambler outside of underground path house west of Saffron City | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/RdtPdUl.png?1= |
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/Yf2aV9B.png |
| 2 | you should be facing west when you return to your game | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/Z7ReGcr.png?1= |
| 2 | nugget bridge one | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/fbgacRf.png?1= |
| 2 | Here | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/ktn2bK3.jpg |
| 2 | senza descrizione | letto a vista: meme: nessun contenuto | http://i.imgur.com/oIMT53Q.png |
| 2 | Walk towards them, pressing start right before the step finishes | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/rc3KeV7.png?1= |
| 2 | You’ll surf over the sailor | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/uVn8uay.png?1= |
| 2 | the START menu will pop up | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/vCWPwmK.png?1= |
| 2 | go to any of the long-distance trainers and stand just out of their reach | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/xFrHYnj.png?1= |
| 2 | transform into Kadabra (or whatever Pokémon you've used | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/ykmcESd.png?1= |
| 2 | Pokéball | letto a vista: divisore di pagina o icona: nessun contenuto | https://i.imgur.com/XgAhEXa.png |
| 3 | nature | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/17PlyDA.jpg |
| 3 | the path shown in this image | letto a vista: fotogramma o tabella del glitch di Mew in Rosso, Blu e Giallo (allenatori lontani, camion della M/N Anna): procedura già in S | http://i.imgur.com/3o7klcA.png |
| 3 | this is the final state | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/7grgOoS.png?1= |
| 3 | Hatch the egg | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | http://i.imgur.com/8LDE3wO.png?1= |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/9zS2Nsv.jpg |
| 3 | Listen to the cry of either Machop, Machoke, Bellsprout, Omanyte or Celebi in the Pokédex | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/AX0lYmk.png?1= |
| 3 | but it only knows Splash | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/AkdJS3r.png?1= |
| 3 | it's beautiful | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/CNxQwf6.jpg |
| 3 | This is what it looks like after I execute the first code | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/DEs0AXG.png?1= |
| 3 | This is my initial item list | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/EEjqFe7.png?1= |
| 3 | Open our Pokédex | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/GkakEW8.png?1= |
| 3 | “Use” the coin case | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/JMrUhTJ.png?1= |
| 3 | boss called RICK | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | http://i.imgur.com/KMrQpaV.png?1= |
| 3 | Quagsire with Protein and 4 moves with the first being Sleep Talk | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/KuQsNWD.png?1= |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/OJQJYN6.png |
| 3 | we fly to Cherrygrove City | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | http://i.imgur.com/P9RfMJv.png?1= |
| 3 | an UMBREON should come out | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | http://i.imgur.com/RzE7Bf1.png?1= |
| 3 | We give it a Rare Candy to level 1 and POOF, Umbreon will relearn all its default moves | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/UwQI59C.png?1= |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/X75kwOi.jpg |
| 3 | senza descrizione | letto a vista: meme: nessun contenuto | http://i.imgur.com/YAGpXPd.png |
| 3 | MRW after getting excited for getting Mew, and then seeing how long and complex this and the 8F item methods are. | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/YO9YFgc.mp4 |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/ZNn7K6j.png |
| 3 | We name Box 9 **!/RZ’v♂** | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/ZXgSGNa.png?1= |
| 3 | little green guy | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/eZqV6b6.jpg |
| 3 | IVs | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/fo5WNjO.jpg |
| 3 | my Umbreon is now level 0 | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/j3yeMjZ.png?1= |
| 3 | Step exactly 4 tiles to the right | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | http://i.imgur.com/jKxEVTN.png?1= |
| 3 | go out | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | http://i.imgur.com/kqmBl63.png?1= |
| 3 | I got a shiny | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/mBznNBB.jpg |
| 3 | Go inside the Mart | letto a vista: fotogramma del codice nel nome del box in Oro, Argento e Cristallo, con l'uovo che schiude Umbreon: procedura già in STUDIO-0 | http://i.imgur.com/oaA4AXS.png?1= |
| 3 | lvl 254 Blissey with Tail Whip (which I defeat with Toxic) | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/vOMd5Yq.png?1= |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i.imgur.com/yefMuNy.jpg |

### serebii.net (50)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Pokémon Scarlet & Violet - Sandwich Ingredients | scaricato | https://serebii.net/scarletviolet/sandwichingredients.shtml |
| 2 | Pokémon Black 2 & Pokémon White 2 - Gift Pokémon | scaricato | https://www.serebii.net/black2white2/gift.shtml |
| 2 | Pokémon Black 2 & Pokémon White 2 - In-Game Events | scaricato | https://www.serebii.net/black2white2/ingameevent.shtml |
| 2 | Pokémon Black 2 & Pokémon White 2 - N's Pokémon | scaricato | https://www.serebii.net/black2white2/nspokemon.shtml |
| 2 | Pokémon Black & White - Wi-Fi Events | scaricato | https://www.serebii.net/blackwhite/wifievents.shtml |
| 2 | Pokémon Brilliant Diamond & Shining Pearl - Shiny Pokémon & Shiny Rates | scaricato | https://www.serebii.net/brilliantdiamondshiningpearl/shinypokemon.shtml |
| 2 | Serebii.net Eventdex - #0386 Deoxys | scaricato | https://www.serebii.net/events/dex/386.shtml |
| 2 | Serebii.net Eventdex - #0647 Keldeo | scaricato | https://www.serebii.net/events/dex/647.shtml |
| 2 | Serebii.net Eventdex - #0649 Genesect | scaricato | https://www.serebii.net/events/dex/649.shtml |
| 2 | Serebii.net Games - The Feebas Factor | scaricato | https://www.serebii.net/games/feebas.shtml |
| 2 | Serebii.net Games - PokéBall Details | scaricato | https://www.serebii.net/games/pokeball.shtml |
| 2 | Pokémon Heart Gold & Soul Silver - PokéWalker | scaricato | https://www.serebii.net/heartgoldsoulsilver/pokewalker.shtml |
| 2 | Pokémon Heart Gold & Soul Silver - The Wi-Fi Events | scaricato | https://www.serebii.net/heartgoldsoulsilver/wifievents.shtml |
| 2 | Serebii.net ItemDex - Salty Herba Mystica | scaricato | https://www.serebii.net/itemdex/saltyherbamystica.shtml |
| 2 | Pokémon Legends: Arceus - Massive Mass Outbreaks | scaricato | https://www.serebii.net/legendsarceus/massivemassoutbreaks.shtml |
| 2 | Pokémon Legends: Arceus - Mass Outbreaks | scaricato | https://www.serebii.net/legendsarceus/massoutbreaks.shtml |
| 2 | Pokémon Let's Go, Pikachu & Let's Go, Eevee - Wild Pokémon & Capture Mechanics | scaricato | https://www.serebii.net/letsgopikachueevee/capture.shtml |
| 2 | Pokémon Let's Go, Pikachu & Let's Go, Eevee - Catch Combo | scaricato | https://www.serebii.net/letsgopikachueevee/catchcombo.shtml |
| 2 | Pokémon Let's Go, Pikachu & Let's Go, Eevee - Gift Pokémon | scaricato | https://www.serebii.net/letsgopikachueevee/gift.shtml |
| 2 | Pokémon Let's Go, Pikachu & Let's Go, Eevee - Rare Spawns | scaricato | https://www.serebii.net/letsgopikachueevee/rarespawns.shtml |
| 2 | Pokémon Platinum - The Regi Factor | scaricato | https://www.serebii.net/platinum/regigigas.shtml |
| 2 | Pokémon Champions - Available Pokémon | scaricato | https://www.serebii.net/pokemonchampions/pokemon.shtml |
| 2 | Pokémon HOME - Changing Moves | scaricato | https://www.serebii.net/pokemonhome/changemoves.shtml |
| 2 | Pokémon Red & Blue - Japanese Green & Blue Versions | scaricato | https://www.serebii.net/rb/greenblue.shtml |
| 2 | Pokémon Scarlet & Violet - In-Game Trades | scaricato | https://www.serebii.net/scarletviolet/ingametrades.shtml |
| 2 | Pokémon Scarlet & Violet - Mass Outbreaks | scaricato | https://www.serebii.net/scarletviolet/massoutbreaks.shtml |
| 2 | Pokémon Scarlet & Violet - Sandwiches | scaricato | https://www.serebii.net/scarletviolet/sandwich.shtml |
| 2 | Pokémon Stadium - Prizes | scaricato | https://www.serebii.net/stadium/prizes.shtml |
| 2 | Pokémon Stadium 2 - Prizes | scaricato | https://www.serebii.net/stadium2/prizes.shtml |
| 2 | Pokémon Sun & Pokémon Moon - Unobtainable Pokémon | scaricato | https://www.serebii.net/sunmoon/unobtainable.shtml |
| 2 | Pokémon Sword & Shield - Max Raid Battles - Event Den Listings - Secrets of the Jungle Tie-In | scaricato | https://www.serebii.net/swordshield/maxraidbattles/eventden-secretsofthejungletie-in.shtml |
| 2 | Pokémon Sword & Shield - Shiny Pokémon | scaricato | https://www.serebii.net/swordshield/shinypokemon.shtml |
| 2 | Pokémon Ultra Sun & Ultra Moon - Alola Photo Club | scaricato | https://www.serebii.net/ultrasunultramoon/alolaphotoclub.shtml |
| 2 | Pokémon Ultra Sun & Pokémon Ultra Moon - Unobtainable Pokémon | scaricato | https://www.serebii.net/ultrasunultramoon/unobtainable.shtml |
| 3 | Serebii | non raggiunto | https://serebii.net/ |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/battlesubway.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/droppeditem.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/funfestmission.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/hiddengrotto.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/ingametrade.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/joinavenue.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/medals.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/pokestar.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/tmhm.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/trainercard.shtml |
| 3 | here | non raggiunto | https://www.serebii.net/black2white2/worldtournament.shtml |
| 3 | the eventdex for every pokemon on Serebii here | non raggiunto | https://www.serebii.net/events/dex |
| 3 | the full list of ribbons and their games on Serebii | non raggiunto | https://www.serebii.net/games/ribbons.shtml |
| 3 | ORAS Demo | non raggiunto | https://www.serebii.net/omegarubyalphasapphire/demo.shtml |
| 3 | Sun/Moon demo | non raggiunto | https://www.serebii.net/sunmoon/demo.shtml |

### docs.google.com (37)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | complete (I think) list | letto: estratto senza affermazioni pertinenti | https://docs.google.com/document/d/1hkdRJFgZOEzhKMHH0opOv0E2Qs8EecjpulPGFJefZ8c/edit?usp=sharing |
| 2 | senza descrizione | letto: estratto con 55 affermazioni, verificate | https://docs.google.com/document/d/1lbcUDFVjqDQLn0INCJBrJvMTzzlQ-cpmzQCzp9rAQTs/edit?usp=drivesdk |
| 2 | a guide to collecting every possible underleveled Pokemon. | letto: estratto con 93 affermazioni, verificate | https://docs.google.com/document/d/e/2PACX-1vSZHF4sdFUmF0ttnVfgwFrKzfa99gm1OEy0UJ9KkFWvBA4fFKPyNcwWyfqaGS5CbFGtuk0M67cKEWI8/pub |
| 2 | https://docs.google.com/spreadsheets/d/11lZYY9qUE3I1d7\_Kc3M3q03KIuYGFBaWvWqN2X\_qSOk/edit?usp=sharing | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/11lZYY9qUE3I1d7_Kc3M3q03KIuYGFBaWvWqN2X_qSOk/edit?usp=sharing |
| 2 | Bank Closing all possible things checklist V0.5 | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/14QTf2q3rRFlaIqHxigfFyKiKZdL9o6uc_bQE-OtOTwk/edit?gid=1932480820 |
| 2 | spreadsheet | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/14QTf2q3rRFlaIqHxigfFyKiKZdL9o6uc_bQE-OtOTwk/edit?usp=sharing |
| 2 | https://docs.google.com/spreadsheets/d/160\_C7klF\_MFGlZJnnfmYe1cjW-uFAto9CB3yLSe8Tv0/edit?usp=sharing | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/160_C7klF_MFGlZJnnfmYe1cjW-uFAto9CB3yLSe8Tv0/edit?usp=sharing |
| 2 | https://docs.google.com/spreadsheets/d/17K4aF5H3ALbvdi65IN5npJ4L7LxmUjgVUNS9-orS\_G8/edit?usp=sharing | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/17K4aF5H3ALbvdi65IN5npJ4L7LxmUjgVUNS9-orS_G8/edit?usp=sharing |
| 2 | senza descrizione | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1ClSTolvZmTHeI4uItfKIVsSHfUxws7BnzlUTVV9zEYs/edit?usp=sharing |
| 2 | https://docs.google.com/spreadsheets/d/1JOdD5FECYkZqWuLoc6vV1mhbBl\_4AuvE/edit?gid=179090297#gid=179090297 | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1JOdD5FECYkZqWuLoc6vV1mhbBl_4AuvE/edit?gid=179090297 |
| 2 | Kipter's Edition of Austin John's Shiny Dex Organizer with Extension to LGPE | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1LHYu6VQru7snvshafOvBItlVr_LTLf4WH4TYiQyO6GY/edit?usp=sharing |
| 2 | senza descrizione | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1Np71tQe_CLWfVEHNY6158twKeGSq3lUdAJTxlRjuRAw/edit?usp=sharing |
| 2 | https://docs.google.com/spreadsheets/d/1S5LkoD502R9H2rbAkKsbnqrjckhlMqRP6ooG2iGyL5Q/edit?usp=sharing | letto: estratto con 1 affermazioni, verificate | https://docs.google.com/spreadsheets/d/1S5LkoD502R9H2rbAkKsbnqrjckhlMqRP6ooG2iGyL5Q/edit?usp=sharing |
| 2 | **Legal Matching Pokéballs 2.0** | letto: estratto senza affermazioni pertinenti | https://docs.google.com/spreadsheets/d/1T5RMu189-uMrknJlAPNp3QbQAyp8t0N5/edit?usp=sharing&ouid=103067789524497045001&rtpof=true&sd=true |
| 2 | https://docs.google.com/spreadsheets/d/1TLEbEeXsaCsJgPNN-ehrVqTvNbP8KM9f3U5FLKNS6TI/edit?usp=sharing | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1TLEbEeXsaCsJgPNN-ehrVqTvNbP8KM9f3U5FLKNS6TI/edit?usp=sharing |
| 2 | senza descrizione | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1U_X4rB3LIAI66HpFE8lDIsCHkZbOiQ7rZAxmahUZ_Z4/edit?usp=sharing |
| 2 | senza descrizione | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1X4HlOobLKhBNfxMy3yUbXe015Sr_nZybKlQD7GuR8LU/edit |
| 2 | https://docs.google.com/spreadsheets/d/1asxeqWirsimzhBaFChP7Yavf5RdEFu9gHJ4tpmD6N5o/edit?usp=sharing | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1asxeqWirsimzhBaFChP7Yavf5RdEFu9gHJ4tpmD6N5o/edit?usp=sharing |
| 2 | hisuian voltorb/electrode | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1bvIx7Q2Lxp7efHRrUh48WkuwirNlKardwSHVz_R8kA0/edit |
| 2 | collegamento del post | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1nE47IB6uY81f8ESsg05iCuA34QmoCJNqYb3qNyUOm_A/edit |
| 2 | https://docs.google.com/spreadsheets/d/1uv3jgQw\_1yJeNZucT-DPzWWhHEwitx6-1qAzh9FQ6ZA/edit?gid=459916946#gid=459916946 | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1uv3jgQw_1yJeNZucT-DPzWWhHEwitx6-1qAzh9FQ6ZA/edit?gid=459916946 |
| 2 | https://docs.google.com/spreadsheets/d/1xvCQs2JprtSVOf47omRvoaMwTO7EXtRLKbdZyAnRc4U/edit?gid=1179485747#gid=1179485747 | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1xvCQs2JprtSVOf47omRvoaMwTO7EXtRLKbdZyAnRc4U/edit?gid=1179485747 |
| 2 | spreadsheet/checklist | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/e/2PACX-1vTusrkjjQVxfqANVboZbw-VplOUBioFRDcHi5yEz4tXupmNvs9s2MHDBPA0jBzS38Ic9UT6Xulr0Sko/pubhtml |
| 2 | senza descrizione | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/u/0/d/1bvIx7Q2Lxp7efHRrUh48WkuwirNlKardwSHVz_R8kA0/htmlview |
| 3 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://docs.google.com/document/d/1Q733nUB-q_1Ao3qTMN_0pjFkwW2NyRXdsZtW9r795SU/edit |
| 3 | Click here to apply! | letto: estratto senza affermazioni pertinenti | https://docs.google.com/forms/u/0/d/e/1FAIpQLScQPusfkDX9P2IWBKo8KIdBitvjMXn43TFt2DEzHCTTtmHXSw/formResponse |
| 3 | Updated Spreadsheet | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/14W8CAS9SBq3jDuZAl0YncFrrtr8z6RWUGZoqtrKMxFc/edit?usp=sharing |
| 3 | https://docs.google.com/spreadsheets/d/17DXQplJ78ZsBbpMUWVTQSvtsL\_ivug1\_Iv4QBlitq8A/edit?usp=sharing | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/17DXQplJ78ZsBbpMUWVTQSvtsL_ivug1_Iv4QBlitq8A/edit?usp=sharing |
| 3 | https://docs.google.com/spreadsheets/d/1R0H24zZ3MaxQY6IBnsPttUMD4MK4fXeOmcqPNrZJaKM/copy | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1R0H24zZ3MaxQY6IBnsPttUMD4MK4fXeOmcqPNrZJaKM/copy |
| 3 | Link to spreadsheet | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/d/1uV8xqVUqPhyz52aKNzY3VkCg8MG7Lzsdy-FAKVZJzqw/edit |
| 3 | . | letto: foglio di calcolo confrontato riga per riga con la lista completa (fogli-forme-ignote.md) | https://docs.google.com/spreadsheets/u/0/d/1dItpqk-koxZJ3s5mGArWPHo2OGPj3R-Wc_q3bOrTMqg/htmlview |

### youtu.be (37)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | seconds | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/1GF_LFPz34U?t=2647 |
| 2 | this video | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://youtu.be/63LN2N2usbg |
| 2 | Mario 64 | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/7CgXvIuZR40?t=2 |
| 2 | Wishmaker Jirachi | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/8neWF6tQBRc |
| 2 | this video. | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/Bfze_tFEzM4 |
| 2 | this guide | trascritto: estratto con 15 affermazioni, verificate | https://youtu.be/CzNA5enSzOY |
| 2 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://youtu.be/D3EvpRHL_vk |
| 2 | senza descrizione | trascritto: estratto con 10 affermazioni, verificate | https://youtu.be/HSYtttS0nWI |
| 2 | this video | trascritto: estratto con 12 affermazioni, verificate | https://youtu.be/IdlKn5oJyxI |
| 2 | here | trascritto: estratto con 8 affermazioni, verificate | https://youtu.be/PNHZ4xuJH7M |
| 2 | See video guide | trascritto: estratto con 22 affermazioni, verificate | https://youtu.be/SrZAiR38e6E |
| 2 | Analogue Pocket | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/e3SllwKRgMc |
| 2 | 3 beasts | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/gjcrMzTGuwk |
| 2 | senza descrizione | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://youtu.be/h5Igc18hc2Q |
| 2 | this video guide | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/k0HFRpqvSk4 |
| 2 | This might help | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/m42a5W7bUYI |
| 2 | More info here | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/tPFUMRIYT08 |
| 2 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/yesVqZcnIy0 |
| 3 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/5uDQLUi0ZEo |
| 3 | Shiny Ditto Trick | letto: video senza parlato, letti titolo e descrizione: estratto con 2 affermazioni, verificate | https://youtu.be/8Lb5pq0y6h8 |
| 3 | it sucks | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/BNbXfuTocvU |
| 3 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/G19RMhvOzbI |
| 3 | This video | trascritto: estratto con 4 affermazioni, verificate | https://youtu.be/G_D3IIXaoTw |
| 3 | collegamento del post | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/Ld2YphF-HVI |
| 3 | 2 | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://youtu.be/TzRL_opOvVM |
| 3 | Video about it | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/XyKTeQkzqys?t=115 |
| 3 | How to install | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/XyKTeQkzqys?t=629 |
| 3 | Youtube of Crystal_ performing this glitch | letto: video senza parlato, letti titolo e descrizione: estratto senza affermazioni pertinenti | https://youtu.be/ffZjCabeNr4 |
| 3 | senza descrizione | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/iL1PtXHDzFU |
| 3 | It’s even been used to a 43m47s speedrun in Pokémon Gold | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/oklw2swIT4w |
| 3 | https://youtu.be/xxyQFPqltiM | trascritto: estratto senza affermazioni pertinenti | https://youtu.be/xxyQFPqltiM |

### imgur.com (29)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | You are the fucking man! | letto: estratto senza affermazioni pertinenti | http://imgur.com/CQlmBLe |
| 2 | IMGUR GUIDE HERE | letto: estratto con 5 affermazioni, verificate | http://imgur.com/a/fzn0c |
| 2 | possible | letto: estratto senza affermazioni pertinenti | https://imgur.com/HeULTiq |
| 2 | [B | letto: estratto senza affermazioni pertinenti | https://imgur.com/MU4vusD |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/1YAfQGC |
| 2 | result | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/5mbVq |
| 2 | used | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/9S6J5 |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/F9FMS |
| 2 | https://imgur.com/a/JLwZFcW | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/JLwZFcW |
| 2 | this image | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/aT4oB4u |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/cuyXcl2 |
| 2 | collegamento del post | letto: estratto con 1 affermazioni, verificate | https://imgur.com/a/jCZjo |
| 3 | legit shiny magikarp | letto: estratto senza affermazioni pertinenti | http://imgur.com/A6zfset |
| 3 | IMGUR GUIDE HERE | letto: estratto con 1 affermazioni, verificate | http://imgur.com/a/RWaHc |
| 3 | the pride of my pokémon collection | letto: estratto senza affermazioni pertinenti | http://imgur.com/a/YGFwA |
| 3 | senza descrizione | letto: estratto senza affermazioni pertinenti | http://imgur.com/a/ZLcpv |
| 3 | senza descrizione | letto: estratto senza affermazioni pertinenti | http://imgur.com/gallery/8G4fJ |
| 3 | here | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/3ypWcfh |
| 3 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/F0ra5H7 |
| 3 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/Ons79Zw |
| 3 | I made a quick diagram in paint to show the process | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/TTubbHF |
| 3 | Imgur mirror in case it gets taken down | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/YNabu |
| 3 | https://imgur.com/a/bCu6DyK | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/bCu6DyK |
| 3 | Here | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/gen-i-map-of-pok-mon-spawnable-with-trainer-fly-glitch-yAZgdND |
| 3 | https://imgur.com/a/tPk8I8n | letto: estratto senza affermazioni pertinenti | https://imgur.com/a/tPk8I8n |
| 3 | proof I hatched it tonight | letto: estratto senza affermazioni pertinenti | https://imgur.com/gallery/bZrGU |
| 3 | here | letto: estratto senza affermazioni pertinenti | https://imgur.com/gallery/gen-i-chart-of-trainer-fly-glitch-information-OPQlqAE |
| 3 | Daily activities checklist in Pokemon Black 2 & White 2 - Imgur | letto: estratto senza affermazioni pertinenti | https://imgur.com/jyza4r9 |

### i.redd.it (23)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/06z1325nkkcd1.png |
| 2 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/1z8tzc1ks7c61.png |
| 2 | collegamento del post | letto con OCR: estratto con 9 affermazioni, verificate | https://i.redd.it/3rmu9k40o6xz.png |
| 2 | Any advice for the battle tree I'm about to give up | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/44lcsdbtnw8c1.jpeg |
| 2 | Updated my overview: Transfer Pokémon from 2002 to 2024 | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/9zh9ucz7c2dc1.png |
| 2 | collegamento del post | letto con OCR: estratto con 68 affermazioni, verificate | https://i.redd.it/buu3s1tf1ejh1.png |
| 2 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/geqw2xyamtwg1.png |
| 2 | collegamento del post | letto con OCR: estratto con 11 affermazioni, verificate | https://i.redd.it/j1gifqqtm05g1.png |
| 2 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/n329gxohj08c1.jpeg |
| 2 | collegamento del post | letto con OCR: estratto con 13 affermazioni, verificate | https://i.redd.it/n6p7j7u3y7wz.png |
| 2 | collegamento del post | letto con OCR: estratto con 8 affermazioni, verificate | https://i.redd.it/soq68t11ovsg1.png |
| 2 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/tashtuju1x711.png |
| 2 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/zm5mkt70ke7a1.png |
| 3 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/3j5vegztr1c91.jpg |
| 3 | collegamento del post | letto con OCR: estratto con 8 affermazioni, verificate | https://i.redd.it/4vbh98sq1x711.png |
| 3 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/60blf9m4c2dc1.png |
| 3 | collegamento del post | letto a vista: foto di console o schermata del titolo: nessun contenuto sulla collezione | https://i.redd.it/6d4rk2bzebkg1.jpeg |
| 3 | collegamento del post | letto con OCR: estratto con 32 affermazioni, verificate | https://i.redd.it/7w2t0lz8ahlf1.png |
| 3 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/93oog27zod9f1.jpeg |
| 3 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/9i3pw569nw0d1.png |
| 3 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/9v8cvm83k96f1.png |
| 3 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/ge39d5p4m4tc1.jpeg |
| 3 | collegamento del post | letto con OCR: estratto senza affermazioni pertinenti | https://i.redd.it/pd1oktdho4ef1.jpeg |

### gbatemp.net (18)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Game Saves / GBAtemp.net - The Independent Video Game Community | scaricato | https://gbatemp.net/download/categories/game-saves.134 |
| 2 | Game Saves / GBAtemp.net - The Independent Video Game Community | scaricato | https://gbatemp.net/download/categories/game-saves.88 |
| 2 | DeadSkullzJr's NDS(i) Cheat Databases / GBAtemp.net - The Independent Video Game Community | scaricato | https://gbatemp.net/threads/deadskullzjrs-nds-i-cheat-databases.488711 |
| 2 | [NDS] Yet Another nds-bootstrap Forwarder: more than 40 forwarders are now possible / GBAtemp.net - The Independent Video Game Community | scaricato | https://gbatemp.net/threads/nds-yet-another-nds-bootstrap-forwarder-more-than-40-forwarders-are-now-possible.606138 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/3ds-screen-recording-without-a-capture-card-ntr-cfw-method.423445 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/3dshell-multi-purpose-file-manager-for-the-3ds.471503 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/426174 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/609242 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/discussion-new-super-ultimate-injector-nsui.500376 |
| 3 | GameYob DS | non raggiunto | https://gbatemp.net/threads/gameyob-a-gameboy-emulator-for-ds.343407 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/nds-forwarder-cias-for-your-home-menu.426174 |
| 3 | https://gbatemp.net/threads/pokemon-virtual-console-patches-debug-menu-speed-up-full-screen.498833 | non raggiunto | https://gbatemp.net/threads/pokemon-virtual-console-patches-debug-menu-speed-up-full-screen.498833 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/pokemon-virtual-console-patches-debug-menu-speed-up-full-screen.498833/page-2 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/release-godmode9-scripts-megathread.482150/page-10 |
| 3 | Source 1 | non raggiunto | https://gbatemp.net/threads/trading-in-gba-pokemon-games-on-ds.599309 |
| 3 | senza descrizione | non raggiunto | https://gbatemp.net/threads/xy-oras-sm-custom-3d-models-textures-sharing-thread.392711/page-108 |

### projectpokemon.org (15)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://projectpokemon.org/forums/forums/topic/39841-pokemon-bank-update?page=2 |
| 2 | program on this projectpokemon post | letto: estratto con 2 affermazioni, verificate | https://projectpokemon.org/home/files/file/647-feebas-fishing-spot-finder |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://projectpokemon.org/home/forums/topic/37192-feebas-fishing-spot-value-rusaem |
| 2 | There is an effort to recover | letto: estratto senza affermazioni pertinenti | https://projectpokemon.org/home/index/announcements/help-awaken-the-pokémon-dream-world-r162 |
| 2 | Add borders to .GB games | letto: estratto senza affermazioni pertinenti | https://projectpokemon.org/home/tutorials/rom/3ds-pokemon-games-hacking-tutorials/injecting-a-custom-virtual-console-frame-into-an-official-virtual-console-release-r120 |
| 2 | Use Checkpoint | letto: estratto con 2 affermazioni, verificate | https://projectpokemon.org/home/tutorials/save-editing/managing-nds-saves/using-checkpoint-r70 |
| 2 | More Info Here | letto: estratto con 4 affermazioni, verificate | https://projectpokemon.org/home/tutorials/save-editing/using-pkhex/how-to-use-the-batch-editor-in-pkhex-r77 |
| 2 | Legality checking and fixing with PKHeX and RNGReporter | letto: estratto con 6 affermazioni, verificate | https://projectpokemon.org/home/tutorials/save-editing/using-pkhex/pid-mismatch-origin-game-rsefrlg-dppthgss-rngreporter-r31 |
| 3 | senza descrizione | non raggiunto | https://projectpokemon.org/ |
| 3 | PKHeX | non raggiunto | https://projectpokemon.org/home/files/file/1-pkhex |
| 3 | senza descrizione | non raggiunto | https://projectpokemon.org/home/files/file/2107-ohana3ds |
| 3 | senza descrizione | non raggiunto | https://projectpokemon.org/home/forums/forum/83-pkhex |
| 3 | senza descrizione | non raggiunto | https://projectpokemon.org/home/forums/topic/41730-managing-gba-saves-using-gba-backup-tool |
| 3 | this | non raggiunto | https://projectpokemon.org/home/forums/topic/56414-living-form-dex-in-home-checklist |
| 3 | senza descrizione | non raggiunto | https://projectpokemon.org/home/tutorials/save-editing |

### glitchcity.wiki (12)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Time Capsule exploit - Glitch City Wiki | scaricato | https://glitchcity.wiki/Time_Capsule_exploit |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://glitchcity.wiki/wiki/Coin_Case_glitches?oldid=51753 |
| 2 | GlitchDex/GS/255 - Glitch City Wiki | scaricato | https://glitchcity.wiki/wiki/GlitchDex/GS:255 |
| 2 | Guides:Mail Writer Codes - Glitch City Wiki | scaricato | https://glitchcity.wiki/wiki/Guides:Mail_Writer_Codes |
| 2 | Guides:RAM Writer - Glitch City Wiki | scaricato | https://glitchcity.wiki/wiki/Guides:RAM_Writer |
| 2 | Guides:TimoVM's gen 2 ACE setups - Glitch City Wiki | scaricato | https://glitchcity.wiki/wiki/Guides:TimoVM%27s_gen_2_ACE_setups |
| 2 | here\ | fallito | https://glitchcity.wiki/wiki/Main\_Page |
| 3 | senza descrizione | non raggiunto | https://glitchcity.wiki/wiki/GlitchDex/GS/255?oldid=52928 |
| 3 | senza descrizione | non raggiunto | https://glitchcity.wiki/wiki/Guides:Mail_Writer_Codes?oldid=47483 |
| 3 | senza descrizione | non raggiunto | https://glitchcity.wiki/wiki/Guides:RAM_Writer?oldid=47527 |
| 3 | senza descrizione | non raggiunto | https://glitchcity.wiki/wiki/Guides:TimoVM%27s_gen_2_ACE_setups?oldid=51789 |
| 3 | senza descrizione | non raggiunto | https://glitchcity.wiki/wiki/Time_Capsule_exploit?oldid=51684 |

### pastebin.com (10)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Arrange your bag as follows and use 8F:8F x1Any Item xAnyAnt - Pastebin.com | scaricato | http://pastebin.com/MDm58HSq |
| 2 | Mew Farming Setup - Pastebin.com | scaricato | http://pastebin.com/uFTQtwwZ |
| 3 | Pastebin | non raggiunto | http://pastebin.com/4Gp9Esm9 |
| 3 | this list for how to convert it into actual BOX9 code (courtesy of Crystal_) | non raggiunto | http://pastebin.com/4ZDpQXGe |
| 3 | senza descrizione | non raggiunto | http://pastebin.com/5HBY4Adv |
| 3 | senza descrizione | non raggiunto | http://pastebin.com/XVkbu6JL |
| 3 | you need to have these (and only these) items in your own PC item box | non raggiunto | http://pastebin.com/in4MS7zW |
| 3 | senza descrizione | non raggiunto | http://pastebin.com/wpvRzC01 |
| 3 | senza descrizione | non raggiunto | https://pastebin.com/3EdALBrP |
| 3 | https://pastebin.com/hr2vmPCN | non raggiunto | https://pastebin.com/hr2vmPCN |

### discord.gg (9)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### drive.google.com (9)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | https://drive.google.com/drive/folders/159W-2Wlo5sPA5DSqHwijdVWuA9z4-qfe | letto: estratto senza affermazioni pertinenti | https://drive.google.com/drive/folders/159W-2Wlo5sPA5DSqHwijdVWuA9z4-qfe |
| 2 | Battle Pyramid Glitch | letto: estratto senza affermazioni pertinenti | https://drive.google.com/drive/folders/15RNkGdAzbalwlzwijt1E8SnnMX9lHM8i |
| 2 | https://drive.google.com/drive/u/0/folders/1aBDkBWJbZj-3AYjDCd7K5NG9zCSFP9WT | letto: estratto senza affermazioni pertinenti | https://drive.google.com/drive/u/0/folders/1aBDkBWJbZj-3AYjDCd7K5NG9zCSFP9WT |
| 2 | https://drive.google.com/file/d/1gX85mbFEIi7DrQSweJpX\_xWFNtCVwIJR/view?usp=sharing | letto a vista: mappa di Paldea: nessun contenuto sulla collezione | https://drive.google.com/file/d/1gX85mbFEIi7DrQSweJpX_xWFNtCVwIJR/view?usp=sharing |
| 3 | https://drive.google.com/file/d/1-IosLxZV1cVYWU9dyWV0qPTverNZmTk6/view?usp=sharing | letto con OCR: estratto con 16 affermazioni, verificate | https://drive.google.com/file/d/1-IosLxZV1cVYWU9dyWV0qPTverNZmTk6/view?usp=sharing |

### smogon.com (9)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Gen III Battle Frontier Discussion and Records / Smogon Forums | scaricato | https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697 |
| 2 | Metagame - LGPE OverUsed / Smogon Forums | scaricato | https://www.smogon.com/forums/threads/lgpe-overused.3644015 |
| 2 | Shiny Hunting in Pokémon Sword and Shield - Smogon University | scaricato | https://www.smogon.com/ingame/guides/swsh_shiny_hunt |
| 3 | senza descrizione | non raggiunto | http://www.smogon.com/forums/threads/breeding-rng-quirk.3589338 |
| 3 | senza descrizione | non raggiunto | https://www.smogon.com/forums/threads/battle-tree-discussion-and-records.3587215 |
| 3 | senza descrizione | non raggiunto | https://www.smogon.com/forums/threads/dans-macabre-a-record-breaking-gen-3-battle-tower-singles-team.3651964 |
| 3 | senza descrizione | non raggiunto | https://www.smogon.com/forums/threads/emerald-battle-frontier-guide-please-help-developing.3579762/post-7800197 |
| 3 | senza descrizione | non raggiunto | https://www.smogon.com/forums/threads/lgpe-little-cup.3645797 |
| 3 | senza descrizione | non raggiunto | https://www.smogon.com/ingame/rng/dpphgss_rng_part5 |

### gamebrew.org (8)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | 3DShell - GameBrew | scaricato | https://www.gamebrew.org/wiki/3DShell |
| 2 | New Super Ultimate Injector 3DS - GameBrew | scaricato | https://www.gamebrew.org/wiki/New_Super_Ultimate_Injector_3DS |
| 2 | PKHeX 3DS - GameBrew | scaricato | https://www.gamebrew.org/wiki/PKHeX_3DS |
| 2 | PKSM 3DS - GameBrew | scaricato | https://www.gamebrew.org/wiki/PKSM_3DS |
| 3 | senza descrizione | non raggiunto | https://www.gamebrew.org/index.php?title=3DShell&oldid=191635 |
| 3 | senza descrizione | non raggiunto | https://www.gamebrew.org/index.php?title=New_Super_Ultimate_Injector_3DS&oldid=154359 |
| 3 | senza descrizione | non raggiunto | https://www.gamebrew.org/index.php?title=PKHeX_3DS&oldid=209501 |
| 3 | senza descrizione | non raggiunto | https://www.gamebrew.org/index.php?title=PKSM_3DS&oldid=209458 |

### mtheall.com (7)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://mtheall.com/~mtheall/ftpd-classic.3dsx |
| 3 | senza descrizione | non raggiunto | https://mtheall.com/~mtheall/ftpd-classic.cia |
| 3 | senza descrizione | non raggiunto | https://mtheall.com/~mtheall/ftpd-classic.nro |
| 3 | senza descrizione | non raggiunto | https://mtheall.com/~mtheall/ftpd.3dsx |
| 3 | senza descrizione | non raggiunto | https://mtheall.com/~mtheall/ftpd.cia |
| 3 | senza descrizione | non raggiunto | https://mtheall.com/~mtheall/ftpd.nro |

### twitter.com (7)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | https://twitter.com/JoeMerrick/status/1228055915573710849 | letto: estratto con 2 affermazioni, verificate | https://twitter.com/JoeMerrick/status/1228055915573710849 |
| 2 | https://twitter.com/JoeMerrick/status/1664958038657187842 | letto: estratto con 1 affermazioni, verificate | https://twitter.com/JoeMerrick/status/1664958038657187842 |
| 2 | Link | letto: estratto con 1 affermazioni, verificate | https://twitter.com/REVERSALx7/status/1463350315579842563?t=qbnAE0Mh82ztKbZ1hz8uQQ&s=19 |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://twitter.com/riiconnect24/status/1583996519325147137?s=46&t=zixZJ1jNdh4EIWdujbBRGg |

### x.com (7)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | https://x.com/Sibuna\_Switch/status/1462473371917111303 | letto: estratto senza affermazioni pertinenti | https://x.com/Sibuna_Switch/status/1462473371917111303 |
| 2 | this | letto: estratto senza affermazioni pertinenti | https://x.com/Sibuna_Switch/status/1492970750264979456 |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://x.com/Sibuna_Switch/status/1495426743343194117 |
| 2 | here | letto: estratto senza affermazioni pertinenti | https://x.com/Sibuna_Switch/status/1538721002645073920 |
| 2 | https://x.com/Sibuna\_Switch/status/1768100276399968414?lang=en | letto: estratto senza affermazioni pertinenti | https://x.com/Sibuna_Switch/status/1768100276399968414?lang=en |
| 2 | Misty mark in SV | letto: estratto senza affermazioni pertinenti | https://x.com/Sibuna_Switch/status/1930459094202163632 |
| 3 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://x.com/lewchube/status/1510382980132442113 |

### en.wikipedia.org (6)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | buffer overflow | letto: estratto senza affermazioni pertinenti | https://en.wikipedia.org/wiki/Buffer_overflow |
| 2 | game cart with IR | letto: estratto con 4 affermazioni, verificate | https://en.wikipedia.org/wiki/Nintendo_Game_Card |
| 2 | program counter | letto: estratto senza affermazioni pertinenti | https://en.wikipedia.org/wiki/Program_counter |
| 3 | list | non raggiunto | https://en.wikipedia.org/wiki/Game_Boy_Advance_Wireless_Adapter |
| 3 | gaming the system | non raggiunto | https://en.wikipedia.org/wiki/Gaming_the_system |
| 3 | Here is the list of NA VC games | non raggiunto | https://en.wikipedia.org/wiki/List_of_Virtual_Console_games_for_Nintendo_3DS_(North_America |

### forums.glitchcity.info (6)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | letto: estratto con 2 affermazioni, verificate | http://forums.glitchcity.info/index.php?board=11.0 |
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | http://forums.glitchcity.info/index.php?topic=6638.0 |
| 2 | Link to Code Post | letto: estratto senza affermazioni pertinenti | http://forums.glitchcity.info/index.php?topic=6638.15 |
| 2 | Link to Code Post | letto: estratto senza affermazioni pertinenti | http://forums.glitchcity.info/index.php?topic=6638.msg200226.html |
| 3 | Glitchcity research thread | non raggiunto | http://forums.glitchcity.info/index.php/topic,6716.0.html |
| 3 | this guide | non raggiunto | http://forums.glitchcity.info/index.php?topic=6638.msg198625.html |

### 3ds.hacks.guide (5)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | 3DS Hacks Guide | scaricato | http://3ds.hacks.guide/ |
| 2 | Dumping Titles and Game Cartridges / 3DS Hacks Guide | scaricato | https://3ds.hacks.guide/dumping-titles-and-game-cartridges |
| 2 | Dumping Titles and Game Cartridges / 3DS Hacks Guide | scaricato | https://3ds.hacks.guide/dumping-titles-and-game-cartridges.html |
| 2 | GodMode9 Usage / 3DS Hacks Guide | scaricato | https://3ds.hacks.guide/godmode9-usage |
| 2 | Key Information / 3DS Hacks Guide | scaricato | https://3ds.hacks.guide/key-information.html |

### en-americas-support.nintendo.com (5)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | How to Create a Nintendo Network ID on Nintendo 3DS / Nintendo Support | scaricato | https://en-americas-support.nintendo.com/app/answers/detail/a_id/2221/~/how-to-create-a-nintendo-network-id-on-nintendo-3ds |
| 2 | Compatible Wireless Modes and Wireless Security Types / Nintendo Support | scaricato | https://en-americas-support.nintendo.com/app/answers/detail/a_id/498/~/compatible-wireless-modes-and-wireless-security-types |
| 2 | Announcement of Discontinuation of Online Services for Nintendo 3DS and Wii U software / Nintendo Support | scaricato | https://en-americas-support.nintendo.com/app/answers/detail/a_id/63227 |
| 2 | Announcement of Discontinuation of Online Services for Nintendo 3DS and Wii U software / Nintendo Support | scaricato | https://en-americas-support.nintendo.com/app/answers/detail/a_id/63227/~/announcement-of-discontinuation-of-online-services-for-nintendo-3ds-and-wii-u |
| 3 | Nintendo's servers for Bank still work. They were never closed. | non raggiunto | https://en-americas-support.nintendo.com/app/answers/detail/a_id/61543/~/pok%C3%A9mon-bank-service-update |

### m.bulbapedia.bulbagarden.net (5)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Experience Group | letto: estratto senza affermazioni pertinenti | https://m.bulbapedia.bulbagarden.net/wiki/Category:Pok%C3%A9mon_in_the_Medium_Slow_experience_group |
| 2 | Diamond Storm | letto: estratto senza affermazioni pertinenti | https://m.bulbapedia.bulbagarden.net/wiki/Diamond_Storm_(move |
| 2 | senza descrizione | letto: estratto con 10 affermazioni, verificate | https://m.bulbapedia.bulbagarden.net/wiki/Distribution_device |
| 2 | senza descrizione | letto: estratto con 12 affermazioni, verificate | https://m.bulbapedia.bulbagarden.net/wiki/List_of_Wi-Fi_English_event_Pok%C3%A9mon_distributions_(Generation_IV |
| 3 | Bulbapedia | non raggiunto | https://m.bulbapedia.bulbagarden.net/wiki/List_of_Battle_Maison_Trainers |

### pokepast.es (5)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | this | letto: estratto senza affermazioni pertinenti | https://pokepast.es/e98bb534818c8ec3 |
| 3 | senza descrizione | non raggiunto | https://pokepast.es/1dd2ea15178a1758 |
| 3 | senza descrizione | non raggiunto | https://pokepast.es/219b988b78930fea |
| 3 | senza descrizione | non raggiunto | https://pokepast.es/74628316023deccd |
| 3 | senza descrizione | non raggiunto | https://pokepast.es/bd2463a0228eb753 |

### extratricky.com (4)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | on this tile | non raggiunto | https://www.extratricky.com/pokeworld/rb/1 |
| 3 | 100 coins here | non raggiunto | https://www.extratricky.com/pokeworld/rb/135 |
| 3 | the man at the top left of the hotel | non raggiunto | https://www.extratricky.com/pokeworld/rb/138 |
| 3 | in front of the first trainer, leaving a gap | non raggiunto | https://www.extratricky.com/pokeworld/rb/177 |

### gamefaqs.gamespot.com (4)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | https://gamefaqs.gamespot.com/boards/259372-pokemon-sword/78401974 | fallito | https://gamefaqs.gamespot.com/boards/259372-pokemon-sword/78401974 |
| 2 | this very helpful GameFAQs Thread | fallito | https://gamefaqs.gamespot.com/boards/359434-pokemon-violet/80618645 |
| 2 | GameFAQ's "False Swipe on Breeloom" Guide | fallito | https://gamefaqs.gamespot.com/gba/921905-pokemon-emerald-version/answers/558964-how-to-make-breloom-learn-false-swipe-in-pokemon-emerald- |
| 3 | Source 2 | non raggiunto | https://gamefaqs.gamespot.com/gba/918915-pokemon-firered-version/answers/127512-how-do-i-trade-between-firered-and-leafgreen-with-2-dss |

### glitchcity.info (4)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | link | non raggiunto | http://glitchcity.info/biglist.htm |
| 3 | senza descrizione | non raggiunto | http://glitchcity.info/wiki/Arbitrary%20code%20execution |
| 3 | recommends | non raggiunto | http://glitchcity.info/wiki/Arbitrary_code_execution |
| 3 | this list | non raggiunto | http://glitchcity.info/wiki/The_Big_HEX_List |

### sites.google.com (4)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | PokemonSlots | scaricato | https://sites.google.com/site/pokemonslots |
| 2 | PokemonSlots - Gen V | scaricato | https://sites.google.com/site/pokemonslots/gen-v?authuser=0 |
| 2 | Athis' Ribbon Handbook | scaricato | https://sites.google.com/view/athis-ribbon-handbook |
| 2 | Athis' Ribbon Handbook | scaricato | https://sites.google.com/view/athis-ribbon-handbook/home |

### datacrystal.romhacking.net (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | This Pokémon GS RAM Map | non raggiunto | http://datacrystal.romhacking.net/wiki/Pok%C3%A9mon_Gold:RAM_map |
| 3 | RAM Map | non raggiunto | http://datacrystal.romhacking.net/wiki/Pokémon_Red/Blue:RAM_map |
| 3 | ROM Map | non raggiunto | http://datacrystal.romhacking.net/wiki/Pokémon_Red_and_Blue:ROM_map |

### dragonflycave.com (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Main / The Cave of Dragonflies | scaricato | http://www.dragonflycave.com/ |
| 2 | Gen II Catch Rate Calculator / The Cave of Dragonflies | scaricato | https://www.dragonflycave.com/calculators/gen-ii-catch-rate |
| 2 | Gen III/IV Catch Rate Calculator / The Cave of Dragonflies | scaricato | https://www.dragonflycave.com/calculators/gen-iii-iv-catch-rate |

### gist.github.com (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | https://gist.github.com/Bl4ckSh4rk/256ed3b857c9677310837d5180121f35 | non raggiunto | https://gist.github.com/Bl4ckSh4rk/256ed3b857c9677310837d5180121f35 |
| 3 | How to add rom hacks to 3DS games | non raggiunto | https://gist.github.com/figgyc/0d31b77fc6e4e8f9a49399d392740d46 |

### ibb.co (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | letto: estratto con 1 affermazioni, verificate | https://ibb.co/mJRnpz2 |
| 2 | senza descrizione | letto: estratto con 1 affermazioni, verificate | https://ibb.co/v4q9nFL |

### imgs.xkcd.com (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Image | letto con OCR: estratto senza affermazioni pertinenti | http://imgs.xkcd.com/comics/exploits_of_a_mom.png |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://imgs.xkcd.com/comics/exploits_of_a_mom.png |
| 3 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | https://imgs.xkcd.com/comics/semaphore.png |

### lyra-made-a.website (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Lyra's Living Dex Guide | letto: estratto con 5 affermazioni, verificate | https://lyra-made-a.website/pokemon_gen1/full_guide |
| 2 | Lyra's Gen 2 Living Dex Guide | letto: estratto con 5 affermazioni, verificate | https://lyra-made-a.website/pokemon_gen2/full_guide |
| 2 | Lyra's Gen 3 Living Dex Guide | letto: estratto con 7 affermazioni, verificate | https://lyra-made-a.website/pokemon_gen3/full_guide |

### np.reddit.com (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Info | letto: estratto senza affermazioni pertinenti | https://np.reddit.com/r/SubtleTV/wiki/mentioned_videos |

### twitch.tv (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | the VOD itself | trascritto: estratto con 63 affermazioni, verificate | https://www.twitch.tv/videos/117651897 |
| 3 | starting from 17:05 in the video | non raggiunto | https://www.twitch.tv/videos/117651897?t=17m05s |

### wiki.gbatemp.net (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | GBARunner2/Link - WikiTemp, the GBAtemp wiki | scaricato | https://wiki.gbatemp.net/wiki/GBARunner2/Link |
| 3 | senza descrizione | non raggiunto | https://wiki.gbatemp.net/w/index.php?title=GBARunner2%2FLink&oldid=73221 |
| 3 | This is the compatibility list | non raggiunto | https://wiki.gbatemp.net/wiki/DaedalusX64_3DS_Compatibility_List |

### wolframalpha.com (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### xkcd.com (3)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | xkcd: Semaphore | scaricato | https://www.xkcd.com/ |
| 2 | xkcd: Exploits of a Mom | scaricato | https://xkcd.com/327 |
| 3 | senza descrizione | non raggiunto | https://xkcd.com/3295 |

### 0.0.0.0 (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 1.1.1.1 (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | 1.1.1.1 - The free app that makes your Internet faster. | scaricato | http://1.1.1.1/ |
| 2 | 1.1.1.1 - The free app that makes your Internet faster. | scaricato | https://1.1.1.1/ |

### 164.132.44.106 (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 167.86.108.126 (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 172.104.88.237 (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 178.62.43.212 (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 8.8.8.8 (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### altissimo1.github.io (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Alabaster Icelands Pokémon Map | scaricato | https://altissimo1.github.io/Supplementary-Series/Legends/Legends-Arceus/Pokemon/icelands.html |
| 2 | Pokémon Maps Home | scaricato | https://altissimo1.github.io/Supplementary-Series/Legends/Legends-Arceus/Pokemon/index.html |

### archives.glitchcity.info (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Battle Tower Glitch | letto: estratto con 8 affermazioni, verificate | https://archives.glitchcity.info/forums/board-109/thread-7016/page-0.html |
| 3 | here's the archived ID list. | non raggiunto | https://archives.glitchcity.info/wiki/The_Big_HEX_List.html |

### bepis.io (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Pokémon Platinum National Dex Guide | scaricato | https://bepis.io/pokemon |
| 2 | Pokémon Platinum National Dex Guide | scaricato | https://bepis.io/pokemon/wild.html |

### cdn.discordapp.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Completely the same as the OG | letto: estratto con 3 affermazioni, verificate | https://cdn.discordapp.com/attachments/907741323757506590/908875821769449472/2021111219280400-7DCC42E2AF4C1BBE54BB71700F7161B6.jpg |

### digiex.net (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | 3DS GBA Save Backup and Restore with GodMode9 / Digiex | scaricato | https://digiex.net/threads/3ds-gba-save-backup-and-restore-with-godmode9.15395 |
| 3 | BW-tool | non raggiunto | https://digiex.net/threads/pokemon-black-white-1-2-save-tool-global-link-arceus-entralink-editor-medals-join-avenue.15061 |

### explainxkcd.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | 327: Exploits of a Mom - explain xkcd | scaricato | https://www.explainxkcd.com/wiki/index.php/327 |
| 3 | senza descrizione | non raggiunto | https://www.explainxkcd.com/w/index.php?title=327%3A_Exploits_of_a_Mom&oldid=197752 |

### ezgif.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | PNG Image Compressor | scaricato | https://ezgif.com/optipng |
| 2 | https://ezgif.com/resize | scaricato | https://ezgif.com/resize |

### gamefaqs.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | here | fallito | http://www.gamefaqs.com/gameboy/198314-pokemon-yellow-version-special-pikachu-edition/faqs/27916 |
| 3 | Time Machine Breeding Method | non raggiunto | http://www.gamefaqs.com/boards/696959-pokemon-x/67960441 |

### inject.sigkill.tech (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | convert .SAV files to VC save files here | saltato: applicazione interattiva senza testo statico: è uno strumento da usare, non una fonte da leggere; tentato il 2026-10-01 diretto, co | https://inject.sigkill.tech/converter/3dsvc |
| 3 | convert .SAV files to VC save files | non raggiunto | https://inject.sigkill.tech/vc-save |

### mega.nz (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### mgba.io (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | mGBA 0.9.0 - mGBA | scaricato | https://mgba.io/2021/03/28/mgba-0.9.0 |
| 3 | #190 | non raggiunto | https://mgba.io/i/190 |

### nintendo.co.uk (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Iwata Asks / 1. Just Making The Last Train / Iwata Asks - Pokémon HeartGold Version & SoulSilver Version / Nintendo UK | scaricato | https://www.nintendo.co.uk/Iwata-Asks/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/1-Just-Making-The-Last-Train/1-Just-Making-The-Last-Train-225842.html |
| 3 | senza descrizione | non raggiunto | https://www.nintendo.co.uk/en-gb/-225842.html&original_referer=https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/1-Just-Making-The-Last-Train/1-Just-Making-The-Last-Train-225842.html&source=tweetbutton&text=Iwata+Asks+-+Pokémon+HeartGold+Version+&+SoulSilver+Version&via=NintendoUK |

### nintendo.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/1-Just-Making-The-Last-Train/1-Just-Making-The-Last-Train-225842.html |
| 3 | senza descrizione | non raggiunto | https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/1-Just-Making-The-Last-Train/1-Just-Making-The-Last-Train-225842.html&original_referer=https://www.nintendo.com/en-gb/Iwata-Asks/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/Iwata-Asks-Pokemon-HeartGold-Version-SoulSilver-Version/1-Just-Making-The-Last-Train/1-Just-Making-The-Last-Train-225842.html&source=tweetbutton&text=Iwata+Asks+-+Pokémon+HeartGold+Version+&+SoulSilver+Version&via=NintendoUK |

### pbs.twimg.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Meaning there's more space for you to fail and break your chain even if you are following the rules, unlike before | letto con OCR: estratto senza affermazioni pertinenti | https://pbs.twimg.com/media/FEHhugrVkAA93od?format=png&name=360x360 |
| 2 | Papa Jefe’s 3-ingredient sandwiches | letto con OCR: estratto senza affermazioni pertinenti | https://pbs.twimg.com/media/FiigD-DWIAQViNI?format=jpg&name=medium |

### pokemon.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Pokémon Bank Services Will Be Available at No Cost to Players | scaricato | https://www.pokemon.com/us/pokemon-news/pokemon-bank-services-will-be-available-at-no-cost-to-players |
| 2 | Pokémon.com | fallito | https://www.pokemon.com/us/strategy/gigantamax-shiny-pokemon-sword-pokemon-shield-wild-area?cid=&amp%3Bamp%3Bamp%3Butm_source=tw&amp%3Bamp%3Bamp%3Butm_medium=social&amp%3Bamp%3Bamp%3Butm_campaign=swordshield&amp%3Bamp%3Bamp%3Butm_term=wildareaguide |

### pokemondb.net (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://pokemondb.net/ |
| 3 | here | non raggiunto | https://pokemondb.net/pokebase/99090/what-are-all-the-berries-you-can-possibly-get-in-black-2 |

### problemkaputt.de (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | http://problemkaputt.de/gbatek.htm |
| 3 | senza descrizione | non raggiunto | https://problemkaputt.de/gbatek.htm |

### raw.githubusercontent.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Source | scaricato | https://raw.githubusercontent.com/wiki/FlagBrew/PKSM/Built-In-Scripts.md |
| 3 | senza descrizione | non raggiunto | https://raw.githubusercontent.com/RiiConnect24/DNS-Server/master/dns_zones-hosts.txt |

### scontent-lhr3-1.xx.fbcdn.net (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### stratospherix.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://www.stratospherix.com/products/filebrowser |

### subtletv.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### support.nintendo.com (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Nintendo Customer Support Region Selector - Official Site | scaricato | http://support.nintendo.com/ |
| 3 | senza descrizione | non raggiunto | http://support.nintendo.com/servicesupdate |

### v.redd.it (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | collegamento del post | letto: video senza parlato, letti titolo e descrizione: estratto con 1 affermazioni, verificate | https://v.redd.it/lg0upuoiil191 |
| 3 | collegamento del post | letto: video senza parlato, letti titolo e descrizione: estratto con 1 affermazioni, verificate | https://v.redd.it/mvbczpu4g9z71 |

### wiki.hacks.guide (2)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | see this guide | fallito | https://wiki.hacks.guide/wiki/3DS:Randomizing_Pokémon |
| 2 | 3DS Games - Remove Outlines | fallito | https://wiki.hacks.guide/wiki/3DS:Remove_outlines_in_Pokémon_games |

### 001.001.001.001 (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 167.235.229.36 (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 178.062.043.212 (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 37.97.147.73 (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### 3ds.eiphax.tech (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | PKHeX Desktop App | letto: estratto con 4 affermazioni, verificate | https://3ds.eiphax.tech/pkhex |

### 3ds.guide (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | https://3ds.guide/ | non raggiunto | https://3ds.guide/ |

### 3ds.pokemon-gl.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | https://3ds.pokemon-gl.com/ | non raggiunto | https://3ds.pokemon-gl.com/ |

### 8.8.4.4 (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### addons.mozilla.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Mentioned Videos for Reddit - Get this Extension for 🦊 Firefox (en-US) | scaricato | https://addons.mozilla.org/en-US/firefox/addon/mentioned-videos-for-reddit |

### amiibo.life (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | There are no mainline Pokémon games with Amiibo support | non raggiunto | https://amiibo.life/games |

### angelfire.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | DV Method | letto: estratto senza affermazioni pertinenti | https://www.angelfire.com/pokemon2/dv-info/shinies.html |

### apps.apple.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | ‎FileBrowser: Documents Manager App - App Store | scaricato | https://apps.apple.com/us/app/filebrowser-document-manager/id364738545 |

### archive.nyafuu.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | The hunt started | non raggiunto | https://archive.nyafuu.org/vp/thread/30676572 |

### archive.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | scan the QR codes | non raggiunto | https://archive.org/download/3ds-cia-qr-code |

### archives.bulbagarden.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | nightmare fuel | letto: estratto senza affermazioni pertinenti | https://archives.bulbagarden.net/wiki/Category:Red_and_Green_sprites |

### base64.guru (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Hex to Base64 / Base64 Encode / Base64 Converter / Base64 | scaricato | https://base64.guru/converter/encode/hex |

### bear.ces.cwru.edu (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | http://bear.ces.cwru.edu/eecs_382/ARM7-TDMI-manual-pt3.pdf |

### billspc.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | BillsPC.com | non raggiunto | http://billspc.com/ |

### binance.bh (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### binaryhexconverter.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | A Decimal to Hexadecimal converter | non raggiunto | http://www.binaryhexconverter.com/decimal-to-hex-converter |

### bluemoonfalls.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Time Changing Passcode Generator - Blue Moon Falls | scaricato | https://bluemoonfalls.com/pages/tools/time-passcode-generator |

### bobby-tables.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | http://bobby-tables.com/ |

### bulbagarden.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://www.bulbagarden.net/ |

### cantsay.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://cantsay.github.io/ |

### cdn.bulbagarden.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### cfwaifu.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | 3DS Game Cheats with Checkpoint (Sharkive) - CFWaifu | scaricato | https://www.cfwaifu.com/3ds-cheats |

### chrome.google.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### classic.pokepc.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | saltato: applicazione interattiva senza testo statico: è uno strumento da usare, non una fonte da leggere; tentato il 2026-10-01 diretto, co | https://classic.pokepc.net/apps/livingdex |

### code.google.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### cultivatenation.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | https://cultivatenation.com | non raggiunto | https://cultivatenation.com/ |

### davidgf.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://www.davidgf.net/2024/01/13/gba-wireless-adapter |

### degraiver.deviantart.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | http://degraiver.deviantart.com/art/Pkmn-RBY-Stat-Calculator-V-0-9-82964356 |

### devkitpro.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://devkitpro.org/wiki/devkitPro_pacman |

### dexerto.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | https://www.dexerto.com/pokemon/pokemon-home-players-report-bizarre-magearna-pokedex-gift-bug-1328506 | non raggiunto | https://www.dexerto.com/pokemon/pokemon-home-players-report-bizarre-magearna-pokedex-gift-bug-1328506 |

### discord.kaeru.world (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://discord.kaeru.world/ |

### draw.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | draw.io | letto: estratto senza affermazioni pertinenti | http://draw.io/ |

### dropbox.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### ecs.csun.edu (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | letto: estratto con 15 affermazioni, verificate | https://www.ecs.csun.edu/~smirzaei/docs/ece425/arm7tdmi_instruction_set_reference.pdf |

### eduatec-my.sharepoint.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### emulation.gametechwiki.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | e-Reader Emulators | fallito | https://emulation.gametechwiki.com/index.php/GBA_e-Reader_emulators |

### en.m.wikipedia.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | Taiyaki | non raggiunto | https://en.m.wikipedia.org/wiki/Taiyaki |

### epilogue.co (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Play and manage Game Boy cartridges on your PC / GB Operator | scaricato | https://www.epilogue.co/product/gb-operator |

### exelotl.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### feuniverse.us (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Rip a ROM from a cartridge via a DS, DS Lite, or GameCube | letto: estratto con 2 affermazioni, verificate | https://feuniverse.us/t/dumping-roms-from-gba-cartridges-a-primer/3667 |

### filecenter.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://www.filecenter.com/blog/how-to-unzip-files-mac-iphone-android-windows |

### flagbrew.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://flagbrew.org/ |

### forms.gle (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | Click here to apply! | non raggiunto | https://forms.gle/xPPYT4sa4ZL55gt47 |

### forums.serenesforest.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### foryourinebriation.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### gamerbymistake.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | How to Transfer Pokemon from Game Boy to Pokemon Home: Step-by-Step Guide - Gamer by mistake | scaricato | https://www.gamerbymistake.com/2023/06/how-to-transfer-pokemon-from-game-boy-to-pokemon-home.html |

### gamerguides.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | Black 2 and White 2 - Introduction - Intro and Gameplay / Pokémon: Black & White 2 / Gamer Guides® | non raggiunto | https://www.gamerguides.com/pokemon-black-white-2/guide |

### gaming.stackexchange.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | https://gaming.stackexchange.com/questions/294147/what-determines-the-gender-of-a-gen-1-pokemon | letto: estratto senza affermazioni pertinenti | https://gaming.stackexchange.com/questions/294147/what-determines-the-gender-of-a-gen-1-pokemon |

### gamingintel.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | one | fallito | https://gamingintel.com/how-to-increase-shiny-odds-in-pokemon-scarlet-violet |

### ghosteshop.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### global3.memecdn.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### goo.gl (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### gyazo.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### houssemamor.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Emerald ACE Generator (Web) | scaricato | https://houssemamor.github.io/Emerald-Stable-ACE |

### hq.porygon.co (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | here | non raggiunto | https://hq.porygon.co/ |

### hshop.erista.me (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | H Shop | non raggiunto | https://hshop.erista.me/ |

### i1.kym-cdn.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | letto con OCR: estratto senza affermazioni pertinenti | http://i1.kym-cdn.com/photos/images/original/001/070/953/1da.jpeg |

### is.4chan.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### kaeru.world (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Kaeru WFC - Kaeru Team | scaricato | https://kaeru.world/projects/wfc |

### kotaku.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | essentially unusable | non raggiunto | https://kotaku.com/a-lone-hacker-has-been-terrorizing-pokemon-fans-trying-1848144461 |

### kyraminol.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://kyraminol.github.io/3DSync |

### legendarypkmn.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Pokémon G/S Password Generator / LegendaryPKMN | scaricato | https://legendarypkmn.net/pass |

### linksharing.samsungcloud.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | letto: estratto senza affermazioni pertinenti | https://linksharing.samsungcloud.com/czNRSK1nNfFI |

### m.imgur.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | letto: estratto senza affermazioni pertinenti | http://m.imgur.com/HBb2Zzd,hFCCRWd,FS7VYSA,IzvZClq,a0cl6AS,4gbkU6e,JNAv85o |

### m.xkcd.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | xkcd: Exploits of a Mom | scaricato | https://m.xkcd.com/327 |

### marcrobledo.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Rom Patcher JS | scaricato | https://www.marcrobledo.com/RomPatcher.js |

### melonds.kuribo64.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | https://melonds.kuribo64.net/ | non raggiunto | https://melonds.kuribo64.net/ |

### mobile.twitter.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | No thanks😂 ive netted up to 3-4 shinies per sandwich with this method | letto: estratto senza affermazioni pertinenti | https://mobile.twitter.com/SilentDestroySR/status/1596430687091167235/photo/1 |

### mrnbayoh.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Pokemon 6G Chain Fishing Probability Analysis | scaricato | https://mrnbayoh.github.io/pkmn6gen/chain_fishing_shiny |

### mucksw.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Feebas Tile Calculator | scaricato | https://mucksw.github.io/Feebas-Tile-Calculator |

### nintendo.fandom.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://nintendo.fandom.com/wiki/List_of_Pok%C3%A9mon_games |

### nintendolife.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Picnic Breeding | letto: estratto con 4 affermazioni, verificate | https://www.nintendolife.com/guides/pokemon-scarlet-and-violet-how-to-breed-pokemon |

### olmectron.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### pages.citebite.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### plailect.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | senza descrizione | fallito | https://plailect.github.io/Guide |

### play.google.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | Sync for reddit | non raggiunto | https://play.google.com/store/apps/details?id=com.laurencedawson.reddit_sync |

### play.pokemonshowdown.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://play.pokemonshowdown.com/lgpeoverused |

### pokecommunity.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | follow this tutorial | non raggiunto | https://www.pokecommunity.com/showthread.php?t=378618 |

### pokemonlp.fandom.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Dual Slot Mode | fallito | https://pokemonlp.fandom.com/wiki/Dual-slot_mode |

### pokemonpostgame.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | Black & White 2 Post Game Checklist (pokemonpostgame.com) | non raggiunto | https://pokemonpostgame.com/src/PKMNPostGame.Web/b2w2_checklist.html |

### pokepal.rpintosh.eu (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### pokewiki.de (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Follow this link | letto: estratto con 2 affermazioni, verificate | https://www.pokewiki.de/Spezial:Geheimcode-Generator |

### prama-initiative.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | PRAMA Initiative - Accueil | scaricato | https://www.prama-initiative.com/ |

### pretendo.network (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Pretendo Network | scaricato | https://pretendo.network/ |

### psypokes.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | this calculator | non raggiunto | http://www.psypokes.com/gsc/dv.php |

### puu.sh (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | collegamento del post | letto a vista: mappa completa di Kanto del glitch dell'allenatore e del volo (Ryumaster, dati da glitchcity.info): quale Pokemon si incontra | http://puu.sh/257S |

### pycosites.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Pokemon IV Calculator (Gen 1) | scaricato | https://pycosites.com/pkmn/ivcalc_gen1.php |

### r-roms.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | . | non raggiunto | https://r-roms.github.io/ |

### reddit.zendesk.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | Reddiquette here | non raggiunto | https://reddit.zendesk.com/hc/en-us/articles/205926439-Reddiquette |

### reddithelp.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | reddiquette | non raggiunto | https://www.reddithelp.com/en/categories/reddit-101/reddit-basics/reddiquette |

### redditinc.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | Reddit's Content Policy | non raggiunto | https://www.redditinc.com/policies/content-policy |

### repl.it (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### retrohandhelds.gg (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | How To Backup Cartridge Saves on an Analogue Pocket / Retro Handhelds | scaricato | https://retrohandhelds.gg/how-to-backup-cartridge-saves-on-an-analogue-pocket |

### ribbons.guide (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Ribbons.Guide - Ribbon Tracking and Guidance | scaricato | http://ribbons.guide/ |

### rotomlabs.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | DexNav Shiny Chance Calculator - RotomLabs | scaricato | https://rotomlabs.net/omega-ruby-alpha-sapphire/dexnav-calculator |

### save-editor.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | DeSmuME SAVE CONVERTER (DSV⇔SAV) - SAVE-EDITOR.com | scaricato | https://www.save-editor.com/tools/wse_ds_save_converter_for_emulator_desmume_dsv.html |

### scarletviolet.pokemon.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | https://scarletviolet.pokemon.com/en-us/news/pokemon\_go\_connect/ | non raggiunto | https://scarletviolet.pokemon.com/en-us/news/pokemon_go_connect |

### skeetendo.proboards.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | RAM Map 2 | non raggiunto | http://skeetendo.proboards.com/thread/75/pokemon-golds-ram |

### smoda.elpais.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### ssbwiki.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | still applicable | non raggiunto | http://www.ssbwiki.com/index.php?title=Wobbling&mobileaction=toggle_view_desktop |

### store.xkcd.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://store.xkcd.com/products/signed-prints |

### strategywiki.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Mew glitch | fallito | https://strategywiki.org/wiki/Pok%C3%A9mon_Red_and_Blue/Mew_glitch |

### supereffective.gg (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | SuperEffective.gg | non raggiunto | http://supereffective.gg/ |

### tellu.wpblog.jp (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### thonky.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | How to Trade Between Two Pokémon Games - Pokemon Walkthroughs and Utilities | scaricato | https://www.thonky.com/pokemon/trading |

### timeanddate.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | [this stopwatch | fallito | https://timeanddate.com/stopwatch |

### translate.googleusercontent.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### tshadowknight.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | here | letto: estratto senza affermazioni pertinenti | http://tshadowknight.com/Headbutt%20Grid.htm |

### tswann89.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | list of known genners here | non raggiunto | https://tswann89.github.io/PokemonSV/blacklist |

### universal-team.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | pkmn-chest / Universal-Team | scaricato | https://universal-team.net/projects/pkmn-chest |

### vimm.net (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://vimm.net/vault |

### web.archive.org (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Nintendo Wi-Fi Connection service for Nintendo DS and Wii has ended - Nintendo Official Site | scaricato | https://web.archive.org/web/20140825172450/http://www.nintendo.com/whatsnew/detail/vyWpoM6CBIe6FjW8NIY7bvzOrgBURhzw |

### wii.guide (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | non raggiunto | https://wii.guide/riiconnect24 |

### wiimmfi.de (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | https://wiimmfi.de | fallito | https://wiimmfi.de/ |

### wiki.ds-homebrew.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | TWiLight Menu++ / DS-Homebrew Wiki | scaricato | https://wiki.ds-homebrew.com/twilightmenu |

### wk.reddit.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | obtain the flair | letto: estratto senza affermazioni pertinenti | https://wk.reddit.com/r/pokemontrades/wiki/flair |

### ww1.microchip.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | senza descrizione | letto: documentazione tecnica o pagina generica fuori tema, conservata senza estrazione | http://ww1.microchip.com/downloads/en/DeviceDoc/DDI0029G_7TDMI_R3_trm.pdf |

### xkcdref.info (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### your-domain.com (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|

### yuhasem.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 2 | Feebas Finder | scaricato | https://yuhasem.github.io/FeebasFinder |

### zetadesigns.github.io (1)

| Prof | Che cosa documenta | Esito nella corsa | URL |
|---|---|---|---|
| 3 | 3DS games | non raggiunto | https://zetadesigns.github.io/randomizing-layeredfs.html |


## Fonti operative dei track su hardware fisico

Queste erano già citate dentro i rispettivi handoff e le riporto qui nella parte che ha valore durevole, cioè guide e strumenti. La coda di discussioni, pagine di codici trucco e thread di assistenza resta negli handoff, dove ha il contesto che la rende comprensibile.

| Fonte | URL | Ambito | Track |
|---|---|---|---|
| 3ds.hacks.guide | https://3ds.hacks.guide/ | procedura canonica di modding del 3DS, incluse le pagine su MSET9 e sull'uso di GodMode9 | 3DS |
| 3ds.hacks.guide, dump | https://3ds.hacks.guide/dumping-titles-and-game-cartridges.html | dump di titoli e cartucce dalla console | 3DS |
| Manuale di GBxCart RW | https://www.gbxcart.com/wp-content/uploads/2019/10/GBxCart-RW-Manual-Rev43.pdf | procedura d'uso del lettore, revisione 43 | SME, BRI |
| Driver CH340 | https://www.wch-ic.com/downloads/CH341SER_EXE.html | driver seriale necessario al lettore su Windows | SME |
| Chiusura di Pokemon Bank | https://www.nintendolife.com/news/2026/08/pokemon-bank-is-shutting-down-in-february-2027 | vincolo temporale esterno che tocca le decisioni di trasferimento; letto il 2026-11-03: articolo del 2026-08-13 che dà la chiusura il 27 febbraio 2027, un giorno dopo la data ufficiale che il progetto usa, il 26 febbraio alle 12:00 ora giapponese, che resta valida perché è la più prudente; nomina Pokémon Winds & Waves per Switch 2 nel 2027 | 3DS |
| Annuncio ufficiale, Rosso Fuoco e Verde Foglia si collegano a Home | https://www.pokemon.com/us/news/pokemon-firered-version-and-pokemon-leafgreen-version-link-with-pokemon-home-this-october | letto per intero il 2026-09-07 ed è la fonte primaria su cinque fatti che nessuna fonte secondaria riportava con precisione: l'istante esatto della chiusura della banca, cioè giovedi 25 febbraio 2027 alle 19 del fuso del Pacifico; il regalo di Celebi nel deposito a chi completi il catalogo dei due titoli, senza obbligo di trasferire; i due biglietti consegnati automaticamente dopo la Sala d'Onore, che danno Lugia, Ho-Oh e Deoxys; l'aumento della capienza del piano a pagamento da seimila a novemila con la versione 4.1.0 di ottobre 2026; e il trasferimento, per la prima volta, degli esemplari catturati con la Safari Ball nell'applicazione per telefono, la cui palla diventa una Palla Strana. Dichiara inoltre che la banca non è attualmente scaricabile, il che spiega perché due voci restino fuori portata per chi non l'avesse già | PKD, 3DS, EVT |
| Pagina ufficiale del servizio, in italiano | https://www.pokemon.com/it/app/pokemon-home | la pagina che l'editore aggiorna con i limiti e i prezzi correnti dei due piani; è la fonte da riconsultare quando un numero di capienza va confermato, perché una notizia invecchia e una pagina di servizio no Stato al 2026-10-05, letta ora: Letta ora: pagina italiana di Pokemon HOME; elenca i giochi supportati, scambio con Box prodigioso, GTS e gruppi fino a 20 persone. Non riporta limiti o prezzi dei piani, che stanno altrove. | PKD |
| Assistenza Nintendo Italia, domande frequenti sul deposito | https://www.nintendo.com/it-it/Assistenza/Nintendo-Switch/FAQ-Pokemon-HOME-1728294.html | il confronto fra piano base e piano a pagamento, con rimando alla pagina dell'editore per i limiti aggiornati Stato al 2026-10-05, letta ora: Letta ora: FAQ Nintendo su HOME. Piano base gratuito con Box da 30 Pokemon; senza premium restano visibili solo i 30 depositati o scambiati più di recente. Il premium è per account Nintendo e rinvia ai prezzi correnti. | PKD |
| Servizio clienti dell'editore | https://support.pokemon.com/hc/it | la sezione di assistenza sul deposito, dove stanno le condizioni di servizio e le risposte operative Stato al 2026-10-05, letta ora: Letta via Wayback (live 403): portale del servizio clienti Pokemon, solo menu di prodotti, tra cui HOME e Champions. Nessun contenuto specifico: serve come punto di ingresso alle condizioni. | PKD |

## Che cosa è stato usato davvero

Un registro elenca ciò che esiste, non ciò che è stato consultato, e la differenza va dichiarata perché altrimenti l'ampiezza dell'elenco si scambia per profondità della verifica. L'inventario completo delle verifiche, con il file di sorgente che ha risposto a ciascuna domanda, sta in `docs/23-prove-eseguite.md`; qui basta la sintesi per livello.

Del livello 1 sono stati clonati e cercati nel codice sei repository, cioè i tre disassemblati `pokered`, `pokecrystal` e `pokeemerald`, più il PCCS, Poke Transporter GB e Pokemon-Gen3-to-Gen-X. Pan Docs e GBATEK non sono stati letti, e va corretta un'affermazione precedente di questa stessa sezione che diceva il contrario: la loro esistenza e il loro ambito sono stati confermati dai risultati di ricerca, nessuna delle due pagine è stata aperta, e nessuna affermazione tecnica del progetto poggia su di esse. Gli altri repository del livello 1 sono catalogati e non aperti.

Del livello 2 sono state lette le sedici pagine enciclopediche elencate più le cinque aggiunte il 2026-08-28 e il 2026-08-29 sulla catena di trasferimento e sulle distribuzioni italiane, ed è il livello che ha prodotto le quattro affermazioni sbagliate descritte più sopra. Del livello 3 sono stati letti i sorgenti di nove progetti, mentre gli editor e le librerie come `PKHeX`, `PKSav`, `HexManiacAdvance` e `FlashGBX` sono catalogati e non eseguiti: nessuno di essi è stato lanciato, per la ragione semplice che non esiste ancora un salvataggio reale su cui lanciarli. Il confronto dell'interpretazione dei campi con `PKHeX` è il prossimo controllo in ordine di convenienza, ed è registrato come tale.

Del livello 5 è stata letta anche la discussione sull'algoritmo di generazione degli eventi, che è la sola voce di quel livello a essere stata aperta per il suo contenuto tecnico e non come indicazione di dove cercare. Del livello 4 sono stati letti i quattro articoli tecnici che la tabella cita per contenuto specifico, e dieci video sono stati letti per trascrizione, sei il 2026-08-25 e quattro il 2026-08-28: la pagina di YouTube resta inaccessibile al crawler, ma i sottotitoli si scaricano con lo strumento a riga di comando, quindi il testo di un video è disponibile mentre il video non è stato guardato. Del livello 5 sono state lette le discussioni consegnate dall'utente come schermate. La frase che stava qui, cioè che i thread di Reddit restassero non letti perché il dominio non è raggiungibile, non vale più dal 2026-09-07 e va sostituita da un conto invece che da un'altra dichiarazione. Delle centosettantuno voci del corpus della collezione, sessantacinque post sono stati scaricati con il loro albero di commenti e trentasei pagine esterne sono state ridotte a testo: tutte e centouno stanno su disco sotto `_notes/`, nessuna delle due cifre significa però che siano state lette, e questa è la distinzione che questa sezione esiste per non far perdere. Scaricato vuol dire disponibile senza chiedere altro a nessuno; letto vuol dire che il suo contenuto è stato trasferito in prosa in un documento di progetto. Alla data di oggi il corpus è interamente scaricato e letto per un due per cento, e il debito che ne discende è registrato in `pending.md` con l'ordine di lettura, che non è l'ordine del post ma quello dell'utilità per il lavoro in corso.

Nessuno strumento hardware è stato usato, perché nessuno è disponibile: il lettore di cartucce del track Smeraldo non è ancora arrivato, e nessun emulatore è stato lanciato, nemmeno BGB, di cui è documentata la possibilità di collaudo su TCP.

## Cosa non entra in questo registro

Non entrano le fonti che documentano come ottenere materiale coperto dal perimetro dichiarato in `.claude/rules/hardware-and-perimeter.md`, né i salvataggi di terze parti, e non entra nulla che contenga o distribuisca materiale di chiave console-unica. Non entrano le pagine effimere, cioè thread di assistenza e discussioni che valgono per una singola sessione: quelle restano nell'handoff del track che le ha usate. Non entrano i mirror di ROM, che non servono a nessuno degli obiettivi di questo progetto, dato che si lavora su cartucce possedute. E non entrano le pagine di codici trucco, che sono la causa più probabile del problema che il track Smeraldo deve risolvere e non la sua soluzione.
