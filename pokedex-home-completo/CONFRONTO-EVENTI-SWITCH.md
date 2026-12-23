# Confronto delle liste di eventi di Bulbapedia con i lotti per Switch

> Documento generato da `tools/confronta-eventi-switch.py` dalle liste di Bulbapedia lette con l'API il 2026-12-18 (`tools/fetch-bulbapedia.py`, 14 pagine, copia in `_notes/fonti/raccolte/bulbapedia-eventi-switch-2026-12-18/`), dal rapporto del lotto completo `_notes/lotti/lotto-eventi-switch-completo/` e dal manifesto del lotto scelto (741 esemplari). Non si modifica a mano: si rigenera.

## Che cosa si conta

Le schede dei Pokémon delle liste di eventi di Spada e Scudo, Scarlatto e Violetto, Diamante Lucente e Perla Splendente, Leggende Arceus, Leggende Z-A e Let's Go, comprese quelle della Cina continentale e degli scambi di persona dell'ottava generazione: 234 in tutto. Le liste degli oggetti non portano Pokémon e non si contano; i regali di HOME stanno in `DONI-HOME.md`. Una scheda con il numero di carta si cerca per numero; una senza, per specie e allenatore nella stessa base e, se l'allenatore non trova la carta, per specie e titolo, preferendo le carte non ancora abbinate, purché ne resti una sola. Una scheda è nel lotto scelto se il lotto tiene la sua carta con la sua specie; «carta nel lotto, specie no» vuol dire che il lotto tiene la carta con un'altra specie. La forma non si confronta, perché le schede non la portano.

| Esito | Schede |
|---|---|
| nel lotto scelto | 220 |
| scambio di persona | 13 |
| assente dalla libreria, già ricevuta | 1 |

## Per gioco

| Gioco | Nel lotto scelto | Altro |
|---|---|---|
| Spada e Scudo | 82 | scambio di persona 7 |
| Scarlatto e Violetto | 101 | nessuno |
| Diamante Lucente e Perla Splendente | 6 | scambio di persona 5 |
| Leggende Arceus | 7 | scambio di persona 1 |
| Leggende Z-A | 9 | assente dalla libreria, già ricevuta 1 |
| Let's Go | 15 | nessuno |

## Le schede che non sono nel lotto scelto

| Gioco | Carta | Specie | Allenatore | Date | Esito |
|---|---|---|---|---|---|
| Leggende Z-A | 1614 | Yveltal | Kalos |  | assente dalla libreria, già ricevuta |
| Leggende Arceus |  | Bidoof | ポケタイムス |  | scambio di persona |
| Diamante Lucente e Perla Splendente |  | Bidoof | ポケタイムス |  | scambio di persona |
| Spada e Scudo |  | Dedenne | デデンクス |  | scambio di persona |
| Spada e Scudo |  | Dedenne | デデンクス |  | scambio di persona |
| Spada e Scudo |  | Dedenne | デデンクス |  | scambio di persona |
| Diamante Lucente e Perla Splendente |  | Buizel | ポケタイムス | December 18 and 26, 2021 | scambio di persona |
| Diamante Lucente e Perla Splendente |  | Buizel | ポケタイムス | December 18 and 26, 2021 | scambio di persona |
| Diamante Lucente e Perla Splendente |  | Stantler | ポケタイムス | December 18, 2021 | scambio di persona |
| Spada e Scudo |  | Gible | ポケタイムス | December 18, 2021 | scambio di persona |
| Diamante Lucente e Perla Splendente |  | Stantler | ポケタイムス | December 24, 2021 | scambio di persona |
| Spada e Scudo |  | Gible | ポケタイムス | December 24, 2021 | scambio di persona |
| Spada e Scudo |  | Chansey | ポケタイムス |  | scambio di persona |
| Spada e Scudo |  | Clefairy | ポケタイムス | May 1, 2020 | scambio di persona |

## Che cosa ne segue

Gli scambi di persona sono esemplari passati da una persona reale a un giocatore, con l'allenatore di chi li dava: per il verificatore sono catture ordinarie con quell'allenatore, non hanno una carta e non si ricreano come eventi. Una carta assente dalla libreria non si genera finché una release della libreria non la aggiunge: `tools/controlla-eventi-nuovi.py` sorveglia le release e, quando ne arriva una nuova, si rigenerano il lotto completo e questo confronto.

La carta 1614 di Leggende Z-A è lo Yveltal cromatico di Leggende Z-A, dal 10 dicembre 2026, già ricevuto dal proprietario.
