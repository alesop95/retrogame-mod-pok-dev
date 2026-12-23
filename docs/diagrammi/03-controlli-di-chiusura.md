# I controlli di chiusura

> Diagramma scritto il 2026-12-23 leggendo `tools/chiudi-sessione.ps1` (fasi e tabella `$controlli`) e `tools/controlli-progetto.txt`. Le famiglie sono un raggruppamento di questo documento, non dello script, che li esegue in fila. Lo SVG accanto si rigenera con la procedura di `README.md` di questa cartella.

`chiudi` attraversa più fasi: stato del ramo e dell'albero, controlli del template, controlli propri del progetto, le verifiche finali (lezioni del template e voci parcheggiate fuori dal registro, che avvisano soltanto; fonti a monte, conversioni dipendenti dalla cultura e messaggio di commit preparato, che fermano se lo strumento esce con errore), commit con conferma del proprietario, push, impronta di ripresa con `verifica-ripresa.py --registra` e wipe del magazzino dell'account. Con `-SoloControlli` si ferma dopo le verifiche finali, ed è la corsa che l'agente fa prima di proporre una chiusura: la proposta si fa solo se l'ultima riga dice «Controlli verdi». Un controllo che fallisce entra fra i falliti e ferma il commit, sia che venga dalla tabella del template sia che venga da `tools/controlli-progetto.txt`.

I controlli del template si cercano, fuori dal bundle del template, soltanto in `tools/` e in `scripts/`, e uno che non c'è si salta senza avviso. Misurato il 2026-12-23 su questo albero: girano `md-unwrap.py`, `lint-md-commands.py`, `Test-Anonymization.py` (due corse), `misura-istruzioni.py`, `lint-memoria.py`, `verifica-schede.py`, `lint-md-tables.py` (perché esiste `tools/tables-exclude.txt`), `lint-didattica.py`, `lint-prosa.py`, i tre di `fix-typography`, `codex-parita.py` (cercato anche in `.claude/templates/tools/`), `verifica-link-progetto.py` senza rete e `check-visibilita.py`. Non girano perché non stanno in `tools/` né in `scripts/`: `sync-readme.py`, `doc-ingest.py`, `lint-doc-references.py` e `check-eol.py`, che esistono solo sotto `.claude/templates/`. Il caso di `check-eol.py` conta, perché `rules/chat-non-e-memoria.md` lo indica come il presidio che a ogni chiusura cerca le sequenze di escape finite su disco; qui quel ruolo lo copre in parte `caratteri-di-controllo.py` della lista del progetto.

La lista del progetto conta 50 righe di comando, alcune per lo stesso strumento con argomenti diversi. Sono raggruppate in cinque famiglie: fonti, eventi e date, collezione e giri, memoria e fogli del proprietario, pubblicazione e igiene. Diversi controlli leggono dati sotto `_notes/`, che Git esclude, e in un clone si fermano: è voluto, come dice la testata del file.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#F8F3E6", "primaryColor": "#EFE6D0", "primaryTextColor": "#2B2622", "primaryBorderColor": "#B8433A", "lineColor": "#2B2622", "secondaryColor": "#F8F3E6", "tertiaryColor": "#F8F3E6", "fontFamily": "Segoe UI, sans-serif"}}}%%
flowchart TD
  ST["chiudi<br/>tools/chiudi-sessione.ps1"] --> F1["Stato<br/>ramo, albero, resume-prompt di oggi"]
  F1 --> T
  subgraph T["Controlli del template, cercati in tools/ e scripts/"]
    T1["Markdown<br/>md-unwrap, lint-md-commands, lint-md-tables"]
    T2["Tipografia<br/>fix-accents, fix-dashes, fix-missing-accents"]
    T3["Riservatezza<br/>Test-Anonymization due corse, check-visibilita"]
    T4["Memoria e schede<br/>lint-memoria, verifica-schede, misura-istruzioni,<br/>lint-didattica, lint-prosa"]
    T5["Parità e link<br/>codex-parita --check, verifica-link-progetto senza rete"]
    T6["Assenti qui, saltati<br/>sync-readme, doc-ingest, lint-doc-references, check-eol"]
  end
  T --> P
  subgraph P["Controlli del progetto, tools/controlli-progetto.txt"]
    P1["Fonti<br/>build-source-map, build-bibliography, indice-fonti-unico,<br/>rigenera_sicuro, censimento-fonti-codice, schede-fonti-codice,<br/>censimento-fonti-reddit, stato-residuo-corpus"]
    P2["Eventi e date<br/>controlla-date-incontro, finestre-eventi, piano-ridata,<br/>racconti-eventi, catalogo-eventi-gen3, controlla-eventi-nuovi,<br/>censimento-eventi-tabelle, lingue-carte, confronta-eventi-switch"]
    P3["Collezione e giri<br/>controllo-prima-di-bank --check-obblighi, elenco-da-liberare,<br/>censimento-parcheggio, elenco-parcheggio, doppioni-nei-giri, giri-pronti,<br/>confronta-foglio-livingdex, confronta-livingdex-pokepc, censimento-id-notevoli,<br/>censimento-condizionati, mosse-mn, mosse-perdute, enumera-differenze-sesso"]
    P4["Memoria e fogli del proprietario<br/>brain genera e --check, gia-fatti, indice-aggiornato,<br/>foglio-coppie-gts, lista-priorita --check e --desktop"]
    P5["Pubblicazione e igiene<br/>guardia-pubblicazione, caratteri-di-controllo, proponi-covers-paths"]
  end
  P --> AV["Avvisi che non fermano<br/>lezioni del template, voci parcheggiate"]
  AV --> AF["Fermano se escono con errore<br/>fonti-a-monte censisci --check, lint-cultura,<br/>messaggio in _notes/COMMIT-MSG.txt"]
  AF --> V{"Controlli verdi?"}
  V -->|"no"| KO["Si ferma: niente commit"]
  V -->|"sì, con -SoloControlli"| FINE["Fine: l'agente può proporre chiudi"]
  V -->|"sì"| C["Commit<br/>anteprima, conferma del proprietario,<br/>verifica-milestone e identità"]
  C --> PU["Push"]
  PU --> IM["Impronta di ripresa<br/>verifica-ripresa.py --registra"]
  IM --> W["Wipe del magazzino dell'account"]
  classDef assente fill:#F8F3E6,stroke:#3F6A94,stroke-dasharray:4 3,color:#2B2622
  class T6 assente
```

![I controlli di chiusura](03-controlli-di-chiusura.svg)
