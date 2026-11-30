---
generated-from-commit: 8cc1798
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
last-verified-commit: 90adea9
---

# Design e sicurezza

In un progetto software questa scheda descriverebbe superficie di attacco e gestione dei segreti. Qui il perimetro è diverso ma non più leggero: i segreti esistono e non sono ruotabili, i dati personali sono già finiti dentro il materiale di lavoro, e le operazioni distruttive agiscono su hardware fisico. Le norme operative vincolanti stanno in `rules/hardware-and-perimeter.md`; questa scheda spiega perché esistono.

## Le due tensioni di perimetro aperte dal sesto track

Il track della ricreazione delle distribuzioni, nato il 2026-08-28, mette in tensione due norme della regola sull'hardware e sul perimetro, e questa scheda le registra perché la sede di una tensione fra una norma e un obiettivo è qui, mentre la norma resta dove è scritta.

La prima è che l'obiettivo dichiarato, cioè avere in Pokemon Home tutte le specie e le forme prima della chiusura di Bank, dipende in modo essenziale dal suo ultimo tratto, e quel tratto passa da Pokemon Bank e da Pokemon Transporter su questa console, cioè dai due titoli su cui l'assistenza è esclusa. Nessuna via alternativa esiste, perché Poke Transporter è l'unico ingresso verso Home per tutto ciò che precede l'ottava generazione. La contraddizione non si risolve tecnicamente e va decisa dall'utente. Dal 2026-09-23 la divisione del lavoro è scritta in ADR-081: il progetto prepara esemplari e salvataggi fino alla soglia di quel tratto, e il tratto stesso resta del proprietario, fuori dall'assistenza. Al 2026-11-30 il paragrafo è storico: il limite è stato tolto dal proprietario il 2026-11-17 (ADR-132), e l'agente diagnostica gli errori di Bank e Transporter come ogni altro passo, con le regole di `rules/hardware-and-perimeter.md`.

La seconda riguarda il materiale che le vie di iniezione richiedono. La regola esclude i salvataggi scaricati da internet, per il rischio che ricade sull'account e sulla console, e le tre vie di iniezione più economiche di un evento richiedono precisamente materiale di terze parti: una ROM di distribuzione da mettere su una scheda riprogrammabile, oppure un salvataggio precostituito per l'e-Reader. Va notato che non si tratta di un salvataggio di un gioco Pokemon da importare, il che rende la norma non immediatamente applicabile e la decisione non ovvia; resta che il perimetro va dichiarato prima di procurare qualcosa, e non dopo.

## Le tensioni aperte dai track nati dal 2026-08-31, e una che riguarda un account diverso

La sezione precedente registrava due tensioni e nominava un track solo. Al 2026-09-09 le tensioni sono cinque e i track che le portano sono quattro, quindi la sezione va letta come il primo capitolo di questa e non come l'elenco completo.

La terza tensione nasce insieme ai due track del 2026-08-31, cioè l'esecuzione di codice come via di generazione e la generazione dai giochi su console corrente, ed è una sola per entrambi anche se le tecniche sono opposte. L'una scrive i byte di un esemplare dentro un salvataggio proprio, l'altra riceve da terzi un esemplare costruito da loro; le due espongono il medesimo account alla medesima sanzione dichiarata dalla politica ufficiale, cioè la sospensione dell'accesso al deposito, temporanea o indefinita e senza rimborso. Ciò che rende questa tensione diversa dalle altre del progetto è l'oggetto esposto: non è un account accessorio ma il contenitore dell'obiettivo dichiarato, cioè la collezione di una vita. Va inoltre distinto che i verificatori sono tre con severità decrescente e che il progetto persegue la legittimità e non la sola legalità presso il servizio, e che il servizio assegna a ogni esemplare in ingresso un tracciatore univoco: l'esame non è quindi un cancello istantaneo ma un'esposizione permanente, e ciò che oggi è accettato resta identificabile domani. La decisione resta dell'utente, e finché non è presa quei due track producono conoscenza e non esemplari.

La quarta riguarda i salvataggi di provenienza esterna e va scritta con precisione, perché la regola sull'hardware li esclude e il progetto ne usa trenta (diciotto dal 2026-09-24, dopo la pulizia di ADR-084, che registra il motivo di ogni scarto). La distinzione che risolve la tensione invece di aggirarla è fra leggere e importare: leggere un salvataggio scaricato sul calcolatore per ricavarne valori di campo non tocca né la console né l'account, e da quei valori il progetto rigenera l'esemplare con il proprio codice, cosicché ciò che entra in un salvataggio proprio sia prodotto qui; importare il salvataggio altrui o i suoi esemplari nella catena è invece l'uso che la regola esclude. Su questa base ADR-029 ammette l'iniezione di uno stato di avanzamento per sbloccare un passaggio a tre condizioni, fra cui lo svuotamento del deposito del salvataggio importato prima dell'uso, e ADR-037 aggiunge il triage da fare prima di studiare un salvataggio esterno, dopo che la provenienza ne ha predetto la qualità su cinque casi su cinque.

La quinta non riguarda la console ma un account di terze parti, ed è ADR-019. Per leggere i canali di community dove il bot account non può essere invitato, l'utente ha scelto di usare il proprio token personale con lo strumento della comunità, accettando esplicitamente il rischio di sospensione dopo che gli era stato esposto tre volte, con la cadenza di poche esportazioni all'anno. Il presidio operativo è che quel token non si scrive in alcun file, nemmeno in quello escluso dal version control, e si incolla nel comando al momento dell'uso; la via lecita del bot account resta preferibile dove il consenso di chi amministra si ottenga, e l'agente non ripropone l'obiezione perché la decisione è stata presa con i fatti davanti.

Va infine registrata una conseguenza che tocca la conservazione dei dati di terzi e non il rischio dell'utente. Gli archivi delle community e l'archivio pubblico da cui si leggono i post contengono messaggi scritti da altre persone, e la loro visibilità non equivale a un'autorizzazione a conservarli altrove: il progetto conserva quindi l'identificativo dell'autore accanto al contenuto, perché senza di esso una richiesta di cancellazione non sarebbe eseguibile, tiene quel materiale in un posto solo cosicché una cancellazione sia un'operazione e non una caccia, e considera il grezzo sacrificabile una volta che la sintesi con l'attribuzione è entrata nel registro.

## Segreti non ruotabili

Il materiale di chiave console-unica è la categoria più delicata del progetto, e la sua particolarità è che non ammette la mitigazione standard. Quando un segreto ordinario trapela, lo si ruota e l'esposizione finisce. I file `movable.sed`, `boot9.bin`, `boot11.bin`, `otp.bin`, i dump della NAND e i seed di LocalFriendCodeSeed non si possono rigenerare: sono derivati dal silicio di quella specifica console. Chi li ottiene può decrittare la NAND e i salvataggi di quella console per sempre. Per questo sono esclusi dal version control con un blocco dedicato del `.gitignore`, scritto prima che i file esistano invece che dopo, e per questo non vanno incollati in una chat né caricati altrove.

Lo stesso trattamento si applica agli identificatori derivati. Il file oggi `3ds-related/appunti/dove-si-trova-il-salvataggio-reale.txt` conteneva, dentro un output di comando, l'identificativo della cartella della SD, mascherato con segnaposto nel file e in tutta la storia pubblicata il 2026-10-06 (ADR-097). Quell'identificativo è derivato da `movable.sed` e identifica univocamente la console. Non è una chiave e non permette di decrittare nulla da solo, ma è un identificatore persistente della macchina e va trattato con la stessa riservatezza.

Dal 24 agosto 2026 la stessa categoria comprende le `prod.keys` della Nintendo Switch, che il track del trading LDN richiede. Valgono le identiche proprietà: derivano dal firmware proprietario della console, si estraggono solo da una console modificata, non sono legalmente redistribuibili e non sono rigenerabili. Sono escluse dal `.gitignore` insieme alle altre varianti di file di chiave e alla cartella che le ospita per convenzione. Accanto a loro sono esclusi i file di dati Pokemon esportati, `.pk3` e i formati delle generazioni successive, che sono contenuto di salvataggio e non conoscenza tecnica.

Aperto il 2026-09-28 e da chiudere prima di qualunque uso: la via che scambia fra Rosso Fuoco su GBA reale e Rosso Fuoco su Switch 2, con GB-Link e una scheda ESP32 con firmware ponte LDN, chiede di caricare le `prod.keys` nella pagina `link-switch.gblink.io`. Va verificato sul sorgente della pagina e di `github.com/GB-Link/GBLink-Firmware` se le chiavi restano nel browser e sulla scheda o partono verso un server: nel secondo caso la via viola `rules/hardware-and-perimeter.md`, che vieta di caricare le chiavi su servizi di terzi. La voce è in `pending.md` e nella scheda `sub-gba-switch-trading.md`.

## Dati personali

Il materiale di lavoro conteneva dati personali in chiaro. Undici dei tredici screenshot della sessione di acquisto del 18 agosto 2026 mostravano nome e cognome, due indirizzi civici, CAP, comune, provincia, numero di telefono, indirizzo email e numero d'ordine. Due di essi contenevano anche il cognome di una terza persona, l'etichetta sul campanello citata nelle note di consegna, che è un dato di qualcuno che non ha scelto di comparire in un repository.

La bonifica è stata fatta prima del primo commit, che era l'unica finestra in cui costava zero: senza storia git non c'era nulla da riscrivere. Quel materiale è stato messo in quarantena sotto `_notes/media-riservati/`, quindi non è mai entrato nella storia, e il 24 agosto 2026 è stato eliminato dal disco, perché il fatto tecnico che documentava è registrato in prosa nella scheda del sottoprogetto e conservarlo era un rischio senza contropartita. Nessuna credenziale era leggibile, perché il campo password era mascherato e il form di pagamento era vuoto.

La politica che ne discende, registrata come ADR-005, è più ampia del singolo episodio: foto, video e screenshot non si versionano mai. Sono evidenza personale, non conoscenza tecnica, e ciò che documentano si registra in prosa nella scheda del sottoprogetto, dove diventa leggibile e diffabile.

Il 2026-09-17 il nome e cognome reali di una terza persona, l'amico dell'utente con cui è previsto uno scambio di esemplari del Parco Lotta, sono entrati in `pending.md` come attribuzione di alcuni moveset incollati da una chat WhatsApp, con la stessa logica di `fonti-non-recuperabili/RIFERIMENTO.md` sulla conservazione dell'attribuzione. È un caso diverso da quello di Discord (una persona reale nota all'utente, non un handle di community), e diverso anche dall'episodio del 18 agosto (qui il dato è entrato deliberatamente, non per errore di quarantena): si registra qui perché la scheda deve tracciare ogni istanza di dati personali di terzi nei file tracciati, non solo quelle accidentali. Il 2026-09-24 il nome è stato sostituito con `<AMICO>` nei file correnti, e il nome dell'autore del frontespizio con `<AUTORE>`; i nomi e gli identificativi degli allenatori nei dati di gioco sono rimasti per scelta esplicita del proprietario. Il remoto GitHub risulta pubblico e la sua storia conserva le versioni precedenti: l'eventuale bonifica dei vecchi commit richiede una decisione separata.

Aggiornato il 2026-09-29. La decisione è stata presa e attuata il 2026-09-28 (ADR-087): con `git-filter-repo` su un clone speculare sono stati sostituiti nome e cognome dell'autore e del terzo in 185 commit, anche nei messaggi e come allenatore in maiuscolo nelle vecchie mappe, il proprietario ha fatto il push forzato, e gli hash citati nei documenti sono stati riancorati. L'indirizzo email dell'autore nei metadati dei commit resta per sua scelta. Da allora la regola è che nessun nome e cognome reale del proprietario o di terzi entra in un file tracciato, con i segnaposto `<AUTORE>` e `<AMICO>`, e che le chat incollate si mascherano prima di salvarle. Dal 2026-09-29 la regola ha un presidio eseguibile, `tools/Test-Anonymization.py` del pacchetto `anonymization`, con la norma nella skill `anonimizzazione` e i valori da cercare nel solo livello privato `_notes/` (ADR-091): alla prima corsa non ha trovato nomi reali nel perimetro pubblicabile. Nello stesso giro l'indirizzo della macchina con GPU nella rete locale è stato sostituito con `<IP-GPU-LAN>` nei file correnti; resta nella storia, ed è un indirizzo privato non instradabile.

## Perimetro etico e legale

Il dump si applica soltanto a cartucce possedute. Il perimetro è dichiarato nella sezione 2 dell'handoff del sottoprogetto 3DS e vale per tutte le sessioni. Dalla stessa sezione discende un limite operativo: l'assistenza non copre l'installazione e l'uso di Pokemon Bank e Transporter su questa console, e la motivazione sta fuori dal version control, in `_notes/lavoro/riservato/perimetro-bank-transporter.md`. Limite tolto dal proprietario il 2026-11-17, ADR-132.

Questa dichiarazione è già presente nel repository pubblico e nella sua storia Git. La visibilità del remoto è stata verificata il 2026-09-24; la precedente indicazione che lo descriveva come privato era superata.

Il track del trading LDN porta un contesto proprio, che il suo handoff dichiara alla sezione 12 senza esprimere giudizio e che qui si registra allo stesso modo. Il lavoro poggia su reverse engineering di un protocollo di rete proprietario e del formato dati interno di un gioco commerciale, e sulla decompilazione comunitaria del gioco stesso; l'uso delle chiavi presuppone una console modificata. Il punto operativo che ne discende, e che è l'unico azionabile qui, è che quelle chiavi non escono da questa macchina e non entrano nel version control.

## Rischi operativi

I salvataggi scaricati da internet sono la causa principale dei ban quando vengono usati online o depositati su Bank, e il rischio ricade sull'account e sulla console. Le cartucce bootleg causano la perdita dei Pokemon trasferiti attraverso un ponte fra generazioni. Ogni scrittura su hardware originale è irreversibile se non esiste un backup, ed è questa la ragione per cui il backup in doppia copia e il read-back verificato sono vincoli senza eccezioni e non buone pratiche.
