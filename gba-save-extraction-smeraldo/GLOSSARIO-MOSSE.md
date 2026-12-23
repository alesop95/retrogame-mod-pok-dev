# Glossario delle mosse del lotto, inglese del catalogo contro italiano sullo schermo

Documento generato da `tools/parco_lotta_glossario_mosse.py`, che non traduce nulla: accoppia le due liste di mosse dello stesso esemplare nella stessa posizione, prendendo l'inglese dal catalogo e l'italiano dal dump dei box di PKHeX. Serve a una domanda sola, cioè riconoscere sulla cartuccia italiana l'insieme che il catalogo dichiara in inglese, perché la distanza fra le due grafie è la ragione per cui un insieme giusto può sembrare irriconoscibile: Frana e Rock Slide sono la stessa mossa, e Breccia e Brick Break anche.

Le due fonti di questa corsa sono un catalogo del giro 3 che stava nella cartella temporanea di una sessione e non è stato conservato, e il dump `_notes/lotti/lotto-parco-lotta/Box Data Dump round3.csv`, fuori da git. Il documento quindi non è riproducibile: dal 2026-09-29 è misurato che, rigenerato con il catalogo tracciato di oggi e lo stesso dump, accoppierebbe male le mosse, per esempio Fire Punch con Psichico, e per questo non si rigenera finché il catalogo del giro 3 non viene ricostruito dalla storia del repository e passato con `--catalogo-origine`. Il testo qui sopra e le tabelle che seguono sono quelli della corsa originale; il 2026-12-23 è stata corretta a mano soltanto questa riga, che portava il percorso assoluto della cartella temporanea. La coppia conta, perché un dump esportato prima di una modifica del catalogo produrrebbe corrispondenze sfasate di una mossa: quando il catalogo cambia, il glossario si rigenera sul dump corrispondente, e per un giro già archiviato lo si rigenera sul catalogo di quel giro preso dalla storia del repository.

| Nome nel catalogo | Nome sullo schermo in italiano |
|---|---|
| Aerial Ace | Aeroassalto |
| Amnesia | Amnesia |
| Brick Break | Breccia |
| Calm Mind | Calmamente |
| Counter | Contrattacco |
| Curse | Maledizione |
| Destiny Bond | Destinobbligato |
| Double-Edge | Sdoppiatore |
| Dragon Claw | Dragartigli |
| Dragon Dance | Dragodanza |
| Drill Peck | Perforbecco |
| Earthquake | Terremoto |
| Endure | Resistenza |
| Explosion | Esplosione |
| Flamethrower | Lanciafiamme |
| Hidden Power | Introforza |
| Hyper Beam | Iper Raggio |
| Ice Beam | Geloraggio |
| Ice Punch | Gelopugno |
| Iron Tail | Codacciaio |
| Light Screen | Schermoluce |
| Megahorn | Megacorno |
| Metal Claw | Ferrartigli |
| Metal Sound | Ferrostrido |
| Meteor Mash | Meteorpugno |
| Pain Split | Malcomune |
| Protect | Protezione |
| Psychic | Psichico |
| Recover | Ripresa |
| Reflect | Riflesso |
| Rest | Riposo |
| Return | Ritorno |
| Rock Slide | Frana |
| Seismic Toss | Movim. Sismico |
| Shadow Ball | Palla Ombra |
| Sing | Canto |
| Sleep Talk | Sonnolalia |
| Soft-Boiled | Covauova |
| Steel Wing | Alacciaio |
| Substitute | Sostituto |
| Surf | Surf |
| Swords Dance | Danzaspada |
| Taunt | Provocazione |
| Thunderbolt | Fulmine |
| Toxic | Tossina |

Lo stesso accoppiamento, applicato alle nature, produce il glossario che segue. Vale la stessa avvertenza già registrata sul nome Contatore: PKHeX mostra la localizzazione corrente e non quella dell'epoca, quindi questa tabella dice come si legge il dump, e per i nomi che il gioco del 2004 mostrava resta autorevole la wiki italiana.

| Natura nel catalogo | Natura nel dump |
|---|---|
| Adamant | Decisa |
| Bold | Sicura |
| Brave | Audace |
| Calm | Calma |
| Careful | Cauta |
| Hasty | Lesta |
| Jolly | Allegra |
| Modest | Modesta |
| Relaxed | Placida |
| Sassy | Vivace |
| Timid | Timida |
