---
generated-from-commit: 3c8dfae
generated-from-branch: main
generated-date: 2026-09-01
covers-paths:
  - cart-battery-restoration/
last-verified-commit: cb0db5f
stato: runbook scritto (dal 2026-11-30 è lo Studio 01 dentro la pagina della cartella); diagnosi conclusa il 2026-09-01, i due salvataggi sono perduti e l'operazione diventa di rischio basso
---

# Sottoprogetto: conservazione del supporto e sostituzione della batteria

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`.

Obiettivo: sostituire la batteria tampone delle cartucce di prima e seconda generazione, conservando il salvataggio dove ce n'è ancora uno. È l'unico track del progetto la cui scadenza non è annunciata da nessuno: è la carica residua di una pila saldata negli anni Novanta, e quando finisce il salvataggio non si degrada ma cessa di esistere. Su Rosso e Argento, che erano il punto di partenza, quella scadenza è già passata.

## Dove siamo

Il track nasce il 2026-09-01. Il runbook è lo «Studio 01» in `cart-battery-restoration/cart-battery-restoration.md`, e dal 2026-11-30 (ADR-153) la cartella ha un solo file, perché il README e il file separato dello studio sono stati fusi nella pagina; è completo in dieci sezioni: come muore un salvataggio, la differenza fra le due generazioni, il segnale d'allarme della seconda, le due prove di diagnosi, il trabocchetto di tensione, l'estrazione, la sostituzione, il ripristino con il seguito sull'orologio, ciò che resta aperto, e la diagnosi su Rosso e Argento che chiude una parte del track lo stesso giorno in cui è nato.

La risposta alla domanda che ha aperto il track è no, e non è negoziabile: un salvataggio perduto per esaurimento della pila non si recupera, perché la memoria è volatile e i bit non sono danneggiati ma assenti. Tutto ciò che si può fare va fatto prima, e la finestra si chiude senza preavviso. Su queste due cartucce si è chiusa, e la risposta è passata da avvertimento a constatazione.

Il risultato più importante della giornata è però un altro, e riguarda il rischio invece della procedura. Il lettore impiegato da questo progetto, nella revisione in cui la tensione è controllata dal software, parte in modalità a tre virgola tre volt, e una testimonianza del canale del produttore riferisce che inserire una cartuccia di seconda generazione in quella condizione cancella il salvataggio, anche senza premere il pulsante di connessione. È un modo di perdere il dato prima di avere fatto alcun backup, il rimedio è una sequenza documentata, e va conosciuto prima di collegare qualunque cosa.

Il 2026-09-15 la domanda sulla tensione è stata chiusa, e il dettaglio sta nella sezione 5, il trabocchetto di tensione, dello Studio 01 della pagina della cartella. Sul sorgente di FlashGBX, metodo `SetMode` di `LK_Device.py`, scegliere la modalità Game Boy Advance fa scrivere al dispositivo `SET_VOLTAGE_3_3V` e scegliere Game Boy fa scrivere `SET_VOLTAGE_5V`. Un esperimento del proprietario a lettore vuoto ha mostrato che il LED «Mode» accanto al connettore è blu a 3,3 V e rosso a 5 V, quindi la modalità si legge a vista prima di inserire la cartuccia. Il rischio resta quello asimmetrico descritto sopra, cioè una cartuccia di seconda generazione a 3,3 V. Lo stesso giorno il lettore è stato collegato e validato su una cartuccia di prova.

## La diagnosi, arrivata il 2026-09-01

L'utente riferisce che entrambe le cartucce, all'accensione, offrono soltanto la voce per una partita nuova e non conservano il salvataggio che si crea. È la firma completa della pila esaurita: l'assenza della voce di continuazione dice che il gioco non trova un salvataggio valido, e la mancata sopravvivenza di un salvataggio nuovo è la prova di ritenzione già eseguita con esito negativo. I due salvataggi non esistono più e non sono recuperabili.

La diagnosi chiude due delle domande aperte del track e sposta la priorità. Su queste cartucce non c'è nulla da estrarre, quindi l'ordine che imponeva l'estrazione prima della saldatura non si applica e l'operazione passa da rischio alto a rischio basso: resta il solo rischio meccanico della saldatura, che non è irreversibile sul dato perché il dato non c'è. Per la cartuccia di seconda generazione il seguito sull'orologio si riduce al primo dei tre passi, perché una partita nuova fissa da sé lo scostamento dell'ora.

## Stato al 2026-12-07

I registri (`index.md`, `pending.md`, `progress.md`) non riportano nessuna operazione del track dopo il 2026-09-29: né la sostituzione della pila né l'acquisto del porta-pila, e il lavoro dopo l'ancora precedente è solo documentale (fusione di README e studio in un file). Il lettore, validato il 2026-09-15, è lo stesso che il track Smeraldo ha usato fino al 2026-11-25 per Smeraldo, Rubino, Verde Foglia e Zaffiro; il difetto della linea dati D12 del 2026-11-23 era intermittente, si è risolto soffiando sui contatti e non riguarda la tensione né la pila (`sub-smeraldo-save-fix.md`). Rimane vero che le cartucce di seconda generazione si inseriscono solo con il LED «Mode» rosso. La sostituzione della pila, con il lotto Game Boy da iniettare dopo (10 di prima e 107 di seconda generazione, più 121 eventi, e le decorazioni di Argento), è in `pending.md` nel gruppo H, «Dopo il 2027-02-26», con la banca chiusa; l'agente non esegue la saldatura. La pila esaurita di Smeraldo, che tiene fuori l'orologio interno, appartiene allo stesso lavoro. Il seguito sotto resta valido.

## Aggiornamento del 2026-12-11

Il proprietario ha indicato il prodotto usato da un amico, Amazon.it B0989CRC1W, letto dai suoi screenshot: pile CR1616 al litio da 3 V con linguette da saldare, 10 pezzi, con un cacciavite e punte da 3,8 e 4,5 mm. Per Rosso e Argento il formato di campo della sezione 7 dello Studio 01 è CR2025, quindi il prodotto non vale per loro finché la pila letta dentro la cartuccia non dice altro; il CR1616 è un formato delle cartucce GBA e serve alla pila esaurita di Smeraldo. La voce H(24) di `pending.md` lo ripropone quando si passa alle cartucce.

## Prossimo passo concreto

Applicare la prova di ritenzione della sezione 4 del runbook a ogni altra cartuccia di prima o seconda generazione che esista, se ne esistono, perché quelle sono le sole che abbiano ancora una finestra e non si sa quanto sia larga. Su una cartuccia il cui salvataggio interessi, la prima operazione non è la prova ma l'estrazione, che dal 2026-09-15 è possibile perché il lettore è disponibile e validato; su una cartuccia di seconda generazione si controlla prima che il LED «Mode» sia rosso.

Su Rosso e Argento resta la sostituzione, che non ha più fretta e può essere fatta quando conviene. Prima conviene leggere il valore stampato sulla pila dentro ciascuna, che va letto e non dedotto da una guida.

## Decisioni aperte

Se la saldatura la faccia l'utente o un servizio della comunità. Nella comunità del lettore la sostituzione con prova e spedizione di ritorno costa dell'ordine dei venti dollari, cioè meno di una cartuccia di quei titoli, e su una cartuccia di vent'anni l'errore non è un file ma una piazzola staccata. L'assistenza dell'agente finisce dove comincia il saldatore.

Chiusa il 2026-09-01: si monta un porta-pila. La decisione è dell'utente e la ragione va scritta perché guiderà anche le cartucce future. Saldare le linguette di una pila nuova risolve una volta e riporta il problema fra quindici anni nella medesima forma, cioè con un saldatore su una scheda che nel frattempo è invecchiata di altri quindici anni; un porta-pila sposta la saldatura una volta sola e rende ogni sostituzione successiva un gesto a mani nude. Su un progetto il cui obiettivo dichiarato è una collezione da tenere per tutta la vita, la scelta che riduce il numero di interventi futuri sul rame è quella giusta, e il costo è qualche minuto in più adesso.

Ne discende una conseguenza sull'acquisto che va detta prima di ordinare, perché altrimenti si ordina la cosa sbagliata: con il porta-pila la variante a linguette non serve più, e servono invece pile nude del formato corretto, che sono anche quelle che si trovano in qualunque negozio. Il formato si legge comunque sulla pila che sta dentro la cartuccia, e su questo la decisione non cambia nulla.

Resta aperto un solo punto subordinato, e non è una decisione ma una verifica: che il porta-pila scelto stia nello spazio disponibile dentro il guscio della cartuccia. Va confrontata l'altezza del supporto con lo spazio che la pila attuale occupa, prima dell'acquisto e non dopo.

## Evidenze e materiale locale

Nessun salvataggio entra nel repository, per ADR-005. Le due copie di backup prescritte dalla regola dell'hardware stanno su due percorsi distinti del disco locale.

Le testimonianze su cui il runbook poggia vengono dall'esportazione del canale di assistenza del produttore del lettore, che sta in `_notes/fonti/discord/dce/` con i suoi estratti filtrati per parola chiave, non versionata e sacrificabile per ADR-016 ora che la sintesi con l'attribuzione è nel runbook.
