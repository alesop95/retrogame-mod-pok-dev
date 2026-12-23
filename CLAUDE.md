# retrogame-mod-pok-dev

<!-- visibilita: public, verificata il 2026-11-03 -->

## Cos'è questo progetto

Un progetto unico che raccoglie più sottoprogetti paralleli di retrogaming e modding, quasi tutti legati ai Pokemon. Non sono fasi di una sequenza: sono obiettivi diversi che avanzano in parallelo, ciascuno con il proprio handoff, e il progetto è pensato per accoglierne di nuovi nel tempo.

Oggi i track sono undici, elencati con il loro stato nella tabella di `.claude/context/current-work.md` e nelle schede verticali qui sotto, e sopra di essi sta un obiettivo dichiarato che nessuno esaurisce da solo: avere in Pokemon HOME tutte le 1025 specie con le forme alternative e gli esemplari da distribuzione prima che il 26 febbraio 2027 la banca chiuda. Il track a cui l'obiettivo appartiene, `pokedex-home-completo`, è il fuoco corrente; gli altri vanno dal modding del 3DS e dalle estrazioni dalle cartucce GBA al ponte fra le generazioni su hardware originale, che ha un pacchetto con la sua suite di prove, alla ricreazione delle distribuzioni di eventi, che ha portato il progetto dalla lettura dei formati alla loro scrittura, fino alla pila tampone, la sola scadenza che non sta su un calendario.

Una parte dei track sono runbook operativi su hardware fisico, dove gli errori sono irreversibili: è la ragione per cui `rules/hardware-and-perimeter.md` esiste ed è normativa.

## Procedura di ripresa in una sessione nuova

Leggi `.claude/memory/index.md` per primo. La riga del fuoco corrente dice su quale sottoprogetto si sta lavorando adesso, e il blocco sotto dice a che punto è ciascuno degli altri. È la fonte di verità unica: se una scheda o un handoff dicono altro, vale l'indice.

Subito dopo leggi `.claude/memory/pending.md`, che è il registro di tutto ciò che è in sospeso: materiale atteso dall'utente, credenziali da configurare, fonti in sospeso da ricordare a ogni sessione, strumenti da richiamare quando si verifica una condizione, debito di lettura, punti tecnici aperti e blocchi materiali. L'utente non deve essere il sistema di memoria del progetto: le voci pertinenti al lavoro in corso si ricordano senza attendere che le chieda, e quelle marcate come da ricordare sempre si ripetono comunque.

Poi leggi la scheda `.claude/context/sub-<slug>.md` del solo sottoprogetto pertinente, che sta sotto le trenta righe e contiene stato, prossimo passo e decisioni aperte. Apri l'handoff del sottoprogetto soltanto se ti serve la procedura, il troubleshooting o le fonti: l'handoff è conoscenza e non stato, ed è lungo.

Se il lavoro tocca più track o l'infrastruttura, leggi `.claude/context/current-work.md`. La conoscenza tecnica invece non è stato e non si rilegge a ogni sessione: le fonti stanno in `SOURCES.md` e il percorso di studio in `docs/index.md`, e si aprono quando servono al task. Prima di dare per buona una scheda, se ci sono stati commit dall'ultima verifica, invoca `sync-context`.

Il vault di Obsidian `_vaultretrogame-mod-pok-dev/` è il second brain del progetto: le note dell'agente stanno dentro di esso, in `_vaultretrogame-mod-pok-dev/brain/`, e non più in una cartella `brain/` alla radice (ADR-169). Se il vault esiste su questa macchina, perché è locale e un clone non lo ha (ADR-154), leggi `_vaultretrogame-mod-pok-dev/brain/INIZIO.md` e, solo se pertinente al task, la nota di oggetto o di concetto che lo riguarda: si legge a richiesta, non tutto il cervello. Le undici note scritte a mano, cioè l'ingresso, le quattro di oggetti e le sei di concetti, si aggiornano nel giro in cui cambia ciò che descrivono; le quattro generate (`giri-verso-home.md`, `decisioni.md`, `strumenti.md`, `fonti.md`) non si scrivono a mano ma si rigenerano con `python tools/brain.py genera`.

## Se non si trova un documento

`MAPPA-DOCUMENTI.md` alla radice è una pagina per cartella: dice a che cosa serve ciascuna cartella, quali file si aprono e quali sono generati, con lo strumento che li produce. Serve a una domanda sola e la risolve in una lettura: distinguere i file generati, che sono i più grossi e che nessuno legge in sequenza, da quelli autorati, che sono pochi e sono dove sta il ragionamento. La mappa precedente, quella file per file con i candidati alla rimozione, è conservata identica in `archivio/MAPPA-DOCUMENTI-fino-al-2026-11-20.md`.

`README.md` alla radice è l'ingresso pubblico: presenta i risultati tecnici senza duplicare lo stato delle schede e collega il registro e la mappa delle fonti. Quando cambia un risultato tecnico, si aggiorna la sua prosa nello stesso giro; quando nasce o cambia un sottoprogetto, si esegue `python tools/aggiorna-readme.py` per rigenerare l'indice dei track. Prima di consegnare i comandi Git si eseguono `python tools/aggiorna-readme.py --check`, `python tools/build-source-map.py --check`, `python tools/Test-Anonymization.py`, `python tools/lint-memoria.py` e `python tools/lint-didattica.py`, e sui file di prosa cambiati `python tools/lint-prosa.py`, che segnala senza bloccare; `python tools/indice-fonti-unico.py --check` si esegue quando la tesi locale è disponibile, perché senza i suoi capitoli non si può ricostruire la colonna delle citazioni.

## Indice dei file satellite tracciati

Memoria e stato:

```
.claude/memory/index.md       snapshot, fuoco corrente e stato di verifica delle schede
.claude/memory/progress.md    work log append-only, cronologico inverso
.claude/memory/decisions.md   decisioni in forma ADR-lite, append-only
.claude/memory/pending.md     tutto cio' che e' in sospeso, modificabile e non append-only
```

Schede trasversali, cioè ciò che vale per tutto il progetto:

```
.claude/context/STACK.md                inventario di hardware e toolchain, e alternative escluse
.claude/context/design-and-security.md  segreti non ruotabili, dati personali, perimetro, rischi
.claude/context/dev-testing.md          protocollo di verifica su hardware reale
.claude/context/deployment.md           non applicabile allo stato attuale, covers-paths vuoto
.claude/context/current-work.md         tabella dei track paralleli e feature in corso
.claude/context/roadmap.md              cosa sblocca cosa, e come si aggiunge un sottoprogetto
.claude/context/studio-didattico-master.md  racconto evolutivo del perché, dal 2026-09-29, con le schede refactor-NN
```

Schede verticali, una per sottoprogetto:

```
.claude/context/sub-3ds-modding.md            modding 3DS e dump delle cartucce
.claude/context/sub-smeraldo-save-fix.md      correzione dell'inventario di Pokemon Smeraldo
.claude/context/sub-gen12-gen3-bridge.md      ponte fra generazioni su hardware originale
.claude/context/sub-gba-switch-trading.md     scambio fra GBA e Switch, ricerca conclusa e codice non iniziato
.claude/context/sub-poke-automation.md        studio dell'automazione su Switch, perimetro da decidere
.claude/context/sub-distributions-events.md   ricreazione delle distribuzioni di eventi, cinque lotti prodotti
.claude/context/sub-poke-ace.md               esecuzione di codice come via di generazione, e la sua legittimita'
.claude/context/sub-generation-from-switch.md generazione e scambio dai giochi su console moderna
.claude/context/sub-cart-battery.md           conservazione del supporto e pila tampone, diagnosi conclusa
.claude/context/sub-pokedex-home-completo.md  completamento del Pokedex nel deposito, fuoco corrente
.claude/context/sub-switch-modding.md         una Switch modificata per la fase Switch, aperta il 2026-11-17
```

Fuori da `.claude/`, alla radice e nelle cartelle dei sottoprogetti, stanno la conoscenza tecnica e gli strumenti. Sono materiale di riferimento e non di stato, quindi non entrano nel ciclo di verifica delle schede.

```
<slug>/<slug>.md                              pagina di ciascun sottoprogetto, nota di cartella; l'unico README e' alla radice
MAPPA-DOCUMENTI.md                            per ogni cartella a che cosa serve, quali file aprire, quali sono generati
_vaultretrogame-mod-pok-dev/brain/INIZIO.md  ingresso del vault, il second brain: note locali dell'agente, non versionate (ADR-153, ADR-154, ADR-169)
README.md                                    ingresso pubblico ai risultati tecnici, ai track e alle fonti
SOURCES.md                                    registro delle fonti, con il sottoprogetto servito da ciascuna
docs/index.md                                 indice del percorso di studio tecnico, leggibile come vault Obsidian
docs/separazione-ambienti/, docs/anti-slop/     guide e fonti dei pacchetti omonimi, copiate intere dal template
archivio/                                     documenti tolti dall'uso dal 2026-11-20 e conservati identici: mappa precedente, nota sul debito di lettura del 2026-10-01, handoff, sezioni superate di pokedex-home-completo
docs/mappa-fonti/index-fonti.md                     mappa relazionale delle fonti, con abstract e grafo
tesi/                                         documento composto locale, escluso da Git; non disponibile in un clone
scripts/, tex-packages.txt, .latexmkrc          ambiente LaTeX riproducibile della tesi, skill latex-build
tools/                                        gli strumenti deterministici, uno per misura riproducibile
pokemon-gen12-gen3-bridge-original-hardware/  referenza byte per byte, il pacchetto pokebridge e la sua suite
pokedex-home-completo/                        la catena, la roadmap, i censimenti e gli studi del fuoco corrente
recreate-pokemon-distributions-events/        i cataloghi degli eventi, le schede di pedigree e i quattro studi
gba-save-extraction-smeraldo/tools/           diagnostica dello zaino su un salvataggio Gen 3
```

Le regole normative stanno sotto `.claude/rules/` e le skill del motore sotto `.claude/skills/`. Le regole sono quattordici: nove sempre attive e cinque condizionali, che portano un front matter `paths` e si caricano quando si tocca un file corrispondente (`markdown-format.md`, `disclosure-progressiva.md`, `manual-screenshots.md`, `security-permissions.md`, `parita-client.md`). Due vanno conosciute prima delle altre: `hardware-and-perimeter.md`, specifica di questo progetto, da leggere prima di qualsiasi operazione su hardware, e `chat-non-e-memoria.md`, per cui nessun contenuto sostanziale resta nella sola conversazione e ogni giro di lavoro dichiara in chiusura i file scritti. `documenti-personali.md`, sempre attiva, vieta di leggere i documenti personali del proprietario senza una sua richiesta espressa (ADR-100). Le norme lunghe stanno nei `RIFERIMENTO.md` delle skill che le governano, come quella sulle fonti non recuperabili in `.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md`.

Norme caricate su richiesta, una riga per situazione con le parole con cui si presenta, così che il caricamento non dipenda dal ricordare che la norma esista:

- Si scrive o si valuta una prova automatica, si chiude un difetto, una verifica manuale smentisce una suite verde, si sta per dichiarare completo un intervento il cui scopo era un effetto misurabile: skill `prove-che-misurano`.
- Un recupero web fallisce con 403 o con una pagina di verifica anti-bot, la fonte sta su Reddit, su Discord, su Smogon o su Bulbapedia, serve la trascrizione di un video, si sta per annotare in `SOURCES.md` una fonte non letta: skill `fonti-non-recuperabili`.
- `git worktree list` mostra più di un albero, se ne crea o se ne rimuove uno, si deve decidere da dove leggere la memoria versionata: skill `alberi-di-lavoro`.
- Si inizializza o si allinea il progetto, oppure cambia il modo in cui si prova e si rilascia, e va deciso come separare test e produzione: skill `separazione-ambienti`.
- Si sta per scrivere in un file tracciato un nome reale, una casella personale o l'indirizzo di una macchina vera, si salva una chat incollata, si prepara un commit che tocca documentazione: skill `anonimizzazione`.
- Si imposta o si verifica user.name e user.email, si collega o si cambia il remoto o l'alias SSH, si inizializza un repository, un push fallisce per permessi, `/status` mostra un account Claude diverso da quello atteso, si autentica o si usa `gh`: skill `identita-git`.
- Il proprietario indica uno screenshot o una foto da leggere: regola condizionale `manual-screenshots.md`, che il client non carica se non si tocca un'immagine.
- Va prodotto, modificato o convertito un artefatto visivo o documentale, cioè un documento, una presentazione, un PDF, un'immagine, un'animazione, un audio o un impaginato, oppure si sta per scrivere uno script o installare una libreria per farlo: skill `craft-apps`, che prima verifica in locale le applicazioni Craft installate e le usa senza rete né token.
- Apertura di sessione: le righe di `python .claude/templates/tools/verifica-pacchetti.py --riepilogo` entrano nella prima risposta; se dicono «Gate dovuto» si avvia la skill `gate-pacchetti`.
- Il progetto gira su una VM o su un server, si sta sviluppando sulla macchina remota, si sposta lo sviluppo sulla postazione, si rilascia sulla macchina, si ammette un client o un nome, si irrobustisce la macchina: skill `progetti-su-vm`.

Gli handoff dei track 3DS, Smeraldo e scambio GBA-Switch sono in `archivio/handoff/` dal 2026-11-23, identici, dopo il travaso nelle schede di ciò che era ancora vero (ADR-137, che supera ADR-003); quello del ponte era già stato assorbito in `DATA-FORMATS_Gen1-Gen2-Gen3.md` e in `docs/` (ADR-013).

## Come si aggiunge un sottoprogetto

La procedura, con i quattro posti da aggiornare e il passo che non produce errori se dimenticato (estendere il `covers-paths` delle schede trasversali), sta nella sezione omonima di `.claude/context/roadmap.md`.

## Apprendimenti recenti

Buffer di voci brevi e datate che non hanno ancora una sede; quando una voce diventa strutturale migra nella scheda o nell'ADR che le compete. Le cinque voci di agosto 2026 sono migrate il 2026-12-07 nella sezione «Gotcha dell'ambiente» di `.claude/context/STACK.md`.

## Vincoli di team

Le operazioni di `git add`, commit e push restano sempre manuali. L'agente prepara i file e consegna i comandi, non committa. Il `settings.json` lo impone anche in negazione.

Ogni paragrafo di prosa nei file Markdown si scrive come una riga sorgente unica, per quanto lunga: l'a capo separa due paragrafi, mai due frasi. Si verifica con `python tools/md-unwrap.py --check .`

Le schede di `context/` e i file di `memory/` li aggiorna l'agente a ogni giro di lavoro sostanziale, senza attendere una richiesta, come vuole `chat-non-e-memoria.md` dal 2026-09-25 (ADR-085). Il controllo umano sta sul diff e sul commit: l'utente rilegge con `git diff` e decide che cosa versionare.

Il recap di fine giro di `chat-non-e-memoria.md` porta in questo progetto sei campi di dominio, fra «In sospeso» e «Prossimo passo»: le azioni da fare con il 3DS in mano, ripetute a ogni giro finché non sono fatte, la roadmap del fuoco corrente passo per passo con lo stato di ciascuno, lotti per HOME, decisione finale, esemplari giapponesi, eventi per Switch (ADR-095). Il campo «In sospeso» è la vista completa del registro, per gruppi e con chi deve agire, non le sole voci del giro, per richiesta del proprietario del 2026-10-05. Ogni voce di «In sospeso» dice se il proprietario deve rispondere e che cosa; se è dell'agente, lo dice. Finché Bank non chiude, il lavoro che si può fare da sviluppo si fa prima di quello con la console in mano.

Nessun dump di cartuccia, nessun backup di salvataggio, nessun materiale di chiave console-unica e nessun media entra in git. Vedi ADR-005 e il blocco di dominio del `.gitignore`.
