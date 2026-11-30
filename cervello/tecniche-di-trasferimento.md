# Scambio, collegamento ed esecuzione di codice

Questa nota riunisce i modi in cui un Pokémon passa fra console o fra una console e un computer, e la tecnica di esecuzione di codice che usa lo stesso cavo come vettore. Le parti sono [[#Scambio e collegamento fra console]], [[#L'esecuzione di codice come tecnica e come via di generazione]].

## Scambio e collegamento fra console

Lo scambio è il modo in cui due giochi, o un gioco e un computer, si passano un Pokémon: il cavo Link per Game Boy e Game Boy Advance, il multiboot per far eseguire un programma a una console senza cartuccia, il wireless locale per le console moderne, e gli scambi dentro HOME. Nel progetto serve a tre scopi diversi: il ponte fra generazioni su hardware originale, lo scambio fra GBA e Switch, e le sfide di scambio dell'app.

### Come funziona

Il cavo Link è un'interfaccia seriale sincrona a un byte per volta, e ogni trasferimento è uno scambio: il byte che esce e quello che entra attraversano lo stesso registro a scorrimento, per cui non esistono richieste e risposte ma sequenze concordate, con un byte di riempimento quando non c'è nulla da dire (`docs/08-cavo-link.md`). Per il ponte serve il cavo del Game Boy Color e non quello Advance, perché a decidere è il gioco di generazione 1 o 2; il programma lato Advance arriva col multiboot, una modalità che riceve un programma dal cavo e lo esegue in RAM (`docs/10-multiboot-hardware.md`).

Per la Switch il protocollo è LDN, il wireless locale di Nintendo, a metà fra rete di infrastruttura e rete ad-hoc. Un computer può prendere il posto della seconda console usando due interfacce sulla stessa radio, una come punto di accesso per i frame di gestione e una in modalità monitor per i dati; il requisito reale è il driver del chip e non il nome commerciale della scheda. Il demone `ldnd` sposta la procedura su Windows portandosi dietro lo stack wireless di Linux compilato come libreria (`docs/11-wireless-locale-e-ponte-switch.md`, scritto dalla lettura del canale di supporto del 2026-08-26).

Dentro HOME e nei giochi del 3DS gli scambi sono un'altra cosa: le sfide di coppia della scheda «Trades» e gli scambi in gioco, esemplari consegnati da un personaggio in cambio di un altro, che portano allenatore e soprannome altrui. `pokedex-home-completo/CENSIMENTO-SCAMBI.md` li conta dalle tabelle del verificatore: 238 voci e 233 distinte su 152 specie (valori del documento generato, non datati nel testo letto); di 46 la fonte scrive il valore di personalità.

### Che cosa conta qui

La tabella di connettività della comunità (aggiornata il 2026-10-07, post del 2026-10-08) dice quali giochi scambiano con quali, con frecce a senso unico, bidirezionali, con restrizioni o bloccate per regione e lingua (`pokedex-home-completo/CONNETTIVITA-HOME.md`). Il track GBA-Switch è una ricerca conclusa e un proof of concept non allestito: la scheda del track dice nessun ambiente e nessun repository clonato, e che non è una via verso HOME. Per Bank, gli esemplari che esistono nei giochi del 3DS e servono solo per essere scambiati passano in un giro 18, con entrambe le metà di ogni coppia (ADR-145, ADR-146).

## L'esecuzione di codice come tecnica e come via di generazione

L'esecuzione di codice arbitrario (ACE) è la deviazione del flusso di un gioco verso dati scelti dal giocatore, che il processore esegue come programma. Su Game Boy e Game Boy Advance è particolarmente potente perché non c'è separazione fra memoria eseguibile e memoria dati, né un sistema operativo sotto. Nel progetto ha due usi distinti: come meccanismo del ponte fra generazioni, dove serve a rimuovere un esemplare dal salvataggio di partenza, e come possibile via di generazione, dove scrive i byte di un esemplare direttamente nel salvataggio (`poke-ace/poke-ace.md`, track aperto il 2026-08-31).

### Come funziona

La primitiva descritta in `docs/09-esecuzione-codice.md` passa dal cavo Link: la lista degli indici di specie di una squadra è terminata da un byte 0xFF e il gioco la scorre finché non lo trova; una squadra ricevuta senza terminatore fa proseguire la scrittura dei nomi oltre il buffer, fino all'area dello stack e a un indirizzo di ritorno. Chi controlla quei byte controlla la macchina, comprese la SRAM della cartuccia e la porta seriale. Per la terza generazione la comunità usa programmi di piccolo formato, installati dentro il gioco, che permettono di scrivere assembly ed eseguirlo, più strumenti per ispezionare la memoria; lo Studio 08 del 2026-09-09 elenca i codici già scritti e i vincoli d'uso dichiarati dalla fonte.

I byte prodotti possono essere identici a quelli autentici: struttura documentata, cifratura e checksum calcolabili, metodo di generazione noto evento per evento. La differenza sta nella storia, perché HOME conserva sul proprio lato la via da cui un esemplare è entrato e, a parità di dati, non è garantito che sia indistinguibile (`poke-ace/STUDIO-01-ace-e-legalita-in-home.md`). Il confronto fra il costruttore di esemplari della comunità e il metodo ricostruito dal track degli eventi concorda sui dati (ADR-023, 2026-09-01), quindi la scelta fra via lenta e via rapida è interamente di provenienza.

### Che cosa conta qui

Il punto che governa il track è la legittimità, non la tecnica. Secondo la scheda del track, al 2026-11-30 la verifica pratica è possibile dal 2026-10-07 ma non è eseguita, perché dipende da una decisione dell'utente: il rischio dichiarato dal titolare del servizio non è la cancellazione dell'esemplare ma la sospensione dell'accesso a HOME, e la decisione va presa prima di usare la tecnica sull'account che custodisce la collezione, non dentro un altro lavoro. I tre verificatori e la distinzione fra legale e legittimo sono in [[provenienza-ed-eventi#Legalità e provenienza degli esemplari|legalita-e-provenienza]]. Non c'è codice nel track e probabilmente non ce ne sarà: gli strumenti sono mantenuti dalla comunità.

Il perimetro è quello dell'hardware posseduto: la tecnica opera su dati di un salvataggio proprio, ma il suo esito attraversa un servizio di terzi le cui condizioni vietano i dati alterati.

## Decisioni

Scambio e collegamento fra console: ADR-012 per il track LDN, ADR-015 per cui gira su Windows, ADR-096 per le risposte sugli scambi in gioco, ADR-145 e ADR-146 per il giro degli scambi. Testo in [[decisioni]].

L'esecuzione di codice come tecnica e come via di generazione: ADR-050 tratta come chiusa una via aperta ma impercorribile entro la scadenza; ADR-113 colloca le fonti RNG nel track ACE; ADR-023 per il confronto dei metodi. Testo in [[decisioni]].

## Collegamenti

Nel cervello: [[collezione-e-sfide]], [[catena-verso-home]], [[hardware]], [[cartucce-e-giochi]], [[provenienza-ed-eventi]], [[formati-e-cifratura]], [[metodo]].

Documenti e sottoprogetti: [[gba-switch-pokemon-trading]], [[pokemon-gen12-gen3-bridge-original-hardware]], [[poke-automation-study]], [[08-cavo-link]], [[10-multiboot-hardware]], [[11-wireless-locale-e-ponte-switch]], [[pokedex-home-completo/CENSIMENTO-SCAMBI]], [[pokedex-home-completo/STUDIO-07-scambi-in-gioco-e-incontri-condizionati]], [[poke-ace]], [[09-esecuzione-codice]], [[pokedex-home-completo/STUDIO-08-esecuzione-di-codice-e-manipolazione-del-generatore]].
