Sezioni tolte da `pokedex-home-completo/COPIE-PER-HOME.md` il 2026-11-30 perché superate da una sezione più recente dello stesso file (ADR-153, riordino del 2026-11-30), conservate identiche e nello stesso ordine.

## Le copie definitive del 2026-10-05, superate il 2026-10-07 dalle `-fin2`

Sono le copie da portare sulla console, con suffisso `-fin`: stessi esemplari delle copie della tabella sotto negli stessi posti, più i lotti nuovi, e la geolocalizzazione d'origine assegnata come la assegna il gioco a chi riceve l'esemplare (`--regione-del-ricevente` di `tools/pkhex-scrivi-salvataggio`, che segue `WC6.cs`, `WC7.cs`, `EncounterTrade6.cs`, `EncounterTrade7.cs` e i convertitori della libreria). Prima gli esemplari convertiti portavano la regione americana dell'allenatore di riserva della libreria. Tutte sono rilette senza differenze e tutti gli esemplari sono legali per la libreria.

| Gruppo | Copia | Esemplari | Note |
|---|---|---|---|
| per HOME | `per-home/oras-giro-1-fin/main` | 930 | |
| per HOME | `per-home/oras-giro-2-mn-fin/main` | 721 | più le 3 Ombre e-Reader giapponesi di Colosseum e, dal 2026-10-06, i 36 che erano a parte per la macchina nascosta (sostituisce `oras-giro-2-fin`, di cui conserva identici i 685) |
| per HOME | `per-home/oras-giro-3-fin/main` | 914 | |
| per HOME | `per-home/luna-giro-1-fin/main` | 93 | |
| per HOME | `per-home/ultraluna-giro-1-scambi-fin/main` | 613 | più i 26 scambi in gioco e i 12 statici di Ohana |
| superata il 2026-10-06 | `a-parte/oras-macchine-nascoste-fin/main` | 36 | i 36 sono entrati in `oras-giro-2-mn-fin`: nelle copie non conoscono più la macchina nascosta, che la conversione toglie come il Cancellamosse |
| decisione finale | `a-parte/luna-eventi-da-cartuccia-fin/main` | 121 | |
| da provare a parte | `per-home/luna-giappone-14/main` | 14 | |

Per HOME sono 3271 esemplari dal 2026-10-06 (erano 3235). 176 esemplari conservano la geolocalizzazione dell'allenatore che li ha ricevuti nel lotto, perché il sorgente la assegna a lui e non a chi li tiene ora. Le copie `-eu` e quelle senza suffisso erano passi intermedi e non vanno sulla console; il 2026-11-04 sono superate, e con loro le copie intermedie della produzione, e si tolgono con `_notes/pulizia-2026-11-04.ps1`, che il proprietario lancia una volta. Si rifanno, se servisse, con la catena di comandi di `docs/22-strumenti.md`, perché i lotti di partenza restano.

## Stato al 2026-09-30, sera

Nessun esemplare è ancora passato alla banca o al deposito. Ogni copia è stata ricontrollata nello stesso contesto in cui PKHeX apre il salvataggio.

| Gruppo | Copia | Gioco | Esemplari | Stato |
|---|---|---|---|---|
| per HOME | `per-home/oras-giro-1/main` | Rubino Omega, appoggio europeo | 930 | pronta, non trasferita |
| per HOME | `per-home/oras-giro-2/main` | Rubino Omega, appoggio europeo | 682 | pronta, non trasferita |
| per HOME | `per-home/oras-giro-3/main` | Rubino Omega, appoggio europeo | 914 | pronta, non trasferita |
| per HOME | `per-home/luna-giro-1/main` | Luna del proprietario | 93 | pronta, non trasferita |
| per HOME | `per-home/ultraluna-giro-1-scambi/main` | Ultraluna, appoggio europeo dalla rete | 601 | pronta, non trasferita; dal 2026-10-05 sostituisce `ultraluna-giro-1`, di cui conserva identici i 575 esemplari, e aggiunge i 26 scambi in gioco di sesta e settima generazione del passo 3b |
| decisione finale, con la community | `a-parte/oras-macchine-nascoste/main` | Rubino Omega | 36 | pronta, in attesa di decisione |
| decisione finale, con la community | `a-parte/luna-eventi-da-cartuccia/main` | Luna del proprietario | 121 | pronta, in attesa di decisione |
| da provare a parte | `per-home/luna-giappone-14/main` | Luna del proprietario, regione 0, paese Giappone | 14 | pronta il 2026-10-05, non trasferita: i 13 della voce di `pending.md` più il Mew delle manifestazioni giapponesi `GB-tour-jp-151-Mew`; si prova sulla console un esemplare alla volta, perché non è verificato se il gioco su una console europea riscriva i campi di regione |
| generati, senza copia | `_notes/lotti/lotto-eventi-switch-scelta/` | formati Switch: una carta di dono per carta, una distribuzione per tipo, specie e forma | 701 | generati il 2026-10-01 e conformi; entrano in un gioco solo con una console Switch modificata, poi in HOME, che non ha scadenza. L'archivio completo di 29449 righe d'incontro sta in `lotto-eventi-switch-completo/` e non va in HOME |

Il gruppo per HOME conta 3194 esemplari, 3220 dal 2026-10-05 con la copia di Ultraluna che porta gli scambi in gioco, 0 non legali nel contesto di PKHeX, 0 specie che il gioco non conosca e 0 file ripetuti fra una copia e l'altra. Il gruppo della decisione finale conta 158 esemplari: le 36 voci con macchina nascosta, cioè le 31 di prima, il Phione del Ranch con Surf, due Pokéwalker del secondo tempo e due Suicune Ombra di Colosseum con Surf; e i 122 eventi di Game Boy da cartuccia, cioè i 121 della copia più il Mew `EVT-2-0006`. Il proprietario ha deciso che per entrambi si decide alla fine, dopo aver chiesto alla community.

Il giro 3 di Rubino Omega e la copia di Ultraluna sono il secondo tempo della collezione, cioè le voci sotto scadenza oltre la prima di ogni specie: 742 doni di sesta generazione e 167 periferiche nel primo, i 3 esclusivi di Ultrasole e Ultraluna e 572 doni di settima generazione nella seconda.
