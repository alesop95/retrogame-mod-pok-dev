---
generated-from-commit: 26909c4
generated-from-branch: main
generated-date: 2026-08-24
covers-paths:
  - gba-switch-pokemon-trading/
last-verified-commit: cb0db5f
stato: ricerca conclusa, codice non iniziato, nessun ambiente allestito; il proprietario non ha Rosso Fuoco e Verde Foglia per Switch (2026-11-25), e verso HOME la via vale solo per esemplari d'origine Rosso Fuoco o Verde Foglia (correzioni del 2026-12-23)
---

# Sottoprogetto: trading wireless locale fra PC e Nintendo Switch

Lo stato canonico di questo track è questo file, insieme alla riga che lo riguarda in `memory/index.md`. La sezione 14 dell'handoff, che dal 2026-11-23 sta in `archivio/handoff/gba-switch-pokemon-trading/` (ADR-137), propone un prompt di ripartenza scritto per una chat: resta come storico, la precedenza è qui. La cartella `gba-switch-pokemon-trading/` contiene ora soltanto la pagina `gba-switch-pokemon-trading.md`, dal 2026-11-30 al posto del `README.md` (ADR-153).

Obiettivo: far comunicare un PC con una Nintendo Switch tramite LDN, il protocollo wireless locale proprietario di Nintendo, per eseguire uno scambio di Pokemon con una copia di FireRed o LeafGreen in esecuzione sulla console. Il PC simula la seconda console. È un proof of concept dimostrativo, non un tool finito.

## Dove siamo

Fase di ricerca conclusa, nessun ambiente allestito e nessun repository clonato. Sono identificati i due progetti su cui il lavoro si appoggerebbe: `kinnay/LDN`, la libreria Python del protocollo, e `tornadus/frlg-ldn-trade`, il proof of concept che la usa per il trade. Il funzionamento lato gioco dipende dalla decompilazione comunitaria `pret/pokefirered`, quindi un aggiornamento del gioco sulla console potrebbe romperne la compatibilità.

Questo track ribalta il presupposto con cui era stato aperto: non è una via verso Pokemon Home né una sovrapposizione con il track 3DS, come si era ipotizzato quando la cartella era vuota. È un lavoro di rete e di reverse engineering, ed è destinato a produrre software vero, dopo il ponte fra generazioni che già lo è; al 2026-11-30 la ricerca è conclusa e i sorgenti dei due repository non sono ancora letti.

## Prossimo passo concreto

Clonare i due repository e leggere il codice di `frlgtrade.py` e del pacchetto `ldn`, che nessuno ha ancora aperto: l'handoff è costruito su README e metadati, non sul sorgente. Da lì si colmano le lacune della sezione 13.

## Vincolo che condiziona tutto

Serve una scheda Wi-Fi che supporti la modalità monitor, e la scelta è il fattore critico dichiarato: le schede USB esterne di fascia adatta risultano affidabili nei test degli autori, mentre alcune schede interne moderne sono fino alla metà più lente e soggette a deadlock. Prima di allestire qualsiasi cosa va accertato quale scheda è disponibile su questa macchina, perché da quella risposta dipende se il track è praticabile o no.

## Materiale ora letto

Le due fonti portanti del track sono state lette per la prima volta. La libreria di kinnay richiede Linux con Python 3.12 o successivo, il privilegio `CAP_NET_ADMIN`, l'arresto di NetworkManager e hardware wireless capace di ricevere e trasmettere action frame in modalità monitor. La specifica del protocollo non sta nel suo README ma nel wiki di NintendoClients, che documenta l'action frame vendor-specific trasmesso ogni 100 millisecondi con OUI 00:22:AA, i canali 1, 6 e 11 in banda 2.4 GHz, la struttura dell'advertisement campo per campo, i tre livelli di cifratura e la derivazione delle chiavi dalle chiavi di console, la sequenza di connessione con i suoi timeout e l'assegnazione degli indirizzi nella forma 169.254.X.Y.

Il proof of concept di tornadus richiede Python 3.12 o successivo, la libreria di kinnay, le chiavi della console e una scheda Wi-Fi compatibile, e opera facendosi passare per un giocatore che si collega come leader mentre la console avvia lo scambio dal Direct Corner. La logica sta in `frlgtrade.py` con la cartella `frlgsim/`, e i Pokemon si scambiano nei formati `.pk3` in chiaro e `.ek3` cifrato.

Sulla domanda che blocca il track la risposta è arrivata, ed è in due parti. La prima: questa macchina è un computer fisso senza alcuna interfaccia Wi-Fi, quindi la scheda non c'è e non va accertata, va procurata. La seconda: oltre alla lista del progetto, che dichiara affidabili ALFA AWUS036ACHM e Realtek RTL8821CE e poco affidabile AMD RZ616, esiste una testimonianza di campo nel canale di supporto del server Pokemon Multiplayer Research, dove un utente dichiara che il TP-Link AC600 funziona bene e che al contrario una Intel Pro Wireless 5100 AGN integrata non funziona.

La lettura integrale di quel canale, fatta il 2026-08-26, ha corretto la premessa su cui poggiava la riserva registrata qui prima, ed è la correzione più utile di questa scheda. Si era scritto che l'Archer T2U Nano monta un RTL8811AU il cui supporto alla modalità monitor passa da un driver fuori albero. La testimonianza positiva riguarda invece l'Archer T2U Plus, e chi l'ha fatto funzionare su Linux Mint dichiara di non avere installato alcun driver custom e riporta il proprio dispositivo come `driver: rtw_8821cu`, cioè un chip RTL8821CU servito dal driver in albero `rtw88`. Il nome commerciale AC600 copre quindi chip diversi, e ciò che decide non è il nome ma la coppia di identificatori USB e il modulo del kernel che li reclama. La ricerca nel canale con il filtro `8811` non restituisce alcun risultato: sul chip che si credeva montato non esiste alcuna testimonianza, né positiva né negativa.

Il primo passo materiale su questo track è quindi diventato più semplice ed economico di quanto sembrasse. Non serve comprare nulla per sapere se l'adattatore in mano sia adatto: basta collegarlo e leggere il suo identificatore USB, e da quello ricavare il chip e il driver. Se è un chip della famiglia servita da `rtw88` la strada è aperta; se è un RTL8811AU si resta nell'incertezza documentata e conviene procurare uno dei modelli dichiarati affidabili.

## La via Windows, che cancella la tensione di piattaforma

Il fatto più importante emerso il 2026-08-26 è che questo track non richiede necessariamente Linux, e quindi la tensione con il track dello Smeraldo, che richiede Windows per PKHeX, non è più una decisione da prendere. Esiste una seconda implementazione, il demone `ldnd`, che gira su Windows senza macchina virtuale: collega il kernel Linux come libreria statica dentro un eseguibile costruito con MinGW, riceve l'adattatore USB attraverso WinUSB e gli fa caricare i driver e il firmware di Linux. Il meccanismo, il suo prezzo e i suoi guasti tipici sono descritti in `docs/11-wireless-locale-e-ponte-switch.md`.

Ne discendono tre conseguenze operative. La prima è che le due implementazioni non hanno la stessa compatibilità hardware, verificato sul campo da un utente il cui adattatore funziona con quella Windows e non con quella Linux, e la ragione è che quella Windows scavalca gestore di rete e driver di sistema. La seconda è che la via Windows funziona soltanto con adattatori USB, mentre su Linux va bene anche una scheda interna se il suo driver collabora. La terza è che, dopo avere riassegnato il dispositivo a WinUSB con Zadig, quello non funziona più come scheda di rete ordinaria, quindi serve un altro accesso a internet su quella macchina.

## Il ponte verso il Game Boy Advance, e il legame con l'altro track

Questo track e quello del ponte fra generazioni non sono paralleli come si credeva: si toccano, e il punto di contatto è dichiarato dall'autore del progetto. Il Wireless Adapter del Game Boy Advance non è un dispositivo 802.11 ma un progetto interamente proprietario, quindi nessuna scheda Wi-Fi potrà mai parlare con un Game Boy Advance, e la via che l'autore indica per quel tratto è un microcontrollore che si finge quel dispositivo. È parola per parola l'opzione D di ADR-008, e nel canale compare la fotografia di una catena funzionante descritta come Game Boy Advance, adattatore wireless finto costruito su misura, progetto LDN e Nintendo Switch.

Nello stesso canale si chiude anche il punto che questa scheda teneva aperto sul rapporto con il GBxCart RW: l'autore dichiara di distribuire strumenti e non dati, e indica il GBxCart RW o il GB Operator come il modo di ottenere i propri salvataggi da cartuccia fisica per produrre le strutture `.pk3` di partenza. È quindi lo stesso apparecchio del track Smeraldo, e la fase in cui entra è la preparazione dei dati; chi lavora su copie proprie in emulazione non ha bisogno di hardware.

Un ultimo elemento, che vale come rischio e non come opportunità: l'emulatore sulla console riproduce il Wireless Adapter in emulazione di alto livello, dove risulta sempre collegato, e non riproduce il cavo Link. Verso un gioco di generazione 3 su Switch non esiste quindi alcuna via che passi dal cavo.

## Un vincolo di gioco che nessuna documentazione dichiarava

Il giocatore simulato dal computer, nella configurazione predefinita, non ha il Pokedex nazionale, e finché non lo ha il gioco rifiuta lo scambio di molte specie. Chi lo ha scoperto ha modificato il codice del giocatore simulato imponendo il valore `0x0F` alle sue flag di progressione. Per un ponte che porta esemplari dalle generazioni 1 e 2 questo è centrale, perché sono precisamente le specie fuori dalla prima regione a essere rifiutate, e un fallimento per questa ragione somiglierebbe a un errore di formato senza esserlo. Va registrato anche che, per testimonianza di un utente, gli oggetti tenuti non passano nello scambio.

## Da verificare prima di pianificare

La domanda sulla disponibilità di Rosso Fuoco e Verde Foglia su Switch è risolta: il repository del proof of concept dichiara il supporto a Switch e Switch 2, la procedura richiede di aver sbloccato la sala degli scambi con venti o quaranta minuti di gioco, e la decompilazione `pret/pokefirered` comprende il port per Switch. Il presupposto del track esiste quindi già. Resta aperto, come dato di terzi non verificato sul sorgente, che anche Rubino e Zaffiro riceveranno il supporto al Wireless Adapter, cosa che un partecipante dichiara di avere dedotto ispezionando il binario dell'emulatore.

## Decisioni aperte

Superato da ADR-015 e dalla sezione sulla via Windows qui sopra: la riga seguente, scritta prima, dava come aperta una decisione che non lo è più. Serve Linux, e l'handoff propone una chiavetta avviabile con Linux Mint. Questo mette il track in tensione con quello dello Smeraldo, che richiede Windows 11 per PKHeX: va deciso se convivono sulla stessa macchina in dual boot o live USB, o se si separano. La tensione è decaduta, perché il demone `ldnd` porta lo stack su Windows con un adattatore USB; resta aperta soltanto la scelta dell'adattatore.

Restano da chiarire le discrepanze registrate nella sezione 13 dell'handoff. Due sono state superate dalle letture successive: la versione di Python richiesta è la 3.12 o successiva per entrambe le fonti lette (sezione «Materiale ora letto»), e FireRed gira sulla console come port per Switch, con il Wireless Adapter riprodotto in emulazione (sezione «Da verificare prima di pianificare» e sezione sul ponte verso il Game Boy Advance). Resta aperta la scheda Wi-Fi usata nella dimostrazione.

Il rapporto con il GBxCart RW non era spiegato dal materiale dell'handoff: l'apparecchio compare fra i requisiti ma non è detto in quale fase entri. Il punto è stato chiuso dopo (sezione sul ponte verso il Game Boy Advance): serve alla preparazione dei dati, cioè ai salvataggi da cartuccia fisica da cui ricavare i `.pk3`, ed è lo stesso lettore del track Smeraldo.

## Perimetro

Le `prod.keys` della console sono materiale di chiave proprietario, si estraggono solo da una console modificata e non sono redistribuibili. Sono escluse dal version control dal blocco dedicato del `.gitignore`, insieme ai file di dati `.pk3`, e valgono le stesse cautele del materiale di chiave del 3DS descritte in `design-and-security.md`.

## Procedura del proof of concept, travasata dall'handoff il 2026-11-23

La procedura viene dal README del proof of concept. Sulla Switch si avvia lo scambio al Direct Corner come capo sessione. Si lancia lo script; può servire più di un tentativo. Si approva la richiesta di «EMU» e ci si sposta sulla sedia sinistra; il movimento può laggare. Si sceglie il Pokémon da cedere e si conferma, e questo consegna il secondo membro simulato. Tornati al menu, si annulla lo scambio e si esce. Il Pokémon ceduto finisce in `output.pk3`. Il comando è `sudo -E ./venv/bin/python frlgtrade.py --live -o output.pk3 PARTY1.pk3 PARTY2.pk3`. Si aggiunge `--verbose` per il log, `--keys` per un percorso delle chiavi diverso da quello predefinito e `--phy` per scegliere la scheda di rete. Gli altri flag sono sperimentali e non si usano. Non si esegue senza aver risolto prima la questione delle `prod.keys` (`hardware-and-perimeter.md`).

Se qualcosa si blocca: dopo un crash dello script la scheda può restare in modalità monitor o AP e impedire un riavvio pulito. Si terminano i processi Python (`sudo killall python3 python python3.12`) e, a fine uso, si riavvia NetworkManager (`sudo systemctl start NetworkManager`). Il README dichiara un uso intensivo di strumenti di IA nello sviluppo, guidato dall'autore. Gli autori di `kinnay/LDN` rimandano i guasti comuni alla loro pagina «Common Issues».

## Evidenze e materiale locale

L'handoff è conservato identico in `archivio/handoff/gba-switch-pokemon-trading/HANDOFF_frlg-ldn-trade.md` dal 2026-11-23 (ADR-137). Non ci sono media. Il codice dei due repository di riferimento non è ancora presente in locale.

## Aggiunta del 2026-09-01: il track è riconosciuto dall'esterno, e siamo più aggiornati della fonte

Nel server della comunità dell'esecuzione di codice, l'autore degli strumenti indica il proof of concept su cui questo track si appoggia come la via alternativa alla propria per portare un esemplare di terza generazione dentro la riedizione per console moderna, osservando che per questa via non serve alcun codice e che il suo costruttore può produrre il file di struttura da trasferire. È una conferma esterna che il track affronta un problema reale e non una curiosità.

Sulla medesima descrizione il progetto è però più aggiornato della fonte, e vale registrarlo perché è il tipo di scarto che si perde: la fonte elenca fra i requisiti Linux, mentre ADR-015 ha stabilito che quel requisito è decaduto, perché esiste un demone che porta lo stack senza fili di Linux su Windows. Una fonte di quinto livello resta ferma al momento in cui è stata scritta, e su un dominio che si muove questo è il modo normale in cui invecchia.

## Aggiunta del 2026-09-28: la via esiste già come prodotto di terzi

Il video di Kevdog Plays del 2026-09-24, letto dalla trascrizione e registrato in `SOURCES.md`, mostra un Rosso Fuoco su un GBA SP reale che scambia con Rosso Fuoco su una Switch 2 non modificata. La catena è un adattatore GB-Link sul cavo Link collegato al PC, una pagina web (`link-switch.gblink.io`) che pilota una scheda ESP32-S3 con un firmware bridge, e la scheda che entra nella sessione LDN della Switch al posto della scheda Wi-Fi in modalità monitor. Serve caricare nella pagina le `prod.keys`; esiste anche una modalità dal PC con file `.pk3`, senza GB-Link. Crediti dichiarati Starlark, raf5376 e Lorenzooone, firmware `github.com/GB-Link/GBLink-Firmware`. È la realizzazione del microcontrollore indicato come via per il tratto GBA, e toglie il vincolo della scheda Wi-Fi descritto sopra.

Due riserve prima di adottarla. La prima riguarda il perimetro: per `rules/hardware-and-perimeter.md` le `prod.keys` non si caricano su un servizio di terzi, quindi va verificato sul sorgente della pagina e del firmware se restano nel browser e sulla scheda o se partono verso un server. La seconda riguarda la portata: lo scambio con Rubino, Zaffiro e Smeraldo reali è solo promesso per un video successivo, quindi per le cartucce di Hoenn non è dimostrato. Per HOME la via vale dalla terza generazione in poi e dipende dal collegamento di Rosso Fuoco e Verde Foglia per Switch a HOME annunciato per ottobre 2026 (`memory/index.md`); non cambia la scadenza di Bank per la prima, seconda, quarta e quinta generazione.

## Correzioni del 2026-12-23: ciò che la sezione sopra non registrava

La sezione del 2026-09-28 resta com'era, e queste correzioni la superano per quanto dicono. La prima riguarda il sottodominio. Il 2026-10-05 il progetto ha letto con curl, HTTP 200, anche `https://switch.gblink.io`, che è un indirizzo diverso da `link-switch.gblink.io` citato sopra, e la lettura sta in `SOURCES.md` ma non era mai arrivata in questa scheda. Secondo il testo della pagina, e non secondo una lettura del sorgente, la pagina scambia e lotta con Rosso Fuoco e Verde Foglia per Switch partendo da un GBA reale o da file `.pk3`, invia al gioco per Switch carte di dono segreto, aggira il requisito del Pokédex Nazionale, e passa alla scheda ESP32 quattro chiavi di `prod.keys` via USB senza caricarle in rete. Il video di Papa Jefé letto lo stesso giorno dalla trascrizione (`SOURCES.md`) mostra uno scambio riuscito da Rubino su GBA verso una Switch 2, ed estrae le chiavi con Lockpick_RCM da una Switch modificata. Il supporto alle cartucce di Hoenn quindi non è più soltanto promesso: lo mostra un video, con uno scambio da Rubino, mentre la pagina parla soltanto di un GBA reale senza nominare i giochi, e il sorgente resta da leggere. La riserva sulle `prod.keys` resta intera, perché nessuno ha ancora verificato sul firmware che le chiavi restino sulla scheda: è aperta all'agente nel registro, voci 253 e 384, insieme alla domanda se valgano le chiavi di una Switch qualunque o solo quelle della console che esegue il gioco. Che le chiavi possano venire dalla Switch del primo modello del track `switch-modding` è un'inferenza dell'agente, che nessuna delle due schede ha verificato, e le cautele di `rules/hardware-and-perimeter.md` valgono comunque.

La seconda riguarda il collegamento con HOME, che sopra è dato come annunciato: è avvenuto il 7 ottobre 2026 con la versione 4.1.0 di HOME (`pokedex-home-completo/STRATEGIA-SWITCH.md`). La terza riguarda la portata verso HOME, che la frase «per HOME la via vale dalla terza generazione in poi» sopravvaluta. La pagina «Pokémon HOME» di Bulbapedia, revisione 4692055 del 2026-12-21, trascritta nella sezione «Un'aggiunta da un'altra fonte» di `pokedex-home-completo/CONNETTIVITA-HOME.md`, dice che HOME non riceve da quelle versioni gli esemplari con un gioco d'origine diverso da Rosso Fuoco o Verde Foglia, con un luogo d'incontro a Hoenn, catturati in Dive Ball o in Premier Ball, con un fiocco ottenibile solo a Hoenn o a Orre, o con statistiche gara o lustro aumentati, né le specie che quelle versioni non danno normalmente. Per HOME la via serve quindi solo agli esemplari d'origine Rosso Fuoco o Verde Foglia che rispettano questi limiti; quelli di Rubino, Zaffiro, Smeraldo, Colosseum e XD arrivano in Rosso Fuoco su Switch ma non passano in HOME, e per loro resta Bank.

La quarta è una condizione e non una decisione: il registro delle pendenze dice dal 2026-11-25 che il proprietario non ha Rosso Fuoco e Verde Foglia per Switch. Finché non li ha, il lato console di questo track non si può eseguire; nessun acquisto è stato deciso.
