# Mappa dei documenti

Una pagina sola, riscritta da zero il 2026-11-20 su richiesta del proprietario; la versione precedente è conservata identica in `archivio/MAPPA-DOCUMENTI-fino-al-2026-11-20.md`. Per ogni cartella dice a che cosa serve e quali file si aprono. I file segnati come generati non si leggono in sequenza e non si scrivono a mano: li produce lo strumento indicato, e si rigenerano.

Il progetto ha un solo `README.md`, alla radice: è la pagina pubblica che GitHub mostra, racconta il progetto e porta a tutto il resto. La pagina di ogni sottoprogetto è la nota di cartella, cioè il file che porta il nome della cartella, come `poke-ace/poke-ace.md`: in Obsidian ogni track ha così un nome proprio, e nessun nodo si chiama README (ADR-153).

## Da dove si comincia

| Domanda | File |
|---|---|
| A che punto è il progetto | `.claude/memory/index.md` |
| Che cosa resta da fare, e chi lo fa | `.claude/memory/pending.md` |
| Che cosa è successo, giorno per giorno | `.claude/memory/progress.md` |
| Perché si è deciso così | `.claude/memory/decisions.md` (ADR-001 e seguenti) |
| Stato di un sottoprogetto | `.claude/context/sub-<nome>.md` |
| Da dove viene un'informazione | `SOURCES.md` |
| Come si lavora qui | `CLAUDE.md` e `.claude/rules/` |
| Il cervello dell'agente, per orientarsi nel vault (locale, non in git) | `_vaultretrogame-mod-pok-dev/brain/INIZIO.md` |

## Memoria e regole, in `.claude/`

| Cartella | A che serve |
|---|---|
| `memory/` | i quattro registri qui sopra, più `lezioni-template.md`; `memory/archivio/` tiene identici i registri prima della riduzione del 2026-11-20 |
| `context/` | una scheda breve per sottoprogetto (`sub-*.md`), le schede trasversali (`STACK.md`, `roadmap.md`, `current-work.md`, `dev-testing.md`, `design-and-security.md`) e il livello didattico (`studio-didattico-master.md` con le schede `refactor-NN`) |
| `rules/`, `skills/`, `norme/` | le regole sempre attive, le procedure e la loro motivazione, ereditate dal template |
| `templates/` | i modelli del template; non si modificano qui, li porta l'allineamento |

## Sottoprogetti

| Cartella | A che serve | Si apre | Generati |
|---|---|---|---|
| `pokedex-home-completo/` | il fuoco: tutte le specie e gli esemplari in HOME prima della chiusura di Bank | `pokedex-home-completo.md`, `ROADMAP.md`, `COPIE-PER-HOME.md`, `RUNBOOK-PASSO-1.md`, `RUNBOOK-PASSO-2.md`, `RUNBOOK-ESTRAZIONI.md`, `CATENA-DI-TRASFERIMENTO.md`, gli `STUDIO-NN`; scritti a mano anche `DA-PORTARE-PRIMA-DI-BANK.md`, `PARCHEGGIO-SWITCH.md` (ADR-164), `STRATEGIA-SWITCH.md`, `CONNETTIVITA-HOME.md`, `CONTROLLO-FOGLIO-PRE-SWITCH.md`, `DONI-HOME.md`, `ESEMPLARI-DA-GO.md` (ADR-125), `LETTURA-DEL-CORPUS.md`, che cresce a lotti, e `design-system/design-system.md`; si apre anche `CONTROLLO-PRIMA-DI-BANK.md`, che però è generato | `pedigree/` (`tools/stampa-collezione.py`), i `CENSIMENTO-*`, `LISTA-COMPLETA.md`, `DATE-INCONTRO.md`, `FIOCCHI*`, `SFERE-*`, `SFIDE-BANK.md`, `ELENCO-*`; `CONTROLLO-PRIMA-DI-BANK.md` (`tools/controllo-prima-di-bank.py --scrivi`), `COPERTURA-LOTTI.md` (`tools/copertura-lotti.py --scrivi`), `ALFA-ZA.md` (`tools/alfa-za-documento.py`), `CODA-PRIMO-TEMPO.md` (`tools/checklist-pokedex.py --coda`), `COMPLEMENTO-RUBINO.md` (`tools/complemento-rubino-md.py`), `EVENTI-SENZA-CARTA.md` (`tools/leggi-serebii-eventi.py --senza-carta`), `INDICE-FOGLI-ESTERNI.md` (`tools/leggi-foglio-google.py`), `DIFFERENZE-DI-SESSO.md` (`tools/enumera-differenze-sesso.py`), `ID-NOTEVOLI.md` (`tools/censimento-id-notevoli.py`); dallo strumento omonimo in `tools/`: i tre `CONFRONTO-*` (`confronta-eventi-switch.py`, `confronta-foglio-livingdex.py`, `confronta-livingdex-pokepc.py`), `LINGUE-CARTE.md`, `MARCHI.md`, `MOSSE-MN.md`, `MOSSE-PERDUTE.md`, `OTTENIBILITA-TITOLI.md`, `VERIFICA-TERZA-GENERAZIONE.md`; solo su disco e non in git dal 2026-11-20: `CHECKLIST-COMPLETA.md`, `SCHEDE-EVENTI-GB.md`, `SCHEDE-ESCLUSIVI.md`, `CENSIMENTO-EVENTI-FUORI-DONI.md`, `STUDIO-SWITCH.md`, `SPOGLIO-CORPUS.md` |
| `gba-save-extraction-smeraldo/` | le cartucce GBA di Smeraldo e Rubino: correzioni, scritture, collezione di terza generazione | `gba-save-extraction-smeraldo.md`, `RUNBOOK-RUBINO-SID-POKEDEX.md`, `RUNBOOK-PRIMA-SESSIONE.md`, gli `STUDIO-NN` | `MAPPA-BOX-SMERALDO.md`, `MAPPA-BOX-RUBINO.md`, `PIANO-BOX.md`, `GUIDA-PARCO-LOTTA.md` (`gba-save-extraction-smeraldo/tools/emerald_mappa_box.py` e altri), `CENSIMENTO-BOX.md` (`gba-save-extraction-smeraldo/tools/emerald_box_censimento.py`), `GLOSSARIO-MOSSE.md` (`gba-save-extraction-smeraldo/tools/parco_lotta_glossario_mosse.py`) |
| `recreate-pokemon-distributions-events/` | gli eventi di distribuzione e come si ricreano | `recreate-pokemon-distributions-events.md`, gli `STUDIO-NN` | `CATALOGO-EVENTI.md`, `EVENTI-GEN3.md`, `CONTEGGIO-DONI-MODERNI.md` (`tools/conteggio-doni-moderni.py`); solo su disco: `SCHEDE-ESEMPLARI.md`, `SCHEDE-ESEMPLARI-GEN4.md` |
| `pokemon-gen12-gen3-bridge-original-hardware/` | il ponte fra le generazioni su hardware originale, con il pacchetto `pokebridge` | `DATA-FORMATS_Gen1-Gen2-Gen3.md` | |
| `3ds-related/` | il 3DS modificato e i dump delle cartucce | `3ds-related.md`; i vecchi handoff stanno in `archivio/handoff/` | |
| `switch-modding/` | la Switch modificata per la fase Switch | `switch-modding.md`, con i due studi dentro, e `RUNBOOK-GIORNO-SWITCH.md`, scritto a mano: i passi del giorno in cui arriva la console | |
| `poke-ace/` | esecuzione di codice e legittimità di ciò che produce | `poke-ace.md`, con i tre studi dentro | |
| `cart-battery-restoration/` | la pila tampone delle cartucce | `cart-battery-restoration.md`, con lo studio dentro | |
| `gba-switch-pokemon-trading/` | lo scambio fra GBA e Switch, ricerca conclusa | la scheda `.claude/context/sub-gba-switch-trading.md`; l'handoff è in `archivio/handoff/` | |
| `generation-from-switch/`, `poke-automation-study/` | due track in studio | `generation-from-switch.md` e `poke-automation-study.md`, ciascuno con lo studio dentro | |

## Trasversali

| Percorso | A che serve |
|---|---|
| `tools/` | gli strumenti: generatori, controlli, strumenti PKHeX in C#; ogni file dice in testa perché esiste e come si usa; `docs/22-strumenti.md` descrive quelli che hanno un ragionamento da spiegare e, nella sezione «La catena verso HOME, vista dagli strumenti», quale strumento serve a quale anello del fuoco |
| `docs/` | il percorso di studio tecnico, da `docs/index.md`; `docs/diagrammi/` ha dal 2026-12-23 sette diagrammi (catena verso HOME, ciclo di un giro, controlli di chiusura, mappa dei track, calendario, giorno della Switch, flusso della memoria), sorgenti Mermaid in `.md` e SVG resi con `render-diagrams.mjs` del template, elencati nel loro `README.md`; `docs/mappa-fonti/` è generata da `tools/build-source-map.py`, una nota per fonte; dal 2026-11-30 il vault la esclude dal grafo, e le fonti si leggono in `SOURCES.md` |
| `SOURCES.md` | il registro delle fonti, con il sottoprogetto che ciascuna serve |
| `archivio/` | documenti tolti dall'uso e conservati identici: la mappa precedente, della wiki `knowledge/` mai popolata la sola nota di lettura del 2026-10-01 in `knowledge/sources/notes/`, mai ingerita (schema e log, identici ai modelli del template, tolti il 2026-12-23), dal 2026-11-23 i cinque handoff in `handoff/` (ADR-137) e, dal 2026-11-30, le sezioni superate di `ROADMAP.md` e `COPIE-PER-HOME.md` in `pokedex-home-completo/` |
| `_vaultretrogame-mod-pok-dev/` | il vault di Obsidian, fatto di soli collegamenti, che porta il nome del progetto perché in Obsidian i vault dei progetti si distinguano (richiesta del proprietario del 2026-11-30); si ricrea con `python tools/vault-progetto.py crea --cartella _vaultretrogame-mod-pok-dev`, si allarga con `python tools/brain.py vault` e non è in git |

## Fuori da git

`_vaultretrogame-mod-pok-dev/brain/` è il cervello dell'agente, dentro il vault Obsidian che fa da second brain (dal 2026-12-23, ADR-169: prima era `brain/` alla radice, collegata nel vault, e le due cartelle erano ridondanti): le note collegate con cui ragiona sul progetto, con l'ingresso `brain/INIZIO.md`, quattro note di oggetti, sei di concetti e quattro note generate da `tools/brain.py` (`giri-verso-home.md`, `decisioni.md`, `strumenti.md`, `fonti.md`). È locale e non si versiona (ADR-154): è il modo in cui questo agente su questa macchina tiene in mano il progetto, mentre ciò che serve a riprodurre il progetto e a capirlo sta nei file versionati, a cominciare dalle pagine dei sottoprogetti. `_notes/` tiene salvataggi, lotti, cloni dei disassemblati, fonti scaricate, consegne del proprietario e il file di ripresa; il suo registro dei salvataggi è `_notes/salvataggi/cartucce/LEGGIMI.md`. `tesi/` è il documento composto locale. Nessuno dei due entra nel repository.
