# La connettività verso HOME, e che cosa vuol dire per i nostri lotti

> Documento autorato, nato il 2026-11-03 su richiesta del proprietario, che voleva una tabella di connettività del progetto aggiornata. La fonte è la tabella della comunità di r/PokemonHome, «Pokémon HOME Connectivity Chart - Updated 2026.10.07» di Muddy0258, post `1x128s6` del 2026-10-08, registrata in `SOURCES.md` e conservata fuori da Git in `_notes/fonti/reddit/reddit-pokemonhome-1x128s6-2026-11-03/immagini/`. Le regole in fondo alla tabella sono state lette a piena risoluzione e sono trascritte fedelmente; i percorsi sono stati letti su una vista ridotta e la direzione di ogni freccia va riguardata sull'originale prima di citarla come fatto. Non è una fonte ufficiale: dove una regola tocca un passo della roadmap, conta il giudizio della libreria di PKHeX e la prova del passo 1.

## I percorsi, dalla terza generazione a HOME

La tabella separa i giochi in riquadri. Dentro un riquadro con il bordo spesso ogni gioco scambia con tutti gli altri, comprese le copie dello stesso gioco. Le frecce rosse sono trasferimenti a senso unico, quelle verdi trasferimenti o scambi nei due sensi, le gialle percorsi con restrizioni, le azzurre percorsi bloccati per regione o lingua.

La terza generazione, cioè Rubino, Zaffiro, Rosso Fuoco, Verde Foglia e Smeraldo, scambia nei due sensi con Colosseum, XD e Pokémon Box, e sale a senso unico in quarta generazione con il Parco Amici. Vi entrano le cartucce di distribuzione e Pokémon Channel, e, su percorsi bloccati per regione, i dischi dimostrativi e la cartuccia giapponese delle bacche. La quarta generazione, Diamante, Perla, Platino, HeartGold e SoulSilver, riceve da My Pokémon Ranch e da Pokémon Battle Revolution e sale a senso unico in quinta generazione con il Trasferitore. La quinta generazione, Nero, Bianco, Nero 2 e Bianco 2, riceve dal Dream World e dal Dream Radar e sale a senso unico nella banca con Poké Transporter. Le Console Virtuali di prima e seconda generazione salgono anch'esse a senso unico con Poké Transporter, con un ramo giapponese e uno coreano separati.

La banca scambia nei due sensi con X, Y, Rubino Omega e Zaffiro Alpha, e con Sole, Luna, Ultrasole e Ultraluna. Richiede il pass a pagamento. Dalla banca a HOME il percorso è a senso unico e solo con il piano Premium di HOME.

HOME scambia nei due sensi con Let's Go Pikachu ed Eevee, Spada e Scudo, Diamante Lucente e Perla Splendente, Leggende Arceus, Scarlatto e Violetto, Leggende Z-A e Pokémon Champions. Riceve a senso unico da Pokémon GO e dalle versioni per Switch di Rosso Fuoco e Verde Foglia.

Precisazione del progetto, del 2026-12-23, che non sta nella tabella: con Pokémon Champions il percorso nei due sensi vale solo per un Pokémon di HOME portato in visita, che resta bloccato in HOME finché non torna; i Pokémon nati in Champions, cioè regali, reclutati ed eventi, non si depositano in HOME e non contano per la collezione. Lo dicono la libreria di PKHeX, che per un esemplare di HOME conosce verso Champions i soli stati «depositato», bloccato finché non torna, e «restituito» (`PKHeX.Core/PKM/HOME/GameDataPC9.cs`, enumerazione `ChampionsTransferState`) e non ha incontri con Champions come gioco d'origine (`Legality/Encounters/Generator/EncounterGenerator.cs`, `EncounterGeneratorDummy` per Champions), e le fonti già registrate: la collezione di theSLAYER in `SOURCES.md`, per cui i regali e i reclutati di Champions non escono dal gioco, e la campagna con GO di `DONI-HOME.md`, che porta in Champions Pokémon di HOME come visitatori.

## Le regole, trascritte

I percorsi di trasferimento e di scambio accettano ogni specie e forma presente in entrambi i giochi ai due capi del percorso, salvo quelli che accettano solo una selezione di Pokémon e con le restrizioni seguenti.

Pikachu Compagno, Eevee Compagno, Pichu Spunzorecchio, Kyurem Bianco, Kyurem Nero, Necrozma Criniera del Vespro, Necrozma Ali dell'Aurora, Calyrex Cavaliere Glaciale e Calyrex Cavaliere Spettrale non si possono spostare.

I Pokémon non passano fra le copie in lingua coreana di Diamante, Perla, Platino, HeartGold e SoulSilver e le copie in altre lingue degli stessi giochi.

Pikachu Cosplay si sposta solo fra Rubino Omega e Zaffiro Alpha.

I Pokémon leggendari, misteriosi e Ultracreature provenienti da Pokémon GO, salvo Meltan e Melmetal, non si spostano da HOME verso un salvataggio che non abbia già ottenuto un Pokémon della stessa forma. Mew non si sposta da Pokémon GO a Let's Go Pikachu o Let's Go Eevee.

Pikachu con il Berretto Originale, Pikachu con il Berretto Mondiale, Spinda, Dialga e Palkia Forma Origine, Keldeo Forma Risoluta, Zygarde, Zacian Spada Suprema, Zamazenta Scudo Supremo ed Eternatus non si spostano da Pokémon GO a HOME. Nemmeno i Pokémon Ombra, quelli allenati con l'Allenamento Supremo e quelli con il fattore Gigamax.

Nincada originario di Diamante Lucente o Perla Splendente non si sposta da HOME verso altri giochi che quei due; Nincada originario di altri giochi non si sposta da HOME verso quei due. Spinda non si sposta fra HOME e Diamante Lucente o Perla Splendente. I Pokémon allenati con l'Allenamento Supremo sotto il livello 100 non si spostano da HOME a Diamante Lucente o Perla Splendente.

Un solo esemplare di ciascuna specie ottenibile una sola volta per salvataggio in Diamante Lucente, Perla Splendente e nelle versioni per Switch di Rosso Fuoco e Verde Foglia si sposta liberamente da un salvataggio verso HOME.

## Un'aggiunta da un'altra fonte: che cosa HOME rifiuta da Rosso Fuoco e Verde Foglia per Switch

Questa sezione non è trascritta dalla tabella di Muddy0258, che di queste versioni dice solo la regola dell'esemplare unico per salvataggio. Viene dalla pagina «Pokémon HOME» di Bulbapedia, revisione 4692055 del 2026-12-21, letta il 2026-12-23 con il confronto fra revisioni dell'API (copia in `_notes/fonti/raccolte/differenze-fonti-vive-2026-12-22/`); la pagina è sorvegliata in `data/fonti-sorvegliate.json`. Un Pokémon che non si può ottenere normalmente nelle versioni per Switch di Rosso Fuoco e Verde Foglia non si trasferisce: Mew, Celebi, Latias, Latios, Kyogre, Groudon, Rayquaza e Jirachi compaiono come Uovo, e ogni altro Pokémon non ottenibile compare normale ma il trasferimento dà un codice d'errore. Anche un Pokémon altrimenti ammesso è bloccato se ha un attributo impossibile in quelle versioni, e la pagina nomina le statistiche gara o il lustro aumentati, un fiocco ottenibile solo a Hoenn o a Orre, la cattura in Dive Ball o in Premier Ball, un luogo d'incontro a Hoenn e, in una frase aggiunta alla pagina il 2026-12-20 (revisione 4691566, perché i luoghi di Orre coincidono con quelli di Hoenn e di Kanto e si distinguono solo per il gioco d'origine), un gioco d'origine diverso da Rosso Fuoco o Verde Foglia. La pagina ufficiale giapponese delle versioni per Switch con HOME non è stata letta dal progetto, quindi i limiti che eventualmente aggiunge non sono riportati qui.

Ne segue che la via di `STRATEGIA-SWITCH.md` che porta in HOME un esemplare passando da Rosso Fuoco per Switch vale solo per esemplari nati in Rosso Fuoco o Verde Foglia con un luogo d'incontro fuori da Hoenn: i file `.pk3` di Rubino, Zaffiro e Smeraldo delle cartucce del proprietario ne restano fuori, e lo stesso vale per ogni esemplare in Premier Ball.

## Che cosa vuol dire per la roadmap del 2026-10-05

La catena che i nostri lotti percorrono è quella di settima generazione: le copie si ripristinano in Rubino Omega, Luna e Ultraluna, passano alla banca e dalla banca a HOME. La tabella conferma che quel tratto è aperto, nei due sensi fra i giochi e la banca e a senso unico verso HOME, con il piano Premium attivo dal 2026-10-01. Il Parco Amici, il Trasferitore e Poké Transporter non servono più ai lotti, perché gli esemplari sono già scritti nelle copie di sesta e settima generazione (ADR-092).

Due regole toccano voci del progetto. La barriera coreana è quella di ADR-040, chiusa da ADR-096 il 2026-10-05: delle 28 voci coreane di quarta generazione, 27 sono già scritte nelle copie per HOME e la ventottesima sta con la decisione finale. La barriera della tabella vale fra giochi di quarta generazione, e le copie sono di sesta e settima generazione, dove non esiste. Il Pichu Spunzorecchio e il Pikachu Cosplay non compaiono nelle liste del progetto, e la tabella conferma che è corretto così. Il Pikachu Cosplay non può lasciare Rubino Omega e Zaffiro Alpha, quindi non è un'assenza da colmare.

Una regola tocca l'asse senza scadenza di Rosso Fuoco e Verde Foglia per Switch: delle specie ottenibili una volta per salvataggio, in HOME ne passa un solo esemplare. Il Deoxys del Biglietto Aurora e i leggendari del Monte Cordone vanno quindi pianificati uno per specie.
