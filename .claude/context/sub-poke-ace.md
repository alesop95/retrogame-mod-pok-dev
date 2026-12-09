---
generated-from-commit: dd43a3f
generated-from-branch: main
generated-date: 2026-08-31
covers-paths:
  - poke-ace/
last-verified-commit: 82afbe1
stato: tre studi scritti; bloccato su una decisione dell'utente, e la verifica pratica è possibile dal 2026-10-07, quando Rosso Fuoco e Verde Foglia su Switch si collegano a HOME, ma non è eseguita perché dipende dalla decisione aperta
---

# Sottoprogetto: esecuzione di codice arbitrario come via di generazione

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`.

Obiettivo: impiegare l'esecuzione di codice arbitrario nei giochi di terza generazione per scrivere dati di esemplari direttamente nel salvataggio, come via per ottenere ciò che nessuna via di gioco può più dare, al servizio dell'obiettivo dichiarato di una collezione completa in Pokemon Home.

## Dove siamo

Il track nasce il 2026-08-31 e ha tre studi. Dal 2026-11-30 i tre studi stanno nell'unica pagina `poke-ace/poke-ace.md` (ADR-153), come Studio 01, 02 e 03, e i file separati `STUDIO-01`, `STUDIO-02`, `STUDIO-03` e `README.md` non esistono più. Il primo, lo Studio 01, contiene l'inventario degli strumenti della comunità con la funzione di ciascuno, undici voci fra generatori, convertitori, guide ed editor, nessuno eseguito e la maggior parte non aperti. La tecnica in sé il progetto la documenta già in `docs/09-esecuzione-codice.md`, dove serve al ponte fra generazioni: la novità è il suo uso come strumento di generazione invece che di trasferimento.

Il secondo, lo Studio 02, chiude con dati un punto che il primo lasciava aperto, ed è stato prodotto sondando per costanti il fascio JavaScript compilato della lista di controllo indicata dall'utente, che nessuna richiesta HTTP restituisce. Due esiti. L'informazione di provenienza è categorica e visibile all'utente, cioè un marchio scelto in un insieme di undici, e la riedizione della terza generazione ne ha uno proprio che il codice tratta come non ancora ottenibile: un esemplare entrato dalla porta nuova sarà quindi distinguibile a occhio da uno passato per la catena storica, che non porta alcun marchio. E la lista di controllo non è una lista ma un insieme parametrico con quindici profili, la cui cardinalità differisce di un ordine di grandezza, il che rende malposta la domanda se sia completa e impone di precisare l'obiettivo del progetto scegliendo un profilo.

Il punto che governa il track è una domanda con risposta verificata in tre parti. I byte prodotti possono essere identici a quelli autentici. Home però conserva sul proprio lato la via da cui un esemplare è entrato, quindi a parità di dati la storia differisce. E la politica ufficiale sui dati alterati elenca fra le sanzioni la sospensione dell'accesso a Home, a discrezione del titolare e senza rimborso. Al 2026-11-30 la verifica pratica è possibile dal 2026-10-07, perché il collegamento di Rosso Fuoco e Verde Foglia con HOME esiste (`sub-3ds-modding.md`), ma non è eseguita: dipende dalla decisione aperta. Fino al 2026-10-06 era impossibile, perché la compatibilità non esisteva ancora.

Il terzo, lo Studio 03, è del 2026-09-01 e corregge la parte più importante del primo: la domanda era posta come se ci fosse un verificatore solo, mentre i verificatori sono tre con severità decrescente, cioè lo strumento della comunità che pretende la coerenza fra valore di personalità e identificativi, il servizio che rileva i soli errori clamorosi, e il gioco competitivo che squalifica. Ne discende che legale e legittimo non sono sinonimi e che il progetto persegue il secondo. Porta inoltre quattro fatti nuovi, di cui il più pesante è che il servizio assegna a ogni esemplare in ingresso un tracciatore univoco: l'esame non è un cancello istantaneo ma un'esposizione permanente.

Il passo che non richiedeva la decisione è stato eseguito il 2026-09-01 ed è concluso, ed è ADR-023: il confronto fra il costruttore di esemplari della comunità e il metodo ricostruito dal track degli eventi concorda sui dati, quindi la via lenta non ha alcun vantaggio tecnico sulla via rapida e la scelta fra le due è interamente una decisione di provenienza.

## Prossimo passo concreto

Non è tecnico ed è una decisione dell'utente: se impiegare la tecnica sull'account che custodisce la collezione, sapendo che la sanzione dichiarata è la sospensione dell'accesso a quel medesimo account. Lo studio espone i termini reali e non li ammorbidisce, e dal secondo studio viene un elemento nuovo che la decisione deve includere: la provenienza non resta interna al servizio ma è stampata sull'esemplare, quindi non esiste la variante prudente in cui l'esito passa inosservato. Finché la decisione non è presa, il track resta studio.

Il passo che non richiedeva la decisione, cioè confrontare i dati che il costruttore di esemplari produce per una distribuzione di evento con quelli che il track delle distribuzioni ricostruisce dal metodo di generazione, era fattibile senza hardware e senza toccare alcun account ed è già stato eseguito il 2026-09-01 (ADR-023, sopra): questo paragrafo, scritto prima, lo dava ancora da fare.

## Decisioni aperte

Se impiegare la tecnica, e su quale account. La differenza rispetto alle altre decisioni di rischio già prese in questo progetto è che l'oggetto esposto non è un account accessorio ma il contenitore dell'obiettivo dichiarato.

Se, ammesso che si usi, la si usi soltanto per ciò che nessuna via legittima può dare, che è il caso in cui il track ha senso, oppure anche per ciò che si potrebbe ottenere giocando o trasferendo. La prima lettura è quella che lo studio raccomanda.

Quale profilo di collezione sia l'obiettivo. È una decisione nuova, aperta dal secondo studio, e non è del solo track: fra il profilo minimo e quello che conta una casella per specie e per marchio di origine la cardinalità differisce di un ordine di grandezza, quindi finché non è presa non si sa quale lavoro sia necessario e quale superfluo. Va decisa nominando le dimensioni, cioè quali marchi, quali collezioni, quali forme, quali differenze di sesso e quali livelli di reperibilità.

## Evidenze e materiale locale

Nessun salvataggio, nessun dump e nessuna ROM entra nel repository. La trascrizione del video sta in `_notes/fonti/consegne/`, non versionata, ed è sacrificabile per ADR-016 ora che il suo contenuto è nello studio e nel registro delle fonti.

Il server di community da cui viene l'inventario degli strumenti è già nella tabella `GUILDS` di `tools/export-discord.py` (voce «ACE, EVT»), quindi non va aggiunto; il suo canale dei collegamenti è la fonte dell'inventario, consegnato a mano dall'utente, e le esportazioni da Discord restano escluse per decisione del proprietario (ADR-094).
