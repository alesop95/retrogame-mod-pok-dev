# La catena verso HOME

> Diagramma scritto il 2026-12-23 leggendo `pokedex-home-completo/CATENA-DI-TRASFERIMENTO.md` (sezione del 2026-09-30, ADR-092), la tabella dei giri di `pokedex-home-completo/ROADMAP.md` e le sezioni dei giri di `pokedex-home-completo/RUNBOOK-PASSO-2.md`. È una vista: i numeri di HOME stanno nel gruppo A di `.claude/memory/pending.md`, che resta la fonte. Lo SVG accanto si rigenera con la procedura di `README.md` di questa cartella.

Il progetto porta gli esemplari in HOME per una via più corta della catena di console descritta all'inizio di `CATENA-DI-TRASFERIMENTO.md`. Dal 2026-09-30 (ADR-092) la libreria PKHeX.Core converte ogni esemplare nel formato del gioco 3DS che lo ospita, e lo strumento `pkhex-scrivi-salvataggio` lo scrive nei box di una copia di Rubino Omega, nata per la terza, quarta e quinta generazione, oppure di Luna e Ultraluna, nate per la prima, seconda e settima e usate dal giro 17 per ogni generazione (tabella dei giri di `ROADMAP.md`). La copia va sulla SD del 3DS e si ripristina con Checkpoint, poi passa da Bank a HOME. Il Parco Amici, il Poké Transfer e Poké Transporter restano nel diagramma, tratteggiati, come la catena di console che la scrittura diretta ha superato: le sezioni che li descrivono restano valide per le mutazioni che applicano, e il progetto ne imita una, la data di Poké Transfer fra il 2011 e il 2013 (ADR-128).

Le sorgenti sono di due specie. Le cartucce vere del proprietario si leggono in sola lettura, in due copie identiche su E: e J:, con il lettore GBxCart RW e FlashGBX 5.1 per le GBA e con Checkpoint sul 3DS per Diamante (ADR-129). Gli esemplari degli eventi, degli incontri e degli scambi si generano invece dalle fonti con la libreria e si giudicano prima di entrare in una copia. Fuori dalla catena del 3DS stanno Pokémon GO, che manda direttamente in HOME, e i giochi per Switch: un Pokémon portato in Leggende Z-A non va più in altri giochi, mentre Violetto è il parcheggio previsto per i giri 23 e 24.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#F8F3E6", "primaryColor": "#EFE6D0", "primaryTextColor": "#2B2622", "primaryBorderColor": "#B8433A", "lineColor": "#2B2622", "secondaryColor": "#F8F3E6", "tertiaryColor": "#F8F3E6", "fontFamily": "Segoe UI, sans-serif"}}}%%
flowchart LR
  subgraph S["Sorgenti"]
    GBA["Cartucce GBA<br/>Smeraldo, Rubino, Zaffiro, Verde Foglia"]
    DS["Cartuccia DS<br/>Diamante"]
    FON["Fonti e cataloghi<br/>eventi, incontri, scambi, curiosità"]
  end
  GBA -->|"GBxCart RW e FlashGBX 5.1<br/>due letture identiche, E: e J:"| EST
  DS -->|"Checkpoint sul 3DS<br/>ADR-129"| EST
  EST["Salvataggi estratti<br/>sotto _notes, fuori da git"]
  EST --> LIB
  FON --> LIB
  LIB["Libreria PKHeX.Core 26.12.02<br/>pkhex-produci-elenco, pkhex-rigenera, pkhex-genera"]
  LIB --> GIU["pkhex-giudica<br/>entrano solo i conformi"]
  GIU --> SCR["pkhex-scrivi-salvataggio<br/>conversione per il gioco 3DS, ADR-092<br/>data di Poké Transfer, ADR-128"]
  SCR --> ORAS["Copie di Rubino Omega<br/>930 posti<br/>giri 1-6 e 13-16"]
  SCR --> UL["Copie di Luna e Ultraluna<br/>giri 7-12 e 17-24<br/>Luna giapponese: giri 11 e 24"]
  ORAS --> SD
  UL --> SD
  SD["SD del 3DS<br/>Checkpoint: Backup, Restore, rilettura SHA-256"] --> BANK
  BANK["Pokémon Bank<br/>ultima sera utile 2027-02-25<br/>chiude alle 04:00 italiane del 26"] --> HOME
  HOME["Pokémon HOME<br/>tetto di 9000 posti"]
  GO["Pokémon GO"] --> HOME
  HOME -->|"solo andata"| ZA["Leggende Z-A"]
  HOME <-->|"parcheggio dei giri 23 e 24"| VIO["Violetto sulla Switch 2"]
  HOME --> DOC["stampa-collezione.py<br/>controllo-prima-di-bank.py"]
  subgraph VEC["Catena di console, superata dal 2026-09-30"]
    PA["Parco Amici<br/>terza verso quarta"] -.-> PT["Poké Transfer<br/>quarta verso quinta"] -.-> TR["Poké Transporter<br/>quinta e Console Virtuale"]
  end
  TR -.-> BANK
  classDef vecchia fill:#F8F3E6,stroke:#3F6A94,stroke-dasharray:4 3,color:#2B2622
  class PA,PT,TR vecchia
```

![La catena verso HOME](01-catena-verso-home.svg)
