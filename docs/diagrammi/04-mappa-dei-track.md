# La mappa degli undici track

> Diagramma scritto il 2026-12-23 leggendo le sezioni «L'obiettivo che sta sopra i track», «Cosa sblocca cosa», «Il track che questa scheda non nominava» e gli aggiornamenti del 2026-12-07 e del 2026-12-18 di `.claude/context/roadmap.md`, e la tabella dei track di `.claude/context/current-work.md`. Lo stato di ogni track è la prima frase della sua scheda `sub-*.md`, che prevale. Lo SVG accanto si rigenera con la procedura di `README.md` di questa cartella.

Gli undici track sono paralleli e non fasi di una sequenza. Il completamento del Pokédex in HOME è il fuoco e il punto in cui le dipendenze convergono: non sblocca nessun altro track, ma consuma l'esito di quattro, cioè i lotti delle distribuzioni, il codice del ponte, gli anelli del 3DS e il lettore di cartucce del track di Smeraldo. Dal 2026-11-17 vi si somma anche la fase Switch (ADR-133), da cui dipendono le taglie che un Pokémon passato da Bank non ha.

La roadmap distingue quattro vie verso HOME per provenienza del dato: il 3DS, che dà esemplari autentici delle cartucce, le distribuzioni ricreate, l'esecuzione di codice e la generazione dai giochi su console moderna. Le ultime due aspettano la stessa decisione del proprietario sull'esposizione dell'account, e l'esecuzione di codice converge con le distribuzioni perché produce lo stesso esemplare per la via opposta. La pila tampone non è una via: protegge il supporto, e la roadmap le dà l'unica regola di priorità, svuotata in parte dalla diagnosi del 2026-09-01 su Rosso e Argento; dopo Bank il lotto Game Boy va proprio in quelle cartucce, dopo il cambio della pila (registro, voce 24). Il ponte, lo scambio con la console moderna e Smeraldo servono l'obiettivo indirettamente, con conoscenza dei formati, un canale e strumenti condivisi.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#F8F3E6", "primaryColor": "#EFE6D0", "primaryTextColor": "#2B2622", "primaryBorderColor": "#B8433A", "lineColor": "#2B2622", "secondaryColor": "#F8F3E6", "tertiaryColor": "#F8F3E6", "fontFamily": "Segoe UI, sans-serif"}}}%%
flowchart LR
  HOME(["pokedex-home-completo<br/>fuoco corrente, scadenza Bank 2027-02-26"])
  DIS["recreate-pokemon-distributions-events<br/>produzione per HOME chiusa, legge le fonti vive"]
  BRI["pokemon-gen12-gen3-bridge-original-hardware<br/>pokebridge, 206 prove, ADR-008 aperta"]
  TDS["3ds-related<br/>concluso salvo conferme, Diamante con Checkpoint"]
  SME["gba-save-extraction-smeraldo<br/>scritture con J: da fare"]
  SWM["switch-modding<br/>studio 02 chiuso, Switch da comprare"]
  BAT["cart-battery-restoration<br/>diagnosi conclusa, pila CR2025 da leggere"]
  ACE["poke-ace<br/>tre studi, decisione del proprietario"]
  GFS["generation-from-switch<br/>studio da riscrivere"]
  AUT["poke-automation-study<br/>scopo da decidere"]
  LDN["gba-switch-pokemon-trading<br/>ricerca conclusa, codice non iniziato"]
  DEC{{"Decisione del proprietario<br/>sull'esposizione dell'account"}}

  DIS -->|"lotti prodotti"| HOME
  BRI -->|"codice dei formati e del salvataggio"| HOME
  TDS -->|"anelli intermedi e Checkpoint"| HOME
  SME -->|"lettore GBxCart RW e collezione di terza generazione"| HOME
  SWM -->|"lotti della fase Switch, taglie, dopo Bank"| HOME
  SME -->|"lettore per le vie di iniezione"| DIS
  TDS -->|"cartucce DS"| DIS
  BRI -->|"pokebridge, strutture di terza generazione"| DIS
  BAT -.->|"precede: supporto che si perde da sé<br/>dopo Bank ospita il lotto Game Boy"| HOME
  DEC --> ACE
  DEC --> GFS
  ACE -.->|"via possibile"| HOME
  GFS -.->|"via possibile"| HOME
  ACE <-.->|"stesso esemplare per vie opposte"| DIS
  AUT <-.->|"microcontrollore dell'opzione D"| BRI
  AUT <-.->|"Rosso Fuoco e Verde Foglia su Switch"| LDN
  LDN -.->|"canale, nessun esemplare oggi"| HOME
  classDef fuoco fill:#B8433A,stroke:#2B2622,color:#F8F3E6
  classDef studio fill:#F8F3E6,stroke:#3F6A94,color:#2B2622
  class HOME fuoco
  class ACE,GFS,AUT,LDN studio
```

![La mappa degli undici track](04-mappa-dei-track.svg)

Le frecce piene sono contributi che il fuoco usa già; quelle tratteggiate sono vie o legami che la roadmap descrive senza che oggi portino esemplari in HOME. I nodi a bordo blu sono i track ancora in studio.
