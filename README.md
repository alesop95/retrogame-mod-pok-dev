# Pokémon retro: formati, salvataggi e trasferimenti

Questo repository raccoglie ricerca tecnica, codice e procedure per leggere, verificare e trasformare dati Pokémon fra console e generazioni diverse. I sottoprogetti avanzano in parallelo: alcuni producono software, altri documentano operazioni su cartucce e console possedute. La collezione in Pokémon Home è l'obiettivo che li collega, mentre ogni sottoprogetto ha un risultato tecnico autonomo.

## La parte tecnica

| Tema | Cosa si trova qui |
|---|---|
| Formati delle generazioni 1, 2 e 3 | La [referenza byte per byte](pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md) distingue strutture di box e squadra, codifiche dei nomi, checksum, cifratura e protocollo del cavo Link. Le [tabelle dei caratteri](pokemon-gen12-gen3-bridge-original-hardware/data/) sono estratte dai disassemblati. |
| Libreria e verifiche | [pokebridge](pokemon-gen12-gen3-bridge-original-hardware/pokemon-gen12-gen3-bridge-original-hardware.md) legge e scrive strutture e salvataggi delle prime tre generazioni. Le [prove](pokemon-gen12-gen3-bridge-original-hardware/tests/) includono simmetria byte per byte e casi di formato; il modulo `parco_amici.py` descrive la trasformazione dei dati dalla terza alla quarta generazione; dal 2026-09-24 non produce più lotti, che passano da `tools/pkhex-parco-amici` (ADR-082). |
| Salvataggi su cartuccia | Il [caso Smeraldo](gba-save-extraction-smeraldo/gba-save-extraction-smeraldo.md) documenta checksum delle sezioni, ricomposizione degli slot, quantità dello zaino mascherate e verifica della scrittura tramite rilettura. I salvataggi e i dump personali restano fuori da Git. |
| Distribuzioni ed eventi | Il [track degli eventi](recreate-pokemon-distributions-events/recreate-pokemon-distributions-events.md) separa il dato meccanico della distribuzione dalla sua provenienza storica. Cataloghi e schede sono generati da strumenti riproducibili e confrontati con un verificatore indipendente. |
| Catena verso Home | Il [track della collezione](pokedex-home-completo/pokedex-home-completo.md) collega ottenibilità, forme, eventi, vincoli di trasferimento e lotti prodotti. Le tabelle CSV sono in [`data/`](pokedex-home-completo/data/) e i documenti generati dichiarano il programma che li produce. |

Per orientarsi si parte dal [cervello del progetto](cervello/INIZIO.md), una cartella di note collegate che porta dai track, dagli oggetti e dai concetti ai documenti che li descrivono; tre note si generano dai registri con `tools/cervello.py` (ADR-153). Il [percorso di studio](docs/index.md) spiega i meccanismi in ordine didattico. La tesi che li compone in un documento unico vive nella cartella locale `tesi/`, esclusa da Git. Il [catalogo dei documenti](MAPPA-DOCUMENTI.md) distingue materiale autorato, generato, normativo e di stato.

## Fonti e tracciabilità

Il [registro unico delle fonti](SOURCES.md) indica per ciascuna fonte che cosa documenta, il livello di affidabilità e i sottoprogetti che la usano; spiega anche quali materiali sono versionati. Il suo indice generato collega fonti e documenti e conserva una fotografia delle citazioni nella tesi locale. La [mappa relazionale](docs/mappa-fonti/index-fonti.md) rende navigabili abstract e collegamenti; il [registro delle prove](docs/23-prove-eseguite.md) dice quali verifiche sono state eseguite davvero. Per i formati, le note sui disassemblati di [Rosso](docs/mappa-fonti/pokered.md), [Cristallo](docs/mappa-fonti/pokecrystal.md) e [Smeraldo](docs/mappa-fonti/pokeemerald.md) sono punti di ingresso concreti.

Una fonte catalogata e una fonte letta sono stati diversi. Le note indicano la differenza e le affermazioni di formato vengono confrontate con codice o documentazione primaria prima di entrare nella referenza.

<!-- indice-pubblico:inizio -->
## Sottoprogetti

| Area | Punto di ingresso |
|---|---|
| `3ds-related/` | [modding del Nintendo 3DS e dump delle cartucce possedute](3ds-related/3ds-related.md) |
| `cart-battery-restoration/` | [conservazione del supporto e sostituzione della batteria](cart-battery-restoration/cart-battery-restoration.md) |
| `gba-save-extraction-smeraldo/` | [correzione dell'inventario corrotto di Pokemon Smeraldo](gba-save-extraction-smeraldo/gba-save-extraction-smeraldo.md) |
| `gba-switch-pokemon-trading/` | [trading wireless locale fra PC e Nintendo Switch](gba-switch-pokemon-trading/gba-switch-pokemon-trading.md) |
| `generation-from-switch/` | [generazione e scambio dai giochi su console moderna](generation-from-switch/generation-from-switch.md) |
| `poke-ace/` | [esecuzione di codice arbitrario come via di generazione](poke-ace/poke-ace.md) |
| `poke-automation-study/` | [studio dell'automazione dei giochi Pokemon](poke-automation-study/poke-automation-study.md) |
| `pokedex-home-completo/` | [Pokedex completo in Pokemon Home](pokedex-home-completo/pokedex-home-completo.md) |
| `pokemon-gen12-gen3-bridge-original-hardware/` | [ponte Pokemon da Gen 1 e 2 verso Gen 3 su hardware originale](pokemon-gen12-gen3-bridge-original-hardware/pokemon-gen12-gen3-bridge-original-hardware.md) |
| `recreate-pokemon-distributions-events/` | [ricreazione delle distribuzioni e degli eventi Pokemon](recreate-pokemon-distributions-events/recreate-pokemon-distributions-events.md) |
| `switch-modding/` | [una Switch modificata per la fase Switch](switch-modding/switch-modding.md) |
<!-- indice-pubblico:fine -->

## Riprodurre e mantenere

Dalla radice del repository, `python pokemon-gen12-gen3-bridge-original-hardware/tests/run_tests.py` esegue le prove della libreria senza dipendenze esterne. `python tools/check-thesis-coverage.py` controlla la copertura dei documenti nella tesi. `python tools/indice-fonti-unico.py --check` controlla l'indice delle fonti e `python tools/build-source-map.py --check` le note della mappa relazionale. `python tools/aggiorna-readme.py` aggiorna l'indice dei sottoprogetti qui sopra dai README presenti, e `python tools/aggiorna-readme.py --check` ne verifica l'allineamento e i collegamenti locali. Il testo tecnico introduttivo si aggiorna quando cambiano i risultati del progetto; l'indice viene rigenerato nello stesso giro.
