# Catalogo delle distribuzioni di evento di generazione 3

Questo file è generato da `tools/catalogo-eventi-gen3.py` e non si modifica a mano: si rigenera. La fonte è la tabella `PKHeX.Core/Legality/Encounters/Data/Gen3/EncountersWC3.cs` di `PKHeX`, con il vocabolario dei metodi preso da `PKHeX.Core/Legality/RNG/PIDType.cs` dello stesso repository. Il comando è `python tools/catalogo-eventi-gen3.py --pkhex <percorso del clone>`, e il clone non è una dipendenza di questo repository: si passa sulla riga di comando, come per i disassemblati.

Il catalogo serve a una domanda operativa del sottoprogetto: quali eventi sono esistiti e con quale metodo di generazione, perché è il metodo e non il campo visibile a distinguere una ricreazione fedele da un dato costruito a mano. Chi ha bisogno del ragionamento, e non dell'elenco, legga `STUDIO-02-metodi-di-generazione.md`.

Le ultime due colonne, «Luogo» e «Liv. incontro», sono il luogo d'incontro e il livello d'incontro registrati nell'esemplare. Il luogo non è un parametro della singola voce: la classe `EncounterGift3` lo fissa a una costante, e qui è letta da `PKHeX.Core/Legality/Encounters/Templates/Gen3/Gifts/EncounterGift3.cs`. Ciò che distingue una voce dall'altra è il livello d'incontro, che la fonte pone uguale al livello nella forma a tre argomenti, a 0 nella forma con l'argomento uovo se `met` è omesso, e al valore di `met:` se dichiarato. Due avvertenze sul contenuto. La prima è che le date degli eventi non compaiono, perché la fonte le porta soltanto in alcuni commenti di blocco e indovinare le altre sarebbe peggio che ometterle: dove il blocco le dichiara, il titolo del blocco le riporta. La seconda è che il nome della specie viene dal commento di riga della fonte, e dove il commento manca resta il numero interno, che è comunque il dato con cui si cerca.

## Che cosa contiene, in numeri

Le voci sono 177, divise nei quattro insiemi in cui la fonte le tiene separate.

| Insieme | Voci | Perché è separato |
|---|---|---|
| `Common` | 3 | voci consultate più spesso, tenute separate dalla fonte per comodità |
| `Japan` | 23 | distribuzioni giapponesi |
| `International` | 97 | distribuzioni internazionali, divise per lingua dove la lingua cambia il nome dell'allenatore |
| `Eggs` | 54 | distribuzioni consegnate come uova, dove l'allenatore è il ricevente |

## I metodi di generazione, e quanto pesano

La colonna della descrizione riporta la dichiarazione della fonte in inglese e non una sua traduzione, perché è la definizione del metodo e una parafrasi non sarebbe citabile. La sigla BACD nomina l'ordine con cui le quattro estrazioni del generatore compongono il valore di personalità e i valori individuali, ed è invertito rispetto a quello degli incontri ordinari: è questa inversione, e non un algoritmo diverso, la firma di un esemplare da evento.

| Metodo | Voci | Che cosa dichiara la fonte |
|---|---|---|
| `BACD_R_A` | 114 | Event Reversed Order PID restricted to 16bit Origin Seed, anti-shiny. |
| `Method_2` | 25 | Method 2. Generatore: LCRNG. |
| `BACD_R` | 16 | Event Reversed Order PID restricted to 16bit Origin Seed |
| `BACD_TA` | 9 | Event Reversed Order PID restricted to 16bit Origin Seed, consuming 2 calls select the event gift index, anti-shiny. |
| `BACD_RBCD` | 4 | Event Reversed Order PID restricted to [0,213] Origin Seed, shiny (Binary Coded Decimal hh:mm:ss timestamp digit sum from RTC). |
| `BACD_U` | 4 | Event Reversed Order PID without Origin Seed restrictions |
| `BACD_TS` | 2 | Event Reversed Order PID restricted to 16bit Origin Seed, consuming 2 calls select the event gift index, force-shiny. |
| `BACD_M` | 1 | Event Reversed Order PID with Origin Seed restrictions, only using the Mystry Mew table. |
| `BACD_U_AX` | 1 | Event Reversed Order PID without Origin Seed restrictions, anti-shiny (xor) |
| `Channel` | 1 | Generation 3 Pokémon Channel Jirachi. Generatore: XDRNG. |

Restano nell'enumerazione, e nessuna voce li usa, i metodi `BACD`, `BACD_A`, `BACD_AX`, `BACD_EA`, `BACD_EAX`, `BACD_ES`, `BACD_S`. Il fatto va registrato perché è un risultato negativo e non una lacuna: la fonte dichiara accanto a due di essi che nessun evento li ha mai generati, e conservarli documenta lo spazio delle possibilità invece dei soli casi occorsi.

## Le derivazioni del sesso dell'allenatore di provenienza

La fonte le tiene in un'enumerazione propria e dichiara che, quando è casuale, il sesso è determinato dopo il valore di personalità e i valori individuali, e in un caso dopo l'oggetto tenuto. Sono la parte del formato che una ricreazione sbaglia più facilmente, perché non è visibile in gioco.

| Sigla | Che cosa fa | Voci |
|---|---|---|
| `Recipient` | copiato dal ricevente | 1 |
| `Only0` | sempre 0 | 33 |
| `Only1` | sempre 1 | 6 |
| `RandAlgo` | algoritmo proprio, che la fonte dichiara di non verificare con la logica ordinaria | 1 |
| `RandD3` | divisione per 3 | 5 |
| `RandS3` | scorrimento di 3 | 2 |
| `RandS7` | scorrimento di 7 | 97 |
| `RandSG15` | scorrimento di 15, dopo l'oggetto | 3 |
| `RandD3_0` | divisione per 3, obbligata a 0, evento a due allenatori | 2 |
| `RandD3_1` | divisione per 3, obbligata a 1, evento a due allenatori | 2 |

## Le voci, per insieme e per blocco

### Insieme `Common`


Blocco: senza intestazione nella fonte

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Mew | 10 | `MYSTRY` | English | 06930 | `BACD_M` | Never | `RandD3` | incontro fatidico | 255 | 10 |
| specie 385 | 05 | `WISHMKR` | English | 20043 | `BACD_R` | Random | `Only0` |  | 255 | 5 |
| specie 385 | 05 | `CHANNEL` |  | 40122 | `Channel` | Random | `RandAlgo` |  | 255 | 0 |

### Insieme `Japan`


Blocco: senza intestazione nella fonte

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Berry Fix Ruby | 05 | `ルビー` | Japanese | 21121 | `BACD_RBCD` | Always | `RandD3_1` |  | 255 | 5 |
| Berry Fix Sapphire | 05 | `サファイア` | Japanese | 21121 | `BACD_RBCD` | Always | `RandD3_0` |  | 255 | 5 |
| Negai Boshi Jirachi | 05 | `ネガイボシ` | Japanese | 30719 | `BACD_TA` | Never | `Only0` |  | 255 | 5 |
| Negai Boshi Jirachi (Match Recipient) | 05 | `ネガイボシ` | Japanese | 30719 | `BACD_U_AX` | Never | `Recipient` |  | 255 | 5 |
| Tanabata Jirachi (2004) | 05 | `タナバタ` | Japanese | 40707 | `BACD_R_A` | Never | `Only1` |  | 255 | 5 |
| ANA Pikachu | 10 | `ＡＮＡ` | Japanese | 41205 | `BACD_R_A` | Never | `Only0` |  | 255 | 10 |
| PokéPark Meowth | 05 | `ポケパーク` | Japanese | 50318 | `BACD_R_A` | Never | `Only0` |  | 255 | 5 |
| Yokohama Pikachu | 10 | `ヨコハマ` | Japanese | 50319 | `BACD_R_A` | Never | `Only0` |  | 255 | 10 |
| Hadou Mew | 10 | `ハドウ` | Japanese | 50716 | `BACD_R_A` | Never | `RandD3` | incontro fatidico | 255 | 10 |
| GW Pikachu | 10 | `ＧＷ` | Japanese | 50425 | `BACD_R_A` | Never | `RandS3` |  | 255 | 10 |
| Sapporo Pikachu | 10 | `サッポロ` | Japanese | 50701 | `BACD_R_A` | Never | `Only0` |  | 255 | 10 |
| Tanabata Jirachi (2005) | 05 | `タナバタ` | Japanese | 50707 | `BACD_R_A` | Never | `Only1` |  | 255 | 5 |
| Festa Metang | 30 | `フェスタ` | Japanese | 02005 | `BACD_R_A` | Never | `Only0` | nastro nazionale | 255 | 30 |
| Sunday Wobbuffet | 05 | `サンデー` | Japanese | 50701 | `BACD_R_A` | Never | `RandS3` |  | 255 | 5 |
| Regirock | 40 | `ハドウ` | Japanese | 50901 | `BACD_R_A` | Never | `RandSG15` |  | 255 | 40 |
| Regice | 40 | `ハドウ` | Japanese | 50901 | `BACD_R_A` | Never | `RandSG15` |  | 255 | 40 |
| Registeel | 40 | `ハドウ` | Japanese | 50901 | `BACD_R_A` | Never | `RandSG15` |  | 255 | 40 |
| PokéPark Mew | 30 | `ポケパーク` | Japanese | 60510 | `BACD_R_A` | Never | `RandD3` | incontro fatidico | 255 | 30 |
| PokéPark Celebi | 30 | `ポケパーク` | Japanese | 60623 | `BACD_R_A` | Never | `RandS7` |  | 255 | 30 |
| Tanabata Jirachi (2006) | 05 | `タナバタ` | Japanese | 60707 | `BACD_R_A` | Never | `RandS7` |  | 255 | 5 |
| Mitsurin Celebi (2006) | 10 | `ミツリン` | Japanese | 60720 | `BACD_R_A` | Never | `RandS7` |  | 255 | 10 |
| PokéPark Jirachi (2006) | 30 | `ポケパーク` | Japanese | 60731 | `BACD_R_A` | Never | `RandD3` |  | 255 | 30 |
| PokéPark Jirachi (2006) | 30 | `ポケパーク` | Japanese | 60830 | `BACD_R_A` | Never | `RandD3` |  | 255 | 30 |

### Insieme `International`


Blocco: EBGames/GameStop (March 1, 2004, to April 22, 2007), also via multi-game discs

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Berry Fix Ruby | 5 | `RUBY` | English | 30317 | `BACD_RBCD` | Always | `RandD3_1` |  | 255 | 5 |
| Berry Fix Sapphire | 5 | `SAPHIRE` | English | 30317 | `BACD_RBCD` | Always | `RandD3_0` |  | 255 | 5 |

Blocco: English

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Charizard | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Pikachu | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Articuno | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Raikou | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Entei | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Suicune | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Lugia | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Ho-Oh | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latias | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latios | 70 | `10ANNIV` | English | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |

Blocco: French

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Charizard | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Pikachu | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Articuno | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Raikou | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Entei | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Suicune | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Lugia | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Ho-Oh | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latias | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latios | 70 | `10ANNIV` | French | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |

Blocco: German

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Charizard | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Pikachu | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Articuno | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Raikou | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Entei | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Suicune | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Lugia | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Ho-Oh | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latias | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latios | 70 | `10JAHRE` | German | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |

Blocco: Italian

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Charizard | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Pikachu | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Articuno | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Raikou | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Entei | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Suicune | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Lugia | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Ho-Oh | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latias | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latios | 70 | `10ANNI` | Italian | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |

Blocco: Spanish

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Charizard | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Pikachu | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Articuno | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Raikou | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Entei | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Suicune | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Lugia | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Ho-Oh | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latias | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latios | 70 | `10ANIV` | Spanish | 06227 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |

Blocco: Aura Mew

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Mew | 10 | `Aura` |  | 20078 | `BACD_R_A` | Never | `RandS7` | incontro fatidico | 255 | 10 |

Blocco: English Events

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Metang | 30 | `ROCKS` | English | 02005 | `BACD_R_A` | Never | `Only0` | nastro nazionale | 255 | 30 |
| Deoxys | 70 | `DOEL` | English | 28606 | `BACD_R_A` | Never | `RandS7` | incontro fatidico | 255 | 70 |
| Deoxys | 70 | `SPACE C` | English | 00010 | `BACD_R_A` | Never | `RandS7` | incontro fatidico | 255 | 70 |

Blocco: Party of the Decade

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Bulbasaur | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Charizard | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Blastoise | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Pikachu (Fly) | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Alakazam | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Articuno | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Zapdos | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Moltres | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Dragonite | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Typhlosion | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Espeon | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Umbreon | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Raikou | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Entei | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Suicune | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Tyranitar | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Blaziken | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Absol | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latias | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latios | 70 | `10 ANIV` | English | 06808 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |

Blocco: Journey Across America

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Bulbasaur | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Charizard | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Blastoise | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Pikachu (No Fly) | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Alakazam | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Articuno | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Zapdos | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Moltres | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Dragonite | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Typhlosion | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Espeon | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Umbreon | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Raikou | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Entei | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Suicune | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Tyranitar | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Celebi | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Blaziken | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Absol | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latias | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |
| Latios | 70 | `10 ANIV` | English | 00010 | `BACD_R_A` | Never | `RandS7` |  | 255 | 70 |

### Insieme `Eggs`


Blocco: Pokémon Box -- Recipient

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Swablu Egg with False Swipe | 5 | `ＡＺＵＳＡ` |  |  | `BACD_U` |  | `Only1` |  | 255 | 0 |
| Zigzagoon Egg with Extreme Speed | 5 | `ＡＺＵＳＡ` |  |  | `BACD_U` |  | `Only1` |  | 255 | 0 |
| Skitty Egg with Pay Day | 5 | `ＡＺＵＳＡ` |  |  | `BACD_U` |  | `Only1` |  | 255 | 0 |
| Pichu Egg with Surf | 5 | `ＡＺＵＳＡ` |  |  | `BACD_U` |  | `Only1` |  | 255 | 0 |

Blocco: PCJP - Pokémon Center 5th Anniversary Eggs (April 25 to May 18, 2003)

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Pichu with Teeter Dance | 5 | `PCJPEggTrainerName` |  |  | `BACD_TS` | Always | `Only0` |  | 255 | 0 |
| Pichu with Wish | 5 | `PCJPEggTrainerName` |  |  | `BACD_TS` | Always | `Only0` |  | 255 | 0 |
| Pichu with Teeter Dance | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |
| Pichu with Wish | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |
| Ralts with Charm | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |
| Ralts with Wish | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |
| Absol with Spite | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |
| Absol with Wish | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |
| Bagon with Iron Defense | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |
| Bagon with Wish | 5 | `PCJPEggTrainerName` |  |  | `BACD_TA` |  | `Only0` |  | 255 | 0 |

Blocco: PCJP Egg Pokémon Present Eggs - Wondercard (March 21 to April 4, 2004)

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Oddish with Leech Seed | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Meowth with Petal Dance | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Poliwag with Sweet Kiss | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Bellsprout with Teeter Dance | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |

Blocco: PCNY Wish Eggs - Wondercard (December 16, 2004, to January 2, 2005)

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Farfetch'd with Wish & Yawn | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Drowzee with Wish & Belly Drum | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Exeggcute with Wish & Sweet Scent | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Lickitung with Wish & Heal Bell | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Chansey with Wish & Sweet Scent | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Kangaskhan with Wish & Yawn | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |

Blocco: PokéPark Eggs - Wondercard (March 12 to May 8, 2005)

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Psyduck with Mud Sport | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Pichu with Follow me | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Igglybuff with Tickle | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Corsola with Mud Sport | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Taillow with Feather Dance | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Surskit with Mud Sport | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Whismur with Teeter Dance | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Skitty with Rollout | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Plusle with Water Sport | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Minun with Mud Sport | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Spoink with Uproar | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Spinda with Sing | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Cacnea with Encore | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Corphish with Water Sport | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |
| Wynaut with Tickle | 5 | `M2WishEggOT` |  |  | `Method_2` |  |  | incontro fatidico | 255 | 0 |

Blocco: PokéPark  Eggs - DS Download Play (March 12 to May 8, 2005)

| Specie | Liv. | Allenatore | Lingua | Identificativo | Metodo | Lucentezza | Sesso OT | Marche | Luogo | Liv. incontro |
|---|---|---|---|---|---|---|---|---|---|---|
| Psyduck with Mud Sport | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Pichu with Follow Me | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Igglybuff with Tickle | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Corsola with Mud Sport | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Taillow with Feather Dance | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Surskit with Mud Sport | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Whismur with Teeter Dance | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Skitty with Rollout | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Plusle with Water Sport | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Minun with Mud Sport | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Spoink with Uproar | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Spinda with Sing | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Cacnea with Encore | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Corphish with Water Sport | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
| Wynaut with Tickle | 5 | `ポケパーク` |  | 50318 | `BACD_R` |  | `Only0` |  | 255 | 0 |
