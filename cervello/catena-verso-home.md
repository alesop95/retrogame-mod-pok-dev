# La catena verso HOME e la ridatazione

Questa nota riunisce il percorso che porta gli esemplari dal gioco di partenza a HOME e la correzione delle date d'incontro che quel percorso riscrive. Le parti sono [[#La catena verso HOME]], [[#La ridatazione delle date d'incontro]].

## La catena verso HOME

La catena è l'insieme dei passaggi che portano un esemplare dal gioco in cui nasce fino a Pokémon HOME: cartuccia o salvataggio di partenza, conversione verso le generazioni successive, Pokémon Bank, e infine il deposito di HOME. Esiste perché le vecchie generazioni non parlano con HOME direttamente, e perché il servizio che fa da ponte, [[servizi-nintendo#Pokémon Bank|bank]], chiude il 2027-02-26 alle 12:00 JST (fonte: `pokedex-home-completo/CATENA-DI-TRASFERIMENTO.md`, che cita la comunicazione ufficiale letta il 2026-08-28). Dopo quella data non esiste più alcun ingresso per i giochi che non comunicano direttamente con HOME.

### Come funziona

Le vie sono quattro e costano molto diverse. Un esemplare di quinta generazione va dal salvataggio al Trasferitore, poi a Bank. Uno di quarta passa prima per il Trasferimento verso la quinta, sei esemplari alla volta e con una seconda console. Uno di terza passa dal Parco Amici verso la quarta e poi come sopra, con un DS che ha lo slot per le cartucce. Per la prima e la seconda generazione il Trasferitore accetta come sorgente le riedizioni su Console Virtuale. Ogni anello è irreversibile e ne sostituisce qualche campo: il livello d'incontro diventa quello di arrivo, la data diventa quella del trasferimento, e un oggetto tenuto viene rimesso nello zaino.

Dal 2026-09-30 la via ordinaria non usa più i passaggi a sei (ADR-092): gli esemplari di terza, quarta e quinta generazione si convertono con la libreria PKHeX nel formato di sesta e si scrivono direttamente nei box di una copia di Rubino Omega, quelli di prima e seconda nel formato di settima in una copia di Ultrasole. Da lì il proprietario li porta con [[servizi-nintendo#Poké Transporter|transporter]] e Bank nel deposito. Ogni copia è un giro, e il tratto da Bank in poi è sempre un'azione del proprietario con la console in mano.

### Che cosa conta qui

I vincoli si compongono, e comporli a memoria significa scoprire l'ostacolo a metà strada. Il caso tipico è la capienza: un gioco di quinta generazione tiene 720 posizioni, per cui un lotto grande va diviso in due passaggi, mentre il deposito di HOME tiene 6000 esemplari con il piano a pagamento e 9000 dopo l'aggiornamento di ottobre 2026 (fonte: `CATENA-DI-TRASFERIMENTO.md`). Le macchine nascoste bloccano il Trasferimento: ADR-046 stabilisce che gli esemplari che una catena rifiuta si conservano come file in attesa di una catena diversa.

Lo stato corrente non si scrive qui. Al 2026-11-30, dall'indice di memoria, HOME conta 8554 esemplari e il giro 18 è pronto da portare; il numero cambia a ogni giro e la tabella aggiornata sta in [[giri-verso-home]].

## La ridatazione delle date d'incontro

La data d'incontro è un campo dell'esemplare che HOME mostra nella scheda e nel calendario delle catture. Per gli esemplari prodotti dal progetto quella data nasce dalla produzione, cioè dal 2026, oppure da una regola della libreria, e può risultare impossibile o incoerente con la storia dichiarata: un Pumpkaboo di un evento del 2014 datato 2003 è il caso che ha aperto la questione il 2026-11-16. La ridatazione è la correzione deliberata di quel campo, esemplare per esemplare, con una regola esplicita (ADR-126, ADR-128).

### Come funziona

Per i doni da carta di sesta e settima generazione la data la sceglie PKHeX quando costruisce l'esemplare dalla carta: le carte complete del server portano il giorno di produzione, quelle estratte dai giocatori la data di chi le ha ricevute, e quattro di queste hanno l'orologio sbagliato. In quinta e sesta generazione la data reale è quella di ricezione della carta, in settima quella del ritiro dal fattorino (liste di Bulbapedia salvate il 2026-11-07, citate in ADR-126). `tools/controlla-date-incontro.py` classifica ogni data in quattro classi: impossibile, anteriore alla finestra, produzione, storica; il risultato è `pokedex-home-completo/DATE-INCONTRO.md`, generato.

Per la terza e la quarta generazione la data vera non è ottenibile. La terza non salva una data d'incontro e la riceve al Pal Park; Poké Transfer sostituisce quella della quarta con il giorno del trasferimento, che poi resta invariata fino a HOME. Una data del 2003-2005 in HOME non è quindi possibile, e per la quarta la libreria nel clone `bfe89c7` non assegna il risultato di `GetDateNDS()` in `PK4.ConvertToPK5`, per cui conserva la data della quarta invece di sostituirla (ADR-128).

### Che cosa conta qui

La regola ADR-126 chiede che ogni dono da carta di quinta, sesta e settima generazione abbia una data dentro la finestra dell'evento, un giorno diverso per ciascun esemplare, cambiando solo la data. Misura del 2026-11-16 con `tools/piano-ridata.py` e `tools/pkhex-ridata` su 2284 doni: 996 riscritti e conformi, 1282 già a posto, 6 Pikachu senza finestra lasciati. Le copie sono RIDATA1 e RIDATA2 (giri 13 e 12). La regola ADR-128, per gli esemplari di terza e quarta prodotti da allora in poi, assegna un giorno di Poké Transfer fra il 2011-03-04, uscita europea di Bianco e Nero, e il 2013-12-31, scelto in modo deterministico dall'impronta dell'esemplare.

Il catalogo stampato non usa questa data: mostra il giorno storico dell'evento, mai il giorno di Poké Transfer né quello di produzione (ADR-139). Resta aperto un debito dichiarato: la ridatazione dei 1964 esemplari di terza e quarta generazione già in HOME con data del 2026 il proprietario l'ha rimandata il 2026-11-26 alla fine, se avanza tempo (ADR-143). Richiederebbe un altro ciclo di sostituzione e liberazione di pari dimensioni e, dopo la chiusura di Bank, non si potrà più fare. Lo stato attuale sta in [[pending]].

## Decisioni

La catena verso HOME: ADR-092 per la scrittura diretta nei salvataggi, ADR-132 che ha tolto il 2026-11-17 il limite di assistenza su Bank e Transporter, ADR-146 che chiude il lavoro di produzione salvo le sfide degli scambi. Il testo sta in [[decisioni]].

La ridatazione delle date d'incontro: ADR-126 per i doni da carta, ADR-128 per la terza e quarta generazione, ADR-130 che applica la regola al lotto di Diamante, ADR-143 per il rinvio dei 1964. Testo in [[decisioni]].

## Collegamenti

Nel cervello: [[metodo]], [[servizi-nintendo]], [[cartucce-e-giochi]], [[hardware]], [[riserve-dei-salvataggi]], [[pending]], [[collezione-e-sfide]], [[giri-verso-home]], [[provenienza-ed-eventi]].

Documenti e sottoprogetti: [[pokedex-home-completo/RUNBOOK-PASSO-2]], [[pokedex-home-completo/ROADMAP]], [[pokedex-home-completo/COPIE-PER-HOME]], [[pokedex-home-completo]], [[pokedex-home-completo/DATE-INCONTRO]], [[pokedex-home-completo/ELENCO-DATE-FINESTRA]], [[pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK]].
