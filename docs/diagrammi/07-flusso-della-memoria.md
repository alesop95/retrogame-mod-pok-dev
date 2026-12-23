# Il flusso della memoria del progetto

> Diagramma scritto il 2026-12-23 leggendo `CLAUDE.md` (procedura di ripresa e indice dei satelliti), `.claude/rules/chat-non-e-memoria.md`, le testate di `tools/lista-priorita.py` e `tools/brain.py`, `MAPPA-DOCUMENTI.md` e `tools/controlli-progetto.txt`. Lo SVG accanto si rigenera con la procedura di `README.md` di questa cartella.

La regola è che nessun contenuto sostanziale resti nella sola conversazione: ogni giro di lavoro scrive nello stesso giro il work log, le decisioni come ADR, il registro delle pendenze, lo snapshot dell'indice, le schede toccate, il registro delle fonti e, quando passa le due domande del template, una lezione. Il file di ripresa `_notes/resume-prompt.md` si riscrive a ogni giro sostanziale, non è versionato e rimanda ai registri per ciò che è durevole. Il controllo umano sta sul diff e sul commit, che fa il proprietario con `chiudi`.

Due prodotti si generano dai registri invece di scriversi a mano, e per questo non restano indietro. Il registro delle pendenze, sola fonte di ciò che il proprietario legge, diventa con `lista-priorita.py --desktop` la pagina `Azioni manuali - sempre aggiornato.html` e il PDF `Da fare.pdf` sul Desktop, con in fondo i fogli di lavoro delle voci aperte, che i loro generatori riscrivono dai dati. E `brain.py` scrive le note meccaniche del cervello locale `brain/` dalla tabella dei giri, dai titoli degli ADR, dalle testate degli strumenti e dai registri delle fonti; le altre note di `brain/`, a cominciare da `INIZIO.md`, sono scritte a mano. Entrambi girano a ogni `chiudi`, insieme ai controlli che tengono allineati indice, registro e schede. Alla ripresa si legge nell'ordine di `CLAUDE.md`: indice, registro, scheda del track pertinente.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#F8F3E6", "primaryColor": "#EFE6D0", "primaryTextColor": "#2B2622", "primaryBorderColor": "#B8433A", "lineColor": "#2B2622", "secondaryColor": "#F8F3E6", "tertiaryColor": "#F8F3E6", "fontFamily": "Segoe UI, sans-serif"}}}%%
flowchart LR
  G(["Giro di lavoro sostanziale"])
  subgraph V["Memoria versionata, .claude/"]
    IDX["memory/index.md<br/>snapshot e fuoco corrente"]
    PEN["memory/pending.md<br/>registro, ordine di priorità A-I"]
    PRO["memory/progress.md<br/>work log, append-only"]
    DEC["memory/decisions.md<br/>ADR, append-only"]
    LEZ["memory/lezioni-template.md<br/>lezioni-template.py"]
    SCH["context/*.md<br/>schede con last-verified-commit"]
  end
  SRC["SOURCES.md<br/>registro delle fonti"]
  RES["_notes/resume-prompt.md<br/>volatile, non versionato"]
  G --> IDX & PEN & PRO & DEC & SCH & SRC & RES
  G -.->|"se la lezione vale oltre il progetto"| LEZ
  G --> REC["Recap di fine giro in chat<br/>vista del registro, non fonte"]
  PEN --> LP["lista-priorita.py --desktop"]
  FG["Generatori dei fogli<br/>elenco-da-liberare, elenco-parcheggio, foglio-coppie-gts"] --> LP
  LP --> DESK["Desktop del proprietario<br/>Azioni manuali - sempre aggiornato.html<br/>Da fare.pdf"]
  ROAD["pokedex-home-completo/ROADMAP.md<br/>tabella dei giri"] --> BR
  DEC --> BR
  TOOLS["testate di tools/*.py"] --> BR
  SRC --> BR
  BR["brain.py genera"] --> BRAIN["brain/, locale<br/>giri-verso-home, decisioni, strumenti, fonti<br/>più INIZIO.md e note scritte a mano"]
  subgraph CH["chiudi"]
    K1["lint-memoria, verifica-schede,<br/>indice-aggiornato, gia-fatti, lista-priorita --check"]
    K2["Commit del proprietario<br/>impronta verifica-ripresa.py --registra"]
  end
  V --> K1
  LP -.->|"rigenerati a ogni chiudi"| CH
  BR -.->|"rigenerati a ogni chiudi"| CH
  K1 --> K2
  K2 --> RIP(["Ripresa: index.md, poi pending.md,<br/>poi la scheda del track"])
  RES --> RIP
  SCH -.->|"sync-context se ci sono commit<br/>dall'ultima verifica"| RIP
  classDef locale fill:#F8F3E6,stroke:#3F6A94,stroke-dasharray:4 3,color:#2B2622
  class RES,BRAIN,DESK locale
```

![Il flusso della memoria del progetto](07-flusso-della-memoria.svg)

I nodi tratteggiati in blu sono fuori da git: il file di ripresa, il cervello `brain/` (ADR-154) e i due file del Desktop.
