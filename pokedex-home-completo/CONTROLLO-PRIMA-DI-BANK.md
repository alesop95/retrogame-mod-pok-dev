# Controllo prima della chiusura di Bank: che cosa è in HOME e che cosa deve ancora passare

> Documento generato da `tools/controllo-prima-di-bank.py --scrivi`. Non si modifica a mano: si rigenera dopo ogni giro. Conta i soli esemplari passati a HOME, letti dal giudizio `dopo-20261202-giro19.json` attraverso `tools/in_home.py`: 8525 esemplari in 19 gruppi (DIAMANTE1, GIAPPONE2, GIRO17, GIRO18, GIRO19, HOME1, HOME10, HOME2, HOME3, HOME4, HOME5, HOME6, HOME7, HOME8, HOME9, RIDATA1, RIDATA2, VERDEFOGLIA1, ZAFFIRO1). Il totale dell'app, 8557 il 2026-11-26 dopo il giro 17, comprende anche i 34 che erano in HOME prima del giro 1 e quelli arrivati da GO, che i giudizi non leggono, e i 996 vecchi da liberare, che hanno un sostituto identico salvo la data.

## Il verdetto

Prima del 2027-02-26 deve passare da Bank un altro giro. Senza doppioni fra le misure, l'elenco unico di `tools/elenco-giro20.py` (`pokedex-home-completo/data/giro20-elenco.json`) conta 552 esemplari per famiglia di giochi più 67 per versione del gioco, cioè il giro 20 da produrre secondo ADR-163, che ha scelto il gioco esatto; la stessa regola portata alla singola cartuccia (Rubino distinto da Zaffiro, Diamante da Perla) ne chiede 2374, che il proprietario ha voluto il 2026-12-09 (ADR-164) insieme ai simboli d'origine e che passano a giri dal giro 22, con il parcheggio nei giochi per Switch (`PARCHEGGIO-SWITCH.md`); le coppie voce-cartuccia per cui la libreria non ha l'incontro in quel gioco sono tolte da `tools/cartucce-senza-incontro.py`. Le misure, ciascuna con i suoi doppioni con le altre, sommano 558 esemplari: 0 varianti d'allenatore dei doni di terza generazione dei Pokémon Center giapponesi e di New York che ADR-118 vuole tutte, 0 varianti d'allenatore delle carte dalla quarta alla settima generazione, 0 esemplari che chiudono le sfide dell'app di HOME raggiungibili con i giochi del 3DS e 558 voci aperte nella tabella degli obblighi qui sotto (Incontri fissi, doni, uova e scambi di Diamante, Perla, Platino e quinta-settima generazione, per famiglia di giochi (ADR-161): 19; Foglio di greenpangolin17: scambi in gioco, doni, uova, interagibili, per famiglia di giochi (ADR-161): 17; Cromatici che solo una carta dono dava (ADR-161): 1; Doni, incontri fissi, uova e scambi dalle decompilazioni di terza e quarta generazione, per famiglia di giochi (ADR-161): 7; Sfere, Mitici e mosse della pagina «Bank-Exclusive Entities» (ADR-161): 87; Incontri selvatici con traccia unica dalla terza alla settima generazione (ADR-050, ADR-159, ADR-160, ADR-161): 426). Restano fuori dalle misure, e sono scritte sotto: le sfide della scheda «Trades» dell'app, che dal 2026-12-02 si chiudono tutte nel GTS dando una metà e ricevendo l'altra, anche con metà ricevute da altri giocatori (ADR-158), e non chiedono lotti; la ridatazione dei 1964 esemplari di terza e quarta generazione già in HOME con la data del 2026 (ADR-128), che il proprietario ha rimandato il 2026-11-26 alla fine, se avanza tempo (ADR-143), il 2026-12-01 ha lasciato fuori dal giro 19 dubitando di arrivare in tempo (ADR-156), e che dopo la chiusura non si potrà più fare. Una misura vede soltanto ciò per cui è scritta: il 2026-11-25 le varianti di terza generazione erano sfuggite a ogni misura che contava per carta, e il 2026-11-26 si è aggiunta quella per allenatore e ID delle generazioni successive.

## Le misure complete

| Misura | Esito | Strumento |
|---|---|---|
| Caselle di specie e forma fino alla settima generazione | caselle che chiedono un esemplare: 936, coperte 936, mancanti 0 (specie 0, forme 0) | `tools/copertura-lotti.py` |
| Sfide di HOME che dipendono da Bank | 47 sfide controllate, 0 non coperte dalle sole copie per HOME:; Non controllabile dai dati: «Move Pokémon from Pokémon Bank», già fatta il 2026-11-03. | `tools/sfide-bank.py` |
| Sfere e fiocchi che si perdono con Bank | sfere: 82 coppie perse dall'eredità, 82 già nelle copie; 14 coppie precise del foglio, 13 già nelle copie; fiocchi: 63 che si ottengono giocando solo fino alla settima generazione, 27 che restano ottenibili; Fiocco Maestro dalla purificazione: 36 voci, da 18 specie Ombra | `tools/fiocchi-e-sfere-prima-di-bank.py` |
| Voci del foglio comunitario «Bank Closing» per origine, scambi, sesso e forma, livelli minimi, stelle | voci: 1792, coperte dalle copie per HOME: 1790, da produrre: 2; mosse senza specie: 50; delle 4 voci rimaste, il Mew in Cura Ball non esiste: il foglio lo segna come abbinamento estetico fra sfera e Pokémon, e il generatore non trova nessun incontro di Mew in Cura Ball in nessun gioco fino alla settima generazione (ADR-116); Electivire al livello 15 e Magmortar al 14 vengono dall'Electabuzz e dal Magmar selvatici di HeartGold e SoulSilver a quei livelli, sono prodotti conformi in `lotto-livelli-minimi-hgss` ed entrano nel giro 18 (ADR-147, che corregge ADR-116); la voce dell'anziano di Batikopoli in X e Y chiede un Pokémon riavuto con l'affetto al massimo, e il formato di HOME nella libreria non ha il campo dell'affetto, quindi in HOME non resta niente che la distingua (ADR-147); le 50 mosse sono quelle che sul 3DS non si imparano e vanno alla fase Switch (`ELENCO-PRODUZIONE.md`) | `tools/elenco-produzione.py` |
| Eventi che la libreria PKHeX conosce fino alla settima generazione | 1654 gruppi, 1350 riconosciuti negli esemplari in HOME; dei 304 scoperti, 155 sono in HOME sotto una carta gemella con dati identici, 148 sono doni dell'epoca Game Boy, 1 prodotti e non in HOME, 0 mai prodotti | `pkhex-produci-elenco --carte` |
| Varianti d'allenatore e ID delle carte dalla quarta alla settima generazione (ADR-045, ADR-118) | 1528 varianti su 1135 carte, 157 con più varianti: presenti 1528, mancanti 0 | `pkhex-produci-elenco --varianti-carte` |
| Statici, doni e uova fino alla settima generazione (ADR-106, ADR-119) | 1460 gruppi: 1189 riconosciuti dalla libreria negli esemplari in HOME, 136 in HOME sotto un incontro gemello (stessa specie, gioco e livello), 112 doni dell'epoca Game Boy, 22 esclusi (Let's Go, che va in HOME da Switch, e il Pichu dalle orecchie a punta, che non si trasferisce (ADR-119)), residuo 1 | `pkhex-produci-elenco --statici` |
| Incontri fissi, doni, uova e scambi di Diamante, Perla, Platino e quinta-settima generazione, per famiglia di giochi (ADR-161) | 917 voci; mancanti per famiglia 19 (per gioco esatto 48); APERTI 19 | questo strumento, sul giudizio |
| Foglio di greenpangolin17: scambi in gioco, doni, uova, interagibili, per famiglia di giochi (ADR-161) | 589 righe; mancanti per famiglia 17 (per gioco esatto 63); APERTI 17 | questo strumento, sul giudizio |
| Cromatici che solo una carta dono dava (ADR-161) | mancanti 1: Pikachu forma 7; APERTI 1 | questo strumento, sul giudizio |
| Doni, incontri fissi, uova e scambi dalle decompilazioni di terza e quarta generazione, per famiglia di giochi (ADR-161) | 126 voci; mancanti per famiglia 7: Rubino e Zaffiro Lileep; Rubino e Zaffiro Anorith; Rubino e Zaffiro Beldum; Smeraldo Lileep; Smeraldo Anorith; Smeraldo Beldum; Smeraldo Rayquaza (per gioco esatto 18); APERTI 7 | questo strumento, sul giudizio |
| Sfere, Mitici e mosse della pagina «Bank-Exclusive Entities» (ADR-161) | mosse mancanti 0; combinazioni di specie e sfera mancanti 84; Mitici e casi speciali mancanti 3 (Pikachu con il berretto Compagno cromatico; Deoxys in Heal Ball; Deoxys in Quick Ball); APERTI 87 | questo strumento, sul giudizio |
| Simboli d'origine per specie della stessa pagina, asse NON adottato, decisione del proprietario (ADR-161) | specie senza simbolo d'origine (1-649, dal GBA al DS): 6; specie con il simbolo di Kalos (1-721, X Y Rubino Omega Zaffiro Alpha): 487; specie con il simbolo di Alola (801 delle prime 807): 274; specie con il simbolo Game Boy (1-251): 77 | questo strumento, sul giudizio |
| Incontri selvatici con traccia unica dalla terza alla settima generazione (ADR-050, ADR-159, ADR-160, ADR-161) | 539 voci; mancanti 426 (generazione 3: 2, generazione 4: 84, generazione 5: 109, generazione 6: 218, generazione 7: 13); non rappresentabili in HOME 35, perché il Parco Amici e il Pokétrasferitore riscrivono il luogo della terza e quarta generazione (`pokedex-home-completo/data/condizionati-in-home.json`); APERTI 426 | questo strumento, sul giudizio |
| Mosse del Pokédex delle mosse fino alla settima generazione (ADR-108) | 50 assenti dalle 184 che il 2026-11-03 nessuna copia conosceva: 34 mosse Z e Struggle, Light of Ruin, Zippy Zap, Splishy Splash, Floaty Fall, Pika Papow, Bouncy Bubble, Buzzy Buzz, Sizzly Slide, Glitzy Glow, Baddy Bad, Sappy Seed, Freezy Frost, Sparkly Swirl, Veevee Volley, Double Iron Bash, che sul 3DS non si imparano | questo strumento, sul giudizio |
| Abilità Galvanize e Power of Alchemy (ADR-108) | Galvanize sì, Power of Alchemy sì | questo strumento, sul giudizio |
| Cromatici bloccati e Deoxys, Manaphy, Darkrai cromatici (ADR-108) | Mew 5, Celebi 1, Spinda 5, Tipo Zero 1, Naganadel 2, Pikachu 12, Silvally 16, Poipole 14, Deoxys 2, Manaphy 1, Darkrai 1 | questo strumento, sul giudizio |
| Kyogre cromatico 6 IV di blisy (ADR-113, ADR-114) | 1 | questo strumento, sul giudizio |
| Marchio Game Boy che si perde con Bank (ADR-120) | Raichu di Alola 1, Exeggutor di Alola 1, Marowak di Alola 1, Meowth 1, Butterfree 1, Dunsparce con la costante multipla di 100 1 | questo strumento, sul giudizio |
| Eventi dell'Eventdex di Serebii dell'epoca di Bank | in HOME 1510; in HOME, non tutte le varianti d'allenatore 49; in HOME con una differenza di trascrizione 32 | questo strumento |
| Cromatici che si perdono con Bank, su 1332 specie e forme che HOME deposita (dal 2026-12-01) | 1220 si avranno cromatici anche dopo la chiusura da un incontro su Switch o da GO; 84 non hanno nessuna via cromatica, perché bloccati o solo da eventi chiusi, che la riga degli eventi della libreria copre; 28 si hanno cromatici solo dai giochi del 3DS, in HOME 28; 2 dopo la chiusura restano cromatici solo dallo scambio di Let's Go o da GO, cioè mai catturati né nati da un uovo in un gioco della serie principale, in HOME 2; 2 (808 Meltan, 809 Melmetal) vengono solo da GO e non sono mai passati dal 3DS | `pkhex-cromatici-solo-3ds`, contato qui sugli esemplari in HOME |

I doni dell'epoca Game Boy non passano da Bank per costruzione: esistono solo su cartuccia e il Trasportatore non li riceve, e vanno sulle cartucce dopo la sostituzione della pila (ADR-117).

Gruppi della libreria prodotti e non in HOME, o mai prodotti:

- EncountersWC3.Encounter_WC3 Event Gift Skitty ポケパーク 50318 (R): prodotto, non in HOME.

Lo Skitty dell'uovo del PokéPark (allenatore ポケパーク, ID 50318, con Rollout) è in HOME, HOME1 box 6 posto 10, dal lotto degli eventi di terza generazione: la libreria lo attribuisce a una voce gemella della stessa tabella, quindi la sua voce risulta scoperta ma l'esemplare c'è.

## Le varianti d'allenatore di terza generazione, da produrre

La libreria conosce 108 doni dei Pokémon Center giapponesi («Gotta Catch 'Em All», 2005-2006) e del Pokémon Center di New York (2003-2005), con 424 combinazioni di dono e nome d'allenatore valido: in Giappone il nome è la città del negozio (Sapporo esclusa dalla sesta distribuzione), a New York la macchina, PCNYb, PCNYc o PCNYd secondo la settimana (`Distribution3JPN.cs`, `Distribution3NY.cs`; PCNYa non è mai esistito). Le copie ne avevano 422, perché la libreria genera questi doni con un nome solo. ADR-118 vuole tutte le varianti che differiscono per allenatore: ne mancano 0, elencate una per riga in `_notes/lavoro/controllo-prima-di-bank/varianti-gen3.json`.

| Distribuzione | Varianti mancanti |
|---|---|

## Le sfide dell'app di HOME che si chiudono con i giochi del 3DS

I contatori dell'app coincidono con gli esemplari delle copie in HOME nella stessa sfera: l'app conta anche i Pokémon arrivati da Bank, un deposito per esemplare. Le sfide sotto si chiudono quindi con esemplari prodotti nei giochi dalla quarta alla settima generazione e portati con il giro 17. Fonte dei contatori: le schermate del proprietario del 2026-11-25; soglie da Bulbapedia, «Challenge (HOME)».

| Sfida | Nell'app | Nelle copie in HOME | Soglia d'oro | Da aggiungere |
|---|---|---|---|---|
| Deposit Pokémon in a Dive Ball! | 30 | 29 | 30 | 0 |
| Deposit Pokémon in a Luxury Ball! | 30 | 28 | 30 | 0 |
| Deposit Pokémon in a Timer Ball! | 30 | 30 | 30 | 0 |
| Deposit Pokémon in a Net Ball! | 30 | 28 | 30 | 0 |
| Deposit Pokémon in a Premier Ball! | 30 | 27 | 30 | 0 |
| Deposit Pokémon in a Repeat Ball! | 30 | 30 | 30 | 0 |
| Deposit Pokémon in a Beast Ball! | 30 | 30 | 30 | 0 |
| Deposit Pokémon in a Heal Ball! | 30 | 30 | 30 | 0 |
| Deposit Pokémon in a Quick Ball! | 30 | 28 | 30 | 0 |
| Deposit Pokémon in a Nest Ball! | 30 | 29 | 30 | 0 |
| Deposit Pokémon in a Fast Ball! | 30 | 30 | 30 | 0 |
| Deposit Pokémon in a Friend Ball! | 30 | 29 | 30 | 0 |
| Deposit Pokémon in a Heavy Ball! | 30 (stima dalla barra) | 30 | 30 | 0 |
| Deposit Pokémon in a Level Ball! | 30 (stima dalla barra) | 30 | 30 | 0 |
| Deposit Pokémon in a Love Ball! | 30 (stima dalla barra) | 30 | 30 | 0 |
| Deposit Pokémon in a Lure Ball! | 30 (stima dalla barra) | 30 | 30 | 0 |
| Deposit Pokémon in a Moon Ball! | 30 (stima dalla barra) | 30 | 30 | 0 |
| Deposit Pokémon in a Sport Ball! | 30 (stima dalla barra) | 30 | 30 | 0 |
| Deposit Pokémon that embody the ultimate in beauty! | 10 |  | 10 | 0 |
| Deposit Pokémon that embody the ultimate in coolness! | 10 |  | 10 | 0 |
| Deposit Pokémon that embody the ultimate in cuteness! | 10 |  | 10 | 0 |
| Deposit Pokémon that embody the ultimate in cleverness! | 10 |  | 10 | 0 |
| Deposit Pokémon that embody the ultimate in toughness! | 10 |  | 10 | 0 |
| Deposit 30 Ditto! | 30 | 30 | 30 | 0 |
| Deposit Pokémon that show off the ultimate sheen! | 10 |  | 10 | 0 |

Totale delle mancanze: 0. Un esemplare conta per tutte le sfide che soddisfa, quindi `tools/pkhex-sfide-app` mette i Ditto e gli esemplari con le condizioni al massimo dentro le sfere che hanno ancora un bisogno, e dà a dieci esemplari tutte e cinque le condizioni e la lucentezza a 255, che chiudono insieme le sei sfide di gara. La lucentezza si accumula soltanto con i Pokémelle di terza generazione e i Poffin di quarta (`ContestStatInfo.GetContestStatRestriction` della libreria), quindi quei dieci sono catture di Smeraldo; la sfida della lucentezza è aperta per il proprietario (2026-11-26) e il contatore, non fotografato, si prende a zero. Il lotto prodotto ne contiene 352.

Si chiudono solo su Switch, e restano alla fase Switch: Deposit a Pokémon that has the Mightiest Mark!; Deposit a Roaming Form Gimmighoul that was caught in Pokémon GO!; Deposit Caterpie, Weedle, Metapod, Kakuna, and Pikachu from Pokémon FireRed or Pokémon LeafGreen for Nintendo Switch!; Deposit Chansey and Tauros from Pokémon FireRed or Pokémon LeafGreen for Nintendo Switch!; Deposit Lapras from Pokémon FireRed or Pokémon LeafGreen for Nintendo Switch!; Deposit Porygon from Pokémon FireRed or Pokémon LeafGreen for Nintendo Switch!; Deposit Pokémon in a Feather, Gigaton, Great, Heavy, Jet, Leaden, Poké, Wing or Ultra Ball crafted in the Hisui region! (9 sfide); Deposit Pokémon that have the Jumbo Mark and the Mini Mark!; Fill in your Blueberry, Crown Tundra, Galar, Hisui, Hyperspace, Isle of Armor, Kanto (GBA), Kanto (Let's Go), Kitakami, Lumiose, Mega Evolution, Paldea and Sinnoh (BDSP) Pokédex (13 sfide); Register 10 forms of Furfrou!; Register 2 forms of Dudunsparce!; Register 2 forms of Maushold!; Register 3 varieties of Paldean Tauros!; Register 4 colors of Squawkabilly!; Register 4 different Ruinous Pokémon!; Register Alcremie's forms!; Register all the first partner Pokémon that Trainers can choose in Galar!; Register Applin and its 4 Evolutions!; Register Arceus from Pokémon Legends: Arceus!; Register Darkrai from Pokémon Legends: Z-A!; Register Dialga from Pokémon Brilliant Diamond or Pokémon Shining Pearl!; Register Eevee from Pokémon: Let's Go, Pikachu! or Pokémon: Let's Go, Eevee!; Register Eternal Flower Floette from Pokémon Legends: Z-A!; Register Galarian Articuno, Galarian Zapdos, and Galarian Moltres!; Register Hisuian Decidueye, Hisuian Typhlosion, and Hisuian Samurott!; Register Iron Bundle, Iron Hands, Iron Jugulis, and Iron Thorns!; Register Iron Leaves, Iron Boulder, and Iron Crown!; Register Ogerpon!; Register Okidogi, Munkidori, and Fezandipiti!; Register Palkia from Pokémon Brilliant Diamond or Pokémon Shining Pearl!; Register Pecharunt!; Register Pikachu from Pokémon: Let's Go, Pikachu! or Pokémon: Let's Go, Eevee!; Register Pokémon that have the Twinkling Star Ribbon!; Register Pokémon with all their effort levels maxed!; Register Scream Tail, Brute Bonnet, Flutter Mane, and Sandy Shocks!; Register Staraptor, Bidoof, and Bibarel from Pokémon Brilliant Diamond or Pokémon Shining Pearl!; Register Terapagos!; Register Torterra, Infernape, and Empoleon from Pokémon Brilliant Diamond or Pokémon Shining Pearl!; Register Ursaluna and Bloodmoon Ursaluna!; Register Walking Wake, Gouging Fire, and Raging Bolt!; Register Zacian from Pokémon Sword or Pokémon Shield!; Register Zamazenta from Pokémon Sword or Pokémon Shield!; Register Zygarde from Pokémon Legends: Z-A!.

## Eventi di Serebii con una differenza di trascrizione

Il confronto per specie, allenatore e ID manca 32 eventi; la sonda li ritrova tutti in HOME con una differenza nella trascrizione di Serebii, salvo quelli segnati da verificare.

| Specie | Evento | Allenatore e ID di Serebii | Esito |
|---|---|---|---|
| 6 Charizard | Pokémon I Choose You - Pokémon Pop-Up Store Distribution | 지우 170715 | stessa specie e allenatore, ID diverso da quello trascritto |
| 6 Charizard | Pokémon Mega Battle Festival Gift | メガトウキョー 08085 | stessa specie e allenatore, ID diverso da quello trascritto |
| 18 Pidgeot | Pokémon Game Show - Blue's Pidgeot | ブルー 02276 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 25 Pikachu | Pokémon with You - Donation Gift | トウホク2018 201803 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 27 Sandshrew | Toonverse & Pokémon Sun & Moon Collaboration - Code: 2ALOLAFORM7 | 썬문 170503 | stessa specie e allenatore, ID diverso da quello trascritto |
| 67 Machoke | Toys 'R' Us | JEREMY 24680 | stesso allenatore e ID su un'altra specie: evoluzione per scambio o voce sulla forma evoluta |
| 68 Machamp | Pokémon National Championships Distribution | ScreenPeekaz 07016 | stessa specie e allenatore, ID diverso da quello trascritto |
| 93 Haunter | Toys 'R' Us | JEREMY 24680 | stesso allenatore e ID su un'altra specie: evoluzione per scambio o voce sulla forma evoluta |
| 94 Gengar | Pokémon Center/Toys 'R' Us Christmas Event | クリスマス 12213 | stesso allenatore e ID su un'altra specie: evoluzione per scambio o voce sulla forma evoluta |
| 127 Pinsir | Pokémon World Championship Qualifier Gift | WCSK14 07064 | in HOME con allenatore WCS14K e ID 07054, HOME3 box 23: Serebii scrive WCSK14 07064 per tutti e sei i doni coreani del WCS 2014, la libreria (carte di sesta generazione) ne ha tre con 07064 e tre con 07054, e gli esemplari sono conformi |
| 129 Magikarp | Daisuki Club | ルイルイθ 02226 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 133 Eevee | Extremespeed Genesect: Mewtwo Awakens - Event @ Lalaport Toyosu Mall | キヨ 07133 | stessa specie e allenatore, ID diverso da quello trascritto |
| 151 Mew | Pokémon World Championships 2017 Qualifier Gift | 170505 WCSK17 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 212 Scizor | Pokémon Center/Toys 'R' Us Christmas Event | クリスマス 12213 | stesso allenatore e ID su un'altra specie: evoluzione per scambio o voce sulla forma evoluta |
| 214 Heracross | Pokémon World Championship Qualifier Gift | WCSK14 07064 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 229 Houndoom | Pokémon World Championship Qualifier Gift | WCSK14 07064 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 248 Tyranitar | Pokémon World Championship Qualifier Gift | WCSK14 07064 | in HOME con allenatore WCS14K e ID 07054, HOME3 box 23: Serebii scrive WCSK14 07064 per tutti e sei i doni coreani del WCS 2014, la libreria (carte di sesta generazione) ne ha tre con 07064 e tre con 07054, e gli esemplari sono conformi |
| 306 Aggron | Pokémon World Championship Qualifier Gift | WCSK14 07064 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 310 Manectric | Pokémon World Championship Qualifier Gift | WCSK14 07064 | in HOME con allenatore WCS14K e ID 07054, HOME3 box 23: Serebii scrive WCSK14 07064 per tutti e sei i doni coreani del WCS 2014, la libreria (carte di sesta generazione) ne ha tre con 07064 e tre con 07054, e gli esemplari sono conformi |
| 381 Latios | 10th Anniversary | 10JAHRE 06277 | stessa specie e allenatore, ID diverso da quello trascritto |
| 385 Jirachi | Pokémon Center Tohoku - Tanabata Festival | たなばた 180811 | stessa specie e allenatore, ID diverso da quello trascritto |
| 385 Jirachi | Pokémon Center Tohoku - Tanabata Festival Gift | おりひめ 08016 | stessa specie e allenatore, ID diverso da quello trascritto |
| 385 Jirachi | Pokémon Center Tohoku - Tanabata Festival Gift | ひこぼし 08016 | stessa specie e allenatore, ID diverso da quello trascritto |
| 385 Jirachi | Daisuki Club | タナバタ 07078 | stessa specie e allenatore, ID diverso da quello trascritto |
| 417 Pachirisu | Pokémon National Championships - Sejun Park's Pachirisu | 박세준 05655 | stessa specie e allenatore, ID diverso da quello trascritto |
| 417 Pachirisu | Pokémon National Championships - Sejun Park's Pachisiu | 박세준 05655 | stessa specie e allenatore, ID diverso da quello trascritto |
| 445 Garchomp | Pokémon ORAS - Sinnoh Classic Entry Distribution Gift | シロナ 07225 | stessa specie e allenatore, ID diverso da quello trascritto |
| 491 Darkrai | Toys R Us & Nintendo World | ALAMOS 06281 | stessa specie e allenatore, ID diverso da quello trascritto |
| 571 Zoroark | EB Games/GAME/Toys 'R' Us | EVENT011 09161 | stessa specie e ID, allenatore scritto in un'altra lingua o grafia |
| 700 Sylveon | Pokémon Diamond & The Cocoon of Destruction - Prebooking Gift | 이브이하우스 04124 | stessa specie e allenatore, ID diverso da quello trascritto |
| 716 Xerneas | Pokémon XY & Z Tie-in Distribution. Code: POKEMONXYZ | XY&Z 04206 | stessa specie e allenatore, ID diverso da quello trascritto |
| 788 Tapu Fini | Japan Championships 2019 - Entry Gift | Poni 190419 | stessa specie e allenatore, ID diverso da quello trascritto |

## Eventi di Serebii con più nomi d'allenatore

49 eventi hanno in HOME solo una parte dei nomi che Serebii elenca. Per la terza generazione le varianti vere sono quelle della libreria, contate sopra: Serebii elenca anche PCNYa, che non è mai esistito, e Sapporo nella sesta distribuzione. Per le generazioni successive la misura per allenatore e ID delle carte della libreria, qui sopra, dice se manca una variante vera; i nomi che seguono non sono carte della libreria, ma grafie di Serebii di carte che in HOME ci sono (per esempio «ふめやすみ» per la carta «ふゆやすみ» 12270, «ETE2012» per «ÉTÉ2012», «Sunset» e «Moonset» per «Eclipse» 100419). Fino al 2026-11-26 questa frase diceva che ADR-045 conta un nome tradotto come un allenatore solo: era sbagliata, perché ADR-118 vuole tutte le varianti che differiscono per allenatore o per ID.

- 150 Mewtwo, Black & White - 1st Anniversary - European Games: mancano SPR2012 05012.
- 491 Darkrai, ANA & StoreGiveaway: mancano ふめやすみ 12270.
- 647 Keldeo, GAME, GameStop (UK): mancano ETE2012 08272.
- 788 Tapu Fini, 2019 International Challenge May - Entry Gift: mancano ポニ 190524.
- 791 Solgaleo, Cosmic Eclipse Tie In: mancano Sunset 100419.
- 791 Solgaleo, Cosmic Eclipse Tie In: mancano Sunset 100419.
- 792 Lunala, Cosmic Eclipse Tie In: mancano Moonset 100419.
- 792 Lunala, Cosmic Eclipse Tie In: mancano Moonset 100419.

## Gli obblighi delle decisioni, e la misura che li verifica

Ogni decisione che ha chiesto di produrre qualcosa prima di Bank, e dove si misura. Ricognizione del 2026-11-26 sulle decisioni da ADR-106 ad ADR-145 (ADR-146), estesa il 2026-12-02 alle decisioni da ADR-001 ad ADR-105 (ADR-159), dopo che gli incontri condizionati di ADR-050 erano rimasti fuori da ogni misura.

| Decisione | Che cosa chiede | Misura |
|---|---|---|
| ADR-041, ADR-155, ADR-161 | i cromatici come asse misurato, Rattata e Raticate di Alola, i cromatici che solo una carta dono dava | cromatici che Bank toglie; cromatici da carte dono |
| ADR-096, ADR-146, ADR-147, ADR-148 | scambi in gioco di sesta e settima generazione, copia giapponese, giro 18, Electivire 15 e Magmortar 14 | statici per gioco esatto; foglio di greenpangolin17; voci del foglio |
| ADR-123, ADR-124, ADR-125, ADR-130, ADR-131, ADR-136, ADR-140 | giri di bonifica e delle cartucce, già eseguiti | giri in HOME della ROADMAP |
| ADR-164 | un esemplare per ogni singola cartuccia, i simboli d'origine per specie, le voci cromatiche con lo scanner QR | elenco per cartuccia (`per_cartuccia` di giro20-elenco.json); simboli d'origine (Bank-Exclusive Entities); dove metterli e procedura QR da misurare |
| ADR-105, ADR-157, ADR-158, ADR-159, ADR-160, ADR-161, ADR-162, ADR-163 | prima si chiude tutto ciò che passa da Bank: il giro 20 e la prova con fonti indipendenti | incontri con traccia unica; decompilazioni; statici per gioco esatto; foglio di greenpangolin17; Bank-Exclusive Entities; cromatici da carte dono |
| ADR-031, ADR-045 | tutti gli esemplari da distribuzione, un esemplare per ogni allenatore dichiarato | eventi della libreria; varianti delle carte; Eventdex di Serebii |
| ADR-035, ADR-047 | le forme ottenibili e conservabili, le quattro forme di Deoxys | caselle di specie e forma |
| ADR-040 | le voci coreane di quarta generazione | eventi della libreria |
| ADR-049 | ciò la cui sola via non esiste più, fra cui le 181 voci del Dream Radar (26 specie) | eventi della libreria; statici, doni e uova; Dream Radar 26 specie su 26, verificate il 2026-12-02 |
| ADR-050, ADR-051 | si produce tutto: scambi in gioco, incontri condizionati, fissi, doni e vaganti | statici, doni e uova; voci del foglio (asse scambi); incontri condizionati dalla quarta alla settima generazione |
| ADR-076, ADR-080, ADR-099 | la terza generazione completa su Smeraldo e Rubino; un solo ID segreto | voci del foglio (Smeraldo) |
| ADR-106, ADR-119 | statici tipici, doni, vaganti, premi e uova | statici, doni e uova |
| ADR-107 | tutte le sfide di HOME | sfide di Bank; sfide della scheda Pokémon dell'app; sfide degli scambi, da misurare |
| ADR-108 | ciò che Bank porta con sé: mosse, abilità, cromatici bloccati | mosse; abilità; cromatici bloccati |
| ADR-109 | ogni casella di specie e forma fino alla settima generazione | caselle di specie e forma |
| ADR-110 | sfere, fiocchi, abilità, mosse, esemplari della cartuccia | sfere e fiocchi; voci del foglio (Smeraldo) |
| ADR-111 | i sei assi da collezionista del foglio «Bank Closing» | voci del foglio «Bank Closing» |
| ADR-113, ADR-114 | il Kyogre di blisy | Kyogre |
| ADR-115, ADR-116, ADR-117 | eventi della libreria, comunità RNG, pre-evoluzioni, livelli del Flauto Bianco | eventi della libreria; voci del foglio (pre-evoluzioni, livelli minimi); comunità RNG chiusa da ADR-117: 8 prodotti, 2 che non esistono con la specifica |
| ADR-118 | eventi senza carta e varianti per allenatore o ID | Eventdex di Serebii; varianti di terza generazione; varianti delle carte |
| ADR-120 | il marchio Game Boy | marchio Game Boy |
| ADR-121, ADR-122 | i 117 di FINALE in HOME | eventi della libreria (HOME10); i doni dell'epoca Game Boy vanno sulle cartucce dopo Bank (ADR-117) |
| ADR-126, ADR-128 | date d'incontro nelle finestre; giorno di Poké Transfer | ADR-126 fatta (giri 12 e 13); ADR-128 sui 1964 già in HOME rimandata dal proprietario (ADR-143) e lasciata fuori dal giro 19, da ricordare fino alla chiusura (ADR-156) |
| ADR-141 | il Training Ribbon | fiocchi |
| ADR-142, ADR-143, ADR-144 | varianti di terza generazione, sfide dell'app, i tre di ウッツー | varianti di terza generazione; sfide dell'app; giro 17 in HOME |
| ADR-145 | le sfide degli scambi | da misurare: sezione qui sotto |

## Le sfide degli scambi dell'app, da misurare

Le sfide della scheda «Trades» dell'app di HOME, mai misurate prima del 2026-11-26. Elenco da Bulbapedia, «Challenge (HOME)», copia del 2026-11-03 (`_notes/fonti/raccolte/bulbapedia-home-2026-11-03/challenge.wiki`, righe 1321-1667); stato dalle foto 4-9 del proprietario del 2026-11-26 (privato, `_notes/fonti/consegne/2026-11-26-home-giro17-e-scambi/`). Come si completa una sfida «Trade X and Y!» non lo dice né Bulbapedia né Serebii (letta il 2026-11-26): se basta scambiare via uno X e uno Y, o se serve uno scambio di X contro Y, non lo dice nemmeno il dettaglio della sfida nell'app (il proprietario, 2026-11-26): il giro 18 porta quindi entrambe le metà di ogni coppia del 3DS, che bastano per entrambe le letture. La prova del 2026-12-01 ha scartato la prima lettura: Cranidos e Shieldon, mandati via ciascuno con uno scambio della Scatola Magica, hanno lasciato la sfida «Trade Cranidos and Shieldon!» a 0/1, mentre il contatore della Scatola Magica è salito da 30 a 40 (foto del proprietario del 2026-12-02, privato, `_notes/fonti/consegne/2026-12-02-telegram-scatola-magica/`). Resta la seconda, cioè uno scambio che dà via X e riceve Y, e la prova del 2026-12-02 l'ha confermata: un Electivire dato nel GTS in cambio di un Magmortar ha completato «Trade Electivire and Magmortar!» (foto del proprietario del 2026-12-02, privato, `_notes/fonti/consegne/2026-12-02-telegram-gts/`). Per ogni coppia basta quindi una metà da dare, purché nel GTS ci sia qualcuno che offre l'altra e chiede quella. Ogni scambio dà via il Pokémon per sempre: per gli scambi servono esemplari in più, non quelli della collezione.

| Sfida | Soglie | Stato il 2026-11-26 |
|---|---|---|
| Trade using the GTS! | 5/25/50 | 37/50 nella foto del proprietario del 2026-12-07, dopo Lunatone dato per Solrock (36/50 il 2026-12-02 sera: 34 dopo Gardevoir, Glalie e Hitmonlee, 36 dopo Latias e Meowstic); mancano 13 |
| Trade using the Wonder Box! | 5/25/50 | COMPLETATA, 50/50: la finestra della sfida mostra la medaglia d'oro nella foto del proprietario del 2026-12-02 sera, dopo che i 10 rimessi nella Scatola Magica sono stati scambiati |
| Trade using a Room Trade! | 5/25/50 | non cominciata, barra vuota nella foto 8 |
| Host Room Trades! | 1/5/20 | non cominciata, barra vuota; chiede il piano Premium |
| Have a Room Trade with 20 people in it! | una volta | non fatta; chiede una stanza piena, cioè la comunità |
| Deposit 10 Pokémon at once in the Wonder Box! | una volta | fatta, icona colorata nella foto 4 |

Coppie con entrambe le metà nei giochi del 3DS (20): Cranidos e Shieldon; Electivire e Magmortar; Gardevoir e Gallade; Glalie e Froslass; Hitmonlee e Hitmonchan; Latias e Latios; Lunatone e Solrock; Meowstic maschio e femmina; Nidoqueen e Nidoking; Nidorino e Gengar; Pikachu e Mimikyu; Pinsir e Heracross; Plusle e Minun; Staryu e Luvdisc; Throh e Sawk; Voltorb e Foongus; Vulpix e Vulpix di Alola; Gastrodon Mare Ovest e Mare Est; Zangoose e Seviper; lo stesso Pokémon due volte.

Coppie con una sola metà nei giochi del 3DS (24), l'altra su Switch: Arcanine (con Arcanine di Hisui); Avalugg (con Avalugg di Hisui); Braviary (con Braviary di Hisui); Corsola (con Corsola di Galar); Darmanitan (con Darmanitan di Galar); Dugtrio (con Wugtrio); Electrode (con Electrode di Hisui); Farfetch'd (con Farfetch'd di Galar); Goodra (con Goodra di Hisui); Lilligant (con Lilligant di Hisui); Linoone (con Linoone di Galar); Meowth (con Meowth di Galar); Mr. Mime (con Mr. Mime di Galar); Quagsire (con Clodsire); Qwilfish (con Qwilfish di Hisui); Rapidash (con Rapidash di Galar); Scizor (con Kleavor); Slowking (con Slowking di Galar); Stunfisk (con Stunfisk di Galar); Tentacruel (con Toedscruel); Weavile (con Sneasler); Weezing (con Weezing di Galar); Yamask (con Yamask di Galar); Zoroark (con Zoroark di Hisui).

Coppie della sola Switch (7): Armarouge e Ceruledge; Great Tusk e Iron Treads; Koraidon e Miraidon; Basculegion maschio e femmina; Polteageist e Sinistcha; Roaring Moon e Iron Valiant; Slither Wing e Iron Moth.

## Le liste della comunità, voce per voce

Controllo finale del 2026-12-01, chiesto dal proprietario prima del giro 19 perché a ogni giro emergeva qualcosa di nuovo. Un agente ha cercato sul web ogni lista, guida, video e discussione su ciò che si perde con la chiusura di Bank: 73 fonti trovate, 54 lette, 19 non leggibili (blocchi anti-bot, video senza sottotitoli) e dichiarate tali in `pokedex-home-completo/data/controllo-finale-esterno.json`, dove sta l'esito di ogni voce con il suo motivo. Le 114 voci estratte sono confrontate con le misure di questo documento e con riscontri diretti sugli esemplari in HOME: coperta da una misura 73; procedura, non una mancanza 22; fuori dagli assi adottati 10; non dipende da Bank 6; da decidere dal proprietario 2; smentita dalla libreria 1.

- Da decidere dal proprietario (2): Le date: Poké Transfer riscrive la data dei Pokémon di quarta generazione; la ridatazione dei 1964 già in HOME (ADR-128) è rimandata alla fine e dopo la chiusura non si può più fare.
- Smentita dalla libreria (1): Il Pikachu con il berretto di Partner non esce cromatico in Ultrasole e Ultraluna: l'unico Pikachu fisso è quello di Ohana senza berretto (Encounters7USUM.cs riga 39), il berretto esiste solo come dono evento con il cromatico bloccato.
- Fuori dagli assi adottati (10): Obiettivi da collezionista che il progetto non ha adottato: cromatici di ogni specie nel gioco della sua regione, Pokédex vivente per origine, combinazioni di mosse per Spada e Scudo, luoghi d'incontro particolari, catture a tempo, esemplari tenuti per speculazione. Spinda in Safari Ball (2 in HOME) e Victini con l'allenatore del progetto (14) ci sono; il Greninja con il Fiocco Maestro è una combinazione di specie e fiocco che il progetto non ha adottato.
- Non dipende da Bank (6): Doni di HOME, sfida del Pokédex di Rosso Fuoco e Verde Foglia per Switch, ricompense dentro i giochi del 3DS (Amuleto cromatico, sfondi del Photo Club, dialoghi di Morimoto). La sincronia del Pokédex di Bank con quello di HOME riguarda chi deposita Pokémon non suoi.

## I cromatici che si perdono con Bank

La misura nasce il 2026-11-30, quando il video di Methodical «These Shinies are About to Become Impossible» ha nominato il Rattata di Alola cromatico e il proprietario ha fatto notare che i cromatici erano stati coperti solo dove una fonte ne nominava uno (L-018). `tools/pkhex-cromatici-solo-3ds` chiede alla libreria PKHeX, per ogni specie e forma, se dopo la chiusura resta un incontro non bloccato che dia un cromatico legale su Switch o in GO. Per Deoxys e Silvally la forma si cambia in gioco anche su Switch, quindi conta un cromatico di qualunque forma. La regola dell'universo: specie+forma presenti in una tabella personale Gen1-Gen9 (ZA compresa), escluse forme da sola battaglia, fuse, totem, indici di forma inesistenti, Pichu orecchie a punta.

| Specie e forma | Perché si perde | Cromatici in HOME |
|---|---|---|
| 151 Mew | solo dai giochi del 3DS | 5 |
| 251 Celebi | solo dai giochi del 3DS | 1 |
| 385 Jirachi | solo dai giochi del 3DS | 9 |
| 386 Deoxys | solo dai giochi del 3DS | 2 |
| 386 Deoxys Attack | solo dai giochi del 3DS | 2 |
| 386 Deoxys Defense | solo dai giochi del 3DS | 2 |
| 386 Deoxys Speed | solo dai giochi del 3DS | 2 |
| 772 Tipo Zero | solo dai giochi del 3DS | 1 |
| 773 Silvally | solo dai giochi del 3DS | 16 |
| 773 Silvally Fighting | solo dai giochi del 3DS | 16 |
| 773 Silvally Flying | solo dai giochi del 3DS | 16 |
| 773 Silvally Poison | solo dai giochi del 3DS | 16 |
| 773 Silvally Ground | solo dai giochi del 3DS | 16 |
| 773 Silvally Rock | solo dai giochi del 3DS | 16 |
| 773 Silvally Bug | solo dai giochi del 3DS | 16 |
| 773 Silvally Ghost | solo dai giochi del 3DS | 16 |
| 773 Silvally Steel | solo dai giochi del 3DS | 16 |
| 773 Silvally Fire | solo dai giochi del 3DS | 16 |
| 773 Silvally Water | solo dai giochi del 3DS | 16 |
| 773 Silvally Grass | solo dai giochi del 3DS | 16 |
| 773 Silvally Electric | solo dai giochi del 3DS | 16 |
| 773 Silvally Psychic | solo dai giochi del 3DS | 16 |
| 773 Silvally Ice | solo dai giochi del 3DS | 16 |
| 773 Silvally Dragon | solo dai giochi del 3DS | 16 |
| 773 Silvally Dark | solo dai giochi del 3DS | 16 |
| 773 Silvally Fairy | solo dai giochi del 3DS | 16 |
| 803 Poipole | solo dai giochi del 3DS | 14 |
| 804 Naganadel | solo dai giochi del 3DS | 2 |
| 19 Rattata Alola | dopo la chiusura solo dallo scambio di Let's Go o da GO, mai catturati né nati da un uovo in un gioco della serie principale | 1 |
| 20 Raticate Alola | dopo la chiusura solo dallo scambio di Let's Go o da GO, mai catturati né nati da un uovo in un gioco della serie principale | 1 |

## Che cosa resta fuori da Bank, per scelta o perché non esiste fino al 3DS

Gli eventi di Scarlatto e Violetto, che il proprietario non ha, si recuperano scambiando con la comunità dopo la chiusura di Bank, a cominciare dal Dragapult con il marchio dell'Imbattibile; le sfide della sola Switch qui sopra; le forme e i fiocchi che si prendono solo giocando su Switch (`COPERTURA-LOTTI.md`, `FIOCCHI-PRIMA-DI-BANK.md`). La loro sorte è in `pending.md`, nelle voci da ricordare sempre.

