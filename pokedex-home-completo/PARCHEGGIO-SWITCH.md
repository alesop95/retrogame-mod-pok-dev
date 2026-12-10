# Cartucce, simboli d'origine e voci QR: dove farli vivere

Documento del 2026-12-09, per ADR-164. Il proprietario ha detto sì a tre cose che i posti di HOME non contengono: un esemplare per ogni singola cartuccia, un esemplare per ogni simbolo d'origine mancante di ogni specie, le voci cromatiche del Pokédex di HOME che solo lo scanner QR di Sole, Luna, Ultrasole e Ultraluna registra. Ha scelto la via del parcheggio: prima del 2027-02-26 conta il passaggio da Bank, non la permanenza in HOME, quindi dopo l'arrivo una parte degli esemplari si sposta nei box di giochi per Switch comprati originali e torna in HOME quando serve.

## Quanti sono, senza doppioni

Misura del 2026-12-09 su HOME come sarà dopo il giro 20, con la simulazione di `tools/in_home.py` (`HOME_SIMULA_GIRO` sul giudizio della copia `ultraluna-giro-20-v6` e `HOME_SIMULA_LIBERATI=1`): le sette misure che `tools/controllo-prima-di-bank.py --scrivi` rilancia sono state rieseguite in simulazione, i loro file letti e poi ripristinati identici. Ingressi e risultati intermedi stanno in `_notes/lavoro/campagna-20261207/parcheggio/`.

| Voce | Esemplari |
|---|---|
| Un esemplare per ogni singola cartuccia, oltre il giro 20 (`per_cartuccia` di `tools/elenco-giro20.py`, tolte le due riserve di Cranidos e Shieldon) | 1845 |
| Simboli d'origine mancanti dopo il giro 20 (`tools/confronta-bank-exclusives.py`): 5 senza simbolo, 324 di Kalos, 273 di Alola, 77 Game Boy | 679 |
| Coperti due volte, cioè una voce per cartuccia che porta già il simbolo mancante | 1 |
| Unione senza doppioni | 2523 |

Il confronto fra le due misure è per specie: una voce per cartuccia di Rosso, Blu, Giallo, Oro, Argento o Cristallo della Virtual Console porta il simbolo Game Boy, una di X, Y, Rubino Omega o Zaffiro Alpha quello di Kalos, una di Sole, Luna, Ultrasole o Ultraluna quello di Alola, una dalla terza alla quinta generazione nessun simbolo. Le specie senza un esemplare privo di simbolo sono Grotle, Monferno, Prinplup, Gabite e Porygon-Z; Luxio è coperto dal giro 20. Due voci di Porygon2 non hanno trovato il numero di specie nel confronto dei nomi e restano fuori dal conto dei giochi che le accettano, non dall'unione. Una stima del 2026-12-09 mattina dava 162 specie di Kalos già coperte dalle voci per cartuccia: era sbagliata, perché leggeva il gioco nell'ultima posizione della chiave anche per doni e scambi, dove sta altrove.

Dopo i giri 20 e 21 HOME ha 8295 esemplari su 9000, quindi 705 posti. Servono altri 1818 posti, cioè 2523 meno 705.

## In quali giochi si parcheggia

Misura di `tools/pkhex-parcheggio-switch`, con la tabella personale della libreria (`PersonalTable.<gioco>.IsPresentInGame`) sugli 8171 esemplari dei giri giudicati in HOME dopo i giri 20 e 21 e sui 2523 nuovi. I posti sono i box delle costanti `BoxLayout` della libreria per 30 posti ciascuno, per un salvataggio.

| Gioco | Posti per salvataggio | Esemplari di HOME che accetta | Nuovi che accetta |
|---|---|---|---|
| Scarlatto o Violetto | 960 | 5861 | 1704 |
| Diamante Lucente o Perla Splendente | 1200 | 6377 | 1997 |
| Leggende Pokémon: Arceus | 960 | 2741 | 872 |
| Leggende Pokémon Z-A | 960 | 3525 | 926 |

Gli esemplari da parcheggiare non devono essere per forza i nuovi: va bene qualunque esemplare che il gioco accetta, e quelli che il gioco accetta sono migliaia. Diamante Lucente e Perla Splendente, che sono due salvataggi distinti, danno 2400 posti, più dei 1818 necessari; uno dei due insieme a Scarlatto o a Violetto ne dà 2160. Leggende Pokémon Z-A ha già i box del proprietario per gli Alfa e non entra nel conto.

Spada e Scudo sono esclusi. Nel modello dei dati di HOME della libreria, un esemplare nato in un gioco fino al 3DS tiene i dati d'origine che non stanno nel nucleo, cioè mosse, sfera, luogo d'incontro e luogo dell'uovo, nel lato del formato di Spada e Scudo (`PKH.OriginalGameData`, ramo «Gen7 and below» che restituisce `DataPK8`), e Spada e Scudo scrivono proprio quel lato. Gli altri giochi scrivono un lato proprio (`DataPB8`, `DataPK9`, `DataPA8`, `DataPA9`) e lasciano intatto quello d'origine. È il modello della libreria, ricostruito dai formati e non documentato da Nintendo; nel nucleo, che ogni gioco aggiorna, stanno fiocchi, ricordi e allenatore che ha in custodia l'esemplare.

## Le voci cromatiche con lo scanner QR

Fonte: la pagina «Bank-Exclusive Entities» di altissimo1, sezione «Shiny HOME Pokédex Entries», copia del 2026-12-02 in `_notes/fonti/raccolte/reddit-1ya8lld-fonti-2026-12-02/`. Lo scanner QR di Sole, Luna, Ultrasole e Ultraluna registra voci del Pokédex del gioco, e la voce passa a HOME quando il gioco si collega a HOME; non dà l'esemplare. Le voci che solo questa via porta sono cinque: Victini, Greninja di Ash, Floette Fiore Eterno, Hoopa vincolato e Hoopa libero, tutti cromatici. Per i Pikachu con il berretto, Magearna, Cosmog, Cosmoem e Marshadow la chiave di cifratura dei codici non è nota.

Il contenuto dei cinque codici lo scrive `tools/pkhex-qr-pokedex`, con il formato QR7 della libreria (`Saves/Substructures/Gen7/QR7.cs`), lo stesso che PKHeX mostra come codice QR per Sole e Luna. Per ciascuno lo strumento verifica firma, lunghezza di 418 byte, specie, forma, indicatore di cromatico e somma di controllo, e rilegge il contenuto con il decodificatore della libreria. I file stanno in `_notes/lavoro/qr-pokedex/`, uno `.bin` con il contenuto e uno `.pk7` con l'esemplare. Le immagini ci sono dal 2026-12-09, quando il proprietario ha permesso di scaricare QRCoder 1.9.0, la versione che usa PKHeX: lo strumento scrive anche un `.png` per codice, con correzione d'errore Q e 10 pixel per modulo, e verifica che la chiamata di PKHeX, che passa il messaggio come stringa, dia la stessa matrice dei 418 byte grezzi, cioè che la stringa entri nel codice come byte ISO-8859-1 e non in UTF-8 (matrice di 101 moduli per lato, uguale nei cinque casi). Rilettura indipendente con il decodificatore di OpenCV 5.0.0 (`QRCodeDetectorAruco`, `detectAndDecodeBytes`): i cinque codici danno i 418 byte del `.bin`, dopo aver tolto la conversione in UTF-8 che OpenCV applica da sé alla modalità a byte; il decodificatore classico di OpenCV ne leggeva uno solo su cinque e non va usato come prova.

Procedura, scritta nel punto 15 del giro 20 di `RUNBOOK-PASSO-2.md`. Con il salvataggio di Ultraluna del giro già ripristinato e riletto, si apre lo scanner QR, si leggono i cinque codici dallo schermo del computer, si salva, poi si fa il giro con Bank come sempre. Dopo il passaggio a HOME si guarda nel Pokédex di HOME se le cinque voci cromatiche ci sono. Se non ci sono, si riprova al giro seguente, purché prima del 2027-02-26. Se il passaggio della voce richieda Bank o un collegamento diretto con HOME, la fonte non lo dice: lo dirà la prova.

## Che cosa dicono le fonti sul collegamento con HOME

Ricerca del 2026-12-09, fatta da un subagent con le pagine aperte e citate; le righe sono in `SOURCES.md`. Bulbapedia ha risposto 403 e l'archivio non era raggiungibile, quindi tre punti restano aperti.

Da quale punto della partita Diamante Lucente, Perla Splendente, Scarlatto e Violetto ricevono da HOME non è scritto in nessuna delle pagine lette. Per Scarlatto e Violetto la pagina di supporto di Nintendo dice che Poké Portal e Dono Segreto si aprono dopo il primo Centro Pokémon di Los Platos, ma non nomina HOME: che il collegamento abbia lo stesso sblocco è un'inferenza. Il collegamento passa solo da HOME per console, i Pokémon in squadra non si spostano, e il Premium serve per Bank ma non per questi giochi (pagine di supporto 48802 e 48803). Un Pokémon va solo nei giochi in cui compare, e ciascun gioco deposita e ritira liberamente (48803, Serebii).

Due avvertenze di Serebii per Diamante Lucente e Perla Splendente cambiano la scelta di che cosa parcheggiare. Le mosse vengono riportate a quelle che la specie ha in quel gioco. Spinda non entra e non esce, e Nincada entra solo se è nato lì. Nel modello di PKHeX le mosse d'origine di un esemplare nato fino al 3DS stanno nel lato dei dati che questi giochi non scrivono, ma nessuna fonte lo conferma per HOME. Finché non lo conferma una prova, nei giochi per Switch si parcheggiano esemplari il cui valore non dipende dalle mosse. Restano fuori quelli tenuti proprio per una mossa, come le mosse del Move Dex, gli scambi con mosse proprie e gli eventi.

Non trovate: la versione minima dei giochi, la capienza dei box da una fonte (i numeri della tabella sopra vengono dalla libreria) e la sorte di fiocchi, luogo d'incontro e simbolo d'origine dopo l'andata e il ritorno.

## I giri

Le richieste dei 2523 le scrive `tools/giri-adr164-richieste.py`; `tools/pkhex-produci-elenco` ne ha prodotti 2417 conformi su 2523 il 2026-12-09, in `_notes/lotti/lotto-adr164/`. Il giro 22 porta i primi 650, tutti voci per singola cartuccia, cioè quanto sta nei posti di HOME dopo il giro 21 senza parcheggio (sezione «Giro 22» di `RUNBOOK-PASSO-2.md`). Simulazione di HOME dopo i giri 20, 21 e 22, prima della correzione qui sotto: 1192 voci per cartuccia e 679 simboli.

I 106 non prodotti, classificati il 2026-12-09 sera. 90 erano coppie voce-cartuccia che non esistono: la misura per cartuccia divideva una famiglia di giochi in tutte le sue cartucce anche per un incontro esclusivo di una versione (88 righe del foglio di greenpangolin17 e 2 delle decompilazioni, come Kyogre di SoulSilver, che la tabella `Encounters4HGSS.cs` della libreria dà solo in HeartGold, o il Jirachi di Wishmaker fuori da Rubino e Zaffiro, che in HOME c'è già quattro volte, da Rubino). Le scrive `tools/cartucce-senza-incontro.py` in `pokedex-home-completo/data/cartucce-senza-incontro.json`, e `tools/elenco-giro20.py` le toglie dalla misura: su HOME di oggi le voci per cartuccia passano da 2464 a 2374. 5 erano difetti del generatore, corretti o rifatti: due Shedinja con un sesso (ora il generatore lo toglie alle specie senza sesso) e tre scambi di Perla rifiutati per caso, riusciti alla seconda corsa. Gli 11 rimasti, verificati la stessa notte con sette corse ripetute (`_notes/lotti/lotto-adr164/verifica-undici/`) e con il motivo del generatore che ora dice specie e luogo dell'incontro riconosciuto. Tre si producono: Gengar di Ultrasole e Politoed di Ultraluna dai richiami d'aiuto, riusciti in alcune corse e non in altre, e il Magikarp della riga «Other» di Perla, che è lo stesso scambio del Magikarp di Perla e viene rifiutato solo come doppione nella stessa corsa. Sei sono indistinguibili da un altro incontro, sempre: Vaporeon, Jolteon e Flareon dei Boschi Nascosti di Bianco 2 nel Meandro Nascosto, che la libreria riconosce come un Eevee della stessa grotta fatto evolvere; Poliwrath dei richiami d'aiuto del Giardino di Malie in Ultrasole e Ultraluna, riconosciuto come un Poliwhirl dello stesso luogo; lo Skitty dello sciame di Smeraldo, che in HOME la libreria legge come il dono del PokéPark. Si tolgono dalla misura con la loro ragione (`tools/cartucce-senza-incontro.py --verifiche`), come i 35 non rappresentabili già noti. Due chiedono una decisione: Rayquaza e Jumpluff del Bosco Intramondo di Bianco, che la libreria ammette solo dalla promozione del Global Link riservata alla Corea (`GlobalLinkPromotion.cs`), quindi con lingua e allenatore coreani, cinque caratteri al massimo; con il nome di sette lettere del progetto il verificatore li rifiuta. Gli esemplari rifatti, cioè Gengar, Politoed, i tre scambi di Perla e i due Shedinja, sono in `_notes/lotti/lotto-adr164/aggiunti/`.

Con le 96 voci tolte, sulla misura di HOME dopo il giro 19 le voci per cartuccia sono 2368. Dopo i giri 20, 21 e 22 restano circa 1097 voci per cartuccia e 679 simboli, cioè circa 1775 esemplari, tutti prodotti salvo i due coreani.

Simulazione di HOME dopo i giri 20, 21 e 22 con la prima correzione (90 voci): 1103 voci per cartuccia e 679 simboli.

Giri 23 e 24, pronti il 2026-12-09 sera: 1792 esemplari in quattro copie, sezione «Giri 23 e 24» di `RUNBOOK-PASSO-2.md`. Il conto finale è più alto della stima di 1775 perché simulando questi giri sono comparse le voci di incontri fissi con più livelli nello stesso gioco (60 esemplari) e il Graveler col simbolo Game Boy, e più basso per 41 voci tolte come impossibili o indistinguibili. Simulazione dopo i giri 20-24: `tools/controllo-prima-di-bank.py --esito` dice «mancano 0», con a parte la sfida di Cranidos e Shieldon e i due coreani. Posti di parcheggio: 842 prima del giro 23 e altri 895 prima del giro 24, 1737 in tutto.

## Da verificare prima di spostare

A quale punto della partita Diamante Lucente, Perla Splendente, Scarlatto e Violetto permettono di ricevere da HOME non è misurato qui e va letto su una fonte prima di comprare. Ricerca del 2026-12-09 notte (`_notes/lavoro/controllo-completo-20261209/07-parcheggio-fonti.md`, pagine in `SOURCES.md`): nessuna fonte letta indica una condizione di trama; i box di Diamante Lucente e Perla Splendente, fino a 40, si sbloccano riempiendo quelli esistenti; dentro il gioco le mosse si riportano a quelle del gioco e la sfera appare come Strana Ball, che torna normale in HOME secondo una fonte di livello 4. Prima del parcheggio si fa quindi una prova di andata e ritorno con un solo esemplare, confrontato prima e dopo. Lo stesso per il ritorno: la libreria dice che cosa resta nei dati, non se HOME impedisca qualche spostamento.
