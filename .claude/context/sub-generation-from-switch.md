---
generated-from-commit: dd43a3f
generated-from-branch: main
generated-date: 2026-08-31
covers-paths:
  - generation-from-switch/
last-verified-commit: 82afbe1
stato: debito di lettura chiuso il 2026-09-01, entrambe le fonti lette; bloccato sulla decisione di perimetro, non sulla conoscenza
---

# Sottoprogetto: generazione e scambio dai giochi su console moderna

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`.

Obiettivo: studiare le vie con cui un esemplare entra nella collezione passando dai giochi per console moderna invece che dalle cartucce, e in particolare i bot di scambio automatico che la comunità ospita, per coprire le specie e le forme delle generazioni recenti che un giocatore assente in quegli anni non possiede.

## Dove siamo

Il track nasce il 2026-08-31 e il 2026-09-01 ha smesso di essere il meno sviluppato: una delle due fonti è stata letta e lo studio è stato riscritto di conseguenza (la seconda, il canale della comunità, è stata letta lo stesso giorno su consegna dell'utente, come dice la sezione sulle quattro domande). Dal 2026-11-30 lo studio è lo Studio 01 della pagina `generation-from-switch/generation-from-switch.md`, che ha preso il posto del `README.md` e del file `STUDIO-01` separato (ADR-153). La lettura ha reso molto più di quanto il track chiedesse.

Il meccanismo di consegna è noto e non richiede alcuna modifica della propria console: chi ospita il servizio genera l'esemplare e lo consegna per scambio ordinario, e i servizi si trovano fra le trasmissioni più seguite della pagina dedicata a un titolo. Il servizio che il track aveva registrato è identificato, insieme alla sua limitazione dichiarata, cioè che il nome dell'allenatore di provenienza non si può scegliere e resta il proprio: ne segue che ogni esemplare così ottenuto è riconoscibile come costruito.

La parte che vale più del resto non riguarda però questo track ma tutti quelli che producono esemplari, ed è la descrizione per esteso del tracciatore di Pokemon Home. Esso viene assegnato quando un esemplare tocca il servizio per la prima volta, è permanente, non cambia con alcuna modifica successiva, e non è un campo del dato ma un riferimento a un archivio che sta dall'altra parte: un identificativo scritto a mano viene rilevato come falso perché il servizio non lo ha mai emesso. È la seconda descrizione indipendente dello stesso meccanismo trovata lo stesso giorno, di autore diverso e a un anno di distanza dall'altra.

Da quella descrizione lo studio ricava una distinzione che nessuna delle due fonti enuncia e che va portata nella decisione di perimetro: il tracciatore non ostacola un esemplare che entri per una porta vera, perché il servizio glielo assegna in quel momento; ostacola la duplicazione dopo l'ingresso, che è rilevabile, e la fabbricazione di esemplari che potevano esistere soltanto attraversando il servizio.

Lo studio riporta inoltre le cinque categorie che il servizio controlla, e due di esse toccano campi che il generatore del progetto compone con provenienza debole, cioè il contenitore di cattura, che il servizio conserva e mostra, e le sequenze di mosse, che esso conserva separatamente per ciascun gioco.

Ciò che è stabilito, e vale per tutti i track che producono o ricevono esemplari, è la politica ufficiale sui dati alterati: fra le sanzioni compare la sospensione dell'accesso a Home, e l'eccezione per chi possiede dati alterati senza intenzione non copre chi si rivolge deliberatamente a un servizio di generazione.

## Le quattro domande, tutte risposte il 2026-09-01

Il canale è stato letto su consegna dell'utente e i suoi pannelli contenevano per esteso ciò che si cercava. Il servizio è attivo. Opera su cinque titoli dell'ottava e della nona generazione, con un comando di richiesta per titolo e attese nell'ordine dei decimi di minuto. Il nome dell'allenatore non è più fisso, contro quanto la fonte più vecchia affermava, e viene preso da chi richiede: cade il criterio di riconoscimento più economico, mentre non cade nulla di ciò che riguarda la storia dell'esemplare. E la copertura è delle generazioni recenti, che rende il track complementare ai due che coprono le antiche e non alternativo.

## Prossimo passo concreto

Non è di lettura e non è dell'agente. Le due verifiche che restano si fanno su un esemplare ricevuto, cioè dopo avere compiuto uno scambio, e compierlo ricade nella decisione di perimetro aperta: sono descritte e non eseguibili finché quella decisione non è presa. Sono se un esemplare ricevuto superi il controllo di conformità della comunità, e quale marchio di origine porti.

La medesima misura risolve una tensione che il track ha lasciato aperta ed è più interessante di entrambe le fonti: il servizio dichiara ogni richiesta conforme, la fonte di quarto livello afferma che un esemplare che non possa esistere senza essere passato dal deposito viene segnalato, e le due cose non stanno insieme nel caso dei leggendari. Nessuna delle due parti è disinteressata, quindi la si decide misurando.

## Decisioni aperte

Se ricevere esemplari da un servizio di generazione, sapendo che la clausola sull'assenza di intenzione non si applica a chi li richiede consapevolmente. È della stessa famiglia della decisione aperta sul track dell'esecuzione di codice, e conviene prenderle insieme perché espongono il medesimo account.

Se la regola sui salvataggi di terze parti si applichi a un esemplare ricevuto per scambio. Non si applica in modo automatico, perché non si tratta di importare un salvataggio, e proprio per questo va decisa e non dedotta.

## Evidenze e materiale locale

Nulla di locale al momento. Se in futuro arrivassero esemplari, valgono le regole già stabilite: nessun dump e nessun salvataggio nel repository, e la sintesi con l'attribuzione nel registro delle fonti.
