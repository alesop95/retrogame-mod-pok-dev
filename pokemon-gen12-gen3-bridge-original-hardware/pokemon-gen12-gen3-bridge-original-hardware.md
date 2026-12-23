# Sottoprogetto: ponte Pokemon da Gen 1 e 2 verso Gen 3 su hardware originale

Costruisce un trasferimento di Pokémon dalle generazioni 1 e 2 alla generazione 3 su hardware originale, cioè un ponte che Nintendo non ha mai fornito. È il primo track diventato codice vero: il pacchetto `pokebridge/` ha la sua suite di prove, e la conoscenza dei formati che ha prodotto serve anche agli altri track che leggono e scrivono salvataggi.

## Dove siamo

Lo stato del track sta nella scheda [[contesto/sub-gen12-gen3-bridge]], riallineata il 2026-12-18 al commit `cb0db5f`, e nell'[[memoria/index|indice di stato]], e questa pagina non lo ripete (ADR-153). In sintesi la decisione ADR-008 è ancora aperta, e la scheda dice che le tre generazioni sono scritte e collaudate, che dal 2026-09-09 esiste lo strato del salvataggio da 128 KiB e che il modulo del Parco Amici non produce più lotti dopo ADR-082.

## Che cosa conta

La referenza [[DATA-FORMATS_Gen1-Gen2-Gen3]] descrive byte per byte strutture, salvataggi, codifiche di testo, indici di specie e protocollo del cavo Link, ed è verificata sul disassemblato e non sull'enciclopedia: undici punti dubbi sono chiusi, fra cui l'ordine dei nibble dei DV, l'algoritmo del checksum di Gen 3 e il modo in cui Poke Transporter GB ottiene l'esecuzione di codice. Le tabelle di caratteri sono generate dai charmap dei disassemblati e non si correggono a mano, perché le fonti secondarie le sbagliavano in due punti producendo nomi plausibili e sbagliati. La cifratura e il checksum di Gen 3 sono nella nota [[formati-e-cifratura]].

Il 2026-09-16 una verifica sul sorgente ha ritirato un'idea attraente: non esiste alcuna conversione dai formati di prima e seconda generazione a quello di terza, perché la libreria del verificatore la rifiuta esplicitamente, quindi una catena software da prima a quarta generazione non c'è. Lo stesso giorno il pacchetto si è esteso con `parco_amici.py`, che sintetizzava il passaggio dalla terza alla quarta, ma il giudizio della libreria ne ha contestato 148 su 203 e da ADR-082 il lotto si genera con la libreria; il modulo resta come descrizione della trasformazione.

Le quattro strade di ADR-008 sono: usare o contribuire a Poke Transporter GB, un tool software su PC che applichi il metodo di conversione ai dump della SRAM, riprodurre da zero il ponte hardware, o un bridge su microcontrollore. La scelta resta bloccata su una verifica hardware, cioè quali console, flashcart, cavo e capacità di saldatura siano disponibili.

## Decisioni

ADR-008 resta una proposta non decisa. ADR-013 ritira l'handoff di ricerca e assorbe la sua conoscenza nella referenza dei formati. ADR-082 toglie al modulo del Parco Amici il compito di produrre lotti. ADR-092 fa passare il trasferimento per la scrittura diretta nei salvataggi di sesta e settima generazione. Il testo sta in [[decisioni]].

## Il sottoprogetto in breve

Costruire un trasferimento di Pokemon dalle generazioni 1 e 2 alla generazione 3, che ufficialmente non è mai esistito perché Nintendo non lo ha mai fornito. È il primo dei sottoprogetti diventato software, mentre la maggior parte degli altri sono runbook operativi su hardware fisico.

## Che cosa c'è in questa cartella

Il documento di riferimento è `DATA-FORMATS_Gen1-Gen2-Gen3.md`, che descrive byte per byte le strutture Pokemon, i salvataggi, le codifiche di testo, gli indici di specie, il problema della conversione e il protocollo del cavo Link per tutte e tre le generazioni. Ogni sua affermazione è verificata sul disassemblato o sulla decompilazione del gioco, non sull'enciclopedia, e la sezione 11 dichiara cosa resta aperto e perché.

In `data/` stanno le tabelle di codifica dei caratteri generate, e in `tools/extract_charmaps.py` il programma che le genera dai charmap dei disassemblati. Le tabelle non si modificano a mano: si rigenerano, e il generatore si rifiuta di scrivere se le sentinelle di controllo non tornano. Il motivo di questa scelta è che le fonti secondarie sbagliavano quelle tabelle in due punti, con un errore che produce nomi plausibili e sbagliati.

In `pokebridge/` c'è il codice, senza dipendenze esterne. Oggi copre il lato Game Boy: i primitivi in `gb.py`, cioè interi big-endian, nibble dei DV con la derivazione del quinto e byte dei PP; i lettori e scrittori di generazione 1 in `gen1.py` e di generazione 2 in `gen2.py`, per strutture di box, di squadra e liste di squadra; e la transcodifica del testo in `charmap.py`, che legge le tabelle da `data/`. Copre anche la terza generazione: in `gen3.py` le strutture di box e di squadra, con la cifratura, la permutazione delle quattro sottostrutture e il checksum; in `eventi.py` la generazione pseudocasuale degli esemplari da evento a partire dal seme, con l'ordine invertito delle estrazioni che distingue un esemplare da evento da un incontro ordinario. Dal 2026-09-09 c'è anche il contenitore di terza generazione, in `save3.py`: apre un file da 128 KiB come quello che un lettore di cartucce produce, sceglie fra i due slot secondo l'indice di salvataggio con la regola che a parità vince B, ricompone i buffer che le quattordici sezioni frammentano, e legge e scrive le posizioni del deposito e della squadra ricalcolando i checksum. Porta anche `crea_vuoto`, che genera un salvataggio sintetico valido: era il pezzo che serviva a collaudare lo strato prima che il lettore arrivasse, ed è il contenitore da confrontare con quello che il verificatore produce. In `tests/` ci sono le prove, che si lanciano con `python tests/run_tests.py` e non richiedono nulla di installato: sono duecentosei, ricontate il 2026-12-23, di cui venti sullo strato del salvataggio, cinquantasette sulle strutture di terza generazione e sessantuno sulla generazione degli eventi. Quello strato porta anche la conversione fra le due forme che un esemplare assume, cioè quella del file dell'editor, in chiaro e con le sottostrutture nell'ordine logico, e quella della posizione del deposito, permutata secondo il valore di personalità e mascherata in XOR: scambiarle non produce alcun errore visibile e produce esemplari che il gioco distrugge, ed è il difetto che il caricatore dei lotti ha incontrato al primo tentativo.

La prova portante è la simmetria: leggere una struttura e riscriverla deve restituire byte identici, verificata con seme fissato su cinquecento buffer casuali per ciascuna delle quattro strutture di esemplare delle prime due generazioni, cioè box e squadra di prima e di seconda, e su cinquanta per le due liste di squadra; anche le strutture di box e di squadra di terza generazione si provano su cinquecento buffer. Una sola proprietà cattura un intero genere di errori, perché un offset sbagliato, un ordine di byte invertito, un nibble letto dalla metà sbagliata o un campo dimenticato la rompono tutti. Il ragionamento sta in `docs/21-collaudo.md`.

Non esiste più un handoff di ricerca: la sua conoscenza è stata verificata e assorbita fra questo documento e le note di studio, per ADR-013.

## Dove trovare il resto

| Cosa cerchi | Dove sta |
|---|---|
| offset, campi di bit, algoritmi | `DATA-FORMATS_Gen1-Gen2-Gen3.md`, in questa cartella |
| perché le cose stanno così, spiegato per livelli | `docs/index.md`, in particolare le note da 01 a 10 |
| come si stratifica il codice e come si collauda | `docs/20-architettura-codice.md` e `docs/21-collaudo.md` |
| le quattro opzioni di ADR-008 e il loro costo reale | `docs/30-opzioni-implementative.md` |
| le fonti, con il livello di affidabilità di ciascuna | `SOURCES.md` alla radice, colonna BRI |
| a che punto è il track e qual è il prossimo passo | `.claude/context/sub-gen12-gen3-bridge.md` |

Lo stato canonico del track vive nella scheda, e il quadro d'insieme di tutti i sottoprogetti in `.claude/memory/index.md`. Questo file dice cos'è il sottoprogetto; quelli dicono a che punto è.

## Due avvertenze prima di iniziare

Il trasferimento è a senso unico e distruttivo sulla sorgente, cioè il Pokemon viene rimosso dal gioco di partenza, e modifica entrambi i salvataggi: il backup in doppia copia richiesto da `.claude/rules/hardware-and-perimeter.md` non è prudenza, è il presupposto.

La verifica finale del ponte richiede hardware reale, perché nessun emulatore riproduce l'interazione fra Game Boy e Game Boy Advance. Il collegamento fra due Game Boy invece si emula, quindi tutto il lato protocollo si collauda senza cartucce, come spiegato in `docs/21-collaudo.md`.

## Collegamenti

Concetti: [[formati-e-cifratura]], [[tecniche-di-trasferimento]]. Oggetti: [[cartucce-e-giochi]]. Track: [[recreate-pokemon-distributions-events]], [[poke-ace]] per l'esecuzione di codice, [[pokedex-home-completo]]. Dettaglio in [[pokemon-gen12-gen3-bridge-original-hardware]] e nella scheda sopra.
