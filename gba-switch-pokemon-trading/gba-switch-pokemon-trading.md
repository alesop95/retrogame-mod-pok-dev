# Sottoprogetto: trading wireless locale fra PC e Nintendo Switch

Scambio di Pokemon fra un PC Linux e una Nintendo Switch attraverso LDN, il protocollo wireless locale proprietario di Nintendo, con una copia di FireRed o LeafGreen in esecuzione sulla console. Il PC simula la seconda console. È un proof of concept dimostrativo e non un tool finito.

L'handoff `HANDOFF_frlg-ldn-trade.md` è conservato identico in `archivio/handoff/gba-switch-pokemon-trading/` dal 2026-11-23 (ADR-137); la procedura d'uso, il comando e i rimedi dopo un crash sono stati travasati nella scheda del track. Contiene contesto, glossario, architettura, i due repository su cui il lavoro si appoggia, la procedura operativa in sei fasi, i comandi annotati, i rischi e un elenco onesto delle lacune ancora aperte.

Lo stato canonico del track vive in `.claude/context/sub-gba-switch-trading.md`, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`. Questo file dice cos'è il sottoprogetto; quelli dicono a che punto è.

Far comunicare un PC con una Nintendo Switch tramite LDN, il protocollo wireless locale proprietario di Nintendo, per eseguire uno scambio con una copia di Rosso Fuoco o Verde Foglia in esecuzione sulla console, con il PC che simula la seconda console. È un proof of concept dimostrativo, di rete e di reverse engineering, ed è il secondo track destinato a produrre software vero accanto al ponte fra generazioni.

## Dove siamo

Al 2026-11-30 la scheda [[contesto/sub-gba-switch-trading]] dà il track in ricerca, con nessun ambiente allestito e nessun repository clonato; l'[[memoria/index|indice di stato]] non ne porta novità. Gli handoff sono in archivio dal 2026-11-23 (ADR-137).

## Che cosa conta

Il lavoro si appoggerebbe a due progetti della comunità: la libreria Python del protocollo e un proof of concept di scambio per i due giochi. Il lato gioco dipende dalla decompilazione comunitaria di Rosso Fuoco, quindi un aggiornamento del gioco sulla console potrebbe romperne la compatibilità. Il vincolo che decide se il track è praticabile è una scheda Wi-Fi che supporti la modalità monitor: le schede USB esterne adatte risultano affidabili, alcune interne moderne sono più lente e soggette a deadlock. Il codice dei due progetti non è ancora stato letto, perché la ricerca poggia su README e metadati.

Il track non è una via verso HOME né una sovrapposizione con il 3DS, come si era pensato a cartella vuota. Il 27 febbraio 2026 è l'arrivo dei giochi su Switch e ottobre 2026 il collegamento con HOME, due fatti distinti (verifica del 2026-11-23). Il progetto che automatizza i giochi su Switch ha programmi per Rosso Fuoco e Verde Foglia: la sovrapposizione con [[poke-automation-study]] riguarda quindi il titolo oltre che la piattaforma.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| la procedura del proof of concept, il comando e i rimedi | `.claude/context/sub-gba-switch-trading.md`, sezione «Procedura del proof of concept» |
| contesto, glossario, architettura, procedura in sei fasi | `archivio/handoff/gba-switch-pokemon-trading/HANDOFF_frlg-ldn-trade.md` |
| il formato dei dati Pokemon che viaggiano nello scambio | `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md`, sezioni 5 e 6 |
| perché quei dati sono cifrati e come si leggono | `docs/04-cifratura-gen3.md` e `docs/06-identita-pokemon.md` |
| il protocollo LDN, i due repository e gli strumenti | `SOURCES.md` alla radice, colonna LDN |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-gba-switch-trading.md` |

## Che cosa serve, per come lo dichiarano le due fonti portanti

Un sistema Linux con Python 3.12 o successivo, il privilegio `CAP_NET_ADMIN`, NetworkManager fermo, le chiavi della console, e soprattutto una scheda Wi-Fi capace di ricevere e trasmettere action frame in modalità monitor. Su quest'ultimo punto il proof of concept dichiara affidabili la ALFA AWUS036ACHM e la Realtek RTL8821CE, e poco affidabile la AMD RZ616: è la lista che decide se il track sia praticabile su questa macchina.

La specifica del protocollo non sta nel README della libreria ma nel wiki di NintendoClients, che `SOURCES.md` indicizza: action frame vendor-specific ogni 100 millisecondi con OUI 00:22:AA, canali 1, 6 e 11 in banda 2.4 GHz, advertisement documentato campo per campo, tre livelli di cifratura con chiavi derivate da quelle di console, e indirizzi assegnati nella forma 169.254.X.Y con l'host sempre a 169.254.X.1.

Due avvertenze prima di iniziare, entrambe motivate nell'handoff. Il fattore critico è la scheda Wi-Fi, che deve supportare la modalità monitor, e da quale scheda è disponibile dipende se il track sia praticabile. Le `prod.keys` della console sono materiale di chiave proprietario e non redistribuibile: non entrano nel version control, e il `.gitignore` le esclude insieme ai file di dati `.pk3`.

## Decisioni

ADR-012 definisce l'obiettivo del track come scambio LDN fra PC e Switch e ADR-015 sceglie Windows come piattaforma. ADR-137 archivia l'handoff dopo il travaso nella scheda. Il testo sta in [[decisioni]].

## Collegamenti

Concetti: [[tecniche-di-trasferimento]]. Oggetti: [[hardware]]. Track: [[poke-automation-study]], [[switch-modding]], [[generation-from-switch]], [[pokemon-gen12-gen3-bridge-original-hardware]] per l'altro lavoro di rete e protocolli.
