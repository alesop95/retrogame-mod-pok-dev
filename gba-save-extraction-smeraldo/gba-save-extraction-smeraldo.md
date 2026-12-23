# Sottoprogetto: correzione dell'inventario corrotto di Pokemon Smeraldo

Nato per correggere un inventario corrotto della cartuccia di Pokémon Smeraldo, dove oggetti rari erano finiti nella tasca Strumenti Base, agendo sul salvataggio estratto fisicamente con un lettore GBxCart RW e FlashGBX, senza invalidarlo. Il track è cresciuto fino a comprendere le quattro cartucce GBA del proprietario. Smeraldo e Rubino formano la collezione di terza generazione scritta del progetto; Zaffiro è stata estratta il 2026-11-25 ed è servita da fonte per HOME, con il giro 16; Verde Foglia è stata estratta il 2026-11-24 e la sua scrittura al 100% è in attesa. Ogni scrittura su una cartuccia è un'operazione irreversibile su hardware che non si ricompra.

## Dove siamo

Lo stato del track sta nella scheda [[contesto/sub-smeraldo-save-fix]], nell'[[memoria/index|indice di stato]] e nelle voci del gruppo F del registro delle pendenze, e questa pagina non lo ripete (ADR-153). Le scritture ancora da fare sono tre, ciascuna con J: collegato e dopo due letture nuove della cartuccia: Verde Foglia al 100%, Smeraldo con il Salvadanaio e la Grotta Mutevole e senza le Safari Ball, e il Rubino con lo scambio della grotta (ADR-148, ADR-149, ADR-150, ADR-151).

## Che cosa conta

Il lavoro si è svolto per giri di scrittura. Dopo l'inventario e le isole, il deposito è stato riordinato per intero (ADR-074) e la cartuccia è diventata la collezione completa di terza generazione (ADR-076 a ADR-079): 176 eventi in tutte le lingue, 14 incontri da biglietto, 19 scambi in gioco, le catture vere e il lotto del Parco Lotta. Il giudizio di PKHeX sul giro12 fu 423 legali su 423 (2026-09-23). Sul Rubino il complemento di 376 esemplari è scritto dal 2026-09-28 (ADR-088), con PKHeX 382 legali su 382, e il 2026-11-20 il Rubino ha ricevuto un Pokédex coerente con i box e il Biglietto Eone (ADR-135).

Il vincolo che regge tutto è la disciplina di [[metodo]]: backup in doppia copia su due percorsi, rilettura byte per byte dopo ogni scrittura, nessun file di dump in git. Ogni scrittura registra impronte e percorsi in un registro che sta sotto `_notes/` e non si apre dal cervello. La collezione di terza generazione non si riapre per ragioni di metodo, salvo un difetto misurato su un esemplare preciso (ADR-082).

Il Pokédex di una cartuccia non registra gli esemplari scritti direttamente nel deposito: sul Rubino a partita appena iniziata 280 specie presenti risultavano non catturate, e ADR-089 lo risana toccando i soli contrassegni. Il Parco Lotta ha prodotto squadre per edificio (ADR-068), la guida d'uso [[GUIDA-PARCO-LOTTA]] e le mappe stampabili [[MAPPA-BOX-SMERALDO]] e [[MAPPA-BOX-RUBINO]]. La Grotta Mutevole, rimandata a lungo, torna su Smeraldo con ADR-150, mentre ADR-149 ha scoperto che il Salvadanaio mancava dalla ricostruzione di settembre e ha tolto le Safari Ball.

## Decisioni

ADR-006 chiude Action Replay e apre l'estrazione fisica. ADR-029 distingue l'iniezione di uno stato dall'importazione di un esemplare. ADR-066 riapre gli eventi delle quattro isole sulla cartuccia vera. ADR-074 e ADR-076 riordinano il deposito. ADR-082 chiude la collezione di terza generazione. ADR-134 chiude Smeraldo come lo Smeraldo più completo che un giocatore italiano potesse avere. ADR-149, ADR-150 e ADR-151 governano gli ultimi file. Il testo sta in [[decisioni]].

## Il sottoprogetto in breve

Riparare la tasca oggetti corrotta su una cartuccia originale di Pokemon Smeraldo, agendo sul salvataggio estratto fisicamente dalla cartuccia con un lettore invece che con codici trucco. È un runbook operativo su hardware fisico, dove gli errori sono irreversibili; gli strumenti in `tools/` servono a leggere, comporre e verificare i salvataggi, non sono un prodotto a sé.

## Che cosa c'è in questa cartella

L'handoff originale, conservato identico in `archivio/handoff/gba-save-extraction-smeraldo/HANDOFF_progetto_smeraldo.md` dal 2026-11-23 (ADR-137), è oggi storia, e lo stato canonico sta nella scheda `.claude/context/sub-smeraldo-save-fix.md`. Contiene il problema di partenza, la strada dell'Action Replay e le ragioni per cui è stata chiusa, la pipeline attiva basata su GBxCart RW e FlashGBX, le scelte di hardware e software con le loro motivazioni, la sequenza di setup su Windows, il dettaglio dello step corrente sui driver CH340 e l'elenco esplicito di ciò che non è ancora stato fatto.

In `tools/emerald_bag_decode.py` c'è lo strumento di diagnosi, che si usa sui dump delle cartucce, a partire da quello di Smeraldo del 2026-09-17. Non scrive nulla sul salvataggio: valida firma e checksum di ogni sezione, sceglie lo slot più recente, ricompone il blocco di salvataggio, identifica il gioco confrontando le prove di tre candidati, smaschera le quantità dello zaino e riferisce le anomalie che sa riconoscere.

L'identificazione del gioco esiste per una ragione trovata in una discussione di Project Pokemon: un editor che identifica un salvataggio di Smeraldo come Rubino o Zaffiro fa finire gli oggetti negli slot sbagliati, perché applica la maschera sbagliata. Lo strumento quindi non si fida del parametro `--game` e per default lo deduce, stampando le prove di tutti i candidati.

## Il fatto tecnico che cambia la diagnosi

In Smeraldo le quantità degli oggetti nello zaino e il denaro non stanno in chiaro: sono in XOR con una chiave di sicurezza a 32 bit che sta nella sezione 0 del salvataggio all'offset 0x00AC. Le quantità del deposito PC invece sono in chiaro, e Rubino e Zaffiro non mascherano nulla. La verifica viene dal sorgente di `pret/pokeemerald`, dove `GetBagItemQuantity` applica la maschera e `GetPCItemQuantity` no.

Ne segue una conseguenza che va tenuta presente prima di guardare il dump: una quantità assurda letta in chiaro dallo zaino non è una prova di corruzione, è l'aspetto normale di un dato mascherato. Solo dopo lo smascheramento si può dire che cosa sia davvero corrotto.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| la diagnosi completa del salvataggio reale e la proposta di correzione, tasca per tasca, con le fonti | `STUDIO-01-diagnosi-e-correzione-inventario.md` |
| il censimento dei box, i glitch storici raccontati dall'utente e i simboli della Frontiera di Lotta, non ancora conclusi | `STUDIO-02-box-glitch-storici-e-frontiera.md` |
| il censimento sintetico degli slot dei box | `CENSIMENTO-BOX.md` |
| il piano di disposizione e lo spazio nei box | `PIANO-BOX.md` |
| i nomi italiani e inglesi delle mosse del Parco Lotta | `GLOSSARIO-MOSSE.md` |
| i doni segreti e i flag che riaprono gli incontri delle isole | `STUDIO-03-doni-segreti-e-flag-delle-isole.md` |
| la ricerca sui sette simboli d'oro | `STUDIO-04-parco-lotta-simboli-oro.md` |
| le squadre prodotte e il loro spazio nei box | `STUDIO-05-squadre-e-spazio-nei-box.md` |
| il giro sulla cartuccia del Rubino per l'identificativo segreto e il Pokédex (ADR-099, ADR-089), passo per passo | `RUNBOOK-RUBINO-SID-POKEDEX.md` |
| l'analisi dell'Action Replay del 2026-08-16, con il manuale e i caveat del Duo per Windows; le fonti dell'analisi e il video stanno in `SOURCES.md`, colonna SME | `2026-08-16-analisi-action-replay/` |
| che cosa c'è in ciascuna delle 420 posizioni dei box, con l'illustrazione di ogni esemplare | `MAPPA-BOX-SMERALDO.md`, generata da `tools/emerald_mappa_box.py` |
| la disposizione prevista del complemento sul Rubino di prova | `MAPPA-BOX-RUBINO.md`, dallo stesso strumento |
| la collezione intera da stampare, Smeraldo e Rubino | `MAPPA-BOX-COLLEZIONE.pdf`, fuori da git, dallo stesso strumento |
| dove sono gli esemplari del Parco Lotta e come si usano, edificio per edificio | `GUIDA-PARCO-LOTTA.md` |
| la storia del setup e la strada dell'Action Replay | `archivio/handoff/gba-save-extraction-smeraldo/HANDOFF_progetto_smeraldo.md` |
| la sequenza della prima sessione col lettore, in ordine di irreversibilità | `RUNBOOK-PRIMA-SESSIONE.md` |
| la struttura del salvataggio Gen 3, sezione per sezione | `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md`, sezioni 5 e 6 |
| perché esistono checksum e cifratura, spiegato | `docs/03-integrita-checksum.md` e `docs/04-cifratura-gen3.md` |
| come si usa lo strumento di diagnosi | `docs/22-strumenti.md` |
| le fonti, compresi i thread su casi di corruzione reali | `SOURCES.md` alla radice, colonna SME |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-smeraldo-save-fix.md` |

Lo stato canonico del track vive nella scheda, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`. Questo file dice cos'è il sottoprogetto; quelli dicono a che punto è.

## L'avvertenza che non si negozia

Nessuna scrittura sulla cartuccia avviene senza un backup del salvataggio originale in doppia copia su due percorsi distinti, verificato leggibile, e nessuna scrittura si considera riuscita senza aver riletto i byte e confrontati con quelli che si intendeva scrivere. È la regola `.claude/rules/hardware-and-perimeter.md`, ed è normativa perché un salvataggio di vent'anni non ha una seconda occasione.

## Collegamenti

Oggetti: [[hardware]], [[cartucce-e-giochi]], [[riserve-dei-salvataggi]]. Concetti: [[formati-e-cifratura]], [[provenienza-ed-eventi]], [[metodo]]. Track vicini: [[pokedex-home-completo]], che ne usa le estrazioni, [[cart-battery-restoration]] per l'orologio interno rimandato, [[recreate-pokemon-distributions-events]], che produce gli esemplari scritti. Dettaglio in [[gba-save-extraction-smeraldo]], nei cinque studi della cartella e nel runbook [[gba-save-extraction-smeraldo/RUNBOOK-RUBINO-SID-POKEDEX]].
