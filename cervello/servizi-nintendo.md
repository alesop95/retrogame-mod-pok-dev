# I servizi Nintendo: Bank, HOME e Transporter

Questa nota riunisce i tre servizi Nintendo che stanno lungo la catena verso il deposito: Pokémon Bank, che chiude il 2027-02-26, Pokémon HOME, dove tutto deve arrivare, e Poké Transporter, che il progetto non attraversa. Le parti sono [[#Pokémon Bank]], [[#Pokémon HOME]], [[#Poké Transporter]].

## Pokémon Bank

Pokémon Bank è il servizio a pagamento del 3DS che fa da unico passaggio fra i giochi di sesta e settima generazione e Pokémon HOME: scambia nei due sensi con X, Y, Rubino Omega, Zaffiro Alpha, Sole, Luna, Ultrasole e Ultraluna, e verso HOME il percorso è a senso unico e richiede il piano Premium di HOME. Per il progetto è la scadenza che comanda: chiude il 2027-02-26 alle 12:00 ora del Giappone (25 febbraio alle 19:00 del Pacifico, ROADMAP del 2026-10-05), e tutto ciò che deve essere in HOME con provenienza anteriore all'ottava generazione deve esserci prima.

### Dove sta

Sta sul 3DS ([[hardware#Il Nintendo 3DS modificato|console-3ds]]). Il conto di ciò che è passato sta in HOME e nel registro `pokedex-home-completo/COPIE-PER-HOME.md`; il controllo di completezza prima della chiusura è `pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK.md`, generato da `tools/controllo-prima-di-bank.py` (fatto il 2026-11-25, ADR-142).

### Come si usa

Dopo il ripristino della copia in gioco e la rilettura, il proprietario apre Bank, controlla che i Pokémon vi siano e li sposta verso HOME. Se Bank o HOME rifiutano o segnalano un Pokémon ci si ferma senza ripetere e si riferisce quale e con quale messaggio, per confrontarlo con il giudizio di PKHeX. Il totale in HOME che segue ogni giro è scritto prima, e il proprietario lo legge dall'app.

### Che cosa conta

Il limite di assistenza su Bank e Transporter, in vigore dal 2026-08-25, è stato tolto dal proprietario il 2026-11-17 (ADR-132), quando Bank dava errore nel giro 14: oggi l'agente diagnostica gli errori come ogni altro passo, con sola lettura prima di ogni scrittura, riserve e rilettura, senza toccare salvataggi di terzi senza ADR. Errori incontrati: 006-0112 il 2026-11-09 (giro 4, poi il server si è bloccato per una sessione interrotta) e il 2026-11-17 (giro 14), da quel giorno diagnosticato. Dopo la chiusura non si può più depositare, quindi le sfide dell'app che dipendono da Bank (47 controllate, tutte coperte dalle copie) e i fiocchi e le sfere che non si ottengono più giocando (63 e 82) vanno chiusi prima. Restano fuori da Bank: il giro 18 va portato il 2026-11-30, la ridatazione dei 1964 è rimandata alla fine (ADR-143), le Alfa di Z-A e gli eventi di Scarlatto e Violetto sono dopo Bank (ADR-142, ADR-144). Il rischio di usare salvataggi di terzi con Bank è una scelta del proprietario (ADR-124).

## Pokémon HOME

Pokémon HOME è il deposito dove il progetto vuole tutte le 1025 specie con le forme alternative e gli esemplari da distribuzione, prima che Bank chiuda il 2027-02-26: è l'obiettivo dichiarato e il fuoco corrente è il track `pokedex-home-completo`. HOME scambia nei due sensi con i giochi per Switch (Let's Go, Spada e Scudo, Diamante Lucente e Perla Splendente, Leggende Arceus, Scarlatto e Violetto, Leggende Z-A, Champions) e riceve a senso unico da Bank, da Pokémon GO e da Rosso Fuoco e Verde Foglia per Switch.

### Dove sta

Sta nell'app per Switch o per telefono, e il proprietario legge il totale «All Pokémon» e lo fotografa. Il conto di ogni movimento è tenuto in `pokedex-home-completo/ESEMPLARI-DA-GO.md` e nei registri di giro; il catalogo vivente di tutto HOME è lo stampabile, in inglese e in ordine cronologico (ADR-139). I doni di HOME sono in `DONI-HOME.md`.

### Come si usa

Dopo ogni giro il proprietario guarda in HOME, senza spostare niente, che il totale sia quello scritto prima e che il primo e l'ultimo Pokémon nuovo siano quelli del controllo a vista. Le sfide dell'app che chiedono Bank o scambi sono elencate in `SFIDE-BANK.md` e `sfide-home-scambi-20261126.json` (47 sfide di Bank, tutte coperte al 2026-11-26; 51 sfide di scambio di coppia, 20 con entrambe le metà nei giochi del 3DS). La liberazione dei vecchi esemplari sostituiti da versioni conformi si fa con un elenco stampato da `tools/elenco-da-liberare.py`.

### Che cosa conta

Stato al 2026-11-30 (indice): HOME a 8554, cioè 8557 dopo il giro 17 del 2026-11-26 meno i tre «ウッツ?» liberati; restano da liberare 996 voci; il giro 18 è pronto. Il piano Premium è attivo dal 2026-10-01. Il proprietario ha liberato 996 voci il 2026-11-17 portando HOME da 7221 a 6225 con l'elenco già stampato, e il giro 15 del 2026-11-24 ha dato 7825 prima della liberazione e 6829 dopo; il numero da liberare cambia a ogni giro e si legge sempre dal registro. La tabella di connettività della comunità (aggiornata il 2026-10-07) non è una fonte ufficiale e le sue frecce vanno riviste sull'originale. Regole che toccano il progetto: Pikachu Cosplay, Pichu Spunzorecchio e le fusioni di Kyurem e Necrozma non si spostano; un solo esemplare per specie ottenibile una volta per salvataggio passa da Rosso Fuoco e Verde Foglia per Switch. Gli esemplari arrivati a Bank dai salvataggi di terzi sono una scelta accettata (ADR-024). I Pokémon della Grotta Mutevole non arrivano mai in HOME (ADR-134).

## Poké Transporter

Poké Transporter è l'applicazione del 3DS che porta in Bank i Pokémon delle riedizioni su Console Virtuale di prima e seconda generazione, con un ramo giapponese e uno coreano separati; il Trasferimento di quinta generazione è un'altra cosa, di nome simile. Nella catena di questo progetto non è un passaggio: dal 2026-09-30 gli esemplari di prima e seconda generazione si convertono con la libreria di PKHeX nel formato di settima e si scrivono direttamente in un salvataggio di Luna o Ultrasole (ADR-092), senza attraversare né il Transporter né il Parco Amici.

### Dove sta

Sul 3DS ([[hardware#Il Nintendo 3DS modificato|console-3ds]]), accanto a Bank. Il progetto non ne tiene copie né salvataggi propri.

### Come si usa

Non si usa per i lotti. Lo si prende in considerazione solo per capire che cosa farebbe il gioco vero: la libreria giudica gli esemplari anche con la condizione che restino conformi dopo il passaggio del Transporter verso una console europea, o giapponese per le voci giapponesi, e `PK2.ConvertToPK7` è la funzione della libreria che riproduce la conversione di seconda generazione.

### Che cosa conta

Il Transporter legge solo la Console Virtuale, non le cartucce dell'epoca: per questo i 117 doni dell'epoca delle cartucce non arrivano in HOME (il controllo del 2026-11-25 li conta fra i 148 doni dell'epoca Game Boy) e restano per le cartucce Rosso e Argento (ADR-117). Non porta lo strumento tenuto, quindi la Baccamiracolo del Celebi non lo attraversa (ADR-151). Cambia luogo, data, soprannome e punti esperienza dei Pokémon che passano, e il luogo d'incontro è una costante per generazione di partenza (Kanto o Johto); da qui nasce la geolocalizzazione dei 28 esemplari della Console Virtuale nel salvataggio (ADR-120). I 12 esemplari giapponesi scritti in un salvataggio di console americana cadono per il blocco di regione. Come per Bank, il limite di assistenza non vale più dal 2026-11-17 (ADR-132). Una tabella della comunità del 2026-10-07 lo dà a senso unico verso Bank e dice che il Parco Amici, il Trasferitore e il Transporter non servono più ai lotti (`CONNETTIVITA-HOME.md`).

## Decisioni

Pokémon Bank: ADR-092, ADR-117, ADR-120, ADR-132, ADR-142, ADR-143, ADR-145, ADR-146, ADR-148.

Pokémon HOME: ADR-096, ADR-127, ADR-128, ADR-139, ADR-140, ADR-142, ADR-143, ADR-145, ADR-146.

Poké Transporter: ADR-092, ADR-117, ADR-120, ADR-132, ADR-151.

## Collegamenti

Nel cervello: [[cartucce-e-giochi]], [[hardware]], [[catena-verso-home]], [[collezione-e-sfide]], [[giri-verso-home]], [[pending]], [[formati-e-cifratura]], [[provenienza-ed-eventi]], [[decisioni]].

Documenti e sottoprogetti: [[pokedex-home-completo/CATENA-DI-TRASFERIMENTO]], [[pokedex-home-completo/CONNETTIVITA-HOME]], [[pokedex-home-completo/SFIDE-BANK]], [[pokedex-home-completo/ROADMAP]], [[pokedex-home-completo/DONI-HOME]].
