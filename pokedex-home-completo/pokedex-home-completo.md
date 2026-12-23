# Pokedex completo in Pokemon Home

È il track che porta l'obiettivo dichiarato del progetto: avere nel deposito di Pokémon HOME una voce per ognuna delle 1025 specie, per ogni forma che il deposito conti a parte e per ogni esemplare da distribuzione la cui provenienza sia essa stessa un collezionabile, e farlo prima che Pokémon Bank chiuda il 2027-02-26 alle 12:00 del fuso giapponese. Gli altri dieci track vi concorrono restando autonomi: ciascuno ha uno scopo proprio che vale anche se il Pokédex non si completasse. È il fuoco corrente del progetto e quello il cui lavoro si misura in esemplari portati in HOME, giro dopo giro.

## Dove siamo

Al 2026-12-22, secondo l'indice di stato, la foto del proprietario dà HOME a 8644 esemplari: i giri dal 1 al 19 sono in HOME, la liberazione delle 996 voci vecchie è cominciata il 2026-12-20 e dopo di essa vengono le 279 copie doppie, poi i giri 20, 21 e 22, pronti. Anche i giri 23 e 24 sono pronti, ma chiedono un parcheggio nei giochi per Switch su cui decide il proprietario, e la ridatazione dei 1964 esemplari di terza e quarta generazione resta rimandata (ADR-156). I totali attesi dopo ciascun passo non si ricopiano qui: stanno nel gruppo A di [[memoria/pending]], che è la sola fonte. Vedi [[memoria/index|indice di stato]] e la scheda [[contesto/sub-pokedex-home-completo]].

## Che cosa conta

Il risultato che governa la pianificazione è misurato e non assunto: la chiusura di Bank non vincola il completamento a livello di specie né di forma, perché tutte le 1025 specie sono raggiungibili per la via diretta dai titoli moderni, e le dodici voci-forma che solo la via indiretta dichiara sono escluse da un filtro letto dalla fonte. Ciò che scade con la banca sono gli esemplari la cui identità richiede una provenienza anteriore all'ottava generazione: un Charizard si ottiene oggi, il Charizard della distribuzione del decennale no, perché ciò che lo distingue è l'allenatore, l'identificativo, il luogo e il marchio dell'incontro. Per questo il lavoro si spende sui lotti di esemplari e non sulle specie.

La strada è una catena (vedi [[catena-verso-home]]): gli esemplari si producono come file, si giudicano con la libreria PKHeX.Core, si scrivono in un salvataggio di Rubino Omega o di Ultraluna con Checkpoint sul 3DS, passano da Bank e Transporter e arrivano in HOME. I lotti sono raggruppati in giri numerati, che la tabella in testa a [[pokedex-home-completo/ROADMAP]] ordina e che [[giri-verso-home]] riassume; lo stato di ogni copia sta in [[pokedex-home-completo/COPIE-PER-HOME]] e il pedigree di ogni esemplare in `pokedex-home-completo/pedigree/`. Ogni passaggio sulla console segue un runbook, [[pokedex-home-completo/RUNBOOK-PASSO-2]], con riserve in doppia copia e rilettura prima di ogni scrittura.

Gli assi della collezione sono più della sola specie: forme, esemplari da distribuzione, mosse che nessun titolo insegna più, fiocchi conferiti da vie chiuse, sfide interne al deposito, scambi in gioco e incontri condizionati, e dal 2026-09-12 i marchi, che ADR-058 tiene distinti dai fiocchi. Le sfide e il catalogo sono in [[collezione-e-sfide]]. Prima di Bank il controllo rifatto con le misure di ADR-145 per allenatore e ID dà tutto completo (2026-11-26, [[pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK]]), e ADR-146 misura ogni obbligo delle decisioni; ADR-147 ha corretto il caso di Electivire e Magmortar, che vengono da HeartGold.

Le estrazioni dalle cartucce possedute alimentano il track: Verde Foglia estratta il 2026-11-24 (387 Pokémon, 374 dei 381 nei box conformi), Smeraldo e Rubino dalle scritture del track [[gba-save-extraction-smeraldo]], Diamante letta con Checkpoint il 2026-11-17. La procedura è in [[pokedex-home-completo/RUNBOOK-ESTRAZIONI]]. Una regola di metodo ricorrente è l'identificativo segreto unico per l'allenatore del progetto (ADR-099).

## Decisioni

ADR-026 fa del completamento del Pokédex l'obiettivo principale e ne fa un sottoprogetto. ADR-044 stabilisce che la completezza si misura come chiusura e non si dichiara. ADR-049 e ADR-050 fissano il criterio di produzione per le vie chiuse o impercorribili entro la scadenza, ADR-052 ordina la coda per scadenza. ADR-105 mette prima tutto ciò che scade con la banca; ADR-119 chiude tutti i lotti per HOME in un giro, e ADR-128 dà ai Pokémon di terza e quarta generazione un giorno di Poké Transfer fra il 2011-03-04 e il 2013-12-31. ADR-132 toglie il limite di assistenza su Bank e Transporter il 2026-11-17. ADR-143 rimanda la ridatazione dei 1964 e prepara il giro 17, ADR-148 dichiara pronto il giro 18, ADR-156 rimanda ancora la ridatazione. ADR-157 e ADR-158 chiudono le sfide di scambio nel GTS, con Cranidos e Shieldon nel giro 20; ADR-159 e ADR-160 aggiungono gli incontri condizionati e mettono la liberazione prima del giro 20, il cui contenuto definiscono ADR-161, ADR-162 e ADR-163; ADR-164 dice sì alla singola cartuccia, ai simboli d'origine e alle voci cromatiche dello scanner QR, ADR-165 sceglie il parcheggio nei giochi per Switch e la liberazione delle copie doppie, ADR-166 mette dopo Bank la fase Switch. Il testo di ciascuno è raggiungibile da [[decisioni]].

## Il sottoprogetto in breve

Questo sottoprogetto ha per obiettivo la collezione completa in Pokemon Home, cioè una voce per ogni specie e per ogni forma che il deposito possa contenere. Nasce il 2026-09-02 e la sua ragione di esistere separata dagli altri track è di perimetro: riguarda tutte le generazioni e tutti i titoli, mentre gli altri sottoprogetti riguardano ciascuno un pezzo di hardware o una generazione sola.

Il rapporto con gli altri track è doppio e va detto perché governa le priorità. Questo è l'obiettivo principale a cui gli altri possono concorrere, e nello stesso tempo ciascuno di essi resta autonomo e ha uno scopo proprio che vale anche se questo non si completasse. Il ponte fra le generazioni serve il Pokedex e serve anche a se stesso; la ricreazione delle distribuzioni serve il Pokedex e serve anche a possedere quegli esemplari; il modding della console e la correzione del salvataggio corrotto servono il Pokedex e servono anche a far funzionare cose che l'utente possiede.

## Il risultato che cambia il piano, e che va letto prima di tutto

La chiusura di Pokemon Bank, fissata al 26 febbraio 2027, non vincola il completamento del Pokedex. Non lo vincola a livello di specie e non lo vincola a livello di forma, e il conto è stato eseguito e non stimato: lo strumento `tools/disponibilita-titoli.py` legge le tabelle delle statistiche di base che il verificatore di conformità porta per ciascun titolo e riferisce che tutte le milleventicinque specie del Dex Nazionale sono raggiungibili per la via diretta, cioè senza passare dalla banca, e che le dodici voci-forma che soltanto la via indiretta dichiara sono tutte escluse da un filtro letto dalla fonte: dieci sono forme totemiche, che al trasferimento tornano alla forma base o non si trasferiscono affatto, e due sono forme di sola battaglia, che non possono stare in una scatola.

Ne segue che i giorni che restano non si spendono sul Pokedex. Si spendono su ciò che la scadenza vincola davvero, che è un'altra cosa e non si conta in voci di Dex: i singoli esemplari la cui identità richiede una provenienza anteriore all'ottava generazione. Un Charizard si ottiene oggi; il Charizard della distribuzione del decennale no, perché ciò che lo distingue non è la specie ma l'allenatore, l'identificativo, il luogo di incontro e il contrassegno dell'incontro fatidico. Vale con più forza per gli esemplari che l'utente possiede su cartuccia.

Resta una sola eccezione possibile a livello di specie, e va verificata prima di considerare chiuso il discorso. Il materiale consegnato dall'utente afferma che Spinda, pur presente nei dati del titolo che sarebbe la sua via diretta, non possa esservi depositato nel deposito per un difetto di quella implementazione. Lo strumento non può vedere un difetto di quel genere, perché legge se una voce esista nei dati e non se la via funzioni, quindi quella affermazione è l'unico punto su cui il verdetto potrebbe cambiare per una specie.

## I file di questo sottoprogetto

```
pokedex-home-completo.md           questo file
ROADMAP.md                         l'ordine in cui le cose vanno fatte, con le dipendenze e chi esegue
STUDIO-01-che-cosa-vincola-la-scadenza.md   la verifica indipendente e il suo esito
CONFRONTO-FOGLIO-LIVINGDEX.md               il confronto con il foglio comunitario, e le divergenze
data/foglio-livingdex.csv                   il foglio comunitario normalizzato, per il diff
data/serebii-eventi.csv                     le 1880 distribuzioni delle pagine di specie
data/serebii-eventi-senza-specie.csv        i 236 record che nessuna specie indicizza
EVENTI-SENZA-CARTA.md                       la coda delle consegne che non lasciano una carta
CATENA-DI-TRASFERIMENTO.md                  i vincoli di ogni passaggio e la via in emulazione
COPIE-PER-HOME.md                           le copie dei salvataggi per HOME per gruppo, e che cosa è trasferito
RUNBOOK-PASSO-1.md                          la prova pilota con Rubino Omega, passo per passo, con le verifiche
RUNBOOK-PASSO-2.md                          i giri da 2 a 24 di Rubino Omega e di Ultraluna, passo per passo, con le impronte e i Pokémon di controllo
RUNBOOK-ESTRAZIONI.md                       l'estrazione di Verde Foglia e Diamante con FlashGBX e Checkpoint, passo per passo
ESEMPLARI-DA-GO.md                          gli esemplari arrivati in HOME da Pokémon GO e il loro pedigree
DONI-HOME.md                                i doni di HOME e che cosa serve per averli
CONNETTIVITA-HOME.md                        la tabella di connettività verso HOME al 2026-10-07, e che cosa vuol dire per i lotti
DA-PORTARE-PRIMA-DI-BANK.md                 lo stato di ciò che va generato prima della chiusura di Bank, e il passo successivo
COPERTURA-LOTTI.md                          le caselle fino alla settima generazione che le copie non coprono, generato da tools/copertura-lotti.py
SFERE-PRIMA-DI-BANK.md                      le combinazioni di specie e Poke Ball che si perdono con Bank, generato da tools/fiocchi-e-sfere-prima-di-bank.py
FIOCCHI-PRIMA-DI-BANK.md                    i fiocchi che si perdono, il Fiocco Maestro e il set minimo, generato dallo stesso strumento
SFIDE-BANK.md                               le sfide di HOME che dipendono da Bank e se le copie le coprono, generato da tools/sfide-bank.py
ELENCO-PRODUZIONE.md                        l'elenco unico di ciò che va prodotto prima di Bank, ADR-108 a ADR-111, e i posti che chiede, generato da tools/elenco-produzione.py
pedigree/                                   il pedigree di ogni esemplare delle copie, un file per gruppo, ADR-111, generato da tools/stampa-collezione.py
design-system/                              il design system della collezione e dei PDF stampabili, ADR-110 e ADR-111: tokens.json e i file ricavati da tools/design-system.py
data/controllo-eventi.json                  lo stato censito delle cinque fonti di eventi, scritto da tools/controlla-eventi-nuovi.py --segna
CENSIMENTO-FONTI-COLLEZIONE.md              le 171 fonti del corpus, per cluster e con l'esito della corsa
data/fonti-collezione.csv                   le stesse, come tabella per il confronto
STUDIO-04-la-via-del-dns-e-il-servizio-rianimato.md   i servizi in rete ricostruiti da terzi, e le due decisioni che rimettono in gioco
STUDIO-05-gli-assi-che-non-contavamo.md     mosse, fiocchi, sfere e sfide: i tre assi nuovi e la misura sulle mosse
MOSSE-PERDUTE.md                   le mosse perdute derivate dai dati, e il confronto con la testimonianza
FIOCCHI.md                         l'asse dei fiocchi: enumerazione dal sorgente e copertura dei lotti
MARCHI.md                          l'asse dei marchi: 53 voci in sei famiglie, e nessuna sotto scadenza
SPOGLIO-CORPUS.md                  che cosa le fonti del corpus nominano e i nostri lotti non hanno
STUDIO-06-le-enumerazioni-trasversali.md    il cluster delle liste trasversali letto, e le vie chiuse che riapre
DIFFERENZE-DI-SESSO.md                      le 102 specie con differenze di sesso, enumerate e concordi con il foglio
data/differenze-di-sesso.csv                le stesse, come tabella per il confronto
INDICE-FOGLI-ESTERNI.md                     lo scheletro di Livello 1 delle quattro cartelle di calcolo della comunita
data/foglio-sfide-deposito.csv              la scheda delle sfide sotto scadenza, normalizzata
data/foglio-spinoff-greenpangolin17.csv     i doni dei giochi derivati, che sono vie chiuse
data/foglio-storage-greenpangolin17.csv     i doni dei giochi di deposito, compresi quelli del deposito stesso
STUDIO-07-scambi-in-gioco-e-incontri-condizionati.md   le due classi aperte dall'utente, contate sulla fonte di primo livello
CENSIMENTO-SCAMBI.md                        i 238 scambi in gioco di tutte le generazioni, con il valore di personalita
data/scambi.csv                             gli stessi, come tabella per il confronto
CENSIMENTO-CONDIZIONATI.md                  gli incontri che una condizione sblocca, con i tre criteri
data/condizionati.csv                       gli stessi, come tabella per il confronto
STUDIO-08-esecuzione-di-codice-e-manipolazione-del-generatore.md   la via interna al gioco, e la manipolazione come alternativa
STUDIO-09-la-regola-del-tracciatore-e-le-porte-dopo-la-chiusura.md   che cosa il deposito accetta, e le porte che restano
LETTURA-DEL-CORPUS.md                       il registro della lettura integrale, cluster per cluster
ID-NOTEVOLI.md                              gli 896 identificativi notevoli, e quanto ne copriamo
data/id-notevoli.csv                        gli stessi, come tabella per il confronto
MOSSE-MN.md                                 le voci che una macchina nascosta blocca al Parco Amico
data/mosse-mn.csv                           le stesse, come tabella per il confronto
CENSIMENTO-EVENTI-FUORI-DONI.md            le distribuzioni che nessuna pagina di specie indicizza
CENSIMENTO-SALVATAGGI.md                   il censimento dei salvataggi locali, senza i file privati
CHECKLIST-COMPLETA.md                      la lista di spunta generata delle specie e delle forme
CODA-PRIMO-TEMPO.md                        la coda di produzione ordinata per specie
COMPLEMENTO-RUBINO.md                      il rapporto del complemento destinato al Rubino
CONFRONTO-LIVINGDEX-POKEPC.md              il confronto con una seconda enumerazione indipendente
SCHEDE-ESCLUSIVI.md                        le schede di Pokewalker, Ranch, Dream Radar, doni gen 6-7, scambi e Phanpy
OTTENIBILITA-TITOLI.md                     la raggiungibilità delle specie per titolo
SCHEDE-EVENTI-GB.md                        le schede degli eventi delle prime due generazioni
STUDIO-02-salvataggi-esterni-e-che-cosa-provano.md  l'uso dei salvataggi esterni come evidenza
STUDIO-03-la-catena-e-viva-e-la-lista-di-spunta.md  la catena di trasferimento e la prima checklist
STUDIO-10-la-libreria-del-verificatore-come-generatore.md  la generazione tramite la libreria del verificatore
VERIFICA-TERZA-GENERAZIONE.md              i vincoli della collezione di terza generazione
CENSIMENTO-INCURSIONI-SWSH.md              le 359 chiavi delle incursioni di evento di Spada e Scudo, e i 61 generati
```

Lo strumento che produce il conto sta fra quelli comuni, in `tools/disponibilita-titoli.py`, perché serve a più di un track: la sua risposta governa la pianificazione del tempo di tutto il progetto e non soltanto di questo sottoprogetto.

## Dove stanno i documenti aggiornati e i PDF stampabili

Dal 2026-11-04 i documenti di stato sono quattro, e si leggono in quest'ordine: `DA-PORTARE-PRIMA-DI-BANK.md` dice che cosa resta da portare e il passo successivo, `ELENCO-PRODUZIONE.md` dice che cosa è prodotto e che cosa no, `COPIE-PER-HOME.md` dice quali copie esistono e in che stato sono, e il runbook del passo in corso, oggi `RUNBOOK-PASSO-2.md`, dice che cosa fare con la console in mano. Il pedigree di ogni esemplare sta in `pedigree/`, un file per gruppo di copie, e la sua versione stampabile in `_notes/stampa/pedigree/`, un PDF per gruppo, composto con il design system di `design-system/`. Il campionario del design system è `_notes/design-system/campionario.pdf`. Il catalogo stampabile del 2026-10-01, `_notes/stampa/collezione.pdf`, è stato cancellato il 2026-11-04 perché superato dai pedigree. Resta da portare sul design system la mappa dei box dello Smeraldo, `gba-save-extraction-smeraldo/MAPPA-BOX-COLLEZIONE.pdf`.

## Materiale locale, fuori dal version control

La consegna che ha aperto questo sottoprogetto sta in `_notes/fonti/consegne/2026-09-01-consegna-pokedex-e-collezione-theslayer.txt`, che è locale come tutto `_notes/`. Contiene i collegamenti alla collezione di riferimento mantenuta da terzi, le regole operative dichiarate dal suo autore, e le due lacune che quella collezione dichiara.

## Collegamenti

Oggetti e servizi: [[servizi-nintendo]], [[hardware]], [[riserve-dei-salvataggi]]. Concetti: [[catena-verso-home]], [[provenienza-ed-eventi]], [[collezione-e-sfide]], [[metodo]]. Track che gli forniscono materiale: [[recreate-pokemon-distributions-events]], [[gba-save-extraction-smeraldo]], [[3ds-related]], [[switch-modding]]. Per il dettaglio apri [[pokedex-home-completo]], [[pokedex-home-completo/CATENA-DI-TRASFERIMENTO]] e [[memoria/pending]] per ciò che aspetta il proprietario.
