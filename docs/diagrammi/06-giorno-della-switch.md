# Il giorno della console Switch

> Diagramma scritto il 2026-12-23 sulla sezione «La versione 4.0.0 nella copia del sistema: la soluzione, 2026-12-22» dello studio 02 di `switch-modding/switch-modding.md`, sulle sezioni dello stesso studio che descrivono la console come banco di lavoro e lo scambio in locale, e sulle voci 21, 21c, 21d e 24d di `.claude/memory/pending.md`. È per la fase Switch, dopo Bank. Lo SVG accanto si rigenera con la procedura di `README.md` di questa cartella.

Il principio dello studio 02 è che il salvataggio non si sposta: si spostano i Pokémon. Violetto resta sulla Switch 2, in rete, e riceve gli esemplari con lo Scambio link in locale da un secondo salvataggio, di Scarlatto, che vive nella copia del sistema della console modificata e non va mai in rete. Prima dell'acquisto il proprietario manda il numero di serie, decide quale account Nintendo avrà la console e procura i materiali della voce 21d.

Il giorno in cui la console arriva i passi sono cinque, e l'ordine è la soluzione al problema della versione: lo scambio in locale vuole la 4.0.0 su entrambe le console, la copia del sistema non può scaricarla e l'allineamento in locale dalla Switch 2 non vale per un aggiornamento per Switch 2. Per questo la 4.0.0 entra nella memoria interna originale prima che la copia del sistema esista, e la copia, creata con Hekate dallo stato della memoria interna, la eredita: è un'inferenza con buona confidenza dello studio, e i due controlli che la verificano sono la versione letta nella copia appena creata e il primo scambio. Il ciclo d'iniezione che segue è lo stesso del 3DS, con riserve doppie prima di scrivere e rilettura dei byte dopo.

```mermaid
%%{init: {"theme": "base", "themeVariables": {"background": "#F8F3E6", "primaryColor": "#EFE6D0", "primaryTextColor": "#2B2622", "primaryBorderColor": "#B8433A", "lineColor": "#2B2622", "secondaryColor": "#F8F3E6", "tertiaryColor": "#F8F3E6", "fontFamily": "Segoe UI, sans-serif"}}}%%
flowchart TD
  subgraph PRIMA["Prima dell'acquisto"]
    Q1["Numero di serie mandato all'agente prima di pagare<br/>voce 21"]
    Q2["Decisione: account Nintendo diverso, lo stesso o nessuno<br/>voce 21c"]
    Q3["Jig per il Joy-Con destro, cavo USB-C dati,<br/>microSD da 128 GB in FAT32, cartuccia di Scarlatto<br/>voci 21d e 24d"]
  end
  PRIMA --> S1
  S1["1 Console originale, senza microSD, cartuccia di Scarlatto, in rete<br/>scarica firmware e Scarlatto 4.0.0 nella memoria interna"]
  S1 --> S2{"2 La versione dice 4.0.0?<br/>Atmosphère supporta quel firmware?"}
  S2 -->|"Atmosphère non ancora"| ATT["Si aspetta la versione che lo supporta<br/>il firmware non torna indietro"]
  ATT --> S2
  S2 -->|"sì"| S3["3 Rete scollegata, backup dello studio 01<br/>copia del sistema con Hekate sulla microSD"]
  S3 --> S4["4 Prima del primo avvio: server Nintendo bloccati<br/>in /atmosphere/hosts/emummc.txt, modalità aereo"]
  S4 --> S5["5 Nella copia del sistema: Scarlatto dice 4.0.0<br/>salvataggio d'iniezione, prima prova di scambio in locale"]
  S5 --> CI
  subgraph CI["Ciclo d'iniezione, come sul 3DS"]
    C1["Export del salvataggio con JKSV o Checkpoint<br/>riserve doppie"] --> C2["PKHeX: esemplari giudicati conformi"]
    C2 --> C3["Reimport e rilettura dei byte"]
    C3 --> C4["Scambio link in locale, uno per volta<br/>chiuso dal menu del gioco"]
  end
  C4 --> VIO["Violetto sulla Switch 2<br/>32 box da 30, 960 posti"]
  VIO --> HOME["HOME, quando c'è posto"]
  S5 -.->|"se esce una versione dopo la 4.0.0"| NV["Export del salvataggio, aggiornamento in rete della memoria interna,<br/>copia del sistema ricreata, salvataggio reimportato"]
  NV -.-> S5
  classDef prop fill:#F8F3E6,stroke:#3F6A94,color:#2B2622
  class Q1,Q2,Q3 prop
```

![Il giorno della console Switch](06-giorno-della-switch.svg)
