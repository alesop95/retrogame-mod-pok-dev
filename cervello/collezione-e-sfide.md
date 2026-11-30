# La collezione e le sfide di HOME

Questa nota riunisce il catalogo stampabile di ciò che il progetto porta in HOME e le sfide dell'app che Bank rende urgenti. Le parti sono [[#La collezione e il catalogo stampabile]], [[#Le sfide di HOME e di Bank]].

## La collezione e il catalogo stampabile

La collezione è l'insieme di ciò che il progetto porta in HOME; il catalogo è il suo documento stampabile, generato dai dati e mai scritto a mano, con un pedigree per ogni esemplare. Il proprietario lo vuole per leggere e conservare il lavoro: il 2026-09-30 ha chiesto un PDF separato e stampabile di tutta la collezione, aggiornato man mano, con una piccola immagine del Pokémon dalla raccolta locale delle illustrazioni di Ken Sugimori (docstring di `tools/stampa-collezione.py`).

### Come funziona

`tools/pkhex-elenco-copie` legge le copie dei salvataggi, che sono ciò che arriva in HOME, e dà per ogni esemplare i campi del pedigree e l'evento riconosciuto dalla libreria. `tools/stampa-collezione.py` li arricchisce con la descrizione dei lotti senza carta e compone, con LuaLaTeX e il design system, un PDF e un documento Markdown generato per gruppo (`pokedex-home-completo/pedigree/`). Dal 2026-11-23 il catalogo vivente di tutto HOME è `HOME-COLLECTION.pdf`, prodotto con l'opzione `--collezione`: in inglese, perché internazionale e condivisibile, e in ordine cronologico, ciascun esemplare nel giorno in cui il suo evento è stato distribuito o in cui è stato catturato davvero (ADR-139). Gli esemplari senza evento, uova e catture, stanno in un'appendice in ordine di Pokédex.

I racconti delle carte e le traduzioni delle storie sono scritti da agenti economici, ma entrano solo dopo un controllo deterministico di `tools/racconti-eventi.py`: ogni nome proprio, mese, anno e numero deve stare nei dati della carta, altrimenti si ricade nella frase composta dai campi (ADR-139).

### Che cosa conta qui

Lo stampabile segue sempre lo stato del progetto: si rigenera nello stesso giro in cui cambia la collezione, e la decisione chiede che, quando lo strumento esiste, il suo controllo di allineamento entri in `tools/controlli-progetto.txt`, così che `chiudi` si fermi se lo stampabile non segue lo stato (ADR-127); al 2026-11-30 quel file elenca invece il controllo dei racconti degli eventi e delle date di incontro (verificato leggendolo). Gli elenchi operativi da stampare e buttare, come quello delle liberazioni, sono un'altra cosa. La stampa per aggiunte di ADR-138, con la copertina non forata e i fori a passo di 80 mm dalla pagina 2, è stata superata il giorno stesso da ADR-139.

Lo stile è un'eccezione voluta al design system di account (ADR-110): retrò, ispirato a Sugimori, con carta chiara, inchiostro caldo, colori ad acquerello non saturi, forme tonde e il carattere a punti del Game Boy per i numeri di Pokédex. La fonte è `pokedex-home-completo/design-system/tokens.json`; `tools/design-system.py genera` ne ricava gli altri file e `--check` rileva il disallineamento. Nessuna illustrazione ufficiale entra nel design system: le miniature si ricavano dalla raccolta locale e restano fuori da git.

## Le sfide di HOME e di Bank

Le sfide sono i traguardi che l'app Pokémon HOME propone e premia: registrare una specie da una certa regione o da un certo gioco, collezionare sfere, fiocchi, forme, condizioni, scambi. Molte dipendono da Pokémon Bank, cioè richiedono esemplari che dopo la chiusura del 2027-02-26 non si potranno più far entrare. Il progetto ha deciso di completarle tutte (ADR-107, 2026-11-03), e le tratta come requisiti di produzione dei giri oltre che come obiettivo di collezione.

### Come funziona

Due strumenti misurano la copertura sui dati e non sullo stato dell'app. `tools/sfide-bank.py` confronta l'elenco delle sfide che dipendono da Bank con gli esemplari nelle copie giudicate da `tools/pkhex-elenco-copie`, e scrive `pokedex-home-completo/SFIDE-BANK.md`; l'elenco viene da un post di r/PokemonHome dichiarato come preso da Serebii, integrato con la scheda «Home Challenges from bank» del foglio comunitario «Bank Closing» e con Bulbapedia, che al momento della lettura (revisione 4643183) conta 269 sfide in tutto. Nell'ultima rigenerazione citata nel documento le sfide controllate sono 47 e le non coperte 0; «Move Pokémon from Pokémon Bank» è fatta dal 2026-11-03. `tools/controllo-prima-di-bank.py` somma le misure in `CONTROLLO-PRIMA-DI-BANK.md`, con un verdetto calcolato dai numeri e la dichiarazione di ciò che resta fuori.

Una sfida si conta per esemplare e non per sfida: un Ditto in una Rapid Ball conta per due, uno con le cinque condizioni e la lucentezza a 255 conta per sei. `tools/pkhex-sfide-app` distribuisce così gli esemplari nelle sfere che hanno ancora un bisogno (ADR-143, giro 17).

### Che cosa conta qui

Una misura vede soltanto ciò per cui è scritta: il 2026-11-25 310 varianti di terza generazione erano sfuggite a ogni misura perché si contava per carta e la libreria genera quei doni con un nome solo (ADR-145). Per questo il controllo dichiara sempre ciò che non misura. Un esempio è la scheda «Trades» dell'app, registrata il 2026-11-26: 51 sfide di coppia e 6 contatori, di cui 20 coppie con entrambe le metà nei giochi del 3DS, 24 con una sola, 7 della sola Switch (fonte: `pokedex-home-completo/data/sfide-home-scambi-20261126.json`, citato in ADR-145). Il dettaglio dell'app non dice come si completa una sfida di coppia, quindi il giro 18 porta entrambe le metà di ogni coppia del 3DS.

Lo stato aggiornato non si scrive qui: al 2026-11-30 il giro 18 è pronto con 93 esemplari conformi, da portare con Bank prima della chiusura (indice di memoria; tabella in [[giri-verso-home]]). Oltre alle sfide degli scambi non resta altro da generare per Bank (ADR-146).

## Decisioni

La collezione e il catalogo stampabile: ADR-107 (secondo catalogo della collezione completa), ADR-110 (design system proprio), ADR-111 (pedigree per ogni esemplare), ADR-127, ADR-138, ADR-139, ADR-142 (lo stampabile che si chiude). Testo in [[decisioni]].

Le sfide di HOME e di Bank: ADR-107 per tutte le sfide, ADR-143 per il conteggio per esemplare, ADR-145 e ADR-146 per le misure e per il giro 18. Testo in [[decisioni]].

## Collegamenti

Nel cervello: [[provenienza-ed-eventi]], [[catena-verso-home]], [[strumenti]], [[servizi-nintendo]], [[tecniche-di-trasferimento]], [[metodo]], [[hardware]].

Documenti e sottoprogetti: [[design-system]], [[pokedex-home-completo/pedigree/HOME1]], [[pokedex-home-completo/COPIE-PER-HOME]], [[pokedex-home-completo]], [[pokedex-home-completo/SFIDE-BANK]], [[pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK]], [[pokedex-home-completo/CONNETTIVITA-HOME]].
