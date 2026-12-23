---
generated-from-commit: 26909c4
generated-from-branch: main
generated-date: 2026-08-24
covers-paths:
  - 3ds-related/
  - gba-save-extraction-smeraldo/
  - pokemon-gen12-gen3-bridge-original-hardware/
  - gba-switch-pokemon-trading/
  - poke-automation-study/
  - recreate-pokemon-distributions-events/
  - poke-ace/
  - generation-from-switch/
  - cart-battery-restoration/
  - pokedex-home-completo/
  - switch-modding/
last-verified-commit: da91472
stato: adozione conclusa; undici track, fuoco corrente sul completamento del Pokedex nel deposito
---

# Lavoro in corso

La fonte di verità su cosa è fatto resta `memory/index.md`, non le spunte di questo file. Questo progetto ha più track paralleli invece di una sola feature attiva, quindi il campo di stato qui sopra è un aggregato e il dettaglio sta nella tabella: la riga "Fuoco corrente" di `memory/index.md` dice su quale track si sta lavorando adesso, mentre questa tabella dice cosa sono tutti gli altri. Il dettaglio di ciascun track vive nella sua scheda `sub-*.md`.

## Stato dei track

| Sottoprogetto | Stato | Prossima azione concreta | Bloccato da |
|---|---|---|---|
| pokedex-completo | attivo ed è il fuoco corrente; al 2026-12-22 HOME è a 8644 dalla foto del proprietario; la liberazione è cominciata il 2026-12-20 da 8646, cioè 8649 meno i 3 Tatsugiri portati in Leggende Z-A, che da Z-A non tornano in HOME, e la foto comprende i tre starter Alfa di Z-A ritirati il 2026-12-22 (ADR-166), quindi le 5 liberazioni che ne risultano sono una deduzione dal totale (`pending.md`, voce 1); il proprietario finisce le 996 voci ridatate (HOME 7653) e libera le 279 copie doppie (HOME 7374), poi passa i giri 20 (610, copia `ultraluna-giro-20-v7`, HOME 7984), 21 (17, HOME 8001) e 22 (638, copia `ultraluna-giro-22-v2`), HOME 8639 con 361 posti liberi; i giri 23 e 24 (1787, pronti) chiedono 1426 posti e aspettano la decisione sul parcheggio nel Violetto del proprietario, comprato il 2026-12-20, per cui il parcheggio non chiede acquisti (ADR-164, ADR-165, `PARCHEGGIO-SWITCH.md`); le sfide di scambio nel GTS sono a 37 su 50 con il foglio «Coppie nel GTS» (`tools/foglio-coppie-gts.py`, 2026-12-18); la ridatazione dei 1964 è rimandata (ADR-156); la banca chiude il 2027-02-26 | il proprietario libera le 996 voci e le 279 copie doppie e porta i giri 20, 21 e 22 in HOME, poi decide sul parcheggio e chiude le coppie nel GTS; le sue azioni stanno nel PDF «Da fare» sul Desktop, generato dal registro da `tools/lista-priorita.py --desktop` | nulla di tecnico; restano al proprietario i giri, la decisione sul parcheggio e le altre decisioni del gruppo A del registro |
| distributions-events | attivo; al 2026-12-22 la produzione per HOME è chiusa (`pokedex-home-completo/ROADMAP.md`, 2026-11-07; i giri 19 e 20 vengono dal controllo prima di Bank, ADR-155 e ADR-163), i lotti di tutte le generazioni prodotte sono conformi al giudizio della libreria, le 40 voci da periferiche sono prodotte dal 2026-09-30 e ADR-040 è chiusa (27 delle 28 voci coreane sono già nelle copie, la ventottesima ha la decisione finale); il 2026-12-18 i lotti per Switch sono rigenerati con la libreria 26.12.02, 707 esemplari scelti, e confrontati con le liste di Bulbapedia in `pokedex-home-completo/CONFRONTO-EVENTI-SWITCH.md` | leggere a ogni apertura le revisioni nuove delle fonti vive e produrre solo gli eventi che una lettura nuova aggiunge | nulla |
| gen12-gen3-bridge | attivo; le tre generazioni e lo strato del salvataggio da 128 KiB sono scritti e collaudati, 206 prove verdi il 2026-09-29; il modulo `parco_amici.py` non produce più lotti dal 2026-09-24 (ADR-082) e resta come descrizione della trasformazione; ADR-008 ancora aperta | il confronto del salvataggio sintetico con il contenitore che il verificatore genera; decidere se correggere `parco_amici.py` o dichiararlo superato | nulla sul lavoro comune: ADR-008 e la discovery hardware pesano solo sull'ultimo tratto |
| smeraldo-save-fix | al 2026-12-07 le scritture non sono concluse, invariato dal 2026-11-30: Smeraldo è scritta il 2026-11-20 (ADR-134) e il Rubino il 2026-11-20 (ADR-135), restano lo scambio della Grotta Mutevole su Smeraldo, con il Salvadanaio e senza Safari Ball, e quello sul Rubino (ADR-149, ADR-150), file pronti da scrivere con J: collegato dopo due letture nuove (ADR-151), ancora da fare nel registro delle pendenze | scrivere i due file e poi il controllo in gioco (passo 23 di `pokedex-home-completo/RUNBOOK-ESTRAZIONI.md`); ADR-089, da ricordare sempre, resta per i contrassegni del Pokédex | nulla di tecnico; il difetto intermittente del contatto D12 del lettore è risolto dal 2026-11-23 |
| cart-battery | diagnosi conclusa e negativa su Rosso e Argento; il runbook è scritto e verificato sulle fonti; al 2026-12-11 la pila vista dal proprietario è una CR1616 a linguette, adatta alle cartucce GBA e non a Rosso e Argento, che vogliono la CR2025 (formato da leggere sulla pila all'apertura), da riproporre quando si passa alle cartucce | provare le eventuali altre cartucce di prima e seconda generazione, che sono le sole con una finestra ancora aperta | nulla; la saldatura si fa quando conviene, perché su quelle due non c'è più nulla da perdere |
| 3ds-modding | attivo come console ponte verso HOME (Checkpoint, Bank, Transporter) fino al 2027-02-26, perché i giri 20, 21 e 22 passano ancora dal 3DS; dump DS chiuso per decisione del proprietario (2026-11-30, ADR-167); la copia della SD del 2026-09-03 è in `J:\3DS - 03092026\`, con il salvataggio di Y del 2026-08-23 che serve al Vivillon; al 2026-12-07 di Diamante è estratto il salvataggio con Checkpoint (2026-11-17, ADR-129) | nessuno: le cartucce DS oltre a Diamante non contengono niente e si ignorano (proprietario, 2026-11-30) | nulla |
| poke-ace | attivo, tre studi scritti; il confronto fra il costruttore e il metodo ricostruito è fatto e concorda | dal 2026-12-23: ADR-081 e ADR-092 portano già in HOME esemplari generati e scritti nei salvataggi, quindi la scheda propone di ridurre la decisione a chiudere il track come superato o tenerlo come studio | la decisione del proprietario, che il registro delle pendenze porta ancora nella forma vecchia, se usare l'esecuzione di codice come via di generazione, da riformulare come chiusura o studio; il collegamento di Rosso Fuoco e Verde Foglia con HOME esiste dal 2026-10-07, ma il proprietario non ha quei giochi (2026-11-25) e la verifica pratica oggi non si può fare |
| gba-switch-trading | ricerca conclusa, fonti portanti lette, sorgenti dei due repository non ancora letti | leggere l'identificatore USB dell'adattatore che l'utente ha già, che è una misura e non un acquisto, e leggere il codice dei due repository | nulla: il track non richiede più Linux per ADR-015 |
| generation-from-switch | debito di lettura chiuso il 2026-09-01, entrambe le fonti lette; il canale è stato letto su consegna di una schermata | riscrivere lo studio con lo stato corrente del servizio, cioè su quali titoli operi oggi e quali specie copra | materiale che l'utente può procurare, perché quella pagina non si recupera con una richiesta locale |
| poke-automation | studio cominciato | studiare confronto di immagini e riconoscimento ottico dei caratteri, che è la parte trasferibile | una decisione di scopo: il perimetro del progetto di riferimento risulta compatibile con le nostre regole |
| switch-modding | attivo; aperto il 2026-11-17 (ADR-133), studio della Switch usata scritto su fonti lette; al 2026-12-22 il proprietario non ha ancora una Switch del primo modello e la cerca usata (registro, gruppo G); lo studio 02, l'iniezione nei giochi per Switch senza portare in rete la console modificata, è chiuso il 2026-12-22, e l'iniezione è approvata per dopo Bank con una cartuccia di Scarlatto che il proprietario cerca (ADR-166, voce 24d) | confrontare modello e numero di serie della Switch candidata con la tabella dello studio | il dato del proprietario: il numero di serie del candidato |

## Feature: adozione del sistema di progetto portabile

Cosa fa: porta il repository dallo stato di quattro cartelle indipendenti senza version control a un progetto unico allineato allo standard, con anatomia canonica, motore di riconciliazione e una scheda di stato per sottoprogetto.

Definition of done:

- [x] igiene dell'account verificata, auto-memory disattivata, nessun residuo
- [x] inventario e scansione dei dati personali sul working tree
- [x] bonifica pre-commit: quarantena, rinomine ASCII e ISO, deduplica, percorsi stale
- [x] `git init`, identità locale, remoto sull'alias SSH, `.gitignore` verificato con `check-ignore`
- [x] anatomia canonica e schede verticali istanziate
- [x] primo commit e primo push, manuali (storia poi collassata, vedi ADR-014)
- [x] ancoraggio con `sync-context`, secondo commit in consegna

Domande aperte:

Il PDF che documenta il bug dell'inventario è escluso dal version control per la politica sui media, essendo un bundle di sette foto, ma non contiene dati personali ed è evidenza tecnica: versionarlo chiede due passi, come spiega il commento sopra `*.pdf` nel `.gitignore`: prima spostarlo da `_notes/media/` dentro l'albero di progetto, poi aggiungere dopo `*.pdf` una riga `!<percorso>`. Finché vive sotto `_notes/media/` nessuna eccezione lo recupera, perché Git non reinclude un file se una cartella che lo contiene è esclusa, e una riga di eccezione già pronta non esiste (corretto il 2026-12-22: la scheda diceva il contrario). La decisione resta del proprietario, che può anche chiuderla non versionandolo.

## Riconciliazione

Al 2026-12-22 la tabella è riletta contro `da91472` nel controllo profondo: corrette le righe del Pokedex, delle distribuzioni, del 3DS e della Switch modificata, e la domanda aperta sul PDF. Al 2026-12-07 la tabella dei track è riletta con `sync-context` e corretta sulle righe del Pokedex, di Smeraldo e delle date; al 2026-11-30 era riscritta riga per riga dal blocco «Stato» e dal punto di ripresa di `memory/index.md`, con le misure della tabella dei giri di `pokedex-home-completo/ROADMAP.md`; il testo precedente delle righe sta nella storia git. Le righe sotto, fino alla fine, sono storico.

Ultima verifica: 2026-09-29 al commit `90adea9`, con `sync-context` in cinque blocchi su tutte le diciassette schede, confermati uno per volta dal proprietario. Il racconto sta nel work log, dalla terza alla nona parte del 2026-09-29. Le righe della tabella sopra riscritte in quella corsa sono cinque, cioè Pokedex, distribuzioni, ponte, Smeraldo e 3DS, e il loro testo precedente resta nella storia git. La corsa ha trovato il medesimo difetto strutturale delle due precedenti in una forma nuova: `STACK.md` e `dev-testing.md` descrivevano `tools/` senza dichiararlo fra i percorsi coperti, e da oggi lo dichiarano insieme a `scripts/`. Ne ha trovato anche un secondo, che il confronto per cartelle non può vedere: una decisione registrata fuori dall'area di una scheda, come ADR-082 per il ponte, la rende falsa senza che nessun file coperto cambi.

Ultima verifica: 2026-09-09 al commit 7bfd11b, limitata alle schede che questa sezione nomina; le schede trasversali `STACK.md`, `design-and-security.md` e `roadmap.md` restano al 2026-08-26 e vanno rilette, perché i loro percorsi coperti hanno centoquattro file cambiati da allora. La corsa del 2026-09-09 ha riscritto la scheda del fuoco corrente, che era arrivata a ventimila byte duplicando i documenti del track, ha aggiornato quella del ponte, dove lo strato del salvataggio era dichiarato come prossimo passo ed è invece scritto e collaudato, e ha esteso il `covers-paths` di `dev-testing.md` ai due track che gli mancavano, cioè lo scambio locale e l'automazione: è di nuovo il difetto strutturale che la riga seguente descrive, ricomparso su due track invece che su uno.

Verifica precedente: 2026-08-26 al commit 7c36ad4. La corsa di `sync-context` di quella data ha trovato un drift quasi tutto contabile, perché le schede erano state aggiornate a mano nei commit successivi senza che nessuno bumpasse il loro `last-verified-commit`, e tre difetti sostanziali: `dev-testing.md` dichiarava che non esistono test automatici mentre 63 prove passano, l'apertura di `STACK.md` negava l'esistenza del codice che la sua stessa sezione delle dipendenze descriveva, e il conteggio dei track era fermo a quattro. Il difetto strutturale che li rendeva possibili era il `covers-paths` delle schede trasversali, che non seguiva l'aggiunta di un sottoprogetto: è stato esteso, e la procedura di aggiunta ha ora un quarto passo che lo impone.
