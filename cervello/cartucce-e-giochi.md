# Le cartucce e i giochi usati come copie

Questa nota riunisce i supporti di gioco che il progetto legge o usa come veicoli di scrittura: le cartucce Game Boy Advance, Game Boy e Game Boy Color, Nintendo DS e i giochi 3DS usati come copie. Le parti sono [[#Le cartucce Game Boy Advance]], [[#Le cartucce Game Boy e Game Boy Color]], [[#Le cartucce Nintendo DS]], [[#I giochi 3DS usati come copie]].

## Le cartucce Game Boy Advance

Le cartucce GBA del proprietario sono quattro, tutte di terza generazione: Smeraldo, Rubino, Verde Foglia e Zaffiro (Zaffiro è l'ultima cartuccia fisica estratta, il 2026-11-25). Sono i veicoli della collezione di terza generazione: il progetto vi scrive esemplari conformi, e la parte che deve arrivare in HOME passa dalle copie di sesta e settima generazione (ADR-092), non dal Parco Amici. Smeraldo e Rubino sono le due cartucce su cui si consolida tutto ciò che appartiene alle prime tre generazioni.

### Dove sta

Le estrazioni e i file scritti stanno in `_notes/salvataggi/cartucce/`, una sottocartella per gioco, con la seconda copia sul disco esterno di riserva (vedi [[riserve-dei-salvataggi]]). L'indice con le impronte è `_notes/salvataggi/cartucce/LEGGIMI.md`. Gli strumenti di diagnosi e scrittura sono sotto `gba-save-extraction-smeraldo/tools/` ([[strumenti]]).

### Come si usa

Lettura e scrittura passano dal lettore ([[hardware#Il lettore GBxCart RW e FlashGBX|gbxcart]]) con il protocollo di [[metodo#Le regole dell'hardware|regole-dell-hardware]]. Nei file di un giro il nome senza suffisso è l'estrazione fatta prima di scrivere, `CORRETTO` o `DA SCRIVERE` è il file preparato, `READBACK` o «rilettura» è la lettura dopo la scrittura.

| Cartuccia | Che cosa è stato fatto | Date e ADR |
|---|---|---|
| Smeraldo | Zaino corretto dall'Action Replay in poi, flag degli eventi, biglietti e isole, riordino del deposito, collezione completa (giro 12), ultimo giro con Roccia di Re tolta, sfondi dei box 10 e 11 e 120 decorazioni; chiusa | 2026-09-17 e 2026-09-23 (ADR-076, ADR-079), 2026-11-20 (ADR-134) |
| Rubino | Complemento di 376 esemplari, poi SID unico, Pokédex coerente con i box e Biglietto Eone, con la Grotta Mutevole nel box 13 | 2026-09-28 (ADR-080, ADR-088), 2026-11-20 (ADR-099, ADR-135) |
| Verde Foglia | Letta il 2026-11-24 dopo il guasto di contatto; al 100% e con 7 contestati sostituiti pronta come file | ADR-136, ADR-140, ADR-148, ADR-151 |
| Zaffiro | Estratta il 2026-11-25 in sola lettura, 14 sezioni valide su 14; nessuna scrittura | ADR-141 |

### Che cosa conta

Stato al 2026-11-30 (indice): il file di Verde Foglia, quello di Smeraldo con il Salvadanaio e senza le Safari Ball, e quello del Rubino con lo scambio della Grotta Mutevole sono pronti e si scrivono oggi con il disco di riserva collegato (ADR-149, ADR-150, ADR-151); ogni scrittura parte da due letture nuove identiche a quelle di riferimento, altrimenti i file si rifanno. Gli otto incontri della Grotta Mutevole vanno su Smeraldo, che PKHeX non può dichiarare conforme per quel gruppo, e non vanno mai in HOME: vincolo permanente per ogni giro da Smeraldo (ADR-134). Il Training Ribbon si produce sullo Sceptile di Zaffiro (ADR-141). La pila tampone di Smeraldo è esaurita, quindi l'orologio non è disponibile. Nei settori finali del salvataggio PKHeX aggiunge un'intestazione che la cartuccia non ha, e si tengono i byte originali (ADR-150).

## Le cartucce Game Boy e Game Boy Color

Le due cartucce di prima e seconda generazione sono Rosso (Game Boy) e Argento (Game Boy Color), e sono le uniche del progetto con una pila tampone saldata. Entrambe hanno la pila esaurita: il 2026-09-01 il proprietario ha riferito che all'accensione offrono solo la partita nuova e non conservano il salvataggio creato, la firma della ritenzione perduta, e i due salvataggi originali non esistono più e non si recuperano. La loro funzione oggi è un'altra: sono il luogo dove, dopo Bank, si inietterà il lotto dei doni dell'epoca Game Boy.

### Dove sta

Le cartucce stanno dal proprietario. Lo studio della pila è in `cart-battery-restoration/STUDIO-01-batteria-e-ritenzione.md`. I lotti da iniettare sono locali e fuori da git: `_notes/lotti/lotto-gb-epoca-cartucce/` con 10 file di prima e 107 di seconda generazione (ADR-117). In `_notes/salvataggi/terzi/` stanno salvataggi giapponesi di prima generazione di terzi, usati per i 14 esemplari giapponesi e non scritti sulle cartucce.

### Come si usa

Sul lettore la modalità Game Boy fa partire la tensione a 5 V, e prima di inserire una cartuccia di seconda generazione il LED «Mode» deve essere rosso: a 3,3 V il salvataggio si cancella anche senza premere connessione ([[hardware#Il lettore GBxCart RW e FlashGBX|gbxcart]]). La sostituzione della pila è un lavoro di saldatura: prima conviene leggere il valore stampato sulla pila, poi sostituirla; su queste due cartucce non c'è niente da estrarre, quindi il rischio è solo meccanico e la fretta non c'è. Una partita nuova fissa da sé lo scostamento dell'orologio di Argento.

### Che cosa conta

Il Celebi PCNYa di livello 5 del lotto per le cartucce tiene la Baccamiracolo dal 2026-11-27 (ADR-152): su Oro, Argento e Cristallo la bacca si ottiene dal Dono Segreto e si può dare da tenere; il Celebi della GS Ball selvatico, invece, la tiene solo nella Console Virtuale e non arriva in HOME (ADR-151). I 117 doni dell'epoca delle cartucce non entrano in HOME, perché il Transporter legge solo la Console Virtuale ([[servizi-nintendo#Poké Transporter|transporter]]); l'iniezione avverrà dopo il 2027-02-26, con copia di riserva e rilettura, insieme ai 121 esemplari della decisione finale e alle decorazioni di Argento che il proprietario vuole come in ADR-134. Il ponte fra generazioni (pacchetto `pokebridge`, ADR-008 ancora aperto) è un progetto distinto: scrive il formato, non sostituisce questa cartuccia. Se il proprietario possieda Cristallo per 3DS resta da dire.

## Le cartucce Nintendo DS

Le cartucce DS di quarta e quinta generazione entrano nel progetto da due lati: come fonte di esemplari veri, di cui l'esempio finora è Diamante, e come giochi a cui la libreria di PKHeX ha dato la prova di legalità di alcuni esemplari prodotti (HeartGold e SoulSilver per Electivire e Magmortar). Il lettore GBxCart non le legge: il salvataggio di una cartuccia DS si copia con Checkpoint sul 3DS ([[hardware#Il Nintendo 3DS modificato|console-3ds]]).

### Dove sta

L'handoff del 3DS elenca cinque cartucce DS come da dumpare: Diamante, Perla, Platino, Nera 2 e SoulSilver. Di Diamante esistono due letture identiche del salvataggio, fatte con Checkpoint il 2026-11-17 (ADR-129), in `_notes/salvataggi/cartucce/diamante/` con la seconda copia sul disco di riserva e i due backup rimasti anche sulla SD. Per le altre quattro il repository non registra una lettura propria. Salvataggi di terzi di SoulSilver e Nero 2, scaricati, stanno in `_notes/salvataggi/terzi/` e non sono cartucce del proprietario.

### Come si usa

A 3DS spento si inserisce la cartuccia nello slot dei giochi, si accende, si apre Checkpoint senza avviare il gioco, si sceglie la voce con il logo DS, «New...», «Backup» con un nome breve (il limite di lunghezza di Checkpoint ha accorciato i nomi del 2026-11-17), e si ripete per la seconda lettura. Il pulsante «Restore» non si tocca mai. Con la console spenta si toglie la cartuccia e si porta la SD al PC, dove l'agente confronta i byte e legge allenatore e Pokémon con PKHeX. Il dump come ROM di una cartuccia DS passa da GodMode9 e non ha cifratura.

### Che cosa conta

Dalla cartuccia di Diamante entrano in HOME tutti gli esemplari che PKHeX giudica conformi, cromatici e gemelli di Smeraldo compresi (ADR-130); restano fuori i cloni dell'epoca, dieci cromatici con lo stesso PID e i Floatzel (ADR-131). Il giro 14 `oras-diamante-1` ha portato 245 Pokémon veri più le squadre di Smeraldo e Rubino; era in HOME il 2026-11-17 e portava HOME a 7466. Gli esemplari di terza e quarta generazione portano un giorno di Poké Transfer fra il 2011-03-04 e il 2013-12-31 (ADR-128); la ridatazione dei 1964 già in HOME è rimandata alla fine (ADR-143). Electivire livello 15 e Magmortar livello 14 sono prodotti da HeartGold per i giri degli scambi (ADR-147): è una prova della libreria sugli incontri di quel gioco e non una cartuccia posseduta. Le copie coreane di quarta generazione non scambiano con le altre lingue (ADR-040, chiusa da ADR-096).

## I giochi 3DS usati come copie

I giochi 3DS non sono qui per essere giocati ma come veicoli di scrittura: il progetto scrive gli esemplari nei box di un salvataggio di sesta o settima generazione, il proprietario lo ripristina sulla console con Checkpoint e da lì lo porta in Bank e in HOME. Rubino Omega riceve gli esemplari di terza, quarta e quinta generazione; Luna e Ultraluna ricevono quelli di prima e seconda generazione e le copie degli scambi in gioco e delle sfide dell'app (ADR-092).

### Dove sta

Le copie dei giri stanno in `_notes/salvataggi/prove/per-home/`, una cartella per giro (per esempio `oras-giro-2-mn-fin2`, `ultraluna-giro-17`), con le riserve in doppia copia e il pedigree di ogni esemplare in `pokedex-home-completo/pedigree/`. Il registro degli stati è `pokedex-home-completo/COPIE-PER-HOME.md`. Dei titoli, Omega Ruby, Y e Moon sono stati dumpati da cartuccia; Ultraluna risulta installata sulla SD dal 2026-09-30 e la sua partita iniziale è nata nuova perché Checkpoint ripristina solo dove il gioco ha già un salvataggio (ADR-124).

### Come si usa

Un salvataggio di Rubino Omega ha 31 box da 30, cioè 930 posti, quindi più di 930 esemplari chiedono più giri; la banca ne tiene 3000. Ogni giro è: copia di riserva dello stato attuale, ripristino della copia con Checkpoint, controllo a vista, uscita senza salvare, rilettura con Checkpoint, confronto byte per byte al PC e giudizio con PKHeX, poi Bank e HOME con il totale atteso scritto prima. La sequenza vale per ogni giro cambiando il gioco (`RUNBOOK-PASSO-2.md`, giri da 2 a 18).

### Che cosa conta

Alcuni esemplari non lasciano il gioco: il Pikachu Cosplay non esce da Rubino Omega e Zaffiro Alpha, e quattro doni di taglia totem non passano oltre la settima generazione (giro 8, 2026-11-10). La copia HOME5 parte da un salvataggio di Ultraluna di terzi, usato per decisione esplicita (ADR-124, ADR-024), con il rischio che la regola nomina accettato dal proprietario. I giapponesi di prima generazione chiedono un salvataggio di una console di regione giapponese (barriera di regione). Stato al 2026-11-30: giro 17 in HOME il 2026-11-26 a 8557, giro 18 pronto (`ultraluna-giro-18`, 93 conformi) da portare oggi (indice).

## Decisioni

Le cartucce Game Boy Advance: ADR-005, ADR-076, ADR-080, ADR-087, ADR-089, ADR-092, ADR-099, ADR-134, ADR-135, ADR-141, ADR-149, ADR-150, ADR-151.

Le cartucce Game Boy e Game Boy Color: ADR-008 (ponte, aperta), ADR-061, ADR-092 (le generazioni 1 e 2 vanno in HOME come formato di settima), ADR-117, ADR-151, ADR-152.

Le cartucce Nintendo DS: ADR-040, ADR-096, ADR-128, ADR-129, ADR-130, ADR-131, ADR-143, ADR-147.

I giochi 3DS usati come copie: ADR-024, ADR-092, ADR-103, ADR-120 (marchio Game Boy), ADR-124, ADR-143, ADR-148.

## Collegamenti

Nel cervello: [[hardware]], [[riserve-dei-salvataggi]], [[formati-e-cifratura]], [[provenienza-ed-eventi]], [[collezione-e-sfide]], [[servizi-nintendo]], [[decisioni]], [[metodo]], [[catena-verso-home]], [[giri-verso-home]].

Documenti e sottoprogetti: [[gba-save-extraction-smeraldo]], [[contesto/sub-smeraldo-save-fix]], [[pokedex-home-completo/RUNBOOK-ESTRAZIONI]], [[cart-battery-restoration]], [[pokemon-gen12-gen3-bridge-original-hardware]], [[contesto/sub-cart-battery]], [[contesto/sub-gen12-gen3-bridge]], [[3ds-related]], [[pokedex-home-completo]], [[contesto/sub-3ds-modding]], [[pokedex-home-completo/RUNBOOK-PASSO-2|RUNBOOK-PASSO-2]], [[pokedex-home-completo/COPIE-PER-HOME|COPIE-PER-HOME]], [[pokedex-home-completo/ROADMAP|ROADMAP]].
