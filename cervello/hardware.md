# Le console e il lettore di cartucce

Questa nota riunisce i tre oggetti fisici su cui poggia il lavoro con hardware in mano: il 3DS modificato, la Switch che il progetto deve ancora procurarsi e il lettore GBxCart RW con FlashGBX. Le parti sono [[#Il Nintendo 3DS modificato]], [[#La Switch per la fase Switch]], [[#Il lettore GBxCart RW e FlashGBX]].

## Il Nintendo 3DS modificato

Il 3DS del proprietario è un Old 3DS XL (non un New 3DS) portato su custom firmware, ed è la console su cui passa quasi tutto il lavoro con hardware in mano: ripristina sulle copie di Rubino Omega, Luna e Ultraluna i salvataggi che il progetto produce al PC, li lascia rileggere dopo il passaggio, ospita Pokémon Bank e Poké Transporter e ha letto con Checkpoint il salvataggio della cartuccia di Diamante. Senza di lei la catena verso HOME non ha il suo tratto centrale, perché Bank esiste solo sul 3DS.

### Dove sta

Il firmware di partenza era 11.17.0-50E. Il custom firmware è boot9strap con Luma3DS 13.4, installato con MSET9 (ADR-007) e poi rimosso; GodMode9 serve a dumpare e a gestire i file, SEEDconv ha generato il file di seed per i titoli 3DS posteriori al 2014, Checkpoint gestisce i salvataggi. La scheda SD è da 32 GB in FAT32. La copia della SD del 2026-09-03 sta sul disco esterno di riserva, in una cartella dedicata, e le copie di Checkpoint portate al PC stanno in `_notes/salvataggi/console/` (vedi [[riserve-dei-salvataggi]]). Le foto delle procedure svolte stanno in `_notes/media/3ds-related/`, presenti sul disco e mai tracciate.

### Come si usa

Il dump di una cartuccia 3DS passa da GodMode9, voce GAMECART, con «Decrypt file» verso la cartella di uscita della SD; quello di una cartuccia DS è diretto, senza decrittazione. Il dump sorgente si copia sul PC prima di cancellarlo dalla SD. Per un giro verso HOME il proprietario fa con Checkpoint la copia di riserva dello stato attuale, ripristina la copia del giro, controlla a vista i box in gioco, esce senza salvare, rifà una copia di rilettura e porta la SD al PC, dove l'agente confronta i byte (sequenza completa in [[pokedex-home-completo/RUNBOOK-PASSO-2|RUNBOOK-PASSO-2]]). Il passaggio dalla copia ripristinata a Bank e poi a HOME lo esegue sempre il proprietario.

### Che cosa conta

Il materiale di chiave console-unica, cioè i file di chiave, i dump della NAND e l'identificatore della SD che ne deriva, non entra in git, non si incolla in chat e non si copia altrove; la cartella dei dati utente della SD dipende da quel materiale e non si sposta su un'altra console. Dumpati con GodMode9: Omega Ruby, Y e Moon. Delle cinque cartucce DS elencate nell'handoff (Diamante, Perla, Platino, Nera 2, SoulSilver) l'unico fatto registrato è il salvataggio di Diamante letto con Checkpoint il 2026-11-17; se qualcuna sia stata dumpata come ROM è da confermare dal proprietario (scheda sub-3ds-modding, verificata il 2026-11-23). Ultraluna risulta installata sulla SD dal 2026-09-30 e il suo salvataggio iniziale è nato da una partita nuova (ADR-124). Il limite di assistenza su Bank e Transporter non vale più dal 2026-11-17. L'emulatore Azahar è rimandato per scelta.

Due errori da non confondere: «The SD Card couldn't be recognized» è dell'avvio online dei giochi e si cura con la pulizia dei contatti; il codice 006-0112 è di Bank, e il 2026-11-09 e il 2026-11-17 ha fermato due giri. Il 2026-11-06 un dump di Luma3DS ha attribuito un arresto all'applet dell'eShop, difetto dell'applet e non dei dati.

## La Switch per la fase Switch

La Switch modificata è un oggetto che il progetto non ha ancora: è l'undicesimo track, aperto il 2026-11-17 con ADR-133, e serve a gestire salvataggi propri e a produrre gli esemplari dei giochi per Switch senza sporcare la memoria interna della console che usa HOME. I lotti che ne vengono si sommano alla collezione e non sostituiscono niente di ciò che è già in HOME. Per ora la nota descrive un progetto di acquisto e non una console.

### Dove sta

Non sta ancora in nessun posto: al 2026-11-17 il proprietario non ha una Switch del primo modello e cerca un esemplare usato. Lo studio con le fonti è in `switch-modding/STUDIO-01-switch-usata-da-modificare.md`, la guida scelta è la NH Switch Guide, letta e salvata in `_notes/fonti/raccolte/switch-modding-2026-11-17/`, e i prezzi indicativi stanno nel livello privato (`_notes/lavoro/switch-prezzi-20261117.md`).

### Come si usa

Il lavoro modificato vivrà sull'emuMMC, così che la memoria interna resti pulita per HOME. Il proprietario cerca gli annunci con le parole e i link della sezione «Come si cercano gli annunci» dello studio e manda all'agente il numero di serie del candidato prima dell'acquisto; l'agente lo confronta con la tabella dei prefissi. Senza saldare si modificano solo le Switch del primo modello (processore Erista) con numero di serie anteriore alla correzione; V2, Lite e OLED chiedono un modchip saldato. La conclusione che per chi non salda la via sensata sia una V1 non corretta è dell'agente, non della guida.

### Che cosa conta

Che cosa serve davvero dalla Switch è ancora aperto: le 19 voci di `ELENCO-PRODUZIONE.md` che si completano su Switch dicono quali giochi servono. Le `prod.keys`, che il track dello scambio LDN chiede di estrarre, sono materiale di chiave console-unica e seguono la stessa regola dei file del 3DS: mai in git, mai in chat. I salvataggi di terzi non si importano. Il resto della fase Switch (doni di HOME che chiedono Leggende Z-A o Rosso Fuoco e Verde Foglia per Switch) dipende da giochi che il proprietario deve dire se possiede, ed è segnato in `DONI-HOME.md` come fase Switch o dopo Bank. È aperta anche la domanda se la console nuova avrà un account Nintendo diverso o lo stesso, con la regola della console principale.

## Il lettore GBxCart RW e FlashGBX

Il GBxCart RW è il lettore USB con cui il progetto legge e scrive il salvataggio delle cartucce Game Boy e Game Boy Advance, ed è l'unico strumento che tocca la memoria delle cartucce di terza generazione e del lotto di prima e seconda. È un v1.4 Pro in variante USB-C, ordinato il 2026-08-18 e arrivato il 2026-09-09; lo si pilota con FlashGBX 5.1, con firmware R42+L14. Ogni salvataggio che oggi sta su Smeraldo, Rubino, Verde Foglia e Zaffiro è passato da qui.

### Dove sta

Il lettore sta sul PC Windows e compare come porta seriale CH340 (i driver sono arrivati da Windows Update il 2026-09-15). FlashGBX è installato nella cartella dei programmi dell'utente e le letture finiscono in `_notes/salvataggi/cartucce/` (vedi [[riserve-dei-salvataggi]]). Il clone di PKHeX e i programmi che giudicano gli esemplari non stanno qui: il lettore porta il file, gli altri strumenti lo interpretano ([[strumenti]]).

### Come si usa

La sequenza ha un ordine che non si cambia ed è scritta passo per passo in `pokedex-home-completo/RUNBOOK-ESTRAZIONI.md`. Si sceglie «Game Boy Advance», mai «Game Boy», e si guarda il LED «Mode»: blu è 3,3 V, rosso è 5 V. Si disconnette, si stacca il cavo, si inserisce la cartuccia a cavo staccato, si ricollega, si ripete la scelta della modalità e il controllo del LED, si preme «Refresh», che legge soltanto, e si controlla il riquadro (titolo, Boot Logo e Header Checksum non rossi, tipo di salvataggio FLASH da 1 Mbit, cioè 128 KiB). Solo dopo il via dell'agente si preme «Backup Save Data», due volte con due nomi, e si confrontano i byte. Per scrivere vale la regola: copia di riserva in due copie, scrittura, nuova lettura e confronto byte per byte.

### Che cosa conta

Non si toccano mai «Write ROM», «Analyze Flash Cart», «Restore from save data file» ed «Erase cartridge save data», e ogni proposta di aggiornamento di programma o firmware si rifiuta (ADR-061, ADR-129): il firmware L15 e la versione 5.2.1, uscita il 2026-11-01, si valutano soltanto prima di una scrittura e su una cartuccia sacrificabile. Una cartuccia di seconda generazione inserita a 3,3 V perde il salvataggio, quindi con Rosso e Argento il LED deve essere rosso prima dell'inserimento. Il lettore non legge le cartucce DS.

Il 2026-11-23 la linea dati D12 era intermittente e la lettura di Verde Foglia dava il Boot Logo non valido; il lettore è stato verificato su Rubino, e il 2026-11-24, dopo una pulizia dei contatti con alcol, Verde Foglia si è letta pulita, quindi il guasto era il contatto della cartuccia (indice, aggiunta del 2026-11-24). L'opzione per ignorare l'intestazione errata non si usa, perché una copia con un contatto parziale sarebbe sporca.

## Decisioni

Il Nintendo 3DS modificato: ADR-007 (MSET9), ADR-005 (nessun dump né salvataggio in git), ADR-024 e ADR-124 (salvataggi di terzi), ADR-129 (estrazione di Diamante con Checkpoint, mai «Restore» sulle cartucce), ADR-132 (limite su Bank tolto), ADR-137 (handoff in archivio).

La Switch per la fase Switch: ADR-133 apre il track e fissa che gli esemplari della fase Switch si sommano ai totali; le regole di [[metodo#Le regole dell'hardware|regole-dell-hardware]] valgono anche qui.

Il lettore GBxCart RW e FlashGBX: ADR-061 (si tiene il firmware L14), ADR-129 (strumenti già provati, due letture e secondo disco), ADR-005 (niente in git).

## Collegamenti

Nel cervello: [[metodo]], [[servizi-nintendo]], [[cartucce-e-giochi]], [[catena-verso-home]], [[decisioni]], [[tecniche-di-trasferimento]], [[riserve-dei-salvataggi]], [[formati-e-cifratura]].

Documenti e sottoprogetti: [[3ds-related]], [[contesto/sub-3ds-modding]], [[switch-modding]], [[gba-switch-pokemon-trading]], [[poke-automation-study]], [[contesto/sub-switch-modding]], [[pokedex-home-completo/DONI-HOME|DONI-HOME]], [[gba-save-extraction-smeraldo]], [[cart-battery-restoration]], [[contesto/sub-smeraldo-save-fix]], [[contesto/sub-cart-battery]], [[cart-battery-restoration]].
