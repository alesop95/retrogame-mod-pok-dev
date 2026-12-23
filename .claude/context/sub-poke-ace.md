---
generated-from-commit: dd43a3f
generated-from-branch: main
generated-date: 2026-08-31
covers-paths:
  - poke-ace/
last-verified-commit: cb0db5f
stato: tre studi scritti; dal 2026-12-23 la scheda registra che ADR-081 e ADR-092 portano già in HOME esemplari generati dalla libreria e scritti nei salvataggi, quindi la scheda propone di ridurre la decisione del proprietario a chiudere il track come superato o tenerlo come studio, mentre il registro delle pendenze porta ancora la domanda vecchia, se usare l'esecuzione di codice come via di generazione, «da riformulare»; il collegamento di Rosso Fuoco e Verde Foglia per Switch a HOME esiste dal 2026-10-07, ma il proprietario non ha quei giochi (2026-11-25), e la verifica pratica oggi non si può fare
---

# Sottoprogetto: esecuzione di codice arbitrario come via di generazione

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`.

Obiettivo: impiegare l'esecuzione di codice arbitrario nei giochi di terza generazione per scrivere dati di esemplari direttamente nel salvataggio, come via per ottenere ciò che nessuna via di gioco può più dare, al servizio dell'obiettivo dichiarato di una collezione completa in Pokemon Home.

## Dove siamo

Il track nasce il 2026-08-31 e ha tre studi. Dal 2026-11-30 i tre studi stanno nell'unica pagina `poke-ace/poke-ace.md` (ADR-153), come Studio 01, 02 e 03, e i file separati `STUDIO-01`, `STUDIO-02`, `STUDIO-03` e `README.md` non esistono più. Il primo, lo Studio 01, contiene l'inventario degli strumenti della comunità con la funzione di ciascuno, undici voci fra generatori, convertitori, guide ed editor, nessuno eseguito e la maggior parte non aperti. La tecnica in sé il progetto la documenta già in `docs/09-esecuzione-codice.md`, dove serve al ponte fra generazioni: la novità è il suo uso come strumento di generazione invece che di trasferimento.

Il secondo, lo Studio 02, chiude con dati un punto che il primo lasciava aperto, ed è stato prodotto sondando per costanti il fascio JavaScript compilato della lista di controllo indicata dall'utente, che nessuna richiesta HTTP restituisce. Due esiti. L'informazione di provenienza è categorica e visibile all'utente, cioè un marchio scelto in un insieme di undici, e la riedizione della terza generazione ne ha uno proprio che il codice tratta come non ancora ottenibile: un esemplare entrato dalla porta nuova sarà quindi distinguibile a occhio da uno passato per la catena storica, che non porta alcun marchio. E la lista di controllo non è una lista ma un insieme parametrico con quindici profili, la cui cardinalità differisce di un ordine di grandezza, il che rende malposta la domanda se sia completa e impone di precisare l'obiettivo del progetto scegliendo un profilo.

Il punto che governa il track è una domanda con risposta verificata in tre parti. I byte prodotti possono essere identici a quelli autentici. Home però conserva sul proprio lato la via da cui un esemplare è entrato, quindi a parità di dati la storia differisce. E la politica ufficiale sui dati alterati elenca fra le sanzioni la sospensione dell'accesso a Home, a discrezione del titolare e senza rimborso. Al 2026-11-30 la verifica pratica è possibile dal 2026-10-07, perché il collegamento di Rosso Fuoco e Verde Foglia con HOME esiste (`sub-3ds-modding.md`), ma non è eseguita: dipende dalla decisione aperta. Fino al 2026-10-06 era impossibile, perché la compatibilità non esisteva ancora. Correzione del 2026-12-23: il collegamento esiste, ma il registro delle pendenze dice dal 2026-11-25 che il proprietario non ha Rosso Fuoco né Verde Foglia per Switch, quindi oggi la verifica pratica non si può fare, indipendentemente dalla decisione.

Il terzo, lo Studio 03, è del 2026-09-01 e corregge la parte più importante del primo: la domanda era posta come se ci fosse un verificatore solo, mentre i verificatori sono tre con severità decrescente, cioè lo strumento della comunità che pretende la coerenza fra valore di personalità e identificativi, il servizio che rileva i soli errori clamorosi, e il gioco competitivo che squalifica. Ne discende che legale e legittimo non sono sinonimi e che il progetto persegue il secondo. Porta inoltre quattro fatti nuovi, di cui il più pesante è che il servizio assegna a ogni esemplare in ingresso un tracciatore univoco: l'esame non è un cancello istantaneo ma un'esposizione permanente.

Il passo che non richiedeva la decisione è stato eseguito il 2026-09-01 ed è concluso, ed è ADR-023: il confronto fra il costruttore di esemplari della comunità e il metodo ricostruito dal track degli eventi concorda sui dati, quindi la via lenta non ha alcun vantaggio tecnico sulla via rapida e la scelta fra le due è interamente una decisione di provenienza.

## Prossimo passo concreto

Aggiornato il 2026-12-23, prevale sui due paragrafi che seguono, che restano come storico. La domanda di principio su cui il track era fermo, se portare nell'account della collezione esemplari che non vengono da una partita giocata, il progetto l'ha già risolta per un'altra via. ADR-081 (2026-09-23) fa della libreria del verificatore il generatore anche per l'obiettivo primario, cioè per i salvataggi da cui la catena arriva a HOME; ADR-092 (2026-09-30) scrive gli esemplari generati nei salvataggi di Rubino Omega e di Ultrasole, da cui il proprietario li porta nella banca e in HOME, e i giri sono in HOME. Il criterio era già scritto in ADR-067: fabbricare è legittimo solo dove nessuna via legittima esiste. E per ADR-023 la scelta fra ricreare una distribuzione e scrivere direttamente i byte non ha componente tecnica, perché i valori sono gli stessi, e resta soltanto una scelta di provenienza. Ne segue, ed è un'inferenza dell'agente e non un contenuto di ADR-023, che anche l'esecuzione di codice in gioco, la via di questo track, scrive gli stessi byte della scrittura diretta già in uso e non dà vantaggi sui valori. Resterebbe al proprietario una sola domanda, se chiudere il track come superato o tenerlo come studio. È una riformulazione proposta dalla scheda: al 2026-12-23 il registro delle pendenze, sezione dei track minori, porta ancora la domanda vecchia, se usare l'esecuzione di codice come via di generazione, con la nota «da riformulare dopo ADR-081, ADR-092 e ADR-096».

Storico, superato dal paragrafo sopra. Non è tecnico ed è una decisione dell'utente: se impiegare la tecnica sull'account che custodisce la collezione, sapendo che la sanzione dichiarata è la sospensione dell'accesso a quel medesimo account. Lo studio espone i termini reali e non li ammorbidisce, e dal secondo studio viene un elemento nuovo che la decisione deve includere: la provenienza non resta interna al servizio ma è stampata sull'esemplare, quindi non esiste la variante prudente in cui l'esito passa inosservato. Finché la decisione non è presa, il track resta studio.

Il passo che non richiedeva la decisione, cioè confrontare i dati che il costruttore di esemplari produce per una distribuzione di evento con quelli che il track delle distribuzioni ricostruisce dal metodo di generazione, era fattibile senza hardware e senza toccare alcun account ed è già stato eseguito il 2026-09-01 (ADR-023, sopra): questo paragrafo, scritto prima, lo dava ancora da fare.

## Decisioni aperte

Aperta al 2026-12-23, del proprietario, nella forma proposta dalla scheda: se chiudere il track come superato dalle ADR-081 e ADR-092 o tenerlo come studio (paragrafo sopra); il registro delle pendenze porta ancora la domanda nella forma vecchia, da riformulare. I due paragrafi che seguono sono storici: le domande che pongono hanno avuto risposta da quelle decisioni e da ADR-067.

Se impiegare la tecnica, e su quale account. La differenza rispetto alle altre decisioni di rischio già prese in questo progetto è che l'oggetto esposto non è un account accessorio ma il contenitore dell'obiettivo dichiarato.

Se, ammesso che si usi, la si usi soltanto per ciò che nessuna via legittima può dare, che è il caso in cui il track ha senso, oppure anche per ciò che si potrebbe ottenere giocando o trasferendo. La prima lettura è quella che lo studio raccomanda.

Il profilo di collezione, che il secondo studio aveva aperto come decisione, è deciso e non è più aperto: una casella per specie e forma, più come caselle a sé gli statici e gli scambi in gioco peculiari di un titolo, confermato dal proprietario il 2026-10-05 (ADR-096), a cui il 2026-12-09 si sono aggiunti la singola cartuccia e i simboli d'origine per specie (ADR-164).

## Evidenze e materiale locale

Nessun salvataggio, nessun dump e nessuna ROM entra nel repository. La trascrizione del video sta in `_notes/fonti/consegne/`, non versionata, ed è sacrificabile per ADR-016 ora che il suo contenuto è nello studio e nel registro delle fonti.

Il server di community da cui viene l'inventario degli strumenti è già nella tabella `GUILDS` di `tools/export-discord.py` (voce «ACE, EVT»), quindi non va aggiunto; il suo canale dei collegamenti è la fonte dell'inventario, consegnato a mano dall'utente, e le esportazioni da Discord restano escluse per decisione del proprietario (ADR-094).
