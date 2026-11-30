# Formati di salvataggio e cifratura

Questa nota riunisce la struttura dei salvataggi delle prime tre generazioni e la cifratura con il checksum dei Pokémon di terza generazione. Le parti sono [[#I formati di salvataggio delle generazioni 1, 2 e 3]], [[#Cifratura e checksum dei Pokémon di terza generazione]].

## I formati di salvataggio delle generazioni 1, 2 e 3

Un salvataggio dei giochi Game Boy e Game Boy Advance non è un file ma il contenuto di un chip dentro la cartuccia, che diventa file solo quando lo si copia fuori. Nelle generazioni 1 e 2 è una SRAM da 32 KiB tenuta viva da una batteria; nella generazione 3 è una memoria flash da 128 KiB, e la batteria di Rubino, Zaffiro e Smeraldo alimenta soltanto l'orologio interno (fonte: `docs/01-fondamenta-salvataggio.md`). Conoscere la struttura serve a leggere un salvataggio, a scriverlo senza distruggerlo e a capire perché alcune diagnosi sono sbagliate.

### Come funziona

Tre invarianti da fissare prima degli offset (referenza byte per byte: `pokemon-gen12-gen3-bridge-original-hardware/DATA-FORMATS_Gen1-Gen2-Gen3.md`). L'ordine dei byte: big-endian nelle generazioni 1 e 2, little-endian nella 3. La struttura di box è un prefisso di quella di squadra, i cui campi in più sono derivati e il gioco li ricalcola. Soprannome e allenatore originale stanno fuori dalla struttura nelle generazioni 1 e 2, in array paralleli, e dentro la struttura nella 3.

La generazione 1 ha un solo byte di checksum, il complemento della somma dell'area principale, e un indice interno di specie senza relazione con il Pokédex. La 2 usa una somma a 16 bit e tiene due copie dei dati del giocatore, l'unica forma di ridondanza istantanea. La 3 divide il file in due slot da quattordici sezioni da 4096 byte, ciascuna con identificatore, checksum, firma costante 0x08012025 e indice di salvataggio; il gioco sceglie lo slot più recente valido, e una firma sbagliata invalida la sezione e con essa l'intero slot. Il deposito di terza è un buffer contiguo ricostruito dalle sezioni dalla 5 alla 13, con 420 record da 80 byte.

### Che cosa conta qui

Il progetto scrive in questi formati con strumenti propri, quindi un errore di checksum o di ordine dei byte produce numeri plausibili ma sbagliati, che il gioco rifiuta o, peggio, accetta. La codifica dei caratteri non è ASCII in nessuna generazione, e i tre spazi di numerazione delle specie differiscono fra loro. Una misura sul formato va presa sul sorgente dei disassemblati e non sulle enciclopedie: il 2026-08-25 quattro affermazioni da enciclopedia si sono rivelate sbagliate, e il caso più costoso riguarda il checksum di terza generazione, descritto da una pagina come somma byte per byte e invece calcolato per parole.

## Cifratura e checksum dei Pokémon di terza generazione

I 48 byte centrali di un Pokémon di generazione 3 sono cifrati e permutati, e la loro integrità è protetta da un checksum. Non è sicurezza: la chiave si ricava da due campi scritti in chiaro nella stessa struttura, quindi chi ha il dato ha sempre la chiave. È fragilità voluta, perché un byte cambiato senza ricalcolare tutto produce un Uovo Peste, cioè un fallimento visibile invece di un esemplare alterato che circola per anni (ricostruzione ragionevole, non dichiarazione degli autori: `docs/04-cifratura-gen3.md`).

### Come funziona

La struttura di box è di 80 byte, con un'intestazione in chiaro di 32 byte (valore di personalità, ID dell'allenatore a 32 bit, soprannome, lingua, flag, allenatore originale, marcature, checksum) e quattro sottostrutture da 12 byte. La chiave è il valore di personalità in XOR con l'ID dell'allenatore, applicata a ciascuna delle dodici parole da 32 bit; poiché lo XOR è la propria inversa, cifrare e decifrare sono la stessa funzione. L'ordine delle quattro sottostrutture è una delle 24 permutazioni scelta dal valore di personalità modulo 24. Il checksum si calcola sul blocco decifrato, per parole da 16 bit, e si confronta con quello in chiaro (fonte: `DATA-FORMATS_Gen1-Gen2-Gen3.md`, sezione 5, derivata dal sorgente di pokeemerald).

Leggere richiede tre passi: decifrare, ripermutare, verificare il checksum. Scrivere richiede gli stessi in ordine inverso: comporre le sottostrutture, calcolare il checksum, scriverlo nell'intestazione, permutare, cifrare. Calcolare il checksum dopo aver cifrato dà un numero che non c'entra nulla e il gioco mostra un Uovo Peste.

### Che cosa conta qui

Il valore di personalità è insieme chiave, selettore di permutazione e origine di natura, sesso, abilità, lucentezza e forma: cambiarlo dopo aver composto la struttura obbliga a ripermutare e ricifrare da zero, quindi si decide per primo. Una pagina enciclopedica ha descritto il checksum come somma byte per byte invece che per parole da 16 bit, ed è l'errore più costoso incontrato dal progetto; per questo il formato si verifica sul sorgente.

Lo stesso principio compare nel salvataggio: in Smeraldo le quantità dello zaino e il denaro sono in XOR con una chiave di sicurezza del salvataggio, mentre quelle del deposito PC sono in chiaro. È la ragione per cui una quantità assurda nel deposito è un'anomalia vera e nello zaino letto in chiaro non prova nulla, e per cui il track dell'inventario corrotto ha uno strumento dedicato.

## Decisioni

I formati di salvataggio delle generazioni 1, 2 e 3: ADR-004 impone identificatori in ASCII e date in ISO nei file del progetto. La regola sul backup e sulla rilettura prima di ogni scrittura, che discende da queste proprietà, è in [[metodo#Le regole dell'hardware|regole-dell-hardware]].

Cifratura e checksum dei Pokémon di terza generazione: ADR-092 sposta la scrittura degli esemplari nei salvataggi di sesta e settima generazione tramite la libreria, che ricalcola da sé cifratura e checksum quando converte; le copie si giudicano poi con il controllo di conformità, descritto in [[provenienza-ed-eventi#Legalità e provenienza degli esemplari|legalita-e-provenienza]].

## Collegamenti

Nel cervello: [[cartucce-e-giochi]], [[hardware]], [[metodo]].

Documenti e sottoprogetti: [[docs/index]], [[01-fondamenta-salvataggio]], [[02-numeri-e-bit]], [[03-integrita-checksum]], [[05-testo-e-charmap]], [[06-identita-pokemon]], [[07-conversione-vincoli]], [[DATA-FORMATS_Gen1-Gen2-Gen3]], [[pokemon-gen12-gen3-bridge-original-hardware]], [[gba-save-extraction-smeraldo]], [[04-cifratura-gen3]].
