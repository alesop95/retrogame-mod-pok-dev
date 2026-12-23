# Esemplari arrivati in HOME da Pokémon GO, e il loro pedigree

> Documento autorato, nato il 2026-11-13 per ADR-125. Gli esemplari delle copie per HOME hanno il pedigree generato da `tools/stampa-collezione.py`, perché esiste un file da cui leggerlo; quelli che arrivano da Pokémon GO o come doni di HOME non hanno una copia, e il loro pedigree si scrive qui dalle foto delle schede di HOME che il proprietario manda. Un campo che la foto non mostra resta «da leggere», non si deduce. Le foto non si citano per nome: si scrive che cosa si è visto e quando.

## Il conteggio di HOME

| Data | Totale osservato | Che cosa è cambiato |
|---|---|---|
| 2026-11-13 | 6198 | giro 10 chiuso |
| 2026-11-13 | 6200 | più il Cyndaquil mandato da GO e il Melmetal del dono per il primo collegamento |
| 2026-11-13 | 6223 | giro 11 chiuso, l'ultimo |
| 2026-11-16 | 6791 | giro 12 (RIDATA2, 568), dato ricostruito il 2026-11-23 dalla `ROADMAP.md`, non da una foto |
| 2026-11-16 | 7221 | giro 13 (RIDATA1, 430), consultato dal proprietario il 2026-11-17 |
| 2026-11-17 | 7466 | giro 14 (DIAMANTE1, 245), foto del proprietario |
| 2026-11-24 | 7825 | giro 15 (VERDEFOGLIA1, 359), riferito dal proprietario; i 996 non ancora liberati |
| 2026-11-25 | 7892 | giro 16 (ZAFFIRO1, 67), foto del proprietario; i 996 non ancora liberati |
| 2026-11-26 | 8557 | giro 17 di chiusura (+665), foto del proprietario |
| 2026-11-27 | 8554 | i tre vecchi «ウッツ?» liberati (-3), foto del proprietario |
| 2026-11-30 | 8647 | giro 18 degli scambi (+93), foto del proprietario |
| 2026-12-02 | 8649 | giro 19 (+2), riferito dal proprietario; il Mewtwo di GO ripreso dal GTS lo stesso giorno potrebbe averlo portato a 8650, non verificato |
| 2026-12-20 | 8646 | tre Tatsugiri portati da HOME in Leggende Z-A (-3), dalle foto della mossa; il totale è un conto, 8649 meno 3, non una foto del totale |
| 2026-12-22 | 8644 | tre starter Alfa di Leggende Z-A ritirati dai Regali misteriosi (+3), foto del totale; il totale atteso senza liberazioni è 8649, quindi ne risultano liberati 5, per deduzione dal totale e non da un conteggio delle voci spuntate |

Dal 2026-11-23, su richiesta del proprietario, il conto si tiene qui per ogni movimento, non solo per i giri. Contano le liberazioni, le sostituzioni, i lotti nuovi e ogni Pokémon mandato da GO. Ogni movimento entra prima fra gli attesi; quando una foto del totale lo conferma, passa nella tabella sopra.

| Movimento atteso | Variazione | Totale atteso dopo | Chi agisce | Stato, con la data |
|---|---|---|---|---|
| liberazione dei 996 vecchi dell'elenco di `tools/elenco-da-liberare.py` (foglio «Da liberare in HOME») | -996 | 7653 | proprietario | in corso al 2026-12-22: cominciata il 2026-11-24, ripresa il 2026-12-20 sul foglio che parte da 8649; 5 già liberati, per deduzione dalla foto di 8644 |
| liberazione delle 279 copie doppie (foglio «Copie doppie da liberare») | -279 | 7374 | proprietario | da fare dopo i 996, al 2026-12-22 |
| giro 20 | +610 | 7984 | proprietario con l'agente | da fare, al 2026-12-22 |
| giro 21 | +17 | 8001 | proprietario con l'agente | da fare, al 2026-12-22 |
| giro 22 | +638 | 8639, con 361 posti liberi | proprietario con l'agente | da fare, al 2026-12-22 |
| giri 23 e 24, 1787 Pokémon pronti | +1787 | non entrano: chiedono 1426 posti oltre i 361 | proprietario, decisione | da decidere al 2026-12-22 se parcheggiarne in Violetto (ADR-165, `PARCHEGGIO-SWITCH.md`) |
| giro 17 di chiusura (ADR-142, ADR-143, ADR-144) | +665 | 8557 | proprietario | FATTO il 2026-11-26, osservato nella tabella sopra |
| 10ANNI veri di Verde Foglia al posto dei generati identici (ADR-136) | 0 | invariato | proprietario | i veri sono già in HOME da HOME6 (ADR-140); da decidere se liberare i generati italiani di HOME1 |
| lotto di Verde Foglia, PUCCETTO per primo | +359 | 7825 | proprietario con l'agente | FATTO il 2026-11-24, giro 15 |
| Pokémon catturati in GO il 2026-11-21 e 2026-11-22 (96, elenco in `_notes/fonti/raccolte/go-catture-2026-11-21-22/catture.md`), più le 15 del 2026-12-02 | +1 per ciascuno mandato | +k | proprietario | da dire quali e quanti si mandano, al 2026-12-22 |
| Meltan, tutti insieme | +1 per ciascuno | | proprietario | finché non si evolve con 400 caramelle; ogni invio riapre la Scatola misteriosa |

I totali attesi dei giri si sono spostati di conseguenza: dopo il giro 11 HOME conta 6223 invece di 6221. I Meltan il proprietario li porta tutti insieme, quando ha finito di catturarli, e ciascuno arriva con la sua riga qui sotto.

## Gli esemplari

| Esemplare | Arrivo | Che cosa si è visto | Stato |
|---|---|---|---|
| Cyndaquil | mandato da GO a HOME il 2026-11-13 dal proprietario, per aprire il collegamento e il dono del Melmetal | in GO aveva PL 84; in HOME compare nella vista di tutti i Pokémon | da completare con la scheda di HOME: livello, sfera, natura, abilità, mosse, allenatore e ID |
| Melmetal | dono di HOME «Gift for linking Pokémon GO», ricevuto il 2026-11-13 | livello 100, lingua inglese, allenatore HOME, ID 808809, natura Brave, abilità Iron Fist, mosse Double Iron Bash, Hyper Beam, Dynamic Punch, Thunder Punch, nomi come li mostra la scheda in inglese; il dono dice che è capace di Gigamax; statistiche 411, 354, 322, 196, 166, 65 | completo, salvo la sfera, che nella foto è l'icona rossa in alto a sinistra e va confermata nella scheda |

## I Meltan

Dopo il collegamento GO ha reso disponibile la Scatola Misteriosa, e il proprietario ha catturato Meltan finché aveva sfere. Il numero non è ancora noto: lo dice il proprietario. Alla collezione servono quelli che coprono una casella che HOME non ha già, cioè un Meltan e un eventuale Meltan cromatico. La specie Melmetal è già in HOME con il dono del 2026-11-13, quindi un Melmetal evoluto in GO con 400 caramelle è facoltativo, non una casella mancante; gli altri Meltan si liberano in GO, dove ogni esemplare liberato diventa una caramella di Meltan. Ognuno di quelli portati a HOME ha qui la sua riga.

Come si ottengono, dalle fonti lette il 2026-11-09 (copie in `_notes/fonti/web/melmetal-2026-11-09/`). L'evoluzione in Melmetal costa 400 caramelle di Meltan in GO e non ha scadenza (Bulbapedia, pagina di Meltan). Dopo che il tempo dei Meltan è finito la Scatola Misteriosa resta chiusa tre giorni, poi si riapre mandando un Pokémon da GO a HOME o a Let's Go, e fa riapparire i Meltan (Bulbapedia, Mystery Box); durante l'evento «Into the Wild 2026», fino al 15 novembre 2026 alle 18 locali, l'attesa è ridotta e i Meltan possono essere cromatici (notizia di GO). Il biglietto GO gratuito dell'evento dà caramelle di Meltan in più gradi, 40 in tutto secondo Leek Duck. Il Meltan cromatico è quindi legato all'evento, il Melmetal no.

Deciso dal proprietario il 2026-11-13: il Meltan cromatico non si cerca, perché dipende solo dalla fortuna; se ne capita uno, si porta. Il Melmetal evoluto in GO entra nella collezione quando le caramelle arrivano, con la Scatola riaperta ogni tre giorni anche dopo l'evento, senza scadenza.
