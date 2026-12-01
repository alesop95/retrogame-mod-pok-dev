#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera la mappa relazionale delle fonti come note collegate, leggibili in Obsidian.

Perché esiste
--------------
`SOURCES.md` è un registro: dice che una fonte esiste, a cosa serve e a quale
sottoprogetto. Non dice perché è stata salvata, né come si lega alle altre, e una
tabella non produce un grafo. Questo strumento genera una nota per fonte sotto
`docs/mappa-fonti/`, ciascuna con un abstract, il motivo per cui è in archivio, il punto
esatto del progetto che serve, e le relazioni verso le altre fonti. Aprendo la radice
del repository come vault Obsidian, quelle relazioni diventano il grafo.

La scelta di generarle invece di scriverle a mano segue lo stesso principio delle
tabelle caratteri: i dati stanno in un posto solo, la forma è uniforme, e una modifica
alla struttura si applica a tutte le note insieme.

Uso
---
    python tools/build-source-map.py
    python tools/build-source-map.py --check     verifica senza scrivere
"""

import argparse
import io
import os
import sys

# La scrittura passa da rigenera_sicuro, che archivia la versione precedente e si ferma se la
# rigenerazione toglierebbe testo strutturale che il generatore non produce (lezione L-010).
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rigenera_sicuro  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs", "mappa-fonti")

# Vocabolario delle relazioni, tenuto piccolo perché un grafo con venti tipi di arco
# non si legge. Ogni arco dice cosa una fonte fa a un'altra.
RELAZIONI = {
    "conferma": "conferma in modo indipendente",
    "corregge": "corregge un'affermazione di",
    "deriva-da": "è derivato o discende da",
    "usa": "usa come dipendenza o base",
    "documenta": "documenta il funzionamento di",
    "alternativa-a": "è un'alternativa a",
}

# slug, nome, url, livello, letto, track, abstract, perché, serve_a, relazioni
# Il campo letto vale True, False oppure la data della lettura (AAAA-MM-GG), che conta come True
# qui e che tools/indice-fonti-unico.py riporta nel suo blocco come «letta il» seguito dalla data.
FONTI = [
    ("pokered", "pret/pokered", "https://github.com/pret/pokered", 1, True, ["BRI"],
     "Disassemblaggio completo di Pokemon Rosso e Blu che ricompila in una ROM identica all'originale. Contiene le macro delle strutture dati, la mappa della memoria di lavoro, le costanti del protocollo seriale e il codice del Centro Scambi.",
     "È la definizione autorevole del formato di generazione 1: dove una fonte secondaria e questo repository divergono, ha ragione questo.",
     [("[[DATA-FORMATS_Gen1-Gen2-Gen3]]", "sezioni 2 e 3, struttura e salvataggio Gen 1"),
      ("[[08-cavo-link]]", "costanti del protocollo e dimensione del blocco di scambio"),
      ("[[09-esecuzione-codice]]", "la primitiva del terminatore mancante")],
     [("corregge", "bulbapedia")]),

    ("pokecrystal", "pret/pokecrystal", "https://github.com/pret/pokecrystal", 1, True, ["BRI"],
     "Disassemblaggio di Pokemon Cristallo. Oltre alle strutture di generazione 2 contiene la routine di calcolo delle statistiche, la tabella dei caratteri e le due strutture di invio sul cavo, quella nativa e quella del Time Capsule.",
     "Da qui vengono l'ordine dei nibble dei DV e la derivazione del quinto DV, scritti come commento nel sorgente, e la scoperta che la conversione fra formati Gen 1 e Gen 2 esiste già dentro il gioco.",
     [("[[DATA-FORMATS_Gen1-Gen2-Gen3]]", "sezione 4, struttura Gen 2"),
      ("[[06-identita-pokemon]]", "DV e loro derivazione"),
      ("[[08-cavo-link]]", "strutture di invio native e Time Capsule")],
     [("corregge", "bulbapedia")]),

    ("pokeemerald", "pret/pokeemerald", "https://github.com/pret/pokeemerald", 1, True, ["BRI", "SME"],
     "Decompilazione di Pokemon Smeraldo in C e assembly ARM che ricompila in una ROM identica. Contiene la struttura cifrata del Pokemon, il calcolo del checksum, la mappa dei settori del salvataggio, la chiave di cifratura e la maschera sulle quantità degli oggetti.",
     "È la fonte di tutto il lato generazione 3 e l'unica su cui il checksum è verificabile: la sua formula per parole da 16 bit corregge una fonte secondaria che lo descriveva byte per byte, errore che distrugge un Pokemon.",
     [("[[DATA-FORMATS_Gen1-Gen2-Gen3]]", "sezioni 5 e 6, struttura cifrata e salvataggio"),
      ("[[04-cifratura-gen3]]", "cifratura, permutazione e checksum"),
      ("[[03-integrita-checksum]]", "checksum di settore"),
      ("[[22-strumenti]]", "offset e chiave usati dallo strumento di diagnosi"),
      ("[[14-caso-smeraldo]]", "le meccaniche del Parco Lotta: selezione dell'avversario per numero di sfida, scala dei punti individuali, calendario degli Assi, rotazione dei venti giri della Piramide")],
     [("corregge", "bulbapedia")]),

    ("pokefirered", "pret/pokefirered", "https://github.com/pret/pokefirered", 1, True, ["BRI", "LDN", "SME"],
     "Decompilazione di Rosso Fuoco e Verde Foglia. Struttura del salvataggio diversa da quella di Smeraldo in ogni offset che conta: chiave di cifratura, conteggio della squadra, denaro e tasche dello zaino.",
     "Ha corretto un errore nel nostro strumento: la chiave sta a 0xF20 dentro un blocco che misura 0xF24, non a 0x0AF8 come riportava la fonte secondaria. Serve anche al track LDN, perché quelli sono i giochi dello scambio con la Switch.",
     [("[[22-strumenti]]", "offset e capienze delle tasche per quel gioco"),
      ("[[DATA-FORMATS_Gen1-Gen2-Gen3]]", "sezione 6, differenze fra i giochi Gen 3")],
     [("corregge", "bulbapedia")]),

    ("pokeruby", "pret/pokeruby", "https://github.com/pret/pokeruby", 1, True, ["BRI", "SME"],
     "Decompilazione di Rubino e Zaffiro. Non ha alcuna chiave di cifratura, quindi le quantità degli oggetti sono in chiaro, ed è l'unico dei tre giochi Gen 3 a comportarsi così. Riclonata il 2026-10-07 al commit 5784633 e letta per il Pokédex: la funzione GetSetPokedexFlag in src/pokedex.c riga 3986, che accetta un contrassegno di specie vista solo se è acceso in tre copie e altrimenti le spegne tutte, e gli offset delle copie in include/global.h.",
     "Serve come controprova: conferma tutti gli offset che il nostro strumento usava per Rubino e Zaffiro, e la sua assenza di maschera è ciò che rende necessario identificare il gioco prima di leggere lo zaino.",
     [("[[22-strumenti]]", "il candidato senza maschera nel rilevamento del gioco")],
     []),

    ("pandocs", "Pan Docs, trasferimento seriale", "https://gbdev.io/pandocs/Serial_Data_Transfer_(Link_Cable).html", 1, True, ["BRI"],
     "Riferimento tecnico dell'hardware seriale del Game Boy: i registri SB e SC con i loro bit, le frequenze del clock interno, e il comportamento del clock esterno, che il gioco accetta a qualunque velocità fino a 500 kHz e anche a intervalli irregolari.",
     "Da qui viene il fatto che sblocca l'opzione D: chi fornisce il clock decide quando, quindi un microcontrollore può fermarsi a pensare fra un bit e l'altro senza rompere nulla. Blocca il crawler e si scarica con curl locale.",
     [("[[08-cavo-link]]", "sezione sull'hardware sotto il protocollo"),
      ("[[30-opzioni-implementative]]", "costo reale dell'opzione D")],
     [("conferma", "cable-link")]),

    ("gbatek", "GBATEK, multiboot", "https://problemkaputt.de/gbatek-bios-multi-boot-single-game-pak.htm", 1, True, ["BRI"],
     "Specifica del multiboot del Game Boy Advance: la stretta di mano con 0x6200 e la risposta 0x0000, le dimensioni ammesse del programma, gli indirizzi di destinazione in memoria di lavoro, la cifratura del trasferimento e i vincoli di temporizzazione.",
     "È ciò che va implementato se si scegliesse di costruire il ponte da zero, e dice quanto spazio si ha davvero: al massimo circa 256 kilobyte, con gli indirizzi assoluti riferiti alla memoria di lavoro e non alla cartuccia.",
     [("[[10-multiboot-hardware]]", "la procedura di multiboot")],
     []),

    ("copetti", "Copetti, architettura del GBA", "https://www.copetti.org/writings/consoles/game-boy-advance/", 1, True, ["BRI"],
     "Descrizione architetturale del Game Boy Advance: le due memorie di lavoro con le loro dimensioni e velocità, il bus della cartuccia, il buffer di prefetch e il meccanismo della retrocompatibilità con il Game Boy.",
     "Spiega perché un programma multiboot vive nella memoria esterna, che è fino a sei volte più lenta, e quindi perché i progetti di questo tipo curano la compressione dei dati.",
     [("[[10-multiboot-hardware]]", "la memoria in cui vive il programma")],
     []),

    ("devlog-ptgb", "Dev log di Poke Transporter GB", "https://www.austinthomasweber.com/poke-transporter-gb", 4, True, ["BRI"],
     "Serie di undici articoli in cui l'autore del ponte di riferimento racconta il proprio processo, dall'architettura della console al formato di salvataggio, dal protocollo del cavo alla scoperta dell'exploit, fino all'iniezione dell'evento e alla gestione della grafica.",
     "È la fonte più ricca sul nostro problema perché il codice dice cosa fa e questi articoli dicono perché. Da qui vengono la specifica esatta dell'exploit e la scoperta che il Pokemon entra in Gen 3 tramite un evento Dono Segreto.",
     [("[[09-esecuzione-codice]]", "specifica dell'innesco e il lato che scrive"),
      ("[[10-multiboot-hardware]]", "il lato che scrive"),
      ("[[08-cavo-link]]", "voltaggi e temporizzazione del clock")],
     [("documenta", "ptgb")]),

    ("ptgb", "Poke Transporter GB", "https://github.com/Striaton-Lab-Team/Poke_Transporter_GB", 3, True, ["BRI"],
     "Il ponte di riferimento: homebrew per Game Boy Advance in multiboot che trasferisce Pokemon da Gen 1 e 2 a Gen 3 usando il cavo del Game Boy Color, sotto licenza MIT. Contiene un generatore di payload con assemblatore Z80 proprio e tabelle di valori di ROM per lingua.",
     "È la prova che il ponte è possibile, ed è il repertorio delle soluzioni. Il suo codice ha rivelato ciò che il README non dichiara, cioè che il payload viaggia sul cavo al posto della squadra.",
     [("[[09-esecuzione-codice]]", "che cosa ci fa il ponte"),
      ("[[30-opzioni-implementative]]", "opzione A")],
     [("usa", "pccs")]),

    ("pccs", "PCCS", "https://github.com/Striaton-Lab-Team/Pokemon-Community-Conversion-Standard", 3, True, ["BRI"],
     "Libreria C++ che definisce come convertire un Pokemon da Gen 1 e 2 a Gen 3. Il README documenta quattro metodi campo per campo; il codice della release corrente implementa il comportamento di uno solo.",
     "È la specifica di riferimento della conversione, e il suo codice contiene il campionamento con rifiuto del valore di personalità e l'uso dell'ID segreto per la lucentezza, che confermano una deduzione fatta prima di leggerlo.",
     [("[[07-conversione-vincoli]]", "solutore di vincoli e ruolo dell'ID segreto"),
      ("[[DATA-FORMATS_Gen1-Gen2-Gen3]]", "sezione 9, ciò che va inventato")],
     []),

    ("gen3togenx", "Pokemon-Gen3-to-Gen-X", "https://github.com/Lorenzooone/Pokemon-Gen3-to-Gen-X", 3, True, ["BRI"],
     "Homebrew per Game Boy Advance che scambia Pokemon fra Gen 3 e Gen 1 e 2 usando il protocollo normale e non exploit, con in più la gestione dell'orologio interno di Rubino, Zaffiro e Smeraldo.",
     "È l'alternativa architetturale al ponte di riferimento: dimostra che si può fare senza esecuzione di codice, al prezzo di non replicare l'esperienza dello scambio.",
     [("[[08-cavo-link]]", "le due strategie per il ponte"),
      ("[[30-opzioni-implementative]]", "confronto fra le strade")],
     [("alternativa-a", "ptgb")]),

    ("pokemongb-online", "PokemonGB_Online_Trades", "https://github.com/Lorenzooone/PokemonGB_Online_Trades", 3, True, ["BRI"],
     "Implementazione in Python del protocollo di scambio di Gen 1, 2 e 3, funzionante sia su un adattatore USB per il cavo sia sull'emulatore BGB, con multiboot per il lato Gen 3.",
     "È la dimostrazione che il lato Game Boy si collauda su emulatore, e quindi che una parte del protocollo si sviluppa senza hardware.",
     [("[[21-collaudo]]", "il secondo livello di collaudo")],
     []),

    ("cable-link", "CableClub/cable-link", "https://github.com/CableClub/cable-link", 3, True, ["BRI"],
     "Circuito stampato in formato KiCad, con gerber pronti alla produzione, e firmware per Raspberry Pi Pico che parla il protocollo di scambio di generazione 1. Apache 2.0, del 2021.",
     "È il precedente più avanzato per l'opzione D, e vale come conferma indipendente: le sue costanti del protocollo coincidono una per una con quelle che avevamo ricavato dal disassemblato, e apre la porta seriale esattamente al mezzo megahertz che Pan Docs dichiara come massimo.",
     [("[[08-cavo-link]]", "la conferma indipendente delle costanti"),
      ("[[30-opzioni-implementative]]", "opzione D, che non parte da zero")],
     [("conferma", "pokered")]),

    ("pksploit", "PkSploit", "https://github.com/binarycounter/PkSploit", 3, True, ["BRI", "SME"],
     "Suite che dumpa ROM e salvataggio e riscrive il salvataggio di qualunque cartuccia Game Boy e Game Boy Color, usando come vettore una cartuccia di generazione 1, un cavo Link e un microcontrollore compatibile Arduino.",
     "Se l'affermazione regge alla prova, un microcontrollore sostituisce il lettore di cartucce per tutto ciò che è Game Boy, e questo tocca sia il ponte sia il modo di procurarsi i dump. L'autore avverte che è in sviluppo pesante.",
     [("[[09-esecuzione-codice]]", "il precedente minimale"),
      ("[[30-opzioni-implementative]]", "opzione D senza lettore")],
     [("deriva-da", "cableclubhack")]),

    ("cableclubhack", "vaguilar/pokemon-red-cable-club-hack", "https://github.com/vaguilar/pokemon-red-cable-club-hack", 3, True, ["BRI"],
     "Implementazione originale dell'exploit del Centro Scambi con Arduino e Python. Documenta il cablaggio dei pin, cioè uscita seriale sul pin 6, ingresso sul 3, clock sul 2 e massa, e contiene il payload in un array dentro un'intestazione Arduino.",
     "È la base di PkSploit e la fonte del cablaggio, che nessun'altra fonte scriveva. Contiene anche un'implementazione del protocollo dell'emulatore BGB sulla porta 8765, che è il banco di collaudo che ci serve.",
     [("[[09-esecuzione-codice]]", "il vettore dal cavo"),
      ("[[21-collaudo]]", "il protocollo di BGB e la sua porta")],
     []),

    ("linkhack", "Phasip/PokemonLinkHack", "https://github.com/Phasip/PokemonLinkHack", 3, True, ["BRI"],
     "Catena di exploit che dal buffer overflow del cavo arriva a installare programmi persistenti dentro il deposito Pokemon: un selettore nel primo slot e i programmi nei successivi, sopravvivendo ai riavvii grazie al salvataggio della cartuccia.",
     "È la strategia opposta a quella del ponte, che usa un payload transitorio. Se un giorno servisse un lanciatore stabile dentro la cartuccia, questa è la strada, e il suo costo dichiarato è rinunciare all'uso normale dell'asilo.",
     [("[[09-esecuzione-codice]]", "vie alternative e persistenza")],
     [("deriva-da", "cableclubhack")]),

    ("blog-phasip", "Blog di Phasip", "https://www.sn1.se/posts/pokemon/", 4, True, ["BRI"],
     "Racconto della catena di exploit con i numeri: 198 byte di payload utile, i programmi che risiedono negli slot del deposito, e il limite dichiarato che fuori dal buffer si possono scrivere solo nomi di Pokemon predefiniti.",
     "Dà la misura del payload e il vincolo che determina la forma della catena, cioè che il primo salto deve passare per dati che il gioco recupera dalla tabella dei nomi.",
     [("[[09-esecuzione-codice]]", "dimensione del payload e vincoli")],
     [("documenta", "linkhack")]),

    ("arduino-poke-gen2", "arduino-poke-gen2", "https://github.com/stevenchaulk/arduino-poke-gen2", 3, True, ["BRI"],
     "Adattamento a generazione 2 di una macchina a stati Arduino per lo scambio, provato su Cristallo, con schema di cablaggio incluso.",
     "Porta un fatto architetturale che semplifica il firmware: in generazione 2 non serve memorizzare nulla, perché rimandando indietro i byte ricevuti si ottiene la copia della squadra.",
     [("[[30-opzioni-implementative]]", "opzione D, il caso più semplice")],
     [("deriva-da", "arduino-boy")]),

    ("arduino-boy", "pepijndevos/arduino-boy", "https://github.com/pepijndevos/arduino-boy", 3, True, ["BRI"],
     "Deposito Pokemon su Arduino per i giochi di generazione 1: memorizza un Pokemon nella memoria non volatile della scheda e lo scambia con la console. Il codice del protocollo deriva a sua volta da un progetto precedente chiamato gameboy-spoof.",
     "È l'origine della famiglia di implementazioni Arduino del protocollo, quindi il capostipite da leggere per capire da dove viene il codice degli altri.",
     [("[[30-opzioni-implementative]]", "opzione D, genealogia delle implementazioni")],
     []),

    ("gba-link-connection", "gba-link-connection", "https://github.com/afska/gba-link-connection", 3, True, ["BRI"],
     "Libreria C++ per il porto seriale del Game Boy Advance, con moduli separati per la modalità multiplayer, l'invio di multiboot ad altre console, l'adattatore wireless, il protocollo Joybus verso Wii e GameCube, le carte e-Reader e il Mobile Adapter GB.",
     "Il modulo che conta per noi collega la console a un PC o a un Raspberry Pi usando il cavo del Game Boy Color: è l'infrastruttura pronta per l'opzione D dal lato Game Boy Advance.",
     [("[[10-multiboot-hardware]]", "vie per il multiboot"),
      ("[[30-opzioni-implementative]]", "opzione D e opzione C")],
     []),

    ("reon", "Progetto REON", "https://github.com/REONTeam", 3, True, ["BRI"],
     "Ricostruzione dell'infrastruttura di rete del Mobile Adapter GB, l'accessorio che dava funzioni online ai giochi Game Boy. Comprende una libreria del protocollo in C, un server, un emulatore per BGB, un adattatore su Arduino e una utilità dedicata allo scambio nel Trade Corner.",
     "È un secondo canale storico oltre al cavo, e la sua utilità per il Trade Corner riguarda direttamente lo scambio di Pokemon. Da valutare se apra una strada alternativa al cavo per il lato generazione 2.",
     [("[[08-cavo-link]]", "canali alternativi al cavo")],
     []),

    ("gen3distributions", "Goppier/GEN3PokemonDistributions", "https://github.com/Goppier/GEN3PokemonDistributions", 3, True, ["BRI"],
     "Raccolta di cartucce di distribuzione per eventi di generazione 3, con la procedura operativa per usarle fra due console.",
     "Dà il dettaglio che al progetto mancava sul multiboot dal lato dell'utente: la console ricevente si accende tenendo premuti start e select finché il logo Nintendo scompare, con il lato master del cavo nella console che invia.",
     [("[[10-multiboot-hardware]]", "procedura utente del multiboot")],
     []),

    ("stadium-ace", "MrCheeze/pokestadium-ace", "https://github.com/MrCheeze/pokestadium-ace", 3, True, ["BRI"],
     "Esecuzione di codice arbitrario su Pokemon Stadium per Nintendo 64, che passa dal sistema di scambio e presuppone di avere già il controllo su un gioco di generazione 1. Documenta gli indirizzi dove i box vengono convertiti dal formato Gen 1 al formato Stadium.",
     "È il terzo esempio documentato di conversione fra formati Pokemon fatta da software ufficiale, dopo il Time Capsule e il Pal Park, e quindi materiale di studio su come gli autori originali risolvevano il problema.",
     [("[[08-cavo-link]]", "precedenti di conversione fra formati")],
     []),

    ("usb-gba-multiboot", "usb-gba-multiboot", "https://github.com/tangrs/usb-gba-multiboot", 3, True, ["BRI"],
     "Firmware per microcontrollore Teensy e software su PC per caricare un programma nella console via USB, sfruttando il multiboot.",
     "È la via al multiboot che non richiede né GameCube né flashcart, e motiva la scelta della modalità seriale normale perché è a 32 bit e riceve mentre invia.",
     [("[[10-multiboot-hardware]]", "vie per il multiboot")],
     [("alternativa-a", "rom-sender")]),

    ("rom-sender", "gba-link-cable-rom-sender", "https://github.com/FIX94/gba-link-cable-rom-sender", 3, True, ["BRI"],
     "Homebrew per GameCube e Wii che invia un programma multiboot alla console collegata, leggendo i file da una cartella sulla scheda di memoria.",
     "È la via al multiboot che il progetto di riferimento consiglia per prima, e quella che evita lo scambio a caldo della cartuccia se si ha una console adatta.",
     [("[[10-multiboot-hardware]]", "vie per il multiboot")],
     []),

    ("kinnay-ldn", "kinnay, protocollo LDN", "https://github.com/kinnay/NintendoClients/wiki/LDN-Protocol", 1, True, ["LDN"],
     "Specifica del protocollo di rete locale della Nintendo Switch: action frame proprietario trasmesso ogni cento millisecondi, canali radio usati, struttura dell'annuncio campo per campo, tre livelli di cifratura con la derivazione delle chiavi, e sequenza di connessione con assegnazione degli indirizzi.",
     "È la sola specifica completa del protocollo su cui il track dello scambio con la Switch si basa, e spiega perché servano le chiavi della console: senza quelle non si derivano le chiavi di sessione.",
     [("[[04-cifratura-gen3]]", "i dati scambiati sono strutture Gen 3")],
     []),

    ("frlg-ldn-trade", "frlg-ldn-trade", "https://github.com/unlimitedcoder2/frlg-ldn-trade", 3, True, ["LDN"],
     "Proof of concept che fa scambiare Pokemon a un PC con Rosso Fuoco e Verde Foglia in esecuzione su Switch o Switch 2, simulando un giocatore che si collega come capo sessione. Richiede Linux, Python 3.12 o successivo, le chiavi della console, almeno due strutture .pk3 e un gioco portato avanti fino allo sbloccio della sala degli scambi. Licenza AGPLv3.",
     "È il punto di partenza del track, e la sua tabella di compatibilità delle schede Wi-Fi è ciò che decide se il track sia praticabile su una macchina data: affidabili la ALFA AWUS036ACHM con driver mt76x0u e la Realtek RTL8821CE con rtw88_8821ce, inaffidabile la AMD RZ616 con mt7921e, e dichiaratamente problematiche la Intel AX200 con iwlwifi e l Atheros AR9271 con ath9k_htc, entrambe incapaci di ricevere un indirizzo. Il repository dichiara anche che la decompilazione pret/pokefirered comprende il port per Switch, e che il progetto e nato per dimostrare la possibilità di uno scambio non ufficiale.",
     [("[[06-identita-pokemon]]", "i formati .pk3 e .ek3 sono strutture Gen 3"),
      ("[[11-wireless-locale-e-ponte-switch]]", "requisiti hardware e procedura di scambio")],
     [("usa", "kinnay-ldn")]),

    ("ldnd", "unlimitedcoder2/ldnd", "https://github.com/unlimitedcoder2/ldnd", 1, True, ["LDN"],
     "Demone in C, licenza GPL-2.0, che porta lo stack wireless di Linux su Windows: collega il kernel Linux come libreria statica tramite LKL dentro un eseguibile costruito con MinGW, riceve l adattatore USB attraverso WinUSB e gli fa caricare i driver e i file di linux-firmware. Espone il servizio su una pipe con nome, e la sua riga di comando passa parametri di modulo del kernel fra cui rtw88_usb.switch_usb_mode=0.",
     "Ribalta il vincolo di piattaforma che il progetto dava per assodato, perché rende il track eseguibile su Windows e quindi compatibile con il track dello Smeraldo sulla stessa macchina. Ha anche una compatibilità hardware diversa dalla via Linux, verificata sul campo, perché scavalca il gestore di rete e il driver di sistema; in cambio funziona soltanto con adattatori USB e, dopo la riassegnazione a WinUSB, il dispositivo non funziona più come scheda di rete ordinaria.",
     [("[[11-wireless-locale-e-ponte-switch]]", "la via Windows, e il conflitto fra modalità USB 2 e USB 3")],
     [("alternativa-a", "kinnay-ldn")]),

    ("pmr-discord", "Pokemon Multiplayer Research, canali di supporto", "https://discord.gg/nBnTrv3UMn", 4, True, ["LDN", "BRI"],
     "Server della community che sviluppa lo scambio via rete locale sui giochi di generazione 3 su Switch. I canali di supporto e generale contengono la casistica reale degli adattatori wireless, i sintomi dei guasti con le loro cause, e le dichiarazioni degli autori sui limiti del progetto.",
     "È la sola fonte che dice che cosa funziona davvero e perché, e ha corretto tre cose che il progetto dava per certe: che il chip degli adattatori della famiglia AC600 provati con successo e un RTL8821CU servito dal driver in albero e non un RTL8811AU, che il Wireless Adapter del Game Boy Advance non è 802.11 e va quindi emulato con un microcontrollore, e che l emulatore sulla console riproduce quel dispositivo ma non il cavo Link. Contiene inoltre il vincolo del Pokedex nazionale sul giocatore simulato, e la fotografia di una catena funzionante fra Game Boy Advance e Switch.",
     [("[[11-wireless-locale-e-ponte-switch]]", "tutta la nota"),
      ("[[30-opzioni-implementative]]", "conferma indipendente dell opzione D")],
     [("conferma", "frlg-ldn-trade"), ("documenta", "ldnd")]),

    ("ldn-mitm", "ldn_mitm", "https://github.com/spacemeowx2/ldn_mitm", 3, True, ["LDN"],
     "Modulo di sistema per Switch che sostituisce il servizio di rete locale ed emula la scansione delle console vicine usando la rete locale via UDP.",
     "È l'approccio opposto a quello del proof of concept: invece di parlare il protocollo radio, lo sostituisce con traffico di rete. Utile come piano alternativo se la scheda Wi-Fi non supportasse la modalità monitor.",
     [("[[06-identita-pokemon]]", "contesto del track LDN")],
     [("usa", "switch-lan-play")]),

    ("switch-lan-play", "switch-lan-play", "https://github.com/spacemeowx2/switch-lan-play", 3, True, ["LDN"],
     "Client e server che intercettano il traffico di rete della console con libpcap e lo incapsulano in un protocollo minimale, per far credere alle console di essere sulla stessa rete locale.",
     "È la controparte del modulo di sistema, e insieme formano l'alternativa che non richiede hardware radio particolare. Licenza GPL 3.",
     [("[[06-identita-pokemon]]", "contesto del track LDN")],
     []),

    ("bulbapedia", "Bulbapedia, pagine sui formati", "https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_data_structure_(Generation_III)", 2, True, ["BRI", "SME", "LDN"],
     "Insieme di pagine enciclopediche sui formati dei dati e dei salvataggi delle tre generazioni, sui valori individuali, sul valore di personalità, sulla codifica dei caratteri e sugli indici di specie.",
     "È il punto di partenza per orientarsi e la mappa di dove guardare nel disassemblato, ma su cinque punti verificati si è rivelata sbagliata: cifre di Gen 1, maiuscole di Gen 3, checksum di Gen 3, dimensione del blocco di scambio e chiave di Rosso Fuoco.",
     [("[[DATA-FORMATS_Gen1-Gen2-Gen3]]", "tutte le sezioni, come punto di partenza"),
      ("[[23-prove-eseguite]]", "il caso studio sull'affidabilità delle fonti")],
     []),

    ("gcri-discord", "Glitch City Research Institute, canali", "https://discord.com/invite/EA7jxJ6", 4, True, ["BRI"],
     "Server della community che studia i difetti sfruttabili dei giochi Pokemon. I canali per generazione contengono il lavoro corrente, che il wiki recepisce con ritardo o non recepisce affatto.",
     "Ha portato al progetto tutto cio che sa sull esecuzione di codice in generazione 3, che prima non copriva: il ruolo dei byte 0xFC e 0xFD come codice di controllo e sostituzione di variabile nel motore di stampa del testo, la differenza fra Rubino e Zaffiro, dove quei codici passano da una tabella di puntatori senza controllo dei limiti, e le altre tre versioni, dove passano da un costrutto di scelta multipla che rende inerte un indice fuori intervallo, e la catena completa che parte da una posta difettosa. Dal lato generazione 2 ha portato il vincolo per cui un identificativo dell allenatore contenente il byte 0xFF impedisce il traboccamento della squadra, perché introduce un terminatore dove non era previsto.",
     [("[[09-esecuzione-codice]]", "il lato generazione 3, e il vincolo sul traboccamento"),
      ("[[05-testo-e-charmap]]", "i byte di controllo non sono caratteri")],
     [("conferma", "pokeemerald"), ("documenta", "glitchcity")]),

    ("glitchcity", "Glitch City Wiki", "https://glitchcity.wiki", 2, True, ["BRI"],
     "Catalogo della ricerca sui glitch dei giochi di generazione 1 e 2, compresi i metodi di esecuzione di codice raggiungibili giocando e quelli che passano dal cavo.",
     "Serve a orientarsi nel campo e a valutare alternative, ma sul vettore che ci interessa rimanda a fonti esterne. Respinge il recupero automatico e si legge dal mirror statico.",
     [("[[09-esecuzione-codice]]", "vie dal lato del giocatore")],
     []),

    ("pokemon-automation", "Pokemon Automation", "https://pokemonautomation.github.io/", 3, True, ["AUT", "LDN"],
     "Progetto che automatizza le parti ripetitive dei giochi Pokemon su Nintendo Switch con oltre cento programmi. È un anello di controllo chiuso su un sistema che non espone stato: percepisce il fotogramma video e in alcuni titoli l'audio, attua tramite un controller emulato da un microcontrollore, e decide con un programma per compito. Il perimetro dichiarato è console non modificate e nessun accesso alla memoria.",
     "È la fonte fondante del quinto sottoprogetto, che nasce come studio, e la lettura del 2026-08-26 ha prodotto due risultati oltre l'atteso: il perimetro del progetto è compatibile con le regole di questo, e fra i titoli automatizzati compaiono Rosso Fuoco e Verde Foglia su Switch, che è il gioco al centro del track dello scambio con la Switch. La visione artificiale resta una capacità che il progetto non ha in nessun altro track.",
     [("[[30-opzioni-implementative]]", "sovrapposizione di esperienza sul microcontrollore, che è l'opzione D")],
     []),

    ("gambatte-gamelink", "Gambatte con GameLink su TCP", "https://gbatemp.net/threads/mission-wireless-trading-on-gen1-and-gen2-pokemon-games.632492/", 5, True, ["BRI"],
     "Discussione in cui un membro compila una versione di Gambatte con il collegamento seriale del Game Boy emulato su TCP, funzionante sia come client sia come server, e riferisce di aver scambiato e combattuto nei giochi di generazione 1 e 2 fra dispositivi diversi, Switch compreso.",
     "È la seconda via di collaudo del protocollo oltre a BGB, e ha due vantaggi: non è specifica dei Pokemon perché emula un cavo seriale generico, ed esiste come nucleo libretro, quindi si presta a essere pilotata senza interfaccia grafica.",
     [("[[21-collaudo]]", "il secondo livello di collaudo")],
     [("alternativa-a", "cableclubhack")]),

    ("gbatemp-vc-save", "GBAtemp, correzione dei salvataggi in Virtual Console", "https://gbatemp.net/threads/tutorial-fix-all-save-problems-for-pokemon-games-vc-gba.433266/", 4, True, ["3DS"],
     "Tutorial del 2016 che corregge l impossibilità di salvare nei giochi Pokemon per Game Boy Advance iniettati come Virtual Console su Nintendo 3DS, tramite modifica esadecimale della ROM, e in una seconda parte rimuove il messaggio di salvataggio corrotto con offset specifici per versione e lingua.",
     "Va registrata per quello che è e non per quello che si sperava: riguarda l emulazione su console e non le cartucce fisiche, quindi non serve al sottoprogetto dello Smeraldo per cui era stata cercata, e serve invece al track 3DS se un giorno si iniettassero ROM proprie. Il thread stesso ne mostra i limiti, perché la sequenza di byte dichiarata universale non esiste in Rubino e Zaffiro americani, e per Rosso Fuoco e Verde Foglia gli offset della seconda parte non sono mai stati trovati.",
     [("[[01-fondamenta-salvataggio]]", "che cosa cambia quando il supporto e emulato")],
     []),

    ("projectpokemon", "Project Pokemon, discussioni", "https://projectpokemon.org/home/forums/topic/64794-pokemon-emerald-items-are-in-the-right-bag-using-the-app-but-when-i-load-it-into-a-cartridge-they-go-in-the-wrong-slots/", 5, True, ["SME", "BRI"],
     "Tre discussioni lette: una su un dispositivo che fa da sorgente di clock per il protocollo e ha completato scambi via internet, una su un salvataggio assente invece che corrotto su cartuccia contraffatta, e una su un editor che ha identificato male il gioco facendo finire gli oggetti negli slot sbagliati.",
     "La terza ha prodotto codice: il rilevamento automatico del gioco nel nostro strumento di diagnosi nasce da là. La prima ha rivelato l'esistenza di CableClub.",
     [("[[22-strumenti]]", "perché lo strumento non si fida del parametro")],
     [("documenta", "cable-link")]),

    ("pokeyellow", "pret/pokeyellow", "https://github.com/pret/pokeyellow", 1, True, ["BRI"],
     "Disassemblaggio di Pokemon Giallo, clonato e confrontato campo per campo con quello di Rosso e Blu.",
     "Il confronto ha stabilito che la macro della struttura di box e le costanti di lunghezza sono identiche a quelle di Rosso e Blu, dunque il lettore di generazione 1 copre Giallo senza alcuna modifica. È un risultato negativo, e per questo vale registrarlo: ha eliminato una variante di codice che si sarebbe scritta per precauzione.",
     [("[[12-analisi-quantitativa]]", "i risultati negativi come categoria di risultato")],
     []),

    ("pokegold", "pret/pokegold", "https://github.com/pret/pokegold", 1, True, ["BRI"],
     "Disassemblaggio di Pokemon Oro e Argento, clonato e confrontato con quello di Cristallo.",
     "La macro della struttura di squadra è identica a quella di Cristallo, dunque il lettore di generazione 2 copre Oro e Argento senza modifiche; restano diversi soltanto gli offset del salvataggio, che erano già registrati. Secondo risultato negativo utile, con la stessa funzione del primo.",
     [("[[DATA-FORMATS_Gen1-Gen2-Gen3]]", "sezione 4, e la nota sugli offset per gioco")],
     []),

    ("video-goppier", "Goppier, i due video sul primo ponte", "https://www.youtube.com/watch?v=Qcp4vxyaUJc", 4, True, ["BRI"],
     "Le due sole testimonianze esistenti sul primo ponte fra generazioni: l'aggiornamento di sviluppo, trascritto e letto per intero, e il video precedente che presenta il dispositivo, privo di sottotitoli di qualunque tipo e quindi ancora da trascrivere.",
     "Il primo dei due è la fonte più densa dell'intero quarto livello, e documenta sette circostanze che nessuna altra fonte riporta, fra cui il vincolo di sincronizzazione fra i due protocolli, che è il problema architetturale del ponte, e l'affermazione che una ROM per Game Boy Advance possa dialogare direttamente con i giochi di generazione 2. Il secondo è registrato come il più importante degli arretrati, perché il successivo vi si riferisce più volte.",
     [("[[08-cavo-link]]", "il vincolo di sincronizzazione fra i due lati"),
      ("[[30-opzioni-implementative]]", "il ponte di Goppier e la prova che sposterebbe il confronto")],
     []),

    ("video-trascritti", "Quattro video trascritti su formati, cavo e strumenti", "https://www.youtube.com/watch?v=VVbRe7wr3G4", 4, True, ["BRI", "SME", "3DS", "LDN"],
     "Voce aggregata su quattro video trascritti e letti per intero: la dissezione di un salvataggio di Rosso, il cavo Link negli emulatori, lo scambio locale su Switch in Rosso Fuoco, e due dimostrazioni dello strumento di trasferimento di riferimento. La trascrizione è avvenuta con lo strumento a riga di comando che scarica i sottotitoli automatici, ripuliti dal programma del progetto perché i sottotitoli a scorrimento ripetono ogni riga.",
     "Il bilancio di questa lettura è controintuitivo e vale registrarlo: due dei sei video trascritti sono, su punti specifici, la migliore fonte che il progetto possieda, mentre uno non ha prodotto nulla. Il limite del formato resta quello noto, cioè che un video non è citabile per un offset e non è confrontabile riga per riga, dunque ciò che affermano va verificato sul sorgente prima di entrare in codice.",
     [("[[21-collaudo]]", "il secondo livello di collaudo su emulatore"),
      ("[[24-fonti-di-community]]", "la via di recupero dei sottotitoli")],
     []),

    ("gbatemp-smeraldo", "GBAtemp, due discussioni sulla scrittura del salvataggio", "https://gbatemp.net/threads/save-failed-on-real-pokemon-emerald.645336/", 5, True, ["SME"],
     "Voce aggregata su due discussioni lette dalle schermate consegnate dall'utente, perché il dominio respinge il recupero automatico. La prima riguarda il messaggio di salvataggio fallito su cartuccia genuina, la seconda la scrittura di un salvataggio da centoventotto kibibyte su una cartuccia di riproduzione la cui memoria è di sessantaquattro.",
     "La prima è la discussione più importante per il caso di studio dello Smeraldo: stabilisce che su cartuccia genuina quel messaggio indica una memoria di salvataggio che sta cedendo, perché la schermata compare quando vengono rilevati blocchi difettosi, e che la risposta corretta è produrre il dump immediatamente finché il salvataggio si carica ancora. La seconda contiene una diagnosi indipendente che coincide con il controllo che il nostro strumento compie in una riga, cioè l'assenza della firma attesa nel dump.",
     [("[[01-fondamenta-salvataggio]]", "perché il backup non è negoziabile"),
      ("[[22-strumenti]]", "il controllo della firma e quello della dimensione")],
     []),

    ("retroreversing", "RetroReversing, Game Boy", "https://www.retroreversing.com/gameboy", 4, True, ["BRI"],
     "Raccolta di risorse di reverse engineering sulla piattaforma, letta per individuare strumenti e documentazione che il progetto non conosceva.",
     "Da qui provengono lo strumento che identifica la toolchain con cui una ROM è stata compilata, il progetto sugli stati di salvataggio su hardware originale, gli schemi elettrici ricreati dalla comunità, e il protocollo della stampante con i suoi byte di riconoscimento.",
     [("[[08-cavo-link]]", "altri protocolli sul medesimo collegamento seriale")],
     []),

    ("hackaday-ponte", "Hackaday, il ponte impossibile", "https://hackaday.com/2021/12/07/bridging-game-worlds-with-the-impossible-pokemon-trade/", 4, True, ["BRI"],
     "Articolo divulgativo sul primo ponte fra generazioni, letto per estrarne la descrizione dell'hardware.",
     "Descrive il dispositivo come un circuito stampato semplice con le porte per i due tipi di cavo e un microcontrollore ARM interposto che traduce le strutture, e dichiara di non pubblicare né schemi né sorgenti. È la sola descrizione scritta di quell'hardware, e la sua incompletezza è la ragione per cui la trascrizione del video resta necessaria.",
     [("[[30-opzioni-implementative]]", "il ponte di Goppier per come lo racconta lui")],
     []),

    ("pokerom-trader", "pokerom-trader", "https://github.com/savaughn/pokerom-trader", 3, True, ["BRI"],
     "Strumento che esegue uno scambio fra due file di salvataggio delle prime due generazioni su calcolatore, scritto in C con una libreria di manipolazione dei salvataggi e un'interfaccia grafica propria, con ricalcolo dei checksum e regole di evoluzione da scambio.",
     "È il precedente più prossimo all'opzione che opera interamente su calcolatore, e la sua esistenza dimostra che quella strada arriva a un risultato funzionante; mostra anche che l'evoluzione da scambio, che il nostro progetto non ha ancora considerato, è una regola che un convertitore deve conoscere.",
     [("[[30-opzioni-implementative]]", "l'opzione che opera su file di salvataggio")],
     []),

    ("video-distribuzioni", "Goppier, la ricreazione delle distribuzioni Gen 3", "https://www.youtube.com/watch?v=NKBb-YS34wg", 4, True, ["EVT", "BRI"],
     "Racconto tecnico della ricreazione di tutte le distribuzioni di eventi di terza generazione, inglesi, giapponesi e da GameCube, trascritto e letto per intero il 2026-08-28. Descrive come si trova il multiboot dentro la ROM di distribuzione confrontando i byte che passano sul cavo, come lo si decomprime attraverso la chiamata di sistema del BIOS, come si aggira il checksum additivo che ne difende l'integrità, e come si impostano i parametri dell'esemplare riusando il codice del gioco per indice di parametro.",
     "È la sola fonte esistente sul formato interno di una ROM di distribuzione, e porta due contributi che il progetto non aveva. Il primo è la conferma indipendente, ottenuta per reverse engineering e non dal disassemblato, che il salvataggio di terza generazione ha quattordici sezioni che ruotano fra gli slot e due copie alternate, con la posta nella sezione quattro. Il secondo è la disciplina con cui tratta i casi indeterminati: dei tre non chiusi dichiara l'ipotesi e la sua improbabilità invece di promuoverla a fatto, e su uno chiude la questione per ricerca esaustiva sui 65536 semi possibili, trovando l'unico compatibile.",
     [("[[03-integrita-checksum]]", "il checksum additivo come difesa dalla corruzione e non da un avversario"),
      ("[[10-multiboot-hardware]]", "il multiboot come canale ufficiale delle distribuzioni"),
      ("[[06-identita-pokemon]]", "il valore di personalità visto dal lato di chi genera")],
     [("conferma", "pokeemerald"),
      ("documenta", "gen3distributions")]),

    ("video-ereader-eventi", "im a blisy, gli eventi e-Reader su cartuccia vera", "https://www.youtube.com/watch?v=fK-Actf6kME", 4, True, ["EVT", "SME"],
     "Guida esaustiva alle vie con cui un evento entra in una cartuccia originale, trascritta e letta per intero il 2026-08-28: l'emulatore con due istanze collegate e il BIOS reale, l'e-Reader con un salvataggio precostituito, la scheda riprogrammabile, la stampa delle carte con il codice a punti, e l'iniezione diretta della carta meraviglia nel salvataggio estratto.",
     "È la fonte operativa del track delle distribuzioni, e porta l'avvertimento che questo progetto adotta come regola: se il salvataggio contiene già una carta meraviglia, quella va esportata prima di ogni scrittura, perché può essere un evento non ancora preservato dalla comunità. Distingue inoltre due funzioni del gioco che si somigliano e non coincidono, cioè il Dono Segreto e l'Evento Mistero, e documenta che in Smeraldo la seconda è stata rimossa dai menu e si riapre soltanto attraverso la prima. Cita GBxCart RW fra i lettori raccomandati, che è una conferma indipendente della scelta fatta per il caso dello Smeraldo.",
     [("[[01-fondamenta-salvataggio]]", "il ciclo di estrazione e ripristino di un salvataggio"),
      ("[[22-strumenti]]", "i lettori di cartucce e le loro alternative")],
     [("alternativa-a", "video-distribuzioni")]),

    ("video-pcny", "Hard4Games, la macchina del Pokemon Center di New York", "https://www.youtube.com/watch?v=AVhqlol6k9o", 4, True, ["EVT"],
     "Preservazione dell'hardware e del software di distribuzione del Pokemon Center di New York, trascritta e letta per intero il 2026-08-28. Documenta i due dischi in formato proprietario di sviluppo, le schede di campagna che dichiarano quali esemplari distribuire e in quale finestra temporale, le schede che funzionano da chiave, e le date delle campagne di seconda e terza generazione.",
     "È la fonte storica su un apparecchio che si credeva distrutto, ed è quella che spiega perché gli eventi di quel negozio si possano soltanto ricreare e non riprodurre: il trasferimento avviene attraverso uno scrittore dedicato collegato al GameCube, e la fonte dichiara di aver verificato che con un Game Boy Advance ordinario non funziona. Documenta inoltre due proprietà degli esemplari distribuiti là, cioè l'allenatore originale con l'indicazione della postazione e l'identificativo dell'allenatore incrementato a ogni distribuzione, che la ricreazione per multiboot ha replicato.",
     [("[[24-fonti-di-community]]", "la conservazione come attività di ricerca")],
     [("conferma", "video-distribuzioni")]),

    ("video-gbi-bonus", "SuperrSonic, i contenuti bonus dal Game Boy Player", "https://www.youtube.com/watch?v=GBEMP2kEpPw", 4, True, ["EVT"],
     "Programma per GameCube che applica a un salvataggio di cartuccia i contenuti bonus di diversi giochi, fra cui quelli dei giochi Pokemon di terza generazione, trascritto e letto per intero il 2026-08-28. La via passa dall'interfaccia alternativa del Game Boy Player, che invia un programma multiboot senza cavo perché il collegamento è interno alla console, ed è capace di estrarre BIOS, ROM e salvataggio e di ripristinare il salvataggio modificato.",
     "Apre una strada che nessuna delle altre fonti del track nomina, perché l'intero ciclo di modifica avviene sulla console senza calcolatore e senza lettore esterno. Il contributo più utile all'obiettivo di collezione non è però un esemplare ma un oggetto: il quiz del disco bonus consegnava i biglietti degli eventi e, sul salvataggio di Smeraldo, la mappa marina che porta all'incontro con Mew, cioè oggetti irripetibili che sbloccano l'unico modo legittimo di ottenere quelle specie. L'autore dichiara di aver implementato i checksum leggendo Bulbapedia, che è la fonte su cui questo progetto ha già documentato un errore in quella materia.",
     [("[[12-analisi-quantitativa]]", "il costo di modificare un dato cifrato senza invalidarlo"),
      ("[[10-multiboot-hardware]]", "il multiboot inviato senza cavo")],
     [("alternativa-a", "video-ereader-eventi")]),

    ("bank-fine-servizio", "Nintendo, fine del servizio di Pokemon Bank", "https://en-americas-support.nintendo.com/app/answers/detail/a_id/61543", 2, True, ["EVT", "3DS"],
     "Comunicazione ufficiale del supporto Nintendo sulla chiusura di Pokemon Bank, letta il 2026-08-28: il servizio termina giovedì 25 febbraio 2027 alle 19:00 PST, cioè il 26 febbraio alle 12:00 JST, e con esso cessa la possibilità di trasferire verso Pokemon Home. Chi ha esemplari depositati deve spostarli in Home prima di quella data, e la pagina non annuncia alcun periodo di tolleranza.",
     "È il vincolo temporale esterno del track delle distribuzioni e dell'obiettivo di collezione, e va citato dalla fonte ufficiale e non dalla stampa specializzata, perché la data governa una pianificazione e non una notizia. Bank e Poke Transporter erano rimasti gli ultimi software del Nintendo 3DS con funzioni in linea dopo la chiusura generale del 9 aprile 2024.",
     [("[[11-wireless-locale-e-ponte-switch]]", "le vie che restano verso le piattaforme moderne")],
     []),

    ("bulbapedia-trasferimenti", "Bulbapedia, la catena dei trasferimenti fra generazioni", "https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Bank", 2, True, ["EVT", "3DS"],
     "Le tre pagine che descrivono la catena di trasferimento verso le piattaforme moderne, lette il 2026-08-28: Pokemon Bank con i giochi che Poke Transporter accetta come sorgente, cioè la quinta generazione e le riedizioni su Virtual Console della prima e della seconda; il Parco Amico, che porta dalla terza alla quarta generazione; e il Trasferitore, che porta dalla quarta alla quinta.",
     "Serve a stabilire un fatto che decide la praticabilità dell'obiettivo di collezione: la terza generazione non entra in Bank direttamente, quindi un esemplare nato su cartuccia Game Boy Advance deve attraversare quattro passaggi irreversibili, il primo dei quali richiede un Nintendo DS o DS Lite perché è l'unica console con lo slot per le cartucce Game Boy Advance. Da qui vengono anche i limiti di ciascun passaggio, cioè sei esemplari per volta, la stessa lingua ai due capi, il rifiuto delle uova e degli esemplari che conoscono una mossa macchina nascosta, e il Pokedex nazionale come prerequisito del secondo passaggio.",
     [("[[11-wireless-locale-e-ponte-switch]]", "la catena completa verso le piattaforme moderne")],
     [("conferma", "bank-fine-servizio")]),

    ("pkhex-eventi-gen3", "PKHeX, tabella degli eventi Gen 3 e vocabolario dei metodi", "https://github.com/kwsch/PKHeX", 3, True, ["EVT", "BRI", "SME"],
     "Le due parti di PKHeX che documentano le distribuzioni di terza generazione: la tabella `PKHeX.Core/Legality/Encounters/Data/Gen3/EncountersWC3.cs`, con centosettantasette voci ciascuna corredata del proprio metodo di generazione pseudocasuale, e l'enumerazione `PKHeX.Core/Legality/RNG/PIDType.cs`, che documenta i metodi uno per uno. La tabella vive nel codice e non in un documento perché, come dichiara il suo stesso commento, i dati di quella generazione non sono mai stati conservati in forma binaria uniforme e sono quindi scritti a mano.",
     "È la fonte che ha spostato il track dalla congettura al dato, ed è più affidabile dei video su ogni questione di offset e di metodo. La sigla BACD nomina l'ordine invertito con cui le quattro estrazioni compongono valore di personalità e valori individuali, e quell'inversione è la firma di un esemplare da evento: ne segue che ricreare un evento non è produrre i campi visibili giusti ma produrli attraverso la sequenza corretta. Conferma per via indipendente quattro affermazioni tratte dai video, nominandone i metodi, e ne chiude una che i video dichiaravano aperta, cioè la derivazione del sesso dell'allenatore di provenienza dei tre leggendari del film, che risulta uno scorrimento di quindici bit dopo l'oggetto tenuto e non la divisione congetturata. Porta infine il fatto più notevole della ricerca: nel blocco delle uova dichiara che il gioco riceve un'interruzione di sincronismo verticale fra la generazione della personalità e quella dei valori individuali, e che rimuovendola con una modifica alla ROM i medesimi script producono la correlazione ordinaria, quindi il metodo di generazione dipende da un'interruzione hardware e non soltanto dal codice.",
     [("[[06-identita-pokemon]]", "il valore di personalità visto dal lato di chi genera e di chi verifica"),
      ("[[12-analisi-quantitativa]]", "lo spazio dei semi a sedici bit e la sua esplorazione esaustiva"),
      ("[[23-prove-eseguite]]", "la prova di conformità su un esemplare autentico invece che sintetico")],
     [("corregge", "video-distribuzioni"),
      ("conferma", "video-distribuzioni")]),

    ("pkhex-core-libreria", "PKHeX.Core, la libreria del verificatore usata come giudice e come generatore", "https://github.com/kwsch/PKHeX", 3, "2026-11-11", ["PKD", "EVT", "SME"],
     "La libreria che il progetto compila dal clone e chiama dagli strumenti in C# dal 2026-09-25 (ADR-081): l'analisi di legalità con un salvataggio vuoto attivo e le classi d'incontro da cui si genera. Letta nel clone locale al commit e15d246 per i punti della generazione e al commit bfe89c7, release 26.10.18, per quelli del trasferimento. Per la generazione: il calcolo del valore di personalità del contapassi da entrambi gli identificativi, in PKHeX.Core/Legality/RNG/ClassicEra/Gen4/PokewalkerRNG.cs riga 280; il vincolo fra il bit più alto del valore di personalità e la parità della somma esclusiva degli identificativi in quinta generazione, in PKHeX.Core/Legality/RNG/ClassicEra/MonochromeRNG.cs righe 14-25; l'identificativo segreto all'offset 6 e la somma di controllo calcolata sui soli dati da 0x20 in terza generazione, in PKHeX.Core/PKM/PK3.cs righe 56 e 204. Per la scrittura delle copie: il sentimento del ricordo del detentore scelto a caso nella conversione verso la sesta generazione, in PKHeX.Core/PKM/PK5.cs riga 479, con il generatore condiviso di PKHeX.Core/Util/RandUtil.cs riga 8; la data d'incontro posta al giorno della conversione verso la quarta generazione, in PK3.cs riga 255; i due campi agli offset 0xA6 e 0xD6 del formato della sesta generazione, in PKHeX.Core/PKM/PK6.cs righe 333 e 360; l'aggiornamento del registro delle specie a ogni scrittura in un contenitore, in PKHeX.Core/Saves/SaveFile.cs riga 263. Per il trasferimento, letti il 2026-11-11: il rifiuto ha un codice solo, TransferBad, emesso in sei punti, cioè PKHeX.Core/Legality/Verifiers/FormVerifier.cs riga 47 (Pikachu Cosplay fuori dal formato 6), Misc/MiscVerifierPK7.cs righe 20-21 (stato d'evento del resort fuori dai valori da 0 a 19 dell'enumerazione ResortEventState, PKHeX.Core/PKM/PK7.cs righe 584-607), TransferVerifier.cs righe 154 (totem, con IsTotemNoTransfer in Legality/Encounters/Templates/Gen7/EncounterStatic7.cs riga 40), 170 (dimensioni nulle) e 186 (specie assente dal gioco di destinazione), Misc/MiscVerifierPK9.cs riga 75; gli esemplari e gli oggetti che non si scambiano in Legality/Tables/TradeRestrictions.cs righe 15 e 24; la chiamata del verificatore della settima generazione per ogni esemplare in formato 7 in Legality/Verifiers/MiscVerifier.cs riga 49, e la validità come assenza di righe non valide in Legality/LegalityAnalysis.cs riga 157.",
     "È il giudice di tutte le copie per HOME e il generatore dei lotti: ogni affermazione del progetto su che cosa sia conforme rimanda a questo codice e non a una pagina che lo descrive. Le righe sul trasferimento servono a una distinzione che il capitolo 28 della tesi racconta: un vincolo che vale nel formato di partenza il giudizio lo vede, uno che vale soltanto nel formato di arrivo no, ed è così che i Pikachu Cosplay del giro 6 e i quattro totem del giro 8 sono risultati conformi e non sono passati.",
     [("[[07-conversione-vincoli]]", "i vincoli che la conversione fra formati impone"),
      ("pokedex-home-completo/COPIE-PER-HOME.md", "il controllo delle copie dei giri 9, 10 e 11 sulle regole di rifiuto")],
     []),

    ("reddit-home-connettivita", "r/PokemonHome, tabella di connettività di Pokémon HOME aggiornata al 2026-10-07", "https://www.reddit.com/r/PokemonHome/comments/1x128s6/", 5, "2026-11-03", ["PKD"],
     "Tabella della comunità che dice, gioco per gioco, che cosa entra nel deposito e che cosa ne esce, con le regole scritte in fondo: post 1x128s6, pubblicato il 2026-10-08 con il titolo «Pokémon HOME Connectivity Chart - Updated 2026.10.07», letto il 2026-11-03 attraverso Arctic Shift. L'immagine, 9600 per 4900 punti, è conservata fuori da Git ed è stata letta per intero, con le regole a piena risoluzione; fra queste, che il Pikachu Cosplay si sposta solo fra Rubino Omega e Zaffiro Alpha.",
     "È una fonte di comunità e il progetto la tratta come tale: è trascritta e confrontata con le copie in pokedex-home-completo/CONNETTIVITA-HOME.md, e il capitolo 28 della tesi ne riporta la trascrizione. Non nomina i totem, che il progetto ha trovato solo nel codice della libreria.",
     [("pokedex-home-completo/CONNETTIVITA-HOME.md", "la trascrizione e il confronto con il progetto")],
     []),

    ("bulbapedia-eventi-italia", "Bulbapedia, distribuzioni italiane di eventi in Gen 3", "https://bulbapedia.bulbagarden.net/wiki/List_of_Italian_event_Pok%C3%A9mon_distributions_in_Generation_III", 2, True, ["EVT"],
     "Elenco delle distribuzioni italiane della terza generazione con luogo, date e campi di ciascun esemplare, letto il 2026-08-29. Porta la manifestazione del 2006 in un parco di divertimenti, dal ventitré al venticinque giugno, con allenatore di provenienza 10ANNI, identificativo 06227, dieci specie al livello settanta e la facoltà per il partecipante di scegliere tre esemplari, e la manifestazione del 2007 nel medesimo luogo, con un Mew di allenatore Aura e identificativo 20078.",
     "È la fonte che dà luogo e date a ciò che la tabella di PKHeX dà come campi, e serve a un fatto specifico di questo progetto: gli esemplari che l'utente possiede da quella manifestazione sono identificati con precisione, e la loro riga del catalogo diventa il vettore di prova reale che il track del ponte dichiara di non avere. La distinzione fra il nome dell'allenatore italiano e quello delle altre lingue europee, che cambia per la lunghezza consentita, conta per la catena di trasferimento, dove ogni passaggio pretende la stessa lingua ai due capi.",
     [("[[23-prove-eseguite]]", "il primo dato autentico su cui confrontare il lettore di strutture")],
     [("conferma", "pkhex-eventi-gen3")]),

    ("gen-iii-event-patcher", "gen-iii-event-patcher", "https://github.com/superguideguy/gen-iii-event-patcher", 3, True, ["EVT", "BRI"],
     "Strumento in Java che trasforma la ROM di un gioco di terza generazione in una ROM di distribuzione, e che applica uno script di evento a un salvataggio per uso personale. Letto il 2026-08-29 nella descrizione e nella struttura del sorgente, che comprende un compilatore elementare per gli script di evento e un costruttore di checksum.",
     "Documenta il secondo canale di distribuzione, che il primo studio del track confondeva con il primo: il Dono Segreto non attiva una bandiera ma scarica dentro il salvataggio uno script di un kilobyte eseguito più tardi, capace di contenere qualunque istruzione valida compresa quella che porta all'esecuzione di codice arbitrario. È il punto di convergenza più notevole della ricerca, perché è il medesimo meccanismo che il dev log dello strumento di trasferimento fra generazioni descrive dall'altro capo, scoperto in modo indipendente da due progetti con scopi opposti. Dichiara inoltre che Rubino e Zaffiro hanno il precedente Evento Mistero, che è cosa diversa, e che il trasferimento della carta meraviglia passa dall'adattatore senza fili e non dal cavo.",
     [("[[09-esecuzione-codice]]", "la sezione di script eseguibile come porta di servizio del formato"),
      ("[[10-multiboot-hardware]]", "il secondo canale, che non è il multiboot")],
     [("conferma", "devlog-ptgb")]),

    ("project-wonder", "Project Wonder, distribuzioni per applicazione di differenze", "https://github.com/Goppier/Gen3DistributionRoms", 3, True, ["EVT"],
     "Raccolta di dieci differenze da applicare a una ROM di distribuzione preservata, letta il 2026-08-29. Produce distribuzioni degli oggetti di evento, cioè i biglietti, la mappa marina e la grotta alterna, più due eventi costruiti dalla comunità e tre distribuzioni di uova che riproducono quelle dei negozi, con supporto dichiarato a sei lingue fra cui l'italiano.",
     "È la via più pronta all'uso per gli oggetti di evento, che il track considera parte dell'obiettivo di collezione tanto quanto gli esemplari, perché sbloccano gli unici incontri legittimi di alcune specie. Dichiara il proprio fabbisogno di hardware senza attenuazioni, cioè due Game Boy Advance, due adattatori senza fili e una scheda riprogrammabile, e quel fabbisogno va letto insieme a ciò che il track dello scambio con la console moderna ha stabilito, cioè che quell'adattatore è un progetto proprietario e non un dispositivo di rete ordinario.",
     [("[[10-multiboot-hardware]]", "il fabbisogno di hardware delle vie di distribuzione"),
      ("[[11-wireless-locale-e-ponte-switch]]", "l'adattatore senza fili come dispositivo proprietario")],
     [("deriva-da", "gen3distributions")]),

    ("eventsgallery", "Project Pokemon, Events Gallery", "https://github.com/projectpokemon/EventsGallery", 3, "2026-10-05", ["EVT"],
     "Archivio collettivo della conservazione delle informazioni sugli eventi, per tutte le generazioni. Per la terza generazione le carte meraviglia si manipolano con lo strumento dedicato che questo registro già elenca.",
     "È il luogo dove cercare il campione di un evento, ed è la controparte documentale del catalogo che questo repository genera dalla tabella di PKHeX. Non è stato aperto: è la fonte che serve per rispondere alla domanda se il progetto possa contribuire alla conservazione invece di consumarla soltanto, cioè se i campioni degli eventi dichiarati non chiusi manchino davvero.",
     [("[[24-fonti-di-community]]", "la conservazione come attività collettiva")],
     []),

    ("pp-algoritmi-eventi", "Project Pokemon, ricerca sull'algoritmo di generazione degli eventi Gen 3", "https://projectpokemon.org/home/forums/topic/39517-gen-3-event-generation-algorithm-research-10anniv-etc/", 5, True, ["EVT"],
     "Discussione sulla ricostruzione dell'algoritmo di generazione degli esemplari da evento della terza generazione, letta il 2026-08-29. Documenta che la determinazione dei metodi è avvenuta per reverse engineering a partire da campioni raccolti e non da una specifica, e riporta che il metodo di uno degli eventi dei negozi è stato risolto come variante a semi non ristretti in cui la metà alta del valore di personalità è messa in or esclusivo con la metà bassa, con l'identificativo dell'allenatore e con quello segreto.",
     "Serve a una cosa sola e va classificata per quella: dice come la conoscenza dei metodi è stata ottenuta, cioè da campioni e non da un sorgente, il che spiega perché alcuni eventi restino non chiusi e perché la richiesta pubblica di campioni sia il modo in cui quella ricerca progredisce. Sul dettaglio non è citabile e il suo contenuto va verificato sulla tabella di PKHeX, che è la forma consolidata della medesima conoscenza.",
     [("[[24-fonti-di-community]]", "una ricerca che avanza per campioni invece che per sorgente")],
     [("documenta", "pkhex-eventi-gen3")]),

    # Le dieci voci che seguono erano in bibliografia e non in questa tabella, cioè erano
    # state scritte a mano nel file generato fra il 2026-08-31 e il 2026-09-01, contro
    # l'intestazione di quel file che dichiara di non doversi modificare. Sono state
    # riportate qui il 2026-09-09, perché la tabella è la fonte unica e una voce che vive
    # solo nel derivato sparisce alla prima rigenerazione, portandosi via le citazioni che
    # vi puntano. È lo stesso difetto che il progetto ha già registrato altrove con un nome
    # proprio, cioè un dato che esiste in un posto solo e non in quello che lo governa.
    ("frlg-home", "Pokemon, il collegamento della riedizione con il deposito in rete", "https://www.pokemon.com/us/news/pokemon-firered-version-and-pokemon-leafgreen-version-link-with-pokemon-home", 1, True, ["ACE", "EVT", "LDN", "3DS"],
     "Annuncio del 13 agosto 2026, letto il 2026-08-31: le riedizioni per la console corrente dei due titoli della terza generazione si collegheranno al deposito in rete a ottobre 2026, con la versione 4.1.0 del servizio. Il trasferimento è a senso unico, la capienza del piano a pagamento sale da seimila a novemila esemplari, e il completamento dell'inventario consegna un esemplare altrimenti non ottenibile. È la fonte che corregge la scadenza di questo lavoro: per la sola terza generazione la chiusura del servizio di deposito cessa di essere l'ultima porta.",
     "È l'unica fonte ufficiale sul fatto che cambia il calendario del progetto, e va tenuta distinta dalle testimonianze che lo commentano. La sua lettura corretta è stretta: dice che il collegamento esisterà, non quali esemplari il servizio accetterà da quella porta, che è la domanda su cui il progetto ha una previsione dichiarata come tale.",
     [("[[CATENA-DI-TRASFERIMENTO]]", "la seconda catena, e perché non allunga la scadenza per tutti"),
      ("[[STUDIO-09-la-regola-del-tracciatore-e-le-porte-dopo-la-chiusura]]", "la previsione sul ponte di ottobre, marcata come inferenza")],
     []),

    ("tpc-dati-alterati", "Pokemon, gestione dei dati alterati per mezzi non autorizzati", "https://support.pokemon.com/hc/en-us/articles/360055828671-Addressing-the-use-of-data-altered-via-unauthorized-means", 1, True, ["ACE", "GEN", "EVT"],
     "Politica ufficiale, letta il 2026-08-31, ed è l'unico elemento non congetturale sul rischio delle vie che producono esemplari: chi risulti impiegare dati alterati può subire la restrizione del gioco in rete, la restrizione delle funzioni di scambio nella versione per dispositivo mobile e la sospensione dell'accesso al deposito, in forma temporanea o indefinita a discrezione del titolare e senza rimborso. Dichiara un'eccezione che delimita il rischio e non lo assolve: nessuna restrizione per chi possieda dati alterati senza intenzione, per esempio ricevendoli in uno scambio senza saperlo.",
     "È la sola fonte di primo livello sulla decisione di perimetro che resta all'utente, e va letta per ciò che dice invece che per ciò che conforterebbe: l'eccezione descrive chi riceve senza sapere, non chi produce deliberatamente.",
     [("[[20-architettura-codice]]", "il perimetro entro cui gli strumenti di questo progetto sono scritti")],
     []),

    ("mankeymite-home", "MankeyMite, avvertenza sui trasferimenti verso il deposito in rete", "https://www.youtube.com/watch?v=KtJGkd0Qvvg", 4, True, ["ACE", "EVT", "3DS", "LDN"],
     "Trascritta con yt-dlp e letta il 2026-08-31. Porta tre contributi: la catena ufficiale passo per passo, con i dettagli operativi sul luogo e sui prerequisiti di ciascun passaggio; il fatto che il trasferimento dal servizio di deposito verso il deposito in rete richieda il piano a pagamento di quest'ultimo, mentre il piano gratuito conserva trenta esemplari; e l'affermazione centrale sulla provenienza, cioè che il deposito in rete conserva sul proprio lato l'informazione della via da cui un esemplare è entrato, con la conseguenza che a parità di dati la storia differisce.",
     "È la fonte da cui il progetto ha ricavato che la provenienza è una grandezza conservata dal servizio e non una sfumatura, e la regola del tracciatore letta un anno dopo la conferma dall'interno spiegandone il meccanismo. La sua sezione sul piano a pagamento porta i numeri della capienza, che entrano nella pianificazione della campagna.",
     [("[[CATENA-DI-TRASFERIMENTO]]", "la capienza e i prerequisiti di ciascun passaggio"),
      ("[[STUDIO-09-la-regola-del-tracciatore-e-le-porte-dopo-la-chiusura]]", "la porta di ottobre e la riserva dell'autore")],
     []),

    ("gen3-ace-builder", "Gen 3 ACE Pokemon Builder", "https://mankeymite.github.io/Gen3ACEPokemonBuilder/", 3, "2026-10-05", ["ACE", "EVT"],
     "Funzione dichiarata dal suo autore: comporre il dato completo di un esemplare di terza generazione, comprese le vecchie distribuzioni di evento, con informazioni dell'allenatore, statistiche e lucentezza a scelta, restituendo un codice da digitare nei nomi delle scatole ed eseguire con il difetto del motore di testo. L'autore dichiara le opzioni di generazione conforme attive per difetto e dichiara di non poter garantire l'accettazione da parte del deposito in rete.",
     "È il punto di convergenza con il track delle distribuzioni, perché produce lo stesso esemplare per la via opposta: il confronto fra il suo esito e quello del metodo ricostruito da questo progetto è stato fatto e concorda sui dati, il che rende la scelta fra le due vie una questione di provenienza e non di tecnica.",
     [("[[23-prove-eseguite]]", "il confronto fra il costruttore e il metodo ricostruito")],
     [("alternativa-a", "pkhex-eventi-gen3")]),

    ("ace-archive", "Gen 3 ACE Archive", "https://mankeymite.github.io/gen3-ace-archive/", 3, True, ["ACE"],
     "Archivio di codici cercabili per titolo, lingua e piattaforma, con guide video, generatori e documentazione di allestimento, letto il 2026-08-31. Va registrata un'assenza perché è significativa quanto un contenuto: non contiene alcuna dichiarazione sulla legittimità degli esemplari prodotti, sulla loro accettazione da parte dei verificatori né sui rischi per l'account, e tratta la tecnica come problema di implementazione e non di conseguenze.",
     "Serve a stabilire quanto la via sia matura, che è una informazione diversa dal sapere se sia opportuna: la maturità di uno strumento non dice nulla sulle conseguenze del suo uso, e il silenzio dell'archivio su quelle conseguenze è esso stesso un dato per la decisione di perimetro.",
     [("[[09-esecuzione-codice]]", "lo stato dell'arte degli strumenti di quella via")],
     [("deriva-da", "gen3-ace-builder")]),

    ("mankeymite-server", "MankeyMite's server, comunità dell'esecuzione di codice in generazione III", "https://discord.com/invite/rjQGPhG7e3", 5, True, ["ACE", "EVT", "GEN", "LDN"],
     "Ventiquattro canali e centounomilaottocentodiciassette messaggi, esportati il 2026-09-01 e interrogati per le domande dichiarate aperte anziché letti; le affermazioni citate sono attribuite al loro autore. È la fonte che corregge la formulazione della domanda sulla legittimità, stabilendo che i verificatori sono tre con severità decrescente. Porta inoltre il tracciatore univoco assegnato a ogni esemplare in ingresso nel deposito, la via composta attribuita al suo autore e in forma più semplice di quella ipotizzata da questo lavoro, il funzionamento dell'esecuzione di codice sulla riedizione per console moderna con i codici differenziati dal filtro sulle parole vietate, l'ammissione che l'elenco di quel filtro impiegato dal costruttore è una ricostruzione empirica, e la cifra di quattrocento esemplari da distribuzione con la dichiarazione che non si termina prima della chiusura del servizio.",
     "Il grado di fiducia è quello del quinto livello: testimonianze concordi di più membri, alcune ripetute a distanza di mesi, e nessuna verificabile su fonte superiore poiché il titolare del servizio non pubblica i propri criteri. Vale però più di una fonte redazionale, perché parla chi quella via la percorre.",
     [("[[24-fonti-di-community]]", "come si interroga un archivio di community invece di leggerlo")],
     [("conferma", "mankeymite-home")]),

    ("insidegadgets-canale", "insideGadgets, canale di assistenza del produttore del lettore", "https://shop.insidegadgets.com/product/gbxcart-rw/", 5, True, ["BAT", "SME", "BRI"],
     "Canale di assistenza del produttore del lettore di cartucce, esportato il 2026-08-31 con l'esportatore della comunità e letto per filtri il 2026-09-01: cinquantaquattromilasettecentocinquantuno messaggi, dai quali sono state estratte per parola chiave le testimonianze citate in questo lavoro, ciascuna attribuita al proprio autore. È la fonte di ciò che nessuna documentazione di prodotto contiene: la soglia di ritenzione dei componenti impiegati, la prova non strumentale per stabilire se la pila tenga ancora, il fatto che l'avvio dell'interfaccia nella modalità della terza generazione cancelli il salvataggio di una cartuccia della seconda anche senza comando di connessione, il formato della pila con la necessità della variante a linguette, e la sequenza in tre passi per rimettere in ordine l'orologio dopo la sostituzione.",
     "Il grado di fiducia è quello del quinto livello, cioè testimonianza di campo non verificata su fonte superiore: dove una sua affermazione contraddicesse il sorgente o la documentazione dell'hardware, prevarrebbero questi ultimi. Il fatto sulla tensione è però quello che governa la prima sessione con il lettore, e la sua conseguenza è una sequenza e non una impostazione.",
     [("[[RUNBOOK-PRIMA-SESSIONE]]", "il presidio sulla tensione prima di inserire una cartuccia")],
     []),

    ("home-checklist", "Pokemon HOME Checklist, inventario vivente e marchi di origine", "https://jacs720.github.io/Home-Checklist/", 3, True, ["ACE", "GEN", "EVT"],
     "La pagina è un'applicazione a pagina singola e una richiesta restituisce il solo involucro; il contenuto è stato ricavato il 2026-08-31 sondando per costanti il fascio JavaScript, da cui le enumerazioni e le etichette di interfaccia sono leggibili in chiaro anche dopo la minimizzazione. Ne viene il modello dei dati: undici marchi di origine, di cui uno dedicato alla terza generazione e trattato nel codice come non ancora ottenibile; undici collezioni di provenienza speciale; quindici profili di collezione predefiniti, la cui cardinalità differisce di un ordine di grandezza fra il minimo e quello per marchio; quattro livelli di reperibilità di cui uno dichiaratamente ipotetico. Il catalogo delle singole specie non compare in chiaro e non è stato enumerato, quindi la fonte documenta la tassonomia e non l'elenco.",
     "È la fonte che ha reso concreta la domanda su che cosa significhi collezione completa, mostrando che un superlativo non identifica un insieme: finché un profilo non è scelto non si sa quale lavoro sia necessario e quale superfluo.",
     [("[[CHECKLIST-COMPLETA]]", "la nostra enumerazione, che a quella tassonomia si confronta")],
     []),

    ("berichandev", "berichandev, canale di trasmissione sui bot di scambio", "https://www.twitch.tv/berichandev", 5, True, ["GEN"],
     "Registrato il 2026-08-31 su indicazione dell'utente, che lo descrive come noto nella comunità per avere sviluppato e ospitato bot di scambio automatico sui titoli per la console corrente; letto il 2026-09-01 su consegna di una schermata dei pannelli descrittivi del canale, che è la via della consegna manuale prevista dalla regola sulle fonti non recuperabili.",
     "Serve al track della generazione dai giochi su console corrente, e la lezione di metodo che ne è venuta vale oltre il caso: la descrizione di seconda mano andava confermata leggendo la fonte invece che ripetuta, e la prima via del recupero automatico va tentata quando si cataloga e non un giorno dopo.",
     [("[[24-fonti-di-community]]", "la consegna manuale come ultima via, e il suo formato")],
     []),

    ("amiibodoctor-generazione", "amiibodoctor, generare esemplari per il titolo competitivo", "https://amiibodoctor.com/2025/08/25/how-to-generate-pokemon-to-use-in-pokemon-champions/", 4, True, ["GEN"],
     "Registrata il 2026-08-31 e letta per intero il 2026-09-01, recuperata con una richiesta locale al primo tentativo dopo essere stata catalogata come non letta. È dell'agosto 2025 e in questo dominio un anno è molto, quindi va letta sapendo che la procedura descritta può essere stata resa obsoleta da un aggiornamento del titolo.",
     "È precisamente il caso in cui la gerarchia delle fonti prescrive di annotare la data della fonte accanto alla sua affermazione, e il caso in cui la regola sulle fonti non recuperabili ha mostrato il proprio costo quando la si applica in ritardo.",
     [("[[24-fonti-di-community]]", "la data di una fonte come parte dell'affermazione")],
     []),

    ("home-tracker-psa", "Il tracciatore del deposito e la regola che governa chi entra senza", "https://www.reddit.com/r/PokemonHome/comments/1vqrxf4/psa_pok%C3%A9mon_home_bank_connectivity_the_home/", 5, True, ["PKD", "EVT", "ACE"],
     "Nota tecnica della comunità, letta il 2026-09-09 dal cluster del corpus sull'accesso alla banca, che enuncia in una riga la regola di ammissione del deposito: un esemplare privo di tracciatore viene accettato soltanto se il gioco che dichiara come origine coincide con il gioco da cui lo si sta depositando. Porta l'esempio e il controesempio, cioè un leggendario con marchio di origine della nona generazione accettato dentro un salvataggio di nona e il medesimo leggendario con origine di quarta rifiutato dal medesimo salvataggio. Documenta inoltre l'unica eccezione nota, cioè che gli esemplari depositati dal titolo dell'ottava generazione sono accettati qualunque sia la loro origine, e ne spiega il meccanismo con la forma dei dati, poiché quel titolo è il formato di sbarco che la banca impiega.",
     "È la fonte che decide la pianificazione, perché tocca la sola variabile che il progetto non controlla, cioè che cosa il servizio accetti. Da essa discende che dopo la chiusura non basterà iniettare un esemplare antico in un salvataggio moderno e depositarlo, e che la scappatoia dell'ottava generazione non allunga la scadenza perché è probabile che la validazione stretta si estenda quando il formato di sbarco non serva più. È il fondamento dell'ordinamento della coda per scadenza senza eccezioni.",
     [("[[CATENA-DI-TRASFERIMENTO]]", "l'ultimo anello e la regola che lo governa"),
      ("[[STUDIO-09-la-regola-del-tracciatore-e-le-porte-dopo-la-chiusura]]", "la regola, la scappatoia e la previsione sul ponte di ottobre")],
     [("conferma", "mankeymite-home")]),

    ("guide-origine-gen1", "Guida al catalogo per regione d'origine, prima generazione", "https://www.reddit.com/r/PokemonHome/comments/1p0hzxn/original_region_guides_gen_1/", 5, True, ["PKD", "EVT"],
     "Guida della comunità al completamento del catalogo di prima generazione con esemplari nativi di quella regione, letta il 2026-09-09. Dichiara che un esemplare selvatico di prima generazione non può essere legittimamente cromatico, mentre lo possono essere i doni, gli scambi in gioco e gli incontri fissi; enumera gli esclusivi di versione fra le edizioni giapponesi e internazionali, e le tredici specie che la terza versione non dà; elenca i nove scambi in gioco della coppia originale e i sette della terza versione con il loro soprannome.",
     "Serve a due controlli sul lavoro già fatto. Il primo è sulle nostre sedici voci cromatiche di prima generazione, che vanno riviste contro un vincolo di legalità e non di probabilità. Il secondo è sui premi del torneo per console fissa, dove la guida conferma per via indipendente la verifica chiusa lo stesso giorno e la rende più precisa, aggiungendo che per iniezione passano tutti tranne l'esemplare che conosce la mossa che il verificatore del trasferimento non ammette su quella specie.",
     [("[[LETTURA-DEL-CORPUS]]", "il lotto di lettura del 2026-09-09 e i vincoli per generazione"),
      ("[[CENSIMENTO-SCAMBI]]", "il confronto sugli scambi in gioco della prima generazione")],
     [("conferma", "bulbapedia")]),

    ("guide-origine-gen2", "Guida al catalogo per regione d'origine, seconda generazione", "https://www.reddit.com/r/PokemonHome/comments/1p362dn/original_region_guides_gen_2/", 5, True, ["PKD", "EVT"],
     "Guida della comunità al completamento del catalogo di seconda generazione, letta il 2026-09-09. Enuncia le specie che quella generazione non dà legittimamente, cioè gli iniziali della prima, i fossili tranne uno, i tre uccelli leggendari e i due mitici; dichiara che Unown vi esiste nelle sole ventisei lettere, e che le due forme di punteggiatura compaiono per la prima volta nelle riedizioni di terza generazione; registra che il mitico dell'erba è ottenibile soltanto nella terza versione, che è anche la sola in cui lo si possa cercare cromatico.",
     "Il dato sulle forme risolve una discrepanza che il progetto portava senza spiegazione, cioè un'enumerazione a ventotto valori su una generazione che ne ha ventisei, e mostra che la sfida del deposito che chiede ventotto forme non è soddisfacibile con la sola seconda generazione. Le specie escluse dalla generazione sono un vincolo di provenienza e non di ottenibilità, e vanno lette insieme al criterio del catalogo per regione d'origine.",
     [("[[LETTURA-DEL-CORPUS]]", "che cosa vincola la seconda generazione"),
      ("[[CHECKLIST-COMPLETA]]", "l'enumerazione delle forme e il loro denominatore")],
     [("conferma", "bulbapedia")]),

    ("guide-origine-gen3", "Guida al catalogo per regione d'origine, terza generazione", "https://www.reddit.com/r/PokemonHome/comments/1vphi1w/original_region_guides_gen_3/", 5, True, ["PKD", "EVT"],
     "Guida della comunità aggiornata al 15 agosto 2026, cioè dopo l'annuncio della chiusura, letta il 2026-09-09. Dichiara che la versione per console corrente dei due titoli di Kanto include l'evento dell'isola della nascita, che il mitico dello spazio profondo vi si può cercare cromatico e che registra Kanto come regione. Completa l'asse delle uova del deposito per console fissa con la mossa esclusiva di ciascuna delle quattro, e dichiara che soltanto una di esse deve dimenticarla per essere trasferita. Sui due giochi da console fissa chiarisce che non portano specie esclusive ma fiocchi e luoghi d'incontro esclusivi, e che ogni esemplare vi si può cercare cromatico a probabilità piena.",
     "Porta il fatto che sposta un risultato misurato del progetto: se è esatto, delle quattro specie senza alcun incontro nei giochi moderni ne restano tre, e una specie in meno dipende dalla catena storica. Le tre uova che conservano la propria mossa fino al deposito sono collezionabili con una proprietà che nessun'altra via riproduce, e vanno nella coda con quella mossa accanto.",
     [("[[LETTURA-DEL-CORPUS]]", "che cosa cambia nella terza generazione, e riguarda la scadenza"),
      ("[[OTTENIBILITA-TITOLI]]", "la riga delle specie senza incontro moderno, da correggere se il fatto regge")],
     [("corregge", "bulbapedia")]),

    ("bulbapedia-differenze-sesso", "Bulbapedia, elenco delle specie con differenze di sesso visibili", "https://bulbapedia.bulbagarden.net/wiki/List_of_Pok%C3%A9mon_with_gender_differences", 2, True, ["PKD"],
     "Pagina enciclopedica letta il 2026-09-08 con una richiesta locale e salvata in `_notes/fonti/`. Enumera specie per specie le differenze visibili fra i due sessi, con il numero di catalogo a quattro cifre davanti a ciascuna riga, il che la rende estraibile a macchina; dichiara centodue specie nella prosa delle proprie sezioni e ne porta centodue nelle tabelle. Aggiunge fuori tabella la forma regionale di una specie che porta la differenza anche in quella forma.",
     "Chiude l'asse del sesso, che era aperto non sulla decisione di contarlo ma su quale fonte enumerarlo. Il conto concorda con il foglio comunitario a scarto nullo nei due versi, ed è la prima enumerazione del progetto che chiude su entrambi i lati; corregge inoltre un numero che il progetto portava, cioè centotre specie, nato da un denominatore assunto invece che misurato perché una specie porta quattro righe e non due.",
     [("[[DIFFERENZE-DI-SESSO]]", "l'enumerazione generata dalla pagina"),
      ("[[CONFRONTO-FOGLIO-LIVINGDEX]]", "la seconda misura, indipendente, che concorda")],
     [("conferma", "bulbapedia")]),

    ("bulbapedia-id-notevoli", "Bulbapedia, elenco degli identificativi di allenatore notevoli", "https://bulbapedia.bulbagarden.net/wiki/List_of_notable_ID_numbers", 2, True, ["PKD", "EVT"],
     "Tabella enciclopedica di ottocentonovantasei righe utili, ciascuna con l'identificativo, il nome dell'allenatore di provenienza e l'evento a cui appartiene, letta il 2026-09-09 con una richiesta locale dopo che l'attraversamento del corpus non l'aveva scaricata. Dichiara essa stessa tre righe come non appartenenti ad alcun esemplare da collezione, cioè gli identificativi degli esemplari da noleggio e quello che il catalogo di un gioco usa internamente.",
     "È il termine di confronto con cui il progetto misura la propria copertura sulle distribuzioni documentate, in un verso e nell'altro come il criterio di chiusura prescrive: quattrocentosettantatre righe corrispondono sulla coppia fra allenatore e identificativo, trecentouno sul solo numero e centodiciannove restano non coperte. Quelle centodiciannove sono in grandissima parte distribuzioni coreane e giapponesi, il che conferma per via indipendente che la lacuna del progetto sta dove il progetto ha deciso che stesse.",
     [("[[ID-NOTEVOLI]]", "la misura della copertura nei due versi")],
     [("conferma", "bulbapedia")]),

    ("sfide-impossibili", "Le sfide del deposito che la chiusura rende impossibili", "https://www.reddit.com/r/PokemonHome/comments/1voa411/all_pokemon_home_challenges_that_will_become/", 5, True, ["PKD"],
     "Post della comunità che elenca trentasette sfide esplicite più cinque già invisibili fra quelle che la chiusura della banca renderà impossibili, letto il 2026-09-08. L'autore dichiara di averle ricavate dall'elenco di un archivio di terze parti, e nei commenti dichiara di avere voluto escludere le sfide che le riedizioni per console corrente rimetteranno in gioco, dimenticandone una.",
     "È la fonte da cui il progetto aveva preso il numero quarantadue, e il confronto con le schermate dell'applicazione consegnate dall'utente ne ha corretto quattro punti, tre dei quali alleggeriscono la scadenza. Il suo valore residuo è di indizio e non di elenco, perché la lettura ha stabilito che su questo asse la fonte primaria è l'applicazione e che l'archivio da cui il post discende è incompleto.",
     [("[[STUDIO-06-le-enumerazioni-trasversali]]", "le quattro correzioni e la gerarchia delle fonti su questo asse")],
     []),

    ("bank-exclusives", "Raccolta di ciò che si perde con la chiusura della banca", "https://www.reddit.com/r/PokemonHome/comments/1apiuee/pok%C3%A9mon_bank_exclusives_masterpost/", 5, True, ["PKD", "EVT"],
     "Raccoglitore mantenuto da una collezionista, aggiornato al febbraio 2024 e letto il 2026-09-08 come voce principale del cluster sulla chiusura. Elenca sessantatre mosse fra tagliate, esclusive dei mitici e consegnate solo da distribuzioni, più tre abilità nella stessa condizione; elenca i fiocchi che ciascuna generazione ha conferito e le successive no; e nomina le combinazioni fra specie e sfera che nessun gioco moderno può produrre.",
     "È la fonte che ha mostrato che gli assi della collezione erano più di tre, e il modo in cui è stata usata vale quanto il suo contenuto: una testimonianza di quinto livello che elenca cose perdute non si legge per crederle, si trasforma in un predicato e lo si esegue sui propri dati. Fatto così, il suo elenco di mosse ha prodotto una misura che non dipende dalla sua affidabilità per la parte che conta, cioè quali di quelle mosse i nostri lotti già portino.",
     [("[[STUDIO-05-gli-assi-che-non-contavamo]]", "i tre assi nuovi e la misura sulle mosse"),
      ("[[MOSSE-PERDUTE]]", "la derivazione dai dati che ha poi sostituito questa testimonianza come fonte primaria")],
     []),

    ("foglio-scambi-doni", "Cartella di calcolo degli scambi in gioco, dei doni e delle uova", "https://docs.google.com/spreadsheets/d/e/2PACX-1vTusrkjjQVxfqANVboZbw-VplOUBioFRDcHi5yEz4tXupmNvs9s2MHDBPA0jBzS38Ic9UT6Xulr0Sko/pubhtml", 5, True, ["PKD", "EVT"],
     "Cartella di calcolo comunitaria di ottocentouno voci fra scambi in gioco, doni, uova ed esemplari con cui si interagisce, scaricata il 2026-09-08 con una richiesta locale all'indirizzo di pubblicazione e divisa in quattro schede secondo l'epoca e la natura del titolo. Le due schede piccole, cioè quelle sui giochi derivati e sui giochi di deposito, sono l'elenco delle vie che non esistono più.",
     "Serve al controllo all'indietro che il criterio di produzione impone, cioè rileggere le classi scartate chiedendosi se la loro via si sia chiusa: da quelle due schede vengono le undici classi a via chiusa che il progetto ha poi verificato sulle tabelle del verificatore. Porta inoltre l'affermazione, da verificare, che tre esemplari da scambio delle versioni inglesi della quarta generazione dichiarino una lingua diversa da quella che mostrano.",
     [("[[STUDIO-06-le-enumerazioni-trasversali]]", "le undici classi a via chiusa e il controllo all'indietro"),
      ("[[CENSIMENTO-SCAMBI]]", "la stessa classe contata sulla fonte di primo livello")],
     [("conferma", "pkhex-eventi-gen3")]),

    ("foglio-eventi-interni", "Cartella di calcolo degli esemplari da evento interno al gioco", "https://www.reddit.com/r/pokemontrades/comments/18y648l/", 5, True, ["PKD"],
     "Cartella di calcolo comunitaria di millequattrocentocinquantotto esemplari consegnati o imposti una volta sola dalla storia dei giochi, più duecentotrentotto scambi in gioco su una scheda a parte, scaricata il 2026-09-08. La distribuzione per titolo, misurata sulla scheda esportata, dà novecentottantasei voci da titoli la cui via verso il deposito passa dalla banca e quattrocentosettantadue da titoli a via diretta.",
     "Il numero va letto con il criterio di produzione accanto, altrimenti conduce alla conclusione opposta al vero: quelle novecentottantasei voci sono in grandissima parte incontri ordinari, la cui via è aperta perché le cartucce sono possedute, e appartengono quindi alla lista di ciò che si ottiene giocando e non alla coda di produzione. Il suo valore è di enumerazione e di ordine di lavoro.",
     [("[[STUDIO-06-le-enumerazioni-trasversali]]", "che cosa aggiungono davvero le due enumerazioni nuove"),
      ("[[INDICE-FOGLI-ESTERNI]]", "lo scheletro di Livello 1 con cui la cartella si legge")],
     []),

    ("sottolivellati", "Guida agli esemplari sottolivellati", "https://www.reddit.com/r/pokemon/comments/hhlm8k/", 5, True, ["PKD"],
     "Guida comunitaria letta il 2026-09-08, da cui discende la scheda dei sottolivellati della lista di controllo che l'utente ha su disco e che la accredita per nome. Un esemplare sottolivellato è ottenuto a un livello inferiore a quello in cui la sua specie evolve per natura, quindi porta una proprietà che nessun altro titolo può ricreare; la guida dichiara le dieci voci più difficili con la loro probabilità, fra cui una su diecimila per un caso di quinta generazione e una su millecento per uno di terza.",
     "Definisce un asse che il progetto non contava e ne dichiara la parte praticamente irraggiungibile per via di gioco entro la scadenza, che è l'informazione utile: le probabilità riguardano chi cattura e non chi compone, e servono a decidere quali voci dell'asse debbano passare dalla produzione.",
     [("[[STUDIO-06-le-enumerazioni-trasversali]]", "i sottolivellati come asse con la sua fonte")],
     []),

    ("timovm-ace-gen2", "Guide all'esecuzione di codice in seconda generazione", "https://glitchcity.wiki/wiki/Guides:TimoVM%27s_gen_2_ACE_setups", 2, True, ["ACE", "PKD", "EVT"],
     "Guide della wiki dedicata ai difetti sfruttabili, lette il 2026-09-09, che coprono ogni versione e ogni lingua dei tre titoli di seconda generazione, l'italiano compreso, e sono dichiarate compatibili sia con le cartucce originali sia con le riedizioni per console corrente. L'allestimento si raggiunge dopo la seconda medaglia nei due titoli maggiori e senza alcuna medaglia nel terzo, e la fonte dichiara fra trenta e sessanta minuti per installare il programma di cinquanta byte che consente di scrivere ed eseguire codice arbitrario senza più passare dalle quantità degli oggetti.",
     "È la parte più utilizzabile del cluster sulla manipolazione, perché la compatibilità con l'italiano non è un dettaglio: la catena di questo progetto vincola ogni anello alla medesima lingua, e una via che funzionasse solo sull'inglese non servirebbe. La differenza che introduce non è di comodità ma di provenienza, perché un esemplare consegnato dal gioco perché il suo codice è stato indotto a consegnarlo è ottenuto e non creato.",
     [("[[STUDIO-08-esecuzione-di-codice-e-manipolazione-del-generatore]]", "la via interna al gioco, generazione per generazione"),
      ("[[09-esecuzione-codice]]", "la primitiva e i suoi vincoli d'uso")],
     [("deriva-da", "glitchcity")]),

    ("glitchcity-mailwriter", "Glitch City, i codici del programma di scrittura", "https://glitchcity.wiki/wiki/Guides:Mail_Writer_Codes", 2, True, ["ACE", "PKD"],
     "Raccolta dei codici già scritti per il programma di cinquanta byte installato dalle guide di seconda generazione, letta il 2026-09-09. Tre di essi riguardano la produzione: uno consegna un mitico al livello cinque e ne adatta nome e identificativo dell'allenatore perché il trasferimento lo accetti, uno fa lo stesso per la linea di due iniziali di terza generazione, e uno riempie la scatola attiva chiedendo ogni volta specie e livello dell'esemplare successivo. Accanto stanno codici che cambiano le condizioni di una caccia invece di produrre, e un programma più grande con cui si leggono e si cambiano i valori in memoria.",
     "Documenta il fatto che decide se questa via valga il suo costo per il nostro lotto delle prime due generazioni: i codici pubblicati coprono alcune voci e non quelle con allenatore e soprannome storici, che richiederebbero codice proprio. Porta anche i vincoli d'uso che fanno fallire un tentativo, cioè le dimensioni richieste della squadra e della scatola e l'azzeramento dei punti potenza dopo l'esecuzione.",
     [("[[STUDIO-08-esecuzione-di-codice-e-manipolazione-del-generatore]]", "i codici che producono e quelli che cambiano una caccia")],
     [("deriva-da", "glitchcity")]),

    ("pkmnclassic", "Rete ricostruita dei servizi in rete di quarta e quinta generazione", "https://pkmnclassic.net/", 3, True, ["EVT", "PKD"],
     "Servizio non ufficiale che fornisce oggi il sistema di scambio globale, i video delle lotte e altri servizi in rete per la quarta e la quinta generazione, raggiungibile cambiando un solo parametro sulla console. La pagina è stata letta il 2026-09-08 nel momento in cui la si scarica e dichiara contatori di esercizio aggiornati, cioè esemplari offerti e video registrati, il che è la prova che il servizio è vivo e non una pagina abbandonata.",
     "Apre una via che non compone nulla: il gioco riceve una carta vera attraverso il proprio canale, la riscatta con il proprio codice, e l'esemplare che ne esce è generato dal gioco, quindi nessuna correlazione va imitata. Due cose restano non verificate e vanno tenute come tali, cioè se quel servizio distribuisca anche i doni oltre allo scambio, e quale catalogo distribuisca; la prima è una misura da fare sul suo codice pubblico e non una lettura.",
     [("[[STUDIO-04-la-via-del-dns-e-il-servizio-rianimato]]", "la via, ciò che è verificato e ciò che non lo è")],
     []),

    ("shacknews-dns", "Come riaprire i doni segreti di quarta e quinta generazione", "https://www.shacknews.com/article/108512/how-to-unlock-gen-4-and-5-pokemon-mystery-events-in-2018", 4, True, ["EVT", "PKD"],
     "Articolo redazionale del 2018 che descrive la procedura per riaprire i doni segreti nei giochi di quarta e quinta generazione cambiando il nome del server dei nomi sulla console, e che dichiara il sistema di scambio globale pienamente funzionante in quarta generazione. La consegna dei doni vi è descritta come casuale e ripetibile, e produce duplicati.",
     "È la fonte più vecchia delle tre su questa via e serve per la procedura, non per lo stato attuale: l'ostacolo tecnico che dichiara riguarda la sola quarta generazione, la cui radio parla soltanto con reti prive di cifratura o con la più vecchia, e quello di provenienza è la data, che una carta ricevuta oggi scrive nell'esemplare. Per la quinta generazione la data è la firma con cui la comunità riconosce questa via.",
     [("[[STUDIO-04-la-via-del-dns-e-il-servizio-rianimato]]", "gli ostacoli pratici e quello di provenienza")],
     [("documenta", "pkmnclassic")]),

    ("sinjoh-ruins", "La procedura delle rovine e il terzetto al livello uno", "https://www.reddit.com/r/PokemonHGSS/comments/1hy3b12/", 5, True, ["PKD", "EVT"],
     "Guida passo per passo letta il 2026-09-09, che chiude un punto che il progetto teneva aperto: il terzetto del tempo e dello spazio al livello uno si ottiene portando un esemplare mitico di quarta generazione in una riedizione di seconda, tenendolo come solo esemplare in squadra, entrando nelle rovine e scegliendo uno dei tre cerchi, ciascuno dei quali dà una delle tre specie al livello uno.",
     "Sposta la voce da sbloccata da un oggetto a sbloccata dal possesso di un esemplare, e con essa la dipendenza: quel mitico viene dal flauto mai distribuito ufficialmente oppure dalla distribuzione di un rivenditore, che il servizio in rete ricostruito rende di nuovo ottenibile. È il punto in cui due vie che il progetto studiava separatamente si toccano.",
     [("[[LETTURA-DEL-CORPUS]]", "la quarta generazione, e una voce che si chiude"),
      ("[[STUDIO-04-la-via-del-dns-e-il-servizio-rianimato]]", "la via da cui il mitico che la procedura richiede si può ottenere")],
     [("usa", "pkmnclassic")]),

    ("bulbapedia-macchine-nascoste", "Bulbapedia, le macchine nascoste per generazione", "https://bulbapedia.bulbagarden.net/wiki/HM", 2, True, ["PKD", "EVT"],
     "Pagina enciclopedica che elenca quali mosse siano macchine nascoste in ciascuna generazione, consegnata il 2026-09-09 dentro una ricerca dell'utente e assorbita nel documento della catena. È la tavola su cui poggia il controllo automatico che misura quante voci dei lotti prodotti il passaggio fra generazioni rifiuterebbe.",
     "Il vincolo il progetto lo aveva già; questa fonte lo rende meccanico, perché una mossa non è una macchina nascosta in assoluto ma nella propria generazione, e il controllo va fatto con la tavola giusta per ciascun lotto. La misura che ne è venuta è che cinque voci su trecentocinquantuno delle prime tre generazioni sono bloccate, tutte di terza, e che le centosessantacinque delle prime due non lo sono affatto.",
     [("[[MOSSE-MN]]", "la misura sui lotti prodotti"),
      ("[[CATENA-DI-TRASFERIMENTO]]", "il vincolo sull'anello che lo applica")],
     [("conferma", "bulbapedia")]),

    ("surfing-pikachu", "La storia dell'esemplare surfista, dal titolare della serie", "https://www.pokemon.com/us/pokemon-news/waxing-nostalgic-about-surfing-pikachu", 2, True, ["EVT", "PKD"],
     "Articolo del sito ufficiale della serie, consegnato il 2026-09-09 dentro la medesima ricerca, che racconta la storia dell'esemplare consegnato come premio di un torneo per console fissa e della mossa che lo caratterizza. Accanto a esso una voce enciclopedica indipendente stabilisce che quella specie non apprende quella mossa per macchina né per insegnamento in alcun titolo successivo.",
     "È la ragione per cui il vincolo delle macchine nascoste non si risolve cancellando la mossa: toglierla per soddisfare il controllo del passaggio la perderebbe per sempre, e con essa la ragione per cui quell'esemplare è un collezionabile e non un esemplare qualunque della sua specie. Da qui la via che resta, cioè ricostruire il dato direttamente nel formato di destinazione invece di attraversare l'anello che lo rifiuta.",
     [("[[CATENA-DI-TRASFERIMENTO]]", "perché la mossa non si cancella, e la via che resta")],
     [("conferma", "bulbapedia-macchine-nascoste")]),

    ("pokepc-dati", "PokePC Classic, i dati del tracciatore di catalogo vivente", "https://github.com/pokepc/classic.pokepc.net", 3, True, ["PKD"],
     "Il tracciatore già noto come SuperEffective.gg pubblica sotto licenza permissiva i dati che lo alimentano, letti il 2026-09-10 dal deposito pubblico e non dall'interfaccia: un'anagrafica di millecinquecentonovantanove voci con il numero di catalogo e i contrassegni che dicono che cosa ciascuna sia, e sette disposizioni in scatole per il deposito, che sono l'elenco delle caselle da riempire perché un catalogo sia completo. Le sette non differiscono per il solo ordinamento come sembrerebbe: due danno una casella propria alla forma gigamax e due si dichiarano minime, quindi i totali sono millequattrocentoventicinque, milletrecentottantasette e milletrecentosettantatre.",
     "È la terza enumerazione indipendente del catalogo vivente, dopo la nostra e quella del foglio comunitario, e serve a rompere la parità fra le prime due. Risponde inoltre, da fonte di terzo livello, alla domanda che la nostra lista dichiara indeterminata, cioè quali forme il deposito conti come casella separata: colloca trecentosessantadue voci oltre la specie base, di cui centocinquantasette cosmetiche, centotre femminili e centotre forme vere, e non colloca affatto megaevoluzioni, forme gigamax e forme di sola battaglia.",
     [("[[CONFRONTO-LIVINGDEX-POKEPC]]", "il confronto specie per specie con la nostra enumerazione")],
     [("conferma", "home-checklist")]),

    ("monarium", "Monarium, generatore di disposizioni del deposito con marchi", "https://github.com/kristopheles/monarium", 3, True, ["PKD"],
     "Tracciatore pubblicato nel 2026 e letto il 2026-09-10 nella presentazione del suo autore, che va installato per conto proprio perché non esiste un'istanza pubblica. Genera la disposizione delle scatole a partire da più di quindici opzioni, fra cui le sole evoluzioni finali, le varianti regionali accanto alla forma di partenza, i cromatici in scatole dedicate e l'esclusione delle forme da evento; sopra la disposizione tiene cinque contrassegni per esemplare, cioè se porti l'allenatore di chi colleziona, se sia stato catturato nel titolo o nella regione di origine, se sia cromatico, se stia nella sfera giusta e se venga dall'applicazione per telefono.",
     "Corrobora per via indipendente che un catalogo vivente non è una lista ma un insieme parametrico, che è la ragione per cui questo progetto ha una decisione aperta sul profilo da perseguire. I suoi cinque contrassegni sono inoltre la stessa famiglia di assi che il progetto ha enumerato per proprio conto, e il quarto di essi coincide con l'asse delle combinazioni fra specie e sfera.",
     [("[[CHECKLIST-COMPLETA]]", "la nostra enumerazione, che quelle opzioni parametrizzano")],
     [("alternativa-a", "pokepc-dati")]),

    ("foglio-arca", "Cartella di calcolo del catalogo per coppia di sessi", "https://www.reddit.com/r/PokemonHome/comments/1djbdm0/", 5, True, ["PKD"],
     "Foglio comunitario del 2024, letto il 2026-09-10, che definisce operativamente il profilo detto dell'arca: un esemplare per ciascuno dei due sessi di ogni specie e di ogni forma, uno solo per le specie senza sesso o con un sesso solo, e la variante cromatica di ciascuno per chi voglia il caso estremo. L'autore dichiara di escludere gli esemplari a distribuzione limitatissima e di comprendere le sessanta e più configurazioni della specie il cui dolcetto non è un campo della forma.",
     "Vale come definizione di uno dei profili fra cui il progetto deve scegliere, scritta da chi lo persegue invece che dedotta da un'interfaccia. Conferma inoltre per via indipendente il numero delle configurazioni di quella specie, che una decisione del progetto aveva adottato contro la struttura del dato.",
     [("[[CHECKLIST-COMPLETA]]", "il profilo dell'arca fra quelli possibili")],
     [("conferma", "pokepc-dati")]),

    ("foglio-collezione-thundrosaur", "Cartella di calcolo della collezione, sei tracciatori in uno", "https://www.reddit.com/r/PokemonHome/comments/xp1ise/", 5, True, ["PKD"],
     "Foglio comunitario del 2022, letto il 2026-09-10, che l'autore dichiara composto prendendo gli elementi migliori da più strumenti precedenti. Tiene insieme sei tracciatori distinti: il catalogo vivente, il catalogo degli esemplari di taglia massima, i marchi di origine, i marchi ordinari, i fiocchi e le sfere di cattura.",
     "È la prima fonte che enumeri gli assi della collezione nella stessa forma in cui il progetto li ha ricostruiti per conto proprio, e li enumera quattro anni prima: la coincidenza fra i suoi sei tracciatori e i nostri sei assi è una conferma indipendente che l'insieme degli assi sia quello e non un altro.",
     [("[[STUDIO-06-le-enumerazioni-trasversali]]", "gli assi della collezione, enumerati per conto nostro")],
     [("conferma", "foglio-scambi-doni")]),

    ("dns-eventi-gen45", "I doni di quarta e quinta generazione dal servizio ricostruito, elenco e testimonianze", "https://www.reddit.com/r/wiimmfi/comments/fugd8l/", 5, True, ["PKD", "EVT"],
     "Post del 2020 letto il 2026-09-10, con l'elenco dei doni che il suo autore dichiara di avere ricevuto cambiando i server dei nomi sulla console e collegandosi al servizio ricostruito, titolo per titolo, e con milletrecentottantaquattro commenti che lo aggiornano. L'elenco comprende per la quarta generazione i mitici, i tre cani cromatici, alcuni oggetti chiave e due doni che non furono mai distribuiti ufficialmente, cioè il flauto azzurro e la capsula; per la quinta comprende ventidue voci fra cui i tre draghi cromatici e i mitici della generazione. Due testimonianze indipendenti del 2026-09-07, cioè tre giorni prima della lettura, dichiarano il canale ancora attivo e nominano le sole voci che non hanno ottenuto.",
     "Risponde in parte al primo dei quattro passi che il capitolo sulla produzione dentro il gioco lascia aperti, cioè misurare che cosa il canale offra oggi: offre doni oltre allo scambio, e un catalogo per titolo esiste in forma di testimonianza. Ne segue che una parte dell'asse degli eventi potrebbe essere ricevuta invece che composta, che è preferibile su ogni dimensione, e che la domanda residua non è più tecnica ma di perimetro. Resta una fonte di quinto livello: dice che qualcuno ha ricevuto quelle voci, non che il servizio le distribuisca a chiunque oggi.",
     [("[[30-produrre-dentro-il-gioco]]", "il primo dei quattro passi, e ciò che la misura gli risponde")],
     []),

    ("bulbapedia-dream-radar", "Pokemon Dream Radar, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Dream_Radar", 2, True, ["PKD", "EVT"],
     "Pagina enciclopedica letta il 2026-09-12 dopo il recupero del corpus. Enumera le ventisei specie che il sondatore dei sogni consegna, in quattro insiemi che si sbloccano in sequenza: quindici come sfere luminose, tre dietro altrettante estensioni sbloccate da una combinazione di tasti, cinque legate ciascuna a una scheda di gioco di quarta generazione inserita nella console, e le tre forze della natura in volo libero e in forma totemica. Dichiara inoltre che ogni esemplare porta la propria abilità nascosta tranne Rotom che non ne ha, che la sfera è sempre la Sfera Sogno, che il luogo d'incontro è il sondatore stesso, e che il livello non è fissato dalla tavola ma dal numero di medaglie del gioco che riceve, da cinque senza medaglie a quaranta con sette o otto.",
     "È la fonte che trasforma le centottantuno voci del sondatore da conteggio a elenco con le proprie condizioni. Corregge inoltre un'aspettativa del progetto: il livello cinque non è una proprietà dell'esemplare ma una conseguenza di quando lo si riceve, quindi va prodotto o ottenuto su un salvataggio senza medaglie. Registra infine, per la prima volta su un meccanismo di quinta generazione, che la scheda inserita funziona indipendentemente dalla propria lingua.",
     [("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-12, quinta generazione")],
     []),

    ("bulbapedia-n-pokemon", "I Pokemon di N, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/N%27s_Pok%C3%A9mon", 2, True, ["PKD"],
     "Pagina enciclopedica letta il 2026-09-12. Elenca quindici esemplari e ne dichiara i tratti: identificativo 00002 con allenatore N, trenta in ogni valore individuale, natura fissata, amicizia al massimo alla cattura, impossibilità di ricevere un soprannome e cromaticità bloccata nel codice. Dichiara inoltre che la sfera non è fissata ma è quella che il giocatore usa per catturarli.",
     "Conferma per via indipendente il quindici che il progetto aveva misurato sulle tavole del verificatore il 2026-09-08, correggendo il trentasei che portava in memoria. Toglie inoltre un tratto che si sarebbe potuto assumere, cioè che la sfera fosse parte dell'identità dell'esemplare.",
     [("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-12, quinta generazione")],
     []),

    ("bulbapedia-totem", "I Pokemon totemici, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/Totem_Pok%C3%A9mon", 2, True, ["PKD"],
     "Pagina enciclopedica letta il 2026-09-12. Dichiara che gli esemplari di taglia totemica si ottengono soltanto nelle riedizioni della settima generazione, in cambio di adesivi con soglie da venti a cento, che sono undici e tutti tranne uno esclusivi di una versione, e che se trasferiti nel deposito vengono riportati alla taglia ordinaria.",
     "È la conferma indipendente della conclusione che il progetto aveva raggiunto il 2026-09-02 sulle proprie tavole, cioè che quelle voci non sono irrecuperabili dopo la scadenza ma irraggiungibili sempre. Una fonte che non conosce il nostro ragionamento e vi arriva per un'altra strada è esattamente ciò che serve a promuovere una conclusione a fatto.",
     [("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-12, settima generazione")],
     []),

    ("bulbapedia-island-scan", "La scansione dell'isola, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/QR_Scanner", 2, True, ["PKD"],
     "Pagina enciclopedica letta il 2026-09-12. Descrive il meccanismo che, accumulati cento punti, rende disponibile per un'ora una specie non nativa della regione, diversa per isola e per giorno della settimana, e ne enumera quarantasette fra le due coppie di titoli della settima generazione. Dichiara che ciascuna conosce una mossa che a quel livello non avrebbe, e che natura, abilità e dati si rigenerano a ogni incontro se si fugge.",
     "Da' al progetto un insieme che non aveva, e che contiene i capostipiti di ogni regione precedente: è quindi una via alla loro cattura dentro la settima generazione invece che un trasferimento. La mossa che l'esemplare porta è la traccia che lo rende distinguibile da una cattura ordinaria.",
     [("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-12, settima generazione")],
     []),

    ("serebii-titan", "I Pokemon titanici", "https://www.serebii.net/scarletviolet/titanpokemon.shtml", 2, True, ["PKD"],
     "Pagina letta il 2026-09-12. Elenca i sei incontri che restano disponibili dopo la trama, cioè Klawf, Bombirdier, Orthworm, la coppia fra Great Tusk e Iron Treads secondo la versione, e Tatsugiri, ciascuno con livello, luogo, natura, tipo cristallino e mosse, e dichiara che hanno altezza e peso al massimo, trenta garantiti in ogni valore individuale e il marchio del titano.",
     "È una delle tre fonti di questo lotto che hanno reso visibile l'asse dei marchi, che il progetto non aveva perché il formato tiene marchi e fiocchi nella stessa regione di byte. Fissa inoltre il denominatore di uno dei due marchi rari, che è sei e non un numero da stimare.",
     [("[[MARCHI]]", "il marchio del titano e i suoi sei incontri")],
     []),

    ("serebii-tera-eventi", "Gli incontri a cristallo nero", "https://serebii.net/scarletviolet/teraraidbattleevents.shtml", 2, True, ["PKD"],
     "Pagina letta il 2026-09-12. Elenca novantuno edizioni di incontro a distribuzione, ciascuna con le proprie date di apertura e chiusura, e dichiara per la maggior parte di esse che l'esemplare sconfitto conferisce il marchio del più forte. Le edizioni durano tipicamente una settimana e non tornano.",
     "È la seconda delle tre fonti che hanno aperto l'asse dei marchi, ed è quella che ne mostra la forma temporale: un marchio legato a una settimana di calendario si comporta come una distribuzione e non come un merito, quindi appartiene allo stesso genere di collezionabile delle voci da evento. Il conto esatto delle edizioni che lo conferiscono resta da fare sulla pagina e non è stimato.",
     [("[[MARCHI]]", "il marchio del più forte, e perché il suo conto va fatto sulla fonte")],
     []),

    ("serebii-champions-titoli", "I titoli di Pokemon Champions", "https://www.serebii.net/pokemonchampions/pokemontitles.shtml", 2, True, ["PKD", "GFS"],
     "Pagina letta il 2026-09-12. Dichiara che quel gioco non disegna i marchi e li espone come titoli scegliibili, elenca gli undici disponibili con il metodo di ciascuno, e avverte che un esemplare arrivato dal deposito ha i propri titoli disponibili al primo trasferimento, ma che se vi ottiene il titolo di rango massimo non può tornare indietro attraverso il deposito.",
     "È la terza fonte che ha aperto l'asse dei marchi, e la sola che mostri gli stessi marchi sotto un altro nome, il che chiarisce che sono una proprietà dell'esemplare e non una decorazione di un gioco. L'avvertenza sul ritorno è un vincolo di catena e va conservata accanto alle altre: un titolo guadagnato là costa la reversibilità del trasferimento.",
     [("[[MARCHI]]", "i marchi visti da un altro gioco, e il trasferimento che non torna")],
     []),

    ("bulbapedia-pal-park", "Il Parco Amici, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/Pal_Park", 2, True, ["PKD"],
     "Pagina enciclopedica letta il 2026-09-14 dopo il recupero del corpus. Descrive l'anello fra terza e quarta generazione: sei esemplari per volta, limite di ventiquattro ore su Diamante, Perla e Platino e rimosso nelle riedizioni di seconda generazione, nessuna migrazione ulteriore finché i sei non sono stati catturati nello spettacolo, rifiuto degli esemplari che conoscano una macchina nascosta. Elenca le modifiche imposte all'esemplare: allenatore, identificativo e sfera restano, l'amicizia si azzera a settanta, il livello d'incontro diventa il livello di arrivo, il luogo viene sostituito con il Parco e reso secondo il gioco di origine, la data diventa quella dello spettacolo, e il contrassegno di incontro fatidico sopravvive mentre il luogo omonimo viene ignorato. Sulla lingua dichiara che il vincolo è fra i due giochi e non sull'esemplare, con l'eccezione dei giochi coreani di quarta che accettano la migrazione da giochi di terza giapponesi e inglesi.",
     "È la seconda fonte indipendente sul fatto che ha cambiato la scala della campagna il 2026-09-03, cioè la rimozione del limite giornaliero nelle riedizioni. Aggiunge il vincolo di serializzazione che il conto delle sessioni non aveva, cioè che lo spettacolo va completato prima della migrazione successiva, e un ordine di grandezza per la sua durata. Apre inoltre una correzione da verificare alla nostra sezione sulla lingua: se il vincolo è fra i giochi, un esemplare di lingua diversa passa scambiandolo prima in una cartuccia di terza della lingua giusta, e la stazione giapponese in emulazione potrebbe non servire.",
     [("[[CATENA-DI-TRASFERIMENTO]]", "l'anello fra terza e quarta, e la sezione sulla lingua che va verificata"),
      ("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14")],
     [("conferma", "bulbapedia")]),

    ("bulbapedia-sinjoh", "Le rovine di Sinjoh, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/Sinjoh_Ruins", 2, True, ["PKD"],
     "Pagina enciclopedica letta il 2026-09-14. Dichiara che l'evento si attiva portando un Arceus come esemplare che segue il giocatore dentro le rovine di Alph, che Cynthia lascia passare soltanto se l'unico esemplare in squadra è quell'Arceus, che si sceglie uno dei tre draghi e non tre, che l'esemplare arriva al livello uno con il proprio globo come oggetto tenuto, e che l'evento si può attivare due volte in tutto, una con un Arceus da distribuzione e una con un Arceus proveniente dalla Sala Origine, dopo di che le rovine diventano irraggiungibili.",
     "Corregge la procedura che il progetto aveva registrato il 2026-09-09, dove la corrispondenza fra cerchi e specie era giusta ma il numero degli esemplari ottenibili era implicitamente tre. Poiché il flauto azzurro non fu mai distribuito e l'Arceus della Sala Origine è già registrato come non producibile in forma conforme, su un salvataggio si ottiene un drago solo.",
     [("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14, e la correzione alla procedura")],
     [("corregge", "bulbapedia")]),

    ("bulbapedia-in-game-trade", "Gli scambi in gioco, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/In-game_trade", 2, True, ["PKD", "EVT"],
     "Pagina enciclopedica letta il 2026-09-14. Dichiara che l'esemplare ricevuto ha allenatore e soprannome fissi, e che dalle generazioni successive possono essere fissi anche identificativo, oggetto tenuto, natura, valori individuali e livello. Per la prima generazione dichiara che identificativi e valori individuali sono casuali e che l'allenatore è una stringa di controllo sensibile alla lingua, che il Trasferimento converte in modo permanente in una stringa letterale in maiuscoletto nella lingua del gioco di provenienza. Rimanda a una pagina separata per i nomi nelle lingue diverse dall'inglese e dal giapponese.",
     "È la fonte che dice che cosa manchi al nostro censimento degli scambi, che porta le voci e non le stringhe: un esemplare di questa classe è definito dal nome dell'allenatore e dal soprannome, che sono specifici della lingua, e le cartucce possedute sono italiane. Semplifica inoltre la prima generazione, dove la casualità di identificativi e valori individuali rende la fedeltà banale come per le distribuzioni della stessa generazione, e ne fa discendere che quegli esemplari possono essere cromatici una volta trasferiti.",
     [("[[CENSIMENTO-SCAMBI]]", "la classe enumerata, e la lacuna sulle stringhe"),
      ("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14")],
     []),

    ("bulbapedia-vie-chiuse", "Le otto pagine delle classi a via chiusa, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/My_Pok%C3%A9mon_Ranch", 2, True, ["PKD", "EVT"],
     "Gruppo di pagine enciclopediche lette insieme il 2026-09-14, cioè il ranch, il deposito per console fissa, il canale televisivo, il disco promozionale, la rete dei ranger, il gioco di lotta per console fissa e le due avventure per console fissa. Ciascuna dichiara la condizione con cui la propria classe consegnava i suoi esemplari: le quattro uova del deposito alle soglie di zero, cento, cinquecento e millequattrocentonovantanove esemplari depositati, il Phione e il Mew del ranch a duecentocinquanta e novecentonovantanove, il Jirachi del canale nelle sole edizioni europea e australiana e con la possibilità dichiarata di essere cromatico, il Jirachi del disco con una copia inglese di Rubino o Zaffiro, le missioni della rete dei ranger incluse nella cartuccia nelle edizioni localizzate e sbloccate da una parola d'ordine resa pubblica, e il Pikachu con Surf del gioco di lotta come premio locale del campionato.",
     "Permette il controllo all'indietro che ADR-049 impone su otto delle undici classi che STUDIO-06 aveva isolato, e l'esito le riclassifica: una sola è chiusa dalla morte di un servizio, cioè il ranch, che non è più acquistabile dalla chiusura del negozio della console il 31 gennaio 2019; le altre sette dipendono da un supporto fisico e non da una rete, quindi la loro via è aperta a chi possieda il supporto e la questione diventa di perimetro e non tecnica.",
     [("[[STUDIO-06-le-enumerazioni-trasversali]]", "le undici classi a via chiusa, e il controllo all'indietro"),
      ("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14")],
     []),

    ("bulbapedia-indice-distribuzioni", "L'indice delle distribuzioni di evento, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/List_of_event_Pok%C3%A9mon_distributions", 2, True, ["EVT", "PKD"],
     "Pagina enciclopedica letta il 2026-09-14, ed era una delle due voci che il cluster delle altre liste dichiarava non recuperabili il 2026-09-09. Non è un elenco di esemplari ma un indice di sottoliste, separate per generazione, per modo di consegna fra locale e senza fili, e per lingua; le lingue comprendono l'italiano per la quarta e la quinta generazione.",
     "Non cambia i byte di alcun esemplare e quindi non tocca la conformità. Cambia che cosa si possa dire sulla legittimità di una collezione costruita su cartucce italiane, perché nessuna delle due fonti dell'asse degli eventi dichiara in quali paesi una distribuzione sia stata tenuta e la sottolista italiana lo direbbe. Le circa quaranta sottoliste non sono nel corpus e sono un lavoro dichiarato.",
     [("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14")],
     []),

    ("bulbapedia-poke-transfer", "Il Trasferimento fra quarta e quinta generazione, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/Pok%C3%A9mon_Transfer", 2, True, ["PKD"],
     "Pagina enciclopedica recuperata e letta il 2026-09-14 con il sottocomando `pagina` di `tools/fetch-reddit.py`. Dichiara che il passaggio avviene fra un gioco di quarta e uno di quinta generazione della stessa lingua e senza limite giornaliero, che sono esclusi le uova, il Pichu dalle orecchie a punta e gli esemplari che conoscano una macchina nascosta misurata sul gioco di origine, e che gli oggetti tenuti tornano nello zaino. Sulle modifiche dichiara che il livello di incontro diventa il livello di arrivo e la data diventa quella del trasferimento, e soprattutto che il passaggio non legge il luogo di incontro ma soltanto il gioco in cui l'esemplare è stato generato: un esemplare nato in quarta generazione ottiene Sinnoh o Johto anche se veniva da Kanto, dalle rovine di Sinjoh o dal contapassi, mentre uno nato in terza conserva Kanto, Hoenn o terra lontana con l'aggiunta della formula sul lungo viaggio nel tempo.",
     "Corregge un controllo che il progetto aveva dichiarato il 2026-09-03 su una testimonianza di Reddit, cioè che ogni esemplare legittimamente arrivato al deposito debba mostrare il Trasferimento come luogo di incontro: applicato, avrebbe dichiarato illegittima la parte più grossa dei nostri lotti, che è di terza generazione. Chiude inoltre metà della correzione sulla lingua aperta lo stesso giorno, perché mostra che anche il secondo anello vincola i giochi e non gli esemplari.",
     [("[[CATENA-DI-TRASFERIMENTO]]", "il secondo anello, e il controllo corretto"),
      ("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14, seconda parte")],
     [("corregge", "dns-eventi-gen45")]),

    ("bulbapedia-scambi-lingue", "Gli scambi in gioco nelle altre lingue, l'enciclopedia", "https://bulbapedia.bulbagarden.net/wiki/List_of_in-game_trades_in_other_languages", 2, True, ["PKD", "EVT"],
     "Pagina enciclopedica recuperata e letta il 2026-09-14. Porta, per ciascuno scambio in gioco, il soprannome dell'esemplare consegnato in giapponese, inglese, francese, tedesco, italiano e spagnolo, e separatamente i nomi dell'allenatore nelle stesse lingue più il coreano.",
     "È il dato che mancava per produrre la classe degli scambi in gioco: quegli esemplari sono definiti dal nome dell'allenatore e dal soprannome, che sono specifici della lingua, e le cartucce possedute sono italiane. La lacuna si chiude come fonte e resta aperta come lavoro, perché il censimento porta le voci e non ancora le stringhe, e l'estrazione è deterministica e appartiene a `tools/censimento-scambi.py`.",
     [("[[CENSIMENTO-SCAMBI]]", "le stringhe per lingua che il censimento non porta ancora"),
      ("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14, seconda parte")],
     []),

    ("avviso-home-mightiest", "L'avviso del deposito sugli incontri a cristallo nero", "https://home.pokemon.com/", 1, True, ["PKD"],
     "Avviso mostrato dal deposito nella sezione dei programmi collegati, consegnato dall'utente come schermata il 2026-09-14 e conservato in `_notes/media/`. Annuncia un incontro a cristallo nero con Skeledirge di tipo cristallino Fuoco che porta il marchio del più forte, aperto dall'11 settembre 2026 alle 00:00 al 17 settembre 2026 alle 23:59 del tempo universale. Dichiara che quell'esemplare si cattura una sola volta per salvataggio e che chi lo avesse già preso in una edizione precedente non lo riprende, e che potrebbe comparire in eventi futuri o diventare ottenibile per altre vie.",
     "È una fonte di prima parte, quindi di livello superiore all'archivio su cui l'asse dei marchi era stato misurato il 2026-09-12, e cambia il denominatore di quell'asse: il collezionabile è la specie con il marchio e non l'edizione, perché le edizioni si ripetono e la cattura è una sola per salvataggio. Ne segue che contare le edizioni darebbe un numero più grande del vero. Dichiara inoltre, per bocca dell'editore, che una edizione chiusa non chiude necessariamente la via, il che tocca il criterio di produzione di ADR-050.",
     [("[[MARCHI]]", "il marchio del più forte, e il denominatore da contare per specie"),
      ("[[LETTURA-DEL-CORPUS]]", "il lotto del 2026-09-14, seconda parte")],
     [("corregge", "serebii-tera-eventi")]),

    ("bulbapedia-parco-lotta", "Bulbapedia, le nove pagine del Parco Lotta di terza generazione", "https://bulbapedia.bulbagarden.net/wiki/Battle_Frontier_(Generation_III)", 2, True, ["SME"],
     "Le nove pagine che descrivono il Parco Lotta di Smeraldo, cioè quella generale e le otto dei singoli edifici più l'elenco degli allenatori, scaricate per intero il 2026-09-21 con `tools/fetch-bulbapedia.py` per la via dell'API MediaWiki, che è il canale programmatico che il servizio espone senza credenziali. Sono 7120 righe di wikitesto, conservate con la revisione e il momento di lettura nella propria intestazione. Portano i vincoli di iscrizione validi in tutti e sette gli edifici, le soglie di serie a cui compare ciascun Asso per il simbolo d'argento e per quello d'oro, la tabella completa con cui al Palazzo Lotta ogni natura sceglie fra mosse d'attacco, di difesa e di supporto sopra e sotto la metà dei punti salute, e la progressione dei valori individuali degli esemplari in prestito all'Azienda Lotta.",
     "È la fonte che scompone un obiettivo dichiarato come unico, i sette simboli d'oro, in sette problemi diversi. Il fatto che decide la progettazione di una squadra è la tabella delle nature del Palazzo Lotta, perché lì l'allenatore non sceglie le mosse: le sceglie la natura, con proporzioni che cambiano sotto la metà dei punti salute, e una squadra pensata per la Torre può quindi rifiutare di attaccare. Il secondo fatto è il calendario degli Assi, che mostra quanto diversamente costino i sette simboli, da sei serie all'Azienda Lotta e al Palazzo fino a dieci alla Torre, alla Cupola Lotta, alla Piramide e alla Serpe Lotta. Conferma inoltre per via indipendente l'elenco chiuso delle dieci specie escluse, già verificato sul sorgente del gioco, il che consente di darlo per fermo invece che per probabile.",
     [("[[14-caso-smeraldo]]", "i sette edifici, e perché l'unità di lavoro è la coppia edificio-squadra")],
     [("conferma", "pokeemerald")]),

    ("domeassistant", "taxicat1/DomeAssistantWeb, la tabella degli avversari del Parco Lotta", "https://github.com/taxicat1/DomeAssistantWeb/", 3, True, ["SME"],
     "Strumento in licenza MIT che predice le squadre avversarie alla Cupola Lotta, di cui il 2026-09-21 è stata scaricata la sola parte dei dati, cioè gli otto file sotto `data/`. Non è una descrizione degli avversari ma la loro tabella: 888 insiemi distinti di esemplare, ciascuno con natura, strumento tenuto, quattro mosse e distribuzione dei punti base, su 376 specie, distribuiti in 130 formazioni fra 302 allenatori.",
     "Sta un gradino sopra la pagina enciclopedica degli allenatori per la ragione che vale sempre nella gerarchia delle fonti di questo progetto, cioè che cosa una sorgente possa sapere per costruzione: qui i dati sono nella forma in cui il gioco li tiene, quindi una squadra si progetta contro un avversario reale invece che contro un'idea di avversario. È il materiale su cui misurare quali specie, quali strumenti e quali mosse di stato ricorrano davvero ai livelli alti, che è una domanda a cui nessuna guida risponde con un numero.",
     [("[[14-caso-smeraldo]]", "la tabella degli 888 insiemi avversari, contro cui la squadra si progetta")],
     []),

    ("smogon-maxstats-frontiera", "Smogon, il foglio completo del Parco Lotta di Smeraldo", "https://www.dropbox.com/s/qaujn3plwdgfadc/EmeraldBattleFrontierComplete.xlsx", 3, True, ["SME"],
     "Foglio di calcolo pubblicato nel thread Smogon del database dei massimi e scaricato il 2026-09-21. Porta le stesse 888 voci del database dello strumento `DomeAssistantWeb`, e in più tre colonne che quello non ha: le abilità possibili di ciascun insieme, le statistiche già calcolate a livello 100 e a livello 50, e i punti individuali fissi dei soli Assi del Parco. Un secondo foglio porta le formazioni degli allenatori.",
     "Serve come verifica incrociata prima ancora che come dato: due tabelle indipendenti sugli stessi 888 insiemi si possono confrontare l'una contro l'altra, e una squadra non si progetta su una sola sorgente quando ne esistono due. Le statistiche a livello 50 sono inoltre il numero contro cui la squadra va dimensionata, perché quello è il livello a cui si gioca. La sua acquisizione ha prodotto una correzione di metodo: l'indirizzo che il progetto aveva registrato non era incompleto ma inesistente, e la diagnosi giusta è arrivata tornando al documento che lo pubblica invece di deducendo che cosa mancasse al collegamento.",
     [("[[14-caso-smeraldo]]", "la seconda tabella, e perché due sorgenti indipendenti valgono più di una")],
     [("conferma", "domeassistant")]),

    ("smogon-frontier-thread", "Smogon, le sei discussioni del Parco Lotta di terza generazione", "https://www.smogon.com/forums/threads/gen-iii-battle-frontier-discussion-and-records.3648697/", 3, True, ["SME"],
     "Le sei discussioni che il forum dedica al Parco Lotta di Smeraldo, lette per intero il 2026-09-21 con `tools/fetch-smogon.py` senza alcuna credenziale: 2427 messaggi, di cui 2187 nella sola discussione principale, che ha 88 pagine. Duecentosessantotto messaggi portano una squadra dichiarata nella forma canonica del forum, e centoundici di questi portano anche la serie di vittorie con cui è stata provata.",
     "Sono autorevoli su ciò che il catalogo degli avversari non può dire, cioè che cosa ha funzionato: la tabella degli insiemi descrive l'avversario, queste discussioni descrivono le squadre che lo hanno battuto e per quante lotte di fila. La loro lettura ha inoltre corretto una etichetta del registro che le dichiarava tutte protette da autenticazione, supposizione mai verificata che le ha tenute fuori dal progetto per settimane. La lunghezza di una serie resta una dichiarazione di chi la scrive e non una misura, e la discussione stessa lo avverte nel proprio messaggio di apertura.",
     [("[[14-caso-smeraldo]]", "le squadre corroborate dalla pratica, e l'etichetta di indisponibilità che era falsa")],
     [("conferma", "pastebin-simboli-oro")]),

    ("pastebin-simboli-oro", "La guida al completamento dei sette simboli d'oro, con le sette schede per edificio", "https://pastebin.com/c796fkZT", 3, True, ["SME"],
     "Guida in forma di domande e risposte scritta da chi ha affrontato il completamento di tutti e sette i simboli d'oro, letta il 2026-09-21 insieme alle sette schede per edificio che essa cita e che il registro non conosceva, perché i loro indirizzi compaiono soltanto dentro la guida. Porta la squadra Latios, Swampert e Metagross con gli insiemi di mosse che cambiano da edificio a edificio, l'ordine di conduzione per ciascuno dei dieci giri della Piramide Lotta, e la descrizione della progressione della difficoltà in otto categorie di allenatore.",
     "È la fonte da cui vengono i tre difetti del gioco che riscrivono l'ordine di attacco, ciascuno poi verificato sul sorgente prima di essere accolto: i punti individuali fermi a tre per ogni avversario della Cupola Lotta, i punti individuali dell'Azienda Lotta legati alla serie della Torre invece che alla propria, e la convenienza di portare al Palazzo Lotta sole mosse d'attacco. Vale inoltre da controllo sul metodo, perché la sua descrizione della difficoltà in otto gradini con punti individuali 3, 6, 9, 12, 15, 18, 21 e 31 coincide con la struttura ricavata in modo indipendente dalle tabelle del sorgente, prima che la guida fosse letta.",
     [("[[14-caso-smeraldo]]", "i tre difetti del gioco, e la convergenza fra guida e sorgente")],
     [("conferma", "pokeemerald")]),

    ("pokemoncentral-parco-lotta", "Pokemon Central Wiki, il Parco Lotta e i suoi sette edifici in italiano", "https://wiki.pokemoncentral.it/Parco_Lotta_(terza_generazione)", 2, True, ["SME"],
     "Le otto pagine in italiano del Parco Lotta di Smeraldo, lette il 2026-09-21. Portano i nomi con cui il gioco italiano chiama i sette edifici, cioè Torre Lotta, Palazzo Lotta, Azienda Lotta, Piramide Lotta, Cupola Lotta, Dojo Lotta e Serpe Lotta, con i rispettivi Assi del Parco e Simboli, più due vincoli generali che le pagine in inglese non danno, cioè che la Cuorugiada è priva di efficacia in tutto il Parco e che lo stile di lotta è forzato su Fisso.",
     "È entrata nel registro per rimediare a un errore e non per previsione: le fonti di questo fronte sono tutte in inglese e i nomi degli edifici erano stati tradotti invece che verificati, con quattro su sette usciti in una forma che nel gioco italiano non esiste. La cartuccia di questo progetto è italiana e il giocatore legge quei nomi sullo schermo, quindi una fonte in italiano sui nomi non è un di più ma un requisito; ed è la stessa che il progetto usava già per i nomi degli strumenti nella correzione dell'inventario.",
     [("[[14-caso-smeraldo]]", "i nomi italiani dei sette edifici, e l'errore di traduzione che li aveva sostituiti")],
     [("corregge", "bulbapedia-parco-lotta")]),

    ("pokemaps-prima-di-bank", "PokeMaps, la lista di controllo prima della chiusura di Bank", "https://pokemaps.net/guides/before-pokemon-bank-shuts-down", 4, "2026-12-01", ["PKD"],
     "Guida pubblicata il 2026-09-01 che elenca, gioco per gioco, ciò che un collezionista dovrebbe portare in HOME prima della chiusura: i cromatici senza blocco dei giochi del 3DS e della Console Virtuale, gli eventi delle periferiche (My Pokémon Ranch, disco bonus di Colosseum, Pokémon Ranger), le forme distribuite una volta sola come il Vivillon a motivo Poké Ball, i fiocchi che solo i giochi vecchi conferiscono e il marchio Game Boy. Letta il 2026-12-01 con una richiesta locale, è la fonte più ricca del controllo finale, con diciannove voci estratte.",
     "Il controllo finale l'ha trasformata in predicati eseguiti sulla collezione: sedici voci sono coperte da una misura del progetto, due sono procedure e una è falsa, cioè il Pikachu con il berretto di Partner cromatico in Ultrasole e Ultraluna, che la libreria PKHeX smentisce perché l'unico Pikachu fisso di quei giochi è quello di Ohana, senza berretto. Una guida di quarto livello conferma così di essere un indice di dove guardare e non un elenco da credere.",
     [("[[CONTROLLO-PRIMA-DI-BANK]]", "la sezione «Le liste della comunità, voce per voce»"),
      ("[[29-assi-della-collezione]]", "il controllo finale come seconda applicazione del metodo del predicato")],
     [("conferma", "bank-exclusives"), ("documenta", "bank-fine-servizio")]),

    ("lugia-note-spinoff", "Ichino Lugia, la lista dei titoli collaterali prima della chiusura di Bank", "https://note.com/lugia_jp/n/na0372f8af239", 4, "2026-12-01", ["PKD", "EVT"],
     "Articolo giapponese su note.com del 2026-09-05, aggiornato il 2026-09-08, letto il 2026-12-01 nella traduzione inglese della piattaforma. Elenca gli esemplari che vengono soltanto dai titoli collaterali e dalle versioni dimostrative, con allenatore e identificativo: Celebi di Agate, Pikachu di Colosseum e Ho-Oh del Monte Lotta dal disco bonus, i venti esemplari di Hayley di My Pokémon Ranch, il Pikachu di Poketopia di Battle Revolution, lo Steelix della demo di Rubino Omega e Zaffiro Alpha e il Greninja di Ash della demo di Sole e Luna, con i fiocchi Nazionale e del Ricordo che portano.",
     "Delle tredici voci estratte dodici sono coperte da una misura del progetto e una è una procedura: è la lista che controlla l'asse degli eventi sulle periferiche e sulle demo, che nessun catalogo di distribuzioni elenca, e la collezione in HOME ha già ciascuno degli esemplari che nomina.",
     [("[[CONTROLLO-PRIMA-DI-BANK]]", "la sezione «Le liste della comunità, voce per voce»"),
      ("[[29-assi-della-collezione]]", "il controllo finale come seconda applicazione del metodo del predicato")],
     [("conferma", "bank-exclusives")]),

    ("reddit-lista-prima-di-bank", "Reddit, la lista per generazione di ciò che va raccolto prima della chiusura di Bank", "https://www.reddit.com/r/pokemon/comments/1wztgst/", 5, "2026-12-01", ["PKD", "EVT"],
     "Discussione di r/pokemon con una lista personale divisa per generazione, dalla seconda alla settima: Celebi cromatico di Cristallo, i ventotto Unown cromatici, le sei forme di Rotom, i Victini giapponesi con le mosse d'evento, le venti forme di Vivillon, i fiocchi della stella scintillante. Letta il 2026-12-01 dall'archivio Arctic Shift, post e albero dei commenti, e non dalla fonte viva.",
     "Sei voci estratte: cinque coperte da una misura e una fuori dagli assi adottati, cioè i cromatici di ogni specie presi nel gioco della propria regione, obiettivo che il progetto non ha mai fatto suo. È il caso in cui una lista di quinto livello non aggiunge una mancanza ma rende visibile il confine dichiarato della collezione.",
     [("[[CONTROLLO-PRIMA-DI-BANK]]", "la sezione «Le liste della comunità, voce per voce»"),
      ("[[29-assi-della-collezione]]", "gli obiettivi da collezionista che il progetto non ha adottato")],
     [("conferma", "bank-exclusives")]),

    ("methodical-cromatici", "Methodical, i cromatici che la chiusura di Bank rende impossibili", "https://www.youtube.com/watch?v=q1txaHAI8ng", 4, "2026-11-30", ["PKD"],
     "Video del 2026-11-15 indicato dal proprietario senza collegamento e riconosciuto per titolo e data, quindi l'identificazione è la migliore corrispondenza e non una certezza. I sottotitoli automatici inglesi sono stati letti per intero il 2026-11-30 con `yt-dlp`. Elenca i cromatici che dopo la chiusura non si potranno più ottenere: Celebi della Console Virtuale, Tipo Zero e Silvally, Poipole e Naganadel, Mew, Darkrai, Rattata di Alola.",
     "Ha spinto il progetto a misurare i cromatici su tutto lo spazio degli incontri invece che sulla sola lista del video: la misura con la libreria PKHeX trova ventotto cromatici ottenibili soltanto dai giochi del 3DS, tutti già nella collezione, e fa emergere Rattata e Raticate di Alola cromatici con origine in Ultrasole e Ultraluna, che il proprietario ha deciso di portare nel giro 19 (ADR-155).",
     [("[[CONTROLLO-PRIMA-DI-BANK]]", "la sezione «I cromatici che si perdono con Bank»"),
      ("[[29-assi-della-collezione]]", "la misura dei cromatici su tutto lo spazio")],
     [("conferma", "bank-exclusives")]),
]
# ---------------------------------------------------------------------------------------
# I riferimenti teorici canonici dei concetti impiegati nell'analisi quantitativa.
# Schema: (slug, autori, titolo, sede, anno, per che cosa è citato).
#
# Sono citati per attribuzione del concetto e non come fonti consultate in sessione: la
# distinzione è dichiarata nella sezione che li introduce in bibliografia, e la ragione
# per cui non stanno nella tabella FONTI è che quella tabella dichiara per ogni voce se
# sia stata letta, e mescolarvi la letteratura canonica gonfierebbe quel conteggio.
#
# I numeri di pagina non sono riportati: autore, titolo, sede ed edizione si conoscono con
# certezza, un numero di pagina non verificato in sessione sarebbe un dettaglio inventato.
# ---------------------------------------------------------------------------------------
RIFERIMENTI_TEORICI = [
    ("shannon48", "C. E. Shannon", "A Mathematical Theory of Communication",
     "Bell System Technical Journal, vol. 27, pp. 379-423 e 623-656", "1948",
     "Definizione di entropia di una sorgente discreta, di informazione mutua e di capacità di canale. È il riferimento per ogni misura in bit impiegata in questo lavoro."),

    ("shannon49", "C. E. Shannon", "Communication Theory of Secrecy Systems",
     "Bell System Technical Journal, vol. 28, n. 4, pp. 656-715", "1949",
     "Nozione di sicurezza perfetta e dimostrazione che essa richiede una chiave di entropia almeno pari a quella del messaggio. È il criterio contro cui si misura la cifratura della generazione 3."),

    ("vernam26", "G. S. Vernam", "Cipher Printing Telegraph Systems for Secret Wire and Radio Telegraphic Communications",
     "Journal of the American Institute of Electrical Engineers, vol. 45, pp. 109-115", "1926",
     "Il cifrario a somma modulo due fra messaggio e chiave, di cui la cifratura della generazione 3 è un'istanza con chiave riusata."),

    ("cover-thomas", "T. M. Cover, J. A. Thomas", "Elements of Information Theory, 2ª edizione",
     "Wiley", "2006",
     "Trattazione sistematica di entropia, entropia condizionata e informazione mutua, e della disuguaglianza di elaborazione dei dati, impiegata per stabilire che la permutazione non aggiunge incertezza dato il valore di personalità."),

    ("katz-lindell", "J. Katz, Y. Lindell", "Introduction to Modern Cryptography, 3ª edizione",
     "CRC Press", "2020",
     "Enunciato e dimostrazione moderna del teorema sulla sicurezza perfetta, e trattazione dell'attacco per sovrapposizione su una chiave riusata."),

    ("peterson-brown", "W. W. Peterson, D. T. Brown", "Cyclic Codes for Error Detection",
     "Proceedings of the IRE, vol. 49, n. 1, pp. 228-235", "1961",
     "Introduzione dei codici ciclici per la rilevazione d'errore e delle loro garanzie sugli errori a raffica, che è il termine di confronto per il checksum additivo dei giochi."),

    ("lin-costello", "S. Lin, D. J. Costello", "Error Control Coding, 2ª edizione",
     "Pearson Prentice Hall", "2004",
     "Capacità di rilevazione di un codice in funzione della propria distanza minima, e limite della probabilità di errore non rilevato per un codice a sindrome corta."),

    ("rfc1071", "R. Braden, D. Borman, C. Partridge", "Computing the Internet Checksum, RFC 1071",
     "Internet Engineering Task Force", "1988",
     "La somma a complemento a uno con ripiegamento del riporto, cioè la tecnica che la generazione 3 impiega per ridurre a sedici bit una somma calcolata a trentadue."),

    ("rfc1662", "W. Simpson (a cura di)", "PPP in HDLC-like Framing, RFC 1662",
     "Internet Engineering Task Force", "1994",
     "La trasparenza a byte, cioè il byte stuffing con sequenza di fuga, di cui la lista di correzione del cavo Link è l'alternativa a lunghezza fissa."),

    ("rfc3927", "S. Cheshire, B. Aboba, E. Guttman", "Dynamic Configuration of IPv4 Link-Local Addresses, RFC 3927",
     "Internet Engineering Task Force", "2005",
     "Definizione del blocco di indirizzi link-local 169.254.0.0/16 e della sua autoconfigurazione, impiegato dal protocollo di rete locale della console."),

    ("tanenbaum", "A. S. Tanenbaum, D. J. Wetherall", "Computer Networks, 5ª edizione",
     "Prentice Hall", "2011",
     "Delimitazione di trama e trasparenza dei dati, rilevazione d'errore a livello di collegamento, e assegnazione dei canali nelle reti locali senza filo."),

    ("proakis", "J. G. Proakis, M. Salehi", "Digital Communications, 5ª edizione",
     "McGraw-Hill", "2008",
     "Modello del canale, occupazione di banda e relazione fra velocità di simbolo e larghezza spettrale, impiegati nel calcolo della non sovrapposizione dei canali."),

    ("gray-neuhoff", "R. M. Gray, D. L. Neuhoff", "Quantization",
     "IEEE Transactions on Information Theory, vol. 44, n. 6, pp. 2325-2383", "1998",
     "Teoria della quantizzazione scalare, quantizzatori non uniformi e saturazione, che è la forma esatta della conversione dell'allenamento fra le generazioni."),

    ("feller", "W. Feller", "An Introduction to Probability Theory and Its Applications, vol. 1, 3ª edizione",
     "Wiley", "1968",
     "Distribuzione geometrica con il proprio valore atteso e la propria varianza, e approssimazione di Poisson della binomiale, impiegate per il campionamento con rifiuto e per il conteggio delle occorrenze del byte riservato."),

    ("vonneumann51", "J. von Neumann", "Various Techniques Used in Connection with Random Digits",
     "National Bureau of Standards, Applied Mathematics Series, vol. 12", "1951",
     "Formulazione originale del metodo di campionamento con rifiuto, che è l'algoritmo con cui l'implementazione di riferimento genera il valore di personalità."),

    ("devroye", "L. Devroye", "Non-Uniform Random Variate Generation",
     "Springer-Verlag", "1986",
     "Trattazione sistematica del campionamento con rifiuto, compreso il costo atteso in funzione della probabilità di accettazione."),

    ("knuth2", "D. E. Knuth", "The Art of Computer Programming, vol. 2: Seminumerical Algorithms, 3ª edizione",
     "Addison-Wesley", "1997",
     "Aritmetica modulare e teorema cinese del resto, impiegato per stabilire l'indipendenza fra vincoli che agiscono su moduli coprimi."),

    ("knuth3", "D. E. Knuth", "The Art of Computer Programming, vol. 3: Sorting and Searching, 2ª edizione",
     "Addison-Wesley", "1998",
     "Rappresentazione delle permutazioni mediante tavole di inversione e sistema numerico fattoriale, che è la struttura della tabella di permutazione delle sottostrutture."),

    ("ieee80211", "IEEE", "IEEE Standard 802.11: Wireless LAN Medium Access Control and Physical Layer Specifications",
     "Institute of Electrical and Electronics Engineers", "2020",
     "Struttura dei frame di gestione e di azione, piano dei canali nella banda a 2,4 GHz e occupazione di banda delle portanti, su cui il protocollo di rete locale della console è costruito."),
]



def nota(slug, nome, url, livello, letto, track, abstract, perche, serve_a, relazioni):
    righe = []
    righe.append("---")
    righe.append("tipo: fonte")
    righe.append("livello: %d" % livello)
    righe.append("letto: %s" % ("si" if letto else "no"))
    righe.append("track: [%s]" % ", ".join(track))
    righe.append("url: %s" % url)
    righe.append("tags: [fonte, livello-%d]" % livello)
    if relazioni:
        for tipo, altro in relazioni:
            righe.append("%s: \"[[%s]]\"" % (tipo, altro))
    righe.append("---")
    righe.append("")
    righe.append("# %s" % nome)
    righe.append("")
    righe.append("%s" % url)
    righe.append("")
    righe.append("## Abstract")
    righe.append("")
    righe.append(abstract)
    righe.append("")
    righe.append("## Perché è in archivio")
    righe.append("")
    righe.append(perche)
    righe.append("")
    righe.append("## A quale punto del progetto serve")
    righe.append("")
    for dove, cosa in serve_a:
        righe.append("- %s, %s" % (dove, cosa))
    righe.append("")
    if relazioni:
        righe.append("## Relazioni con altre fonti")
        righe.append("")
        for tipo, altro in relazioni:
            righe.append("- %s [[%s]]" % (RELAZIONI[tipo], altro))
        righe.append("")
    righe.append("## Contesto")
    righe.append("")
    righe.append("Livello %d di affidabilità secondo la gerarchia di [[SOURCES]]. Track serviti: %s. La mappa di tutte le fonti e delle loro relazioni è [[index-fonti]]."
                 % (livello, ", ".join(track)))
    righe.append("")
    return "\n".join(righe)


def hub():
    righe = []
    righe.append("---")
    righe.append("tipo: mappa")
    righe.append("tags: [fonti, mappa, indice]")
    righe.append("up: \"[[index]]\"")
    righe.append("---")
    righe.append("")
    righe.append("# Mappa delle fonti")
    righe.append("")
    righe.append("Questa cartella contiene una nota per ciascuna fonte che porta peso tecnico, con il suo abstract, il motivo per cui è in archivio, il punto esatto del progetto che serve e le relazioni verso le altre fonti. Il registro completo, comprese le voci minori e quelle non lette, resta [[SOURCES]]: questa mappa non lo sostituisce, lo rende navigabile.")
    righe.append("")
    righe.append("Il corpus della collezione, cioè le fonti nate dal post di Reddit che censisce i fogli e i tracciatori della comunità, ha una mappa propria generata da `tools/censimento-fonti-reddit.py`: [[collezione-indice]]. Questo collegamento tiene le due mappe in un grafo solo (2026-11-23).")
    righe.append("")
    righe.append("Le note sono generate da `tools/build-source-map.py` a partire da una tabella unica, per la stessa ragione per cui le tabelle caratteri sono generate: i dati stanno in un posto solo e la forma resta uniforme. Modificare una nota a mano significa perderla alla rigenerazione successiva; si modifica la tabella.")
    righe.append("")
    righe.append("Aprendo la radice del repository come vault Obsidian, le relazioni dichiarate nel frontmatter e i collegamenti nel corpo diventano il grafo. Il diagramma qui sotto ne mostra la struttura portante per chi legge il file senza Obsidian.")
    righe.append("")
    righe.append("```mermaid")
    righe.append("graph LR")
    for slug, nome, _u, livello, _l, _t, _a, _p, _s, rel in FONTI:
        for tipo, altro in rel:
            righe.append("  %s -- %s --> %s" % (slug, tipo, altro))
    righe.append("```")
    righe.append("")
    righe.append("## Le fonti, per livello")
    righe.append("")
    for lv in (1, 2, 3, 4, 5):
        gruppo = [f for f in FONTI if f[3] == lv]
        if not gruppo:
            continue
        righe.append("### Livello %d" % lv)
        righe.append("")
        righe.append("| Fonte | Track | Serve a |")
        righe.append("|---|---|---|")
        for slug, nome, _u, _lv, _l, track, _a, _p, serve_a, _r in gruppo:
            dove = ", ".join(d for d, _c in serve_a)
            righe.append("| [[%s]] | %s | %s |" % (slug, ", ".join(track), dove))
        righe.append("")
    return "\n".join(righe)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true", help="verifica senza scrivere")
    ap.add_argument("--forza", action="store_true",
                    help="scrive anche se sparirebbero titoli di sezione; la versione precedente resta archiviata")
    args = ap.parse_args()

    slugs = [f[0] for f in FONTI]
    problemi = []
    if len(slugs) != len(set(slugs)):
        problemi.append("slug duplicati")
    for slug, _n, _u, _lv, _l, _t, _a, _p, _s, rel in FONTI:
        for tipo, altro in rel:
            if tipo not in RELAZIONI:
                problemi.append("%s: relazione sconosciuta %r" % (slug, tipo))
            if altro not in slugs:
                problemi.append("%s: relazione verso uno slug inesistente %r" % (slug, altro))
    if problemi:
        for p in problemi:
            print("PROBLEMA: " + p, file=sys.stderr)
        return 1

    if args.check:
        print("%d fonti, %d relazioni, nessun problema" %
              (len(FONTI), sum(len(f[9]) for f in FONTI)))
        return 0

    os.makedirs(OUT, exist_ok=True)
    fermi = 0
    for f in FONTI:
        path = os.path.join(OUT, "%s.md" % f[0])
        fermi += rigenera_sicuro.scrivi(path, nota(*f), schema=r"^#{1,6} ", forza=args.forza)
    fermi += rigenera_sicuro.scrivi(os.path.join(OUT, "index-fonti.md"), hub(), schema=r"^#{1,6} ",
                                    forza=args.forza)
    if fermi:
        print("%d file non scritti per non perdere testo: vedi sopra" % fermi)
        return 1
    print("scritte %d note più la mappa in %s" % (len(FONTI), OUT))
    return 0


if __name__ == "__main__":
    sys.exit(main())
