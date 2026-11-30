# Provenienza ed eventi di distribuzione

Questa nota riunisce la distinzione fra esemplare legale e legittimo e la storia degli eventi di distribuzione che il progetto ricrea. Le parti sono [[#Legalità e provenienza degli esemplari]], [[#Gli eventi di distribuzione]].

## Legalità e provenienza degli esemplari

Un esemplare può essere legale, cioè accettabile per entrare in HOME, senza essere legittimo, cioè coerente con una storia che il gioco avrebbe potuto produrre. Il progetto costruisce esemplari che non si possono più ottenere per gioco, quindi la distinzione decide che cosa può entrare nella collezione e con quale storia dichiarata. La formula di sintesi, da una voce della comunità citata in `poke-ace/STUDIO-03-la-risposta-della-comunita-e-le-due-severita.md`, è che quegli esemplari possono essere legali per entrare in HOME anche quando non sono legittimi.

### Come funziona

Esistono almeno tre verificatori con severità decrescente. Lo strumento di legittimità della comunità chiede una corrispondenza valida fra valore di personalità, ID dell'allenatore e ID segreto, e rileva una natura cambiata dopo la generazione. HOME rileva gli errori clamorosi, per esempio un luogo d'incontro impossibile, e non l'incoerenza fine. Il più severo in pratica è il gioco competitivo ufficiale, dove un esemplare alterato può comportare squalifica. Ne segue che la domanda giusta non è se un esemplare passi ma quale verificatore lo esamini (studio 03 del track ACE, registrato il 2026-09-01).

Il controllo di conformità del progetto è il giudizio della libreria PKHeX.Core, eseguito su ogni copia dopo la scrittura (versione 26.10.18 citata nel runbook del 2026-11-04) con gli strumenti `tools/pkhex-*`; il risultato per esemplare finisce nel pedigree. Il pedigree è la scheda di ogni esemplare con specie, forma, sfera, gioco d'origine, luogo e data d'incontro, evento con la sua fonte, allenatore e ID, natura, abilità, mosse, fiocchi, giudizio con versione, impronta del file, copia, box e giro (ADR-111). Si genera da `tools/stampa-collezione.py` ed è un documento per gruppo, per esempio `pokedex-home-completo/pedigree/HOME1.md`.

### Che cosa conta qui

La provenienza di un salvataggio di terzi è una domanda separata dalla sua validità tecnica: un file può essere strutturalmente integro, contenere esemplari utili e restare comunque non lecito da usare, e la terza risposta non la dà nessun programma (`pokedex-home-completo/STUDIO-02-salvataggi-esterni-e-che-cosa-provano.md`). Un antivirus pulito non dice nulla, perché un salvataggio è dato e non codice. La regola di perimetro vieta di importare salvataggi scaricati sulla console, con eccezioni solo per ADR. Le date d'incontro sono un caso a parte, trattato in [[catena-verso-home#La ridatazione delle date d'incontro|ridatazione]], e l'esecuzione di codice come via di generazione apre la questione della legittimità in [[tecniche-di-trasferimento#L'esecuzione di codice come tecnica e come via di generazione|esecuzione-di-codice]].

Una nota onesta: lo strumento che giudica è una libreria di terzi, di livello tre nella gerarchia delle fonti, e il suo giudizio non confronta ogni campo con la storia (per esempio la data con l'uscita del gioco, come ha mostrato ADR-126).

## Gli eventi di distribuzione

Un evento di distribuzione è un Pokémon consegnato per un tempo limitato, di solito in un luogo fisico o tramite un cavo, un disco o una macchina in negozio, che dopo la fine dell'evento non si ottiene più per gioco. Per la terza generazione i canali erano il cavo con un GameCube, una ROM di distribuzione e le macchine dei negozi. Ricrearli è la gamba dell'obiettivo di collezione che nessuna quantità di gioco può coprire (`recreate-pokemon-distributions-events/recreate-pokemon-distributions-events.md`, track aperto il 2026-08-28).

### Come funziona

Il meccanismo che rende ricreabile un evento di terza generazione è il metodo di generazione del valore di personalità, dichiarato nella libreria PKHeX con un nome per ciascun evento. La sigla ricorrente è BACD, «Event Reversed Order PID»: un incontro ordinario consuma quattro estrazioni consecutive del generatore pseudocasuale, due per il valore di personalità e due per i valori individuali, e negli eventi l'ordine delle prime due è invertito (`STUDIO-02-metodi-di-generazione.md`). Poiché il metodo è un dato e non una congettura, l'esemplare si costruisce con gli stessi byte che avrebbe prodotto la distribuzione.

Il catalogo di partenza è `EVENTI-GEN3.md`, generato dalla tabella del verificatore (177 voci al momento dello Studio 02, 2026-08-29). `CATALOGO-EVENTI.md` aggiunge la provenienza storica, cioè luogo, finestra e modo di consegna, letta da fonti citate una per una; al momento della lettura copre 38 gruppi, tutti con provenienza. I fatti meccanici vengono da codice eseguito, quelli storici da un'enciclopedia collaborativa.

### Che cosa conta qui

La provenienza storica è ciò che spiega la rarità e non si ricava dal disassemblato. Un evento passa da tre stati e ciascuno ha la sua fonte: annunciato (le notizie e i doni di HOME di Serebii), registrato (le liste di distribuzione di Bulbapedia), conservato (l'archivio EventsGallery e la release di PKHeX). Sono le cinque fonti che `tools/controlla-eventi-nuovi.py` sorveglia a ogni apertura di sessione, e il loro stato sta in `pokedex-home-completo/data/controllo-eventi.json`. I doni da carta di quinta, sesta e settima generazione hanno una finestra di date, trattata in [[catena-verso-home#La ridatazione delle date d'incontro|ridatazione]].

I doni dell'epoca Game Boy e gli eventi senza carta hanno schede proprie (`SCHEDE-EVENTI-GB.md`, `EVENTI-SENZA-CARTA.md`), perché non portano una carta da cui ricostruire il pedigree.

## Decisioni

Legalità e provenienza degli esemplari: ADR-111 per il pedigree di ogni esemplare. ADR-130 per cui dalla cartuccia di Diamante entrano tutti gli esemplari che PKHeX giudica conformi, e ADR-131 che esclude i cloni dell'epoca. ADR-084 e ADR-124 per i salvataggi di terzi. Testo in [[decisioni]].

Gli eventi di distribuzione: ADR-106: entrano statici, doni, vaganti, premi e uova dalla prima alla settima generazione, a condizione che i posti di HOME bastino, e le fonti degli eventi sono cinque. ADR-118 e ADR-119 chiudono i lotti degli eventi senza carta e delle varianti prima di Bank. ADR-142 aggiunge gli eventi di Scarlatto e Violetto dalla comunità. Testo in [[decisioni]].

## Collegamenti

Nel cervello: [[metodo]], [[giri-verso-home]], [[collezione-e-sfide]], [[servizi-nintendo]], [[tecniche-di-trasferimento]], [[formati-e-cifratura]].

Documenti e sottoprogetti: [[pokedex-home-completo]], [[poke-ace]], [[recreate-pokemon-distributions-events]], [[docs/index]].
