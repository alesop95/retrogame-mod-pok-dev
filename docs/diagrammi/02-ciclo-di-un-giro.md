# Il ciclo di un giro

> Diagramma scritto il 2026-12-23 sulla sezione «Giro 20, pronto il 2026-12-07» di `pokedex-home-completo/RUNBOOK-PASSO-2.md`, che è la forma più recente dei passi di un giro, e sulle sezioni dei giri 21-24 dello stesso file. I numeri dei passi sono quelli del runbook. Lo SVG accanto si rigenera con la procedura di `README.md` di questa cartella.

Un giro ha due tempi. Il primo è lavoro di sviluppo dell'agente, senza console: l'elenco delle voci, la produzione con `pkhex-produci-elenco`, il giudizio con `pkhex-giudica`, la rimozione dei doppioni con `pkhex-togli-posti`, la scrittura della copia con `pkhex-scrivi-salvataggio` e la simulazione di HOME dopo il giro con `controllo-prima-di-bank.py` (variabili `HOME_SIMULA_GIRO` e `HOME_SIMULA_LIBERATI`). `giri-pronti.py` e `doppioni-nei-giri.py` ripetono a ogni `chiudi` il controllo che la copia scritta nel runbook sia quella giudicata e senza gemelli in HOME. Prima del giro il proprietario libera i posti che servono, perché HOME ha un tetto di 9000.

Il secondo tempo è il giorno del giro, a turni fra proprietario e agente. La partita vera si salva con Checkpoint prima di tutto (`GIORNO-primaN`), la copia si ripristina, si controllano tre box senza salvare, e si rifà un backup (`GIORNO-rilettN`) che l'agente confronta byte per byte con la copia: è la rilettura che `rules/hardware-and-perimeter.md` chiede dopo ogni scrittura, e le riserve stanno in doppia copia su due percorsi. Il nodo di uscita «non si procede» discende da quella regola e non da un passo del runbook. Il passo 15 con le scansioni dei codici QR e il passo 19 nel GTS sono propri del giro 20; il resto si ripete uguale nei giri successivi, che cambiano la copia e il totale atteso.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#F8F3E6", "primaryColor": "#EFE6D0", "primaryTextColor": "#2B2622", "primaryBorderColor": "#B8433A", "lineColor": "#2B2622", "secondaryColor": "#F8F3E6", "tertiaryColor": "#F8F3E6", "fontFamily": "Segoe UI, sans-serif"}}}%%
flowchart TD
  subgraph SV["Sviluppo, agente, senza console"]
    E1["Elenco delle voci<br/>per esempio data/giro20-elenco.json"] --> E2["pkhex-produci-elenco<br/>lotto sotto _notes/lotti"]
    E2 --> E3["pkhex-giudica<br/>solo conformi"]
    E3 --> E4["pkhex-togli-posti<br/>via i gemelli già in HOME"]
    E4 --> E5["pkhex-scrivi-salvataggio<br/>copia per-home, riletta e rigiudicata"]
    E5 --> E6["controllo-prima-di-bank.py<br/>simulazione di HOME dopo il giro"]
    E6 --> E7["Sezione del runbook<br/>copia, SHA-256, box"]
  end
  E7 --> L["Proprietario: liberare i posti in HOME<br/>fogli sul Desktop"]
  L --> P1["1-2 Proprietario: 3DS spento, SD nel PC"]
  P1 --> A3["3-4 Agente: riserve doppie di Checkpoint/saves con SHA-256<br/>cartella GIORNO-giroN con la copia main, riletta"]
  A3 --> P5["5-7 Proprietario: SD nel 3DS<br/>Checkpoint, Backup GIORNO-primaN"]
  P5 --> P8["8 Restore di GIORNO-giroN"]
  P8 --> P9["9-10 Tre box controllati, uscita senza salvare"]
  P9 --> P11["11-12 Backup GIORNO-rilettN, SD nel PC"]
  P11 --> A13{"13 Agente: SHA-256 della rilettura<br/>uguale alla copia?"}
  A13 -->|"no"| STOP["Non si procede<br/>la partita vera è in GIORNO-primaN"]
  A13 -->|"sì"| A14["14 Agente: giudizio della rilettura<br/>riserve primaN e rilettN in doppia copia"]
  A14 --> P15["15 Solo giro 20: cinque codici QR<br/>nello scanner del gioco"]
  P15 --> P16["16 Proprietario: Bank e HOME<br/>box per box, nell'ordine"]
  P16 --> P17["17 Proprietario: foto del totale di HOME<br/>quello di prima più il giro"]
  P17 --> A18["18 Agente: giro in HOME in stampa-collezione.py<br/>giudizio nuovo, documenti rigenerati<br/>registro e work log"]
  A18 --> P19["19 Solo giro 20: Cranidos o Shieldon nel GTS"]
  classDef prop fill:#F8F3E6,stroke:#3F6A94,color:#2B2622
  classDef agente fill:#EFE6D0,stroke:#B8433A,color:#2B2622
  class L,P1,P5,P8,P9,P11,P15,P16,P17,P19 prop
  class A3,A13,A14,A18,E1,E2,E3,E4,E5,E6,E7 agente
```

![Il ciclo di un giro](02-ciclo-di-un-giro.svg)

Nel disegno il bordo blu indica i passi del proprietario e quello rosso i passi dell'agente.
