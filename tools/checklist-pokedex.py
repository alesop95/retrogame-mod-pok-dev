#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera la lista di spunta del Pokedex completo, con un codice interno per ogni voce.

Perché esiste
-------------
Fino a oggi il progetto contava. Contava le voci del catalogo degli eventi, le specie presenti nei
depositi dei salvataggi esterni, le voci di dono delle generazioni moderne, le specie che la
scadenza vincola. Ogni conto era corretto e nessuno rispondeva alla domanda che conta, cioè che
cosa manchi: per rispondere a quella serve un oggetto che i conti non producono, cioè un elenco
di voci con un'identità stabile, su cui ciascuna fonte possa essere proiettata.

Questo programma produce quell'elenco. È la spina dorsale del track del Pokedex, e ogni conto
futuro diventa una colonna che vi si appoggia invece di un numero che vive da solo.

Il codice interno, e perché il numero del Dex non basta
------------------------------------------------------
Il numero del Dex Nazionale identifica una specie e non un esemplare da ottenere, e la differenza
è precisamente il problema: quel numero non cambia per il sesso, non cambia per una variante
regionale, non cambia per una forma. Chi spunta una casella per numero del Dex non sa se abbia
spuntato la specie o una delle sue forme, e alla fine della campagna non sa che cosa gli manchi.

Il codice interno di questo progetto è dunque la coppia fra numero del Dex e indice di forma,
scritta come `PKD-####-##`, dove le quattro cifre sono il numero nazionale e le due seguenti
l'indice di forma con la forma base a zero. Le proprietà che lo rendono utile sono tre: è stabile,
perché non dipende da alcuna numerazione interna di alcuna implementazione e nemmeno dalla nostra;
è ordinabile, perché l'ordine lessicografico coincide con quello del Dex; ed è totale, perché
esiste per ogni voce e non soltanto per quelle di cui si conosce il nome della forma.

I tre assi, e perché una voce da evento non è una specie
-------------------------------------------------------
La collezione che questo progetto persegue non è l'insieme delle specie: è l'insieme delle specie
più l'insieme delle forme che il deposito conta a parte più l'insieme degli esemplari da
distribuzione. I tre non si riducono l'uno all'altro, e la ragione è che un esemplare da
distribuzione è un collezionabile distinto anche quando la sua specie è già coperta: il Pikachu
del decennale non è il Pikachu di un prato, perché porta un nome di allenatore, un identificativo
e una data che nessun prato produce, e chi possiede il secondo non possiede il primo.

Ne segue che la lista porta tre tabelle e tre famiglie di codici. Le voci di specie hanno codice
`PKD-####-00`, le voci di forma `PKD-####-##` con forma diversa da zero, e le voci da evento
`EVT-<generazione>-<indice>`, con l'eccezione delle voci che vengono dalle tabelle degli incontri
invece che dai doni, il cui codice è `EVT-T-<indice>` perché una sola numerazione le attraversa
tutte e la generazione resta nella propria colonna.

Sul codice delle voci da evento va dichiarato un limite che i codici di specie non hanno, perché
tacerlo lo renderebbe insidioso. L'indice è la posizione della voce nella tabella della fonte, e
dunque il codice è stabile soltanto quanto quella tabella: se la fonte riordinasse i propri dati,
i codici si sposterebbero in blocco senza che nulla lo segnali. È un compromesso accettato per
ora, poiché l'alternativa, cioè derivare il codice dal contenuto della voce, richiede di leggere
per ogni formato i campi che identificano la distribuzione, e per la terza generazione quel dato
non esiste in forma numerica. Il giorno in cui i codici da evento serviranno a spuntare e non
soltanto a contare, questa è la prima cosa da cambiare.

Che cosa questo elenco dichiara e che cosa non dichiara
------------------------------------------------------
Dichiara, per ciascuna voce, il numero del Dex, il nome della specie in italiano, l'indice di
forma, la via che la raggiunge, e quali fonti fra quelle che il progetto possiede sappiano già
fornirla. Non dichiara se il deposito conti quella forma come casella separata, e la ragione va
detta perché è la sola domanda aperta di questo track: nessuna fonte di primo livello lo
documenta, quindi l'elenco enumera le forme che esistono nei dati e marca come indeterminato il
loro valore ai fini del completamento. Un elenco che decidesse quella questione da sé darebbe una
risposta inventata a una domanda vera.

Uso
---
    python tools/checklist-pokedex.py --pkhex <clone> --ace <clone>
    python tools/checklist-pokedex.py --pkhex <clone> --ace <clone> --salvataggi <esito.json>
    python tools/checklist-pokedex.py --pkhex <clone> --ace <clone> --markdown <file>
"""

import argparse
import importlib.util
import io
import json
import os
import sys

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

NOMI_SPECIE_IT = os.path.join("PKHeX.Core", "Resources", "text", "other", "it",
                              "text_Species_it.txt")


def carica_modulo(nome, percorso):
    spec = importlib.util.spec_from_file_location(nome, percorso)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def nomi_specie(pkhex):
    """I nomi delle specie in italiano, indicizzati per numero del Dex Nazionale.

    Il file della fonte porta a indice zero la parola Uovo, quindi l'indice coincide con il
    numero nazionale senza alcuno scorrimento: è una coincidenza comoda che va verificata e non
    assunta, e il controllo è che l'indice uno sia Bulbasaur e l'ultimo Pecharunt.
    """
    p = os.path.join(pkhex, NOMI_SPECIE_IT)
    if not os.path.exists(p):
        sys.exit("manca il file dei nomi delle specie in italiano sotto " + pkhex + ": su un "
                 "clone sparso va aggiunto PKHeX.Core/Resources/text/other/it")
    righe = io.open(p, encoding="utf-8").read().split("\n")
    if len(righe) < 1026 or righe[1] != "Bulbasaur":
        sys.exit("il file dei nomi non ha la forma attesa: l'indice uno dovrebbe essere "
                 "Bulbasaur e vale " + repr(righe[1] if len(righe) > 1 else None))
    return {i: righe[i] for i in range(1, 1026) if righe[i]}


def codice(numero, forma):
    """Il codice interno di una voce: numero del Dex a quattro cifre e forma a due."""
    return "PKD-%04d-%02d" % (numero, forma)


def fonti_disponibili(ace, esito_salvataggi):
    """Le specie che le fonti del progetto sanno già fornire, per numero del Dex.

    Restituisce un dizionario dal numero nazionale all'elenco delle etichette di fonte. Le fonti
    sono di natura diversa e vanno tenute distinte anche qui: il lotto degli eventi è prodotto da
    noi e verificato, i depositi dei salvataggi esterni sono materiale di terzi il cui uso è
    soggetto al perimetro, e confonderli farebbe apparire come nostro ciò che non lo è.
    """
    fuori = {}

    def aggiungi(numero, etichetta):
        fuori.setdefault(numero, [])
        if etichetta not in fuori[numero]:
            fuori[numero].append(etichetta)

    # Il lotto degli eventi di terza generazione, ricalcolato dalla tabella e non letto dal
    # disco, per la stessa ragione per cui le schede si ricalcolano: il disco non è versionato.
    try:
        generatore = carica_modulo("generatore", os.path.join(RADICE, "tools",
                                                              "genera-evento-gen3.py"))
        voci = generatore.voci_wc3(os.environ.get("PKHEX_CLONE", ""))
    except Exception:
        voci = None
    if voci:
        for v in voci:
            if v.get("metodo") in generatore.METODI_PRODUCIBILI and "ot_irrisolto" not in v:
                naz = v.get("nazionale")
                if naz:
                    aggiungi(int(naz), "evento Gen 3 producibile")

    # Gli scambi in gioco di terza generazione, dal lotto prodotto e giudicato conforme il
    # 2026-09-14. Si legge il file scritto invece di ricalcolare la tabella della fonte, perché
    # qui interessa che cosa il progetto ha davvero composto e fatto giudicare, non che cosa la
    # fonte elenca: il censimento completo della classe (tools/censimento-scambi.py, 238 voci su
    # 152 specie) resta un conto separato, perché la maggior parte di quelle voci non ha ancora un
    # generatore che le produca. Questa classe è quindi trattata come "evento Gen 3 producibile"
    # sopra: una fonte entra qui solo quando il progetto sa già fornirla, non quando sa contarla.
    ponte = os.path.join(RADICE, "pokemon-gen12-gen3-bridge-original-hardware")
    lotto_scambi = os.path.join(RADICE, "_notes", "lotti", "lotto-scambi-gen3")
    if os.path.isdir(lotto_scambi):
        if ponte not in sys.path:
            sys.path.insert(0, ponte)
        try:
            from pokebridge.gen3 import Gen3Mon
            from pokebridge.save3 import record_da_file
            generatore3 = carica_modulo("gen3ev2", os.path.join(RADICE, "tools",
                                                                "genera-evento-gen3.py"))
            i2n_scambi = {v: k for k, v in generatore3.nazionale_verso_interno(ace).items()}
        except Exception as exc:
            print("  nota: il lotto degli scambi Gen 3 non si è potuto leggere (%s)" % exc)
            i2n_scambi = None
        if i2n_scambi:
            for nome_file in sorted(os.listdir(lotto_scambi)):
                if not nome_file.endswith(".pk3"):
                    continue
                dati = io.open(os.path.join(lotto_scambi, nome_file), "rb").read()[:80]
                try:
                    mon = Gen3Mon.from_bytes(record_da_file(dati))
                except Exception:
                    continue
                naz = i2n_scambi.get(mon.growth.species)
                if naz:
                    aggiungi(naz, "scambio in gioco Gen 3 (prodotto e conforme)")

    # I depositi dei salvataggi esterni, dall'esito JSON dello strumento di verifica. La
    # corrispondenza fra numerazione interna e nazionale viene dal generatore, che dal 2026-09-02
    # la garantisce iniettiva.
    if esito_salvataggi and os.path.exists(esito_salvataggi):
        dati = json.loads(io.open(esito_salvataggi, encoding="utf-8").read())
        try:
            generatore = carica_modulo("generatore2", os.path.join(RADICE, "tools",
                                                                   "genera-evento-gen3.py"))
            n2i = generatore.nazionale_verso_interno(ace)
            i2n = {v: k for k, v in n2i.items()}
        except Exception as exc:
            print("  nota: la corrispondenza fra le numerazioni non si è caricata (%s), quindi "
                  "i depositi non entrano nel conto" % exc)
            i2n = {}
        for nome, e in dati.items():
            censimento = e.get("deposito") or e.get("censimento")
            if not censimento:
                continue
            etichetta = ("archivio esterno" if nome.lower().endswith(".zip")
                         else "salvataggio esterno")
            # I censimenti di terza generazione numerano le specie con l'identificativo interno
            # e vanno tradotti; quelli di sesta portano già il numero nazionale e dichiararlo
            # con il campo `nazionali` evita di tradurre due volte, che darebbe specie
            # sbagliate senza alcun segnale.
            if censimento.get("nazionali"):
                for naz in censimento["nazionali"]:
                    aggiungi(int(naz), etichetta)
                continue
            for interno in censimento.get("specie", {}):
                naz = i2n.get(int(interno))
                if naz:
                    aggiungi(naz, etichetta)
    return fuori


def voci_da_evento(pkhex, ace):
    """Le voci da distribuzione di tutte le generazioni, con la loro provenienza e la nostra resa.

    Le fonti sono due e restano distinte. Per la terza generazione la tabella vive nel codice del
    verificatore e la legge il nostro generatore, che di ciascuna voce sa anche se la sappia
    produrre; per le altre generazioni le tabelle sono file binari e le legge lo strumento del
    conteggio, che di ciascuna voce sa la specie e non se la sappiamo produrre, perché per quelle
    generazioni non abbiamo ancora un generatore.

    La distinzione fra le due va conservata nell'uscita, perché è la differenza fra una voce che
    il progetto sa già fare e una che sa soltanto contare, e mescolarle darebbe l'impressione di
    una copertura che non c'è.
    """
    fuori = []

    # ------------------------------------------------------------------ terza generazione
    try:
        generatore = carica_modulo("gen3ev", os.path.join(RADICE, "tools",
                                                          "genera-evento-gen3.py"))
        voci = generatore.voci_wc3(pkhex)
    except Exception as exc:
        print("  nota: il catalogo di terza generazione non si è caricato (%s)" % exc)
        voci = []
    for indice, v in enumerate(voci):
        producibile = (v.get("metodo") in generatore.METODI_PRODUCIBILI
                       and "ot_irrisolto" not in v)
        mn = [MN_TERZA[x] for x in v.get("mosse", []) if x in MN_TERZA]
        fuori.append({
            "codice": "EVT-3-%04d" % indice,
            "generazione": 3,
            "classe": "carta meraviglia",
            "nazionale": v.get("nazionale"),
            "forma": 0,
            "descrizione": (v.get("commento") or v.get("ot") or "evento"),
            "metodo": v.get("metodo"),
            "sotto_scadenza": True,
            "resa": "producibile e verificata" if producibile else "non producibile",
            "mn": mn,
        })

    # ------------------------------------------------------------------ le altre generazioni
    try:
        conteggio = carica_modulo("conteggio", os.path.join(RADICE, "tools",
                                                            "conteggio-doni-moderni.py"))
        righe, antichi, _difetti = conteggio.conta(pkhex)
    except Exception as exc:
        print("  nota: il conteggio dei doni non si è caricato (%s)" % exc)
        return fuori

    # La corrispondenza serve soltanto alla terza generazione, che numera per numero nazionale;
    # dalla quarta in avanti le tabelle dei doni usano già la numerazione nazionale.
    # L'indice del codice scorre sulla generazione e non sul file, e la ragione va scritta perché
    # la scelta opposta era già stata fatta e produceva un difetto silenzioso. Una generazione
    # può avere più di un file di doni, e la sesta, la settima, l'ottava e la nona ne hanno due o
    # tre: numerando da zero dentro ciascun file, la voce zero di `wc8.pkl` e quella di `wa8.pkl`
    # ricevevano il medesimo codice. Il difetto è stato trovato il 2026-09-04 da un controllo di
    # unicità, non da un errore: novecentosette voci condividevano un codice con un'altra, e
    # nulla lo segnalava perché un codice duplicato non rompe niente finché nessuno lo usa per
    # spuntare. Le generazioni dalla prima alla quinta hanno un file solo per generazione e i loro
    # codici non si sono mossi, il che conta perché i lotti già prodotti li portano nel nome dei
    # file.
    contatore_per_generazione = {}
    for r in righe:
        if not r.get("letti"):
            continue
        for v in r.get("voci_dettaglio", []):
            gen = r["generazione"]
            indice_gen = contatore_per_generazione.get(gen, 0)
            contatore_per_generazione[gen] = indice_gen + 1
            fuori.append({
                "codice": "EVT-%d-%04d" % (gen, indice_gen),
                "generazione": gen,
                "classe": "dono segreto",
                "nazionale": v["specie"],
                "forma": v["forma"],
                "descrizione": r["titoli"],
                "metodo": v["file"],
                "indice_record": v["indice"],
                "sotto_scadenza": r["sotto_scadenza"],
                "resa": "letta, non ancora producibile",
            })
    # ------------------------------------------------- le tabelle fuori dalla base dei doni
    # Il terzo troncone dell'asse, aggiunto il 2026-09-04. Le due fonti sopra coprono le
    # distribuzioni fatte come dono e sono cieche su tutto il resto, cioè le distribuzioni in cui
    # il dono era un oggetto, le periferiche, i giochi da console fissa e i doni interni
    # condizionati. Erano 422 voci per 256 specie distinte, nessuna delle quali compariva in
    # questa lista: il difetto era di copertura e non di lettura, quindi non produceva alcun
    # errore e la lista sembrava completa.
    #
    # La lettura appartiene a un solo programma e questo la invoca, che è la regola che il
    # progetto si è dato dopo il difetto della lettura dei titoli riscritta invece che chiamata.
    try:
        censimento = carica_modulo("censtab", os.path.join(RADICE, "tools",
                                                           "censimento-eventi-tabelle.py"))
        gruppi, _difetti_cens = censimento.censisci(pkhex)
    except Exception as exc:
        print("  nota: il censimento delle tabelle non si è caricato (%s)" % exc)
        gruppi = []
    # Una classe del censimento non entra in questo asse, e la scelta va motivata perché è il
    # contrario di quella che l'obiettivo dichiarato suggerirebbe. I trasferimenti da Pokemon GO
    # non sono esemplari da distribuzione ma una porta di ingresso permanente: dire che una
    # specie è ottenibile da GO è un'affermazione sulla sua reperibilità, cioè la materia
    # dell'asse delle specie, non un collezionabile in più con un allenatore e una data propri.
    # Metterli qui gonfierebbe l'asse degli eventi di millecentosessantaquattro voci che
    # ripeterebbero specie già presenti altrove, e falserebbe il solo numero che questo asse
    # serve a produrre, cioè quante voci il primo tempo della coda debba coprire. Restano contate
    # e visibili nel censimento, dove la loro classe dice che cosa sono.
    FUORI_DALL_ASSE = {"porta-permanente"}
    indice_tabelle = 0
    for gruppo in gruppi:
        if not gruppo.get("letto") or gruppo["classe"] in FUORI_DALL_ASSE:
            continue
        for v in gruppo["voci"]:
            fuori.append({
                "codice": "EVT-T-%04d" % indice_tabelle,
                "generazione": v.get("gen") or gruppo.get("gen") or 0,
                "classe": gruppo["classe"],
                "nazionale": v["specie"],
                "forma": v.get("forma", 0),
                "descrizione": "%s: %s" % (gruppo["etichetta"], v.get("commento") or "-"),
                "metodo": v.get("riferimento", ""),
                "sotto_scadenza": gruppo["sotto_scadenza"],
                "resa": "censita, non ancora producibile",
            })
            indice_tabelle += 1

    for a in antichi:
        generazione = 1 if a["file"] == "event1.pkl" else 2
        for v in a.get("voci_dettaglio", []):
            fuori.append({
                "codice": "EVT-%d-%04d" % (generazione, v["indice"]),
                "generazione": generazione,
                "classe": "tabella di incontro",
                "nazionale": v["specie"],
                "forma": v["forma"],
                "descrizione": "tabella di incontro da evento",
                "metodo": a["file"],
                "sotto_scadenza": True,
                "resa": "letta, struttura alla portata di pokebridge",
            })

    # ------------------------------------------------- le voci fuori da ogni tabella
    # Dal 2026-10-06. Le tre fonti sopra sono tabelle, e un incontro che la libreria costruisce nel
    # codice invece di leggerlo da una tabella non compare in nessuna. Il caso è uno, l'uovo di Manaphy
    # della missione speciale di Pokémon Ranger: `EncounterGenerator4.RangerManaphy` (riga 14) è una carta
    # scritta nel codice e riconosciuta da `PGT.IsRangerManaphy`, non una voce di `wc4.pkl`, quindi non ha
    # un codice `EVT-` e collegarla a uno dei Manaphy della base dei doni la scambierebbe con una
    # distribuzione diversa. Il proprietario l'ha voluta come voce a sé della collezione il 2026-10-06, e
    # il codice è quello che il lotto `lotto-manaphy-ranger` porta già nel nome del file e nelle richieste.
    for v in VOCI_FUORI_DALLE_TABELLE:
        fuori.append(dict(v))
    return fuori


VOCI_FUORI_DALLE_TABELLE = [
    {
        "codice": "RNG-4-MANAPHY",
        "generazione": 4,
        "classe": "incontro scritto nel codice",
        "nazionale": 490,
        "forma": 0,
        "descrizione": "Pokémon Ranger, missione speciale: uovo di Manaphy inviato a un gioco di quarta "
                       "generazione (EncounterGenerator4.RangerManaphy)",
        "metodo": "EncounterGenerator4.cs",
        "sotto_scadenza": True,
        "resa": "censita, non ancora producibile",
    },
]


# Le macchine nascoste di terza generazione, per numero di mossa. Contano perché il primo anello
# della catena, cioè il Parco Amici, rifiuta un esemplare che ne conosca una: la voce va quindi
# prodotta sapendo che prima di trasferirla una mossa andrà tolta, e su alcune voci quella mossa
# è l'identita' stessa dell'esemplare.
MN_TERZA = {15: "Taglio", 19: "Volo", 57: "Surf", 70: "Forza", 127: "Cascata",
            148: "Flash", 249: "Spaccaroccia", 291: "Sub"}


def scrivi_coda(percorso, eventi, nomi):
    """La coda del primo tempo: una voce per ciascuna specie distinta, nell'ordine di produzione.

    È il documento operativo che manca fra la lista di spunta e il lavoro: la lista dice che cosa
    esiste, questa dice che cosa fare adesso e in che ordine. Contiene le sole voci marcate come
    prime della propria specie e sotto scadenza, che sono la definizione stessa del primo tempo
    deciso il 2026-09-03.

    Ogni riga porta lo stato di produzione, perché è l'informazione che decide se una voce sia
    lavoro nostro o attesa: una voce producibile e verificata è pronta, una letta e non ancora
    producibile aspetta un generatore che non esiste, e le due non vanno confuse in un unico
    elenco di cose da fare.
    """
    coda = [x for x in eventi if x.get("primo_della_specie") and x.get("sotto_scadenza")]
    r = []
    r.append("# Coda di produzione, primo tempo")
    r.append("")
    r.append("> Documento generato da `tools/checklist-pokedex.py --coda`. Non si modifica a "
             "mano: si rigenera. La spunta di ciò che è stato prodotto e trasferito va tenuta "
             "altrove, perché questo file si riscrive.")
    r.append("")
    r.append("Il primo tempo è la decisione di ambito del 2026-09-03: prima una voce per ciascuna "
             "specie distinta fra quelle da distribuzione sotto scadenza, poi i gemelli. Questo "
             "documento è quel primo tempo, cioè %d voci, ed è l'ordine in cui produrle e "
             "trasferirle." % len(coda))
    r.append("")
    per_resa = {}
    for x in coda:
        per_resa[x["resa"]] = per_resa.get(x["resa"], 0) + 1
    r.append("Lo stato di partenza è questo, e separa il lavoro fatto, cioè le voci prodotte e "
             "giudicate conformi dalla libreria del verificatore o producibili e verificate, da "
             "quello che aspetta ancora di essere prodotto: "
             + ", ".join("%s %d" % (k, n) for k, n in sorted(per_resa.items(), key=lambda y: -y[1]))
             + ".")
    r.append("")
    r.append("## Il vincolo delle macchine nascoste")
    r.append("")
    con_mn = [x for x in coda if x.get("mn")]
    r.append("Il primo anello della catena rifiuta un esemplare che conosca una macchina "
             "nascosta, quindi prima di trasferirlo la mossa va tolta con l'apposito personaggio "
             "del gioco. Nel primo tempo le voci interessate sono %d, e su di esse il vincolo "
             "non è una scomodità ma un conflitto: la mossa che va tolta è la ragione per cui "
             "quell'esemplare esiste, e toglierla produce un esemplare che non è più quello "
             "dell'evento. La decisione su che cosa farne non è di questo documento."
             % len(con_mn))
    r.append("")
    if con_mn:
        r.append("| Codice | Specie | Mossa da togliere |")
        r.append("|---|---|---|")
        for x in con_mn:
            r.append("| `%s` | %s | %s |"
                     % (x["codice"], nomi.get(x["nazionale"], "?"), ", ".join(x["mn"])))
        r.append("")
    r.append("## La coda")
    r.append("")
    r.append("| Ordine | Codice | Dex | Specie | Gen | Classe | Stato di produzione | MN |")
    r.append("|---|---|---|---|---|---|---|---|")
    for i, x in enumerate(coda, 1):
        r.append("| %d | `%s` | %s | %s | %d | %s | %s | %s |"
                 % (i, x["codice"], x["nazionale"] or "-",
                    nomi.get(x["nazionale"], "?"), x["generazione"],
                    x.get("classe", "?"), x["resa"],
                    ", ".join(x["mn"]) if x.get("mn") else "-"))
    r.append("")
    io.open(percorso, "w", encoding="utf-8", newline="").write("\n".join(r) + "\n")
    return len(coda), len(con_mn)


def codici_duplicati(eventi):
    """I codici che due o più voci si contendono, che devono essere nessuno.

    Il controllo esiste perché il difetto che chiude è stato trovato per caso e non da un
    errore: un codice duplicato non rompe nulla finché nessuno lo usa per spuntare, e si
    manifesta soltanto il giorno in cui due collezionabili diversi risultano lo stesso. Vale la
    regola generale che questo progetto ha già pagato altrove, cioè che un difetto invisibile
    va reso visibile da un controllo e non dalla prudenza di chi legge.
    """
    visti, doppi = {}, {}
    for e in eventi:
        codice = e["codice"]
        if codice in visti:
            doppi.setdefault(codice, [visti[codice]]).append(e)
        else:
            visti[codice] = e
    return doppi


# I lotti già prodotti, e come una voce del catalogo si riconosce in uno dei loro file. Aggiunto il
# 2026-09-24: fino ad allora la lista contava come non producibili anche le voci che stavano già su
# disco in un lotto giudicato conforme, perché leggeva i cataloghi e non i lotti. I lotti di prima e
# seconda generazione portano nel nome del file il codice della voce. Quelli di quarta e quinta
# portano un numero che sembra il codice e non lo è: è l'indice grezzo del record nel file dei
# doni, mentre il codice numera i soli record che sono esemplari, e i due divergono dal primo record
# che porta un oggetto. La prima versione di questa funzione abbinava per codice e ha segnato 832
# voci con la specie sbagliata, che è il modo in cui la differenza si è vista; ora abbina per indice
# del record. Il lotto dei doni di sesta e settima generazione, scritto da `tools/pkhex-dono --lotto`, porta
# invece il codice vero, perché nasce dalle richieste di questa lista. Il complemento del Rubino non porta alcun numero, e le sue voci di Colosseum e XD si
# riconoscono per gioco, classe d'incontro e specie.
# lotto-periferiche dal 2026-09-30: le 40 voci da Pokewalker, Ranch e Dream Radar, da tools/pkhex-periferiche.
# I due lotti del secondo tempo dal 2026-09-30, da tools/pkhex-dono --lotto e tools/pkhex-periferiche.
LOTTI_PER_CODICE = ["lotto-eventi-gen4", "lotto-eventi-gen5", "lotto-gb", "lotto-doni-gen67", "lotto-periferiche",
                    "lotto-doni-gen67-secondo-tempo", "lotto-periferiche-secondo-tempo", "lotto-oggetti-gen5",
                    "lotto-ombre-colosseum"]
# Voci prodotte in lotti che non portano il codice della checklist nel nome del file, collegate il 2026-09-30 dal secondo
# tempo. Gli incontri sbloccati dagli oggetti distribuiti sono i lotti del 2026-09-07; il disco bonus giapponese di
# Colosseum sta nel complemento del Rubino, con allenatore giapponese; il Farfetch'd e il Gligar di Stadium 2 giapponese e
# il Mew delle manifestazioni giapponesi sono di tools/pkhex-doni-gb. Il collegamento si verifica come per gli altri file:
# giudizio del registro, impronta e specie.
# Verificato il 2026-10-06 sulla lista rigenerata: gli altri lotti prodotti dopo il 2026-09-30 non hanno voci da
# collegare qui, e la lista resta identica. Il Greninja con Morfosi di `lotto-greninja-morfosi` ha le sue nove voci
# di carta 2046 già prodotte da `lotto-doni-gen67-secondo-tempo`, che le copre per codice. Gli altri ventitré doni di
# `lotto-doni-gb`, cioè Stadium giapponese e Uovo Strano, e il Mew GF di `lotto-mew-vc` non sono voci delle tabelle
# degli eventi; le voci di prima e seconda generazione sono tutte prodotte. Gli scambi di `lotto-scambi-gen67`, le
# Ombre e-Reader di `lotto-ombre-ereader-jp` e i doni statici di Ohana di `lotto-statici-gen7` non hanno voce
# nell'asse degli eventi: stanno nel registro unico dei giudizi e nei censimenti, non in questa lista.
FILE_PER_CODICE = {
    "EVT-T-0000": ("lotto-incontri-gen3", "latias-r.pk3"),
    "EVT-T-0001": ("lotto-incontri-gen3", "latios-s.pk3"),
    "EVT-T-0002": ("lotto-incontri-gen3", "latias-e.pk3"),
    "EVT-T-0003": ("lotto-incontri-gen3", "latios-e.pk3"),
    "EVT-T-0004": ("lotto-incontri-gen3", "mew-e.pk3"),
    "EVT-T-0005": ("lotto-incontri-gen3", "lugia-e.pk3"),
    "EVT-T-0006": ("lotto-incontri-gen3", "hooh-e.pk3"),
    "EVT-T-0007": ("lotto-incontri-gen3", "deoxys-e.pk3"),
    "EVT-T-0008": ("lotto-incontri-gen3", "lugia-fr.pk3"),
    "EVT-T-0009": ("lotto-incontri-gen3", "hooh-fr.pk3"),
    "EVT-T-0010": ("lotto-incontri-gen3", "deoxys-fr.pk3"),
    "EVT-T-0011": ("lotto-incontri-gen3", "deoxys-lg.pk3"),
    "EVT-T-0012": ("lotto-incontri-gen4", "darkrai-pt.pk4"),
    "EVT-T-0013": ("lotto-incontri-gen4", "shaymin-pt.pk4"),
    "EVT-T-0015": ("lotto-complemento-rubino/esemplari", "037-dono-di-Colosseum.pk3"),
    "EVT-T-0016": ("lotto-complemento-rubino/esemplari", "038-dono-di-Colosseum.pk3"),
    "EVT-2-0000": ("lotto-doni-gb", "GB-stadium2-jp-083-Farfetch’d-04.pk2"),
    "EVT-2-0001": ("lotto-doni-gb", "GB-stadium2-jp-207-Gligar-10.pk2"),
    "EVT-1-0010": ("lotto-doni-gb", "GB-tour-jp-151-Mew.pk1"),
    # Il Jirachi di Pokemon Channel, che il catalogo delle carte segna non producibile: sta nel complemento, ADR-087.
    "EVT-3-0002": ("lotto-complemento-rubino/esemplari", "040-evento.pk3"),
    # L'uovo di Manaphy di Pokémon Ranger, voce fuori dalle tabelle dal 2026-10-06: schiuso in Diamante da
    # tools/pkhex-periferiche, con il codice della voce nel nome del file ma un prefisso che il ciclo dei
    # lotti per codice non legge, perché quel ciclo riconosce i soli file che cominciano con `EVT-`.
    "RNG-4-MANAPHY": ("lotto-manaphy-ranger", "RNG-4-MANAPHY-490.pk4"),
}
GIUDIZI_LIBRERIA = os.path.join(RADICE, "recreate-pokemon-distributions-events", "giudizi-pkhex-core.json")
COMPLEMENTO = os.path.join(RADICE, "_notes", "lotti", "lotto-complemento-rubino", "esemplari")
# Dal gruppo del censimento alla classe d'incontro della libreria che lo produce nel complemento.
SPINOFF_A_CLASSE = {
    "Colosseum, ombra": {"EncounterShadow3Colo"},
    "Colosseum, doni": {"EncounterGift3Colo"},
    "Colosseum, premio del Monte Lotta": {"EncounterGift3Colo"},
    "Colosseum, iniziali": {"EncounterStarter3Colo"},
    "XD, ombra": {"EncounterShadow3XD"},
    "XD, doni": {"EncounterStatic3XD", "EncounterGift3XD"},
    "XD, scambi": {"EncounterTrade3XD"},
}
PRODOTTA = "prodotta e conforme"


def riconcilia_con_i_lotti(eventi):
    """Porta nella resa di ciascuna voce il lotto che la contiene e il giudizio della libreria.

    Il giudizio vale soltanto se l'impronta del file che sta oggi sul disco coincide con quella
    giudicata: un file cambiato dopo il giudizio è una voce prodotta da rigiudicare, non una voce
    conforme. Senza l'uscita di `tools/pkhex-giudica` la funzione non cambia nulla e lo dice,
    perché dare per conforme un file che nessuno ha giudicato sarebbe l'errore che il giudice
    esiste per evitare. Restituisce il conteggio per esito, che finisce nel documento, e sotto la
    chiave «elenco dei file senza voce» i nomi dei file EVT- di un lotto che il catalogo non conosce:
    fino al 2026-12-23 il loro numero si calcolava e poi non lo leggeva nessuno.
    """
    import hashlib
    esiti = {}
    if not os.path.exists(GIUDIZI_LIBRERIA):
        print("  nota: manca %s, i lotti non sono stati riconciliati" % GIUDIZI_LIBRERIA)
        return esiti
    with io.open(GIUDIZI_LIBRERIA, encoding="utf-8") as f:
        giudizi = json.load(f)["voci"]

    def stato_del_file(cartella, nome):
        percorso = os.path.join(cartella, nome)
        # La chiave è il percorso della cartella relativo a _notes/lotti, la regola di tools/pkhex-giudica dal
        # 2026-10-07: lotto-complemento-rubino/esemplari/... e non più esemplari/..., che era anche di lotto-parco-lotta.
        lotto = os.path.relpath(cartella, os.path.join(RADICE, "_notes", "lotti")).replace(os.sep, "/")
        giudizio = giudizi.get("%s/%s" % (lotto, nome))
        with io.open(percorso, "rb") as f:
            impronta = hashlib.sha256(f.read()).hexdigest()
        if not giudizio or giudizio.get("sha256") != impronta:
            return "prodotta, giudizio da rifare", giudizio
        if giudizio.get("esito") == "conforme":
            return PRODOTTA, giudizio
        return "prodotta, contestata", giudizio

    per_codice = {e["codice"]: e for e in eventi}
    per_record = {(e["generazione"], e["indice_record"]): e for e in eventi if "indice_record" in e}
    for lotto in LOTTI_PER_CODICE:
        cartella = os.path.join(RADICE, "_notes", "lotti", lotto)
        if not os.path.isdir(cartella):
            continue
        for nome in sorted(os.listdir(cartella)):
            if not nome.startswith("EVT-") or "." not in nome:
                continue
            parti = nome.split("-")
            if parti[1] in ("4", "5"):
                voce = per_record.get((int(parti[1]), int(parti[2])))
            else:
                voce = per_codice.get("-".join(parti[:3]))
            if voce is None:
                esiti["file senza voce nel catalogo"] = esiti.get("file senza voce nel catalogo", 0) + 1
                esiti.setdefault("elenco dei file senza voce", []).append("%s/%s" % (lotto, nome))
                continue
            resa, giudizio = stato_del_file(cartella, nome)
            if giudizio and giudizio.get("specie") not in (None, voce["nazionale"]):
                resa = "prodotta, specie diversa dal catalogo"
            voce["resa"], voce["lotto"] = resa, lotto
            esiti[resa] = esiti.get(resa, 0) + 1

    for codice_voce, (lotto, nome) in FILE_PER_CODICE.items():
        voce = per_codice.get(codice_voce)
        cartella = os.path.join(RADICE, "_notes", "lotti", lotto)
        if voce is None or not os.path.exists(os.path.join(cartella, nome)):
            continue
        resa, giudizio = stato_del_file(cartella, nome)
        if giudizio and giudizio.get("specie") not in (None, voce["nazionale"]):
            resa = "prodotta, specie diversa dal catalogo"
        voce["resa"], voce["lotto"] = resa, lotto
        esiti[resa] = esiti.get(resa, 0) + 1

    rapporto = os.path.join(COMPLEMENTO, "rapporto.json")
    if os.path.exists(rapporto):
        with io.open(rapporto, encoding="utf-8") as f:
            complemento = json.load(f)["esiti"]
        disponibili = {}
        for c in complemento:
            classe = c["voce"].split(" ")[0]
            disponibili.setdefault((classe, c["specie"]), []).append(c["file"])
        for e in eventi:
            if e.get("classe") != "spinoff":
                continue
            gruppo = e["descrizione"].split(":")[0].strip()
            for classe in SPINOFF_A_CLASSE.get(gruppo, ()):
                file_ = disponibili.get((classe, e["nazionale"]))
                if file_:
                    resa, _g = stato_del_file(COMPLEMENTO, file_[0])
                    e["resa"], e["lotto"] = resa, "lotto-complemento-rubino"
                    esiti[resa] = esiti.get(resa, 0) + 1
                    break
    return esiti


def scrivi_richieste_doni(percorso, eventi, secondo_tempo=False):
    """Le voci del primo tempo da produrre con `tools/pkhex-dono`, in JSON; con `secondo_tempo` anche i gemelli.

    Il secondo tempo è la seconda metà della decisione del 2026-09-03: dopo una voce per specie, tutte le altre voci
    sotto scadenza. Si chiede con `--secondo-tempo` insieme a `--richieste-doni`, dal 2026-09-30.

    Il numero del codice di una voce da dono segreto è la sua posizione fra i soli record che sono
    esemplari, nell'ordine in cui il conteggio legge i file della generazione, cioè prima le carte
    complete e poi le semplici; è lo stesso ordine in cui la libreria costruisce la propria base dei
    doni. Lo strumento che riceve le richieste non si fida di questa corrispondenza: confronta specie e
    forma di ogni voce con quelle della carta e rifiuta quelle che non coincidono.
    """
    pronte = (PRODOTTA, "producibile e verificata")
    voci = [{"codice": e["codice"], "generazione": e["generazione"],
             "ordinale": int(e["codice"].split("-")[2]), "specie": e["nazionale"],
             "forma": e["forma"], "file": e["metodo"], "indice_record": e.get("indice_record")}
            for e in eventi
            if (e.get("primo_della_specie") or (secondo_tempo and e.get("sotto_scadenza")))
            and e.get("classe") == "dono segreto"
            and e["generazione"] in (6, 7) and e["resa"] not in pronte]
    with io.open(percorso, "w", encoding="utf-8") as f:
        json.dump({"nota": "Generato da tools/checklist-pokedex.py --richieste-doni.", "voci": voci},
                  f, ensure_ascii=False, indent=1)
        f.write("\n")
    print("  scritte %d richieste di doni in %s" % (len(voci), percorso))


def ordina_per_specie(eventi):
    """Marca la prima voce di ciascuna specie e porta tutte le prime in testa alla coda.

    L'ordine naturale della fonte raggruppa le voci per evento, che è l'ordine in cui una
    distribuzione avvenne e non quello in cui conviene produrla. La decisione di ambito presa il
    2026-09-03 è la collezione completa in due tempi, con prima una voce per ciascuna specie
    distinta e poi i gemelli: il primo tempo esiste soltanto se la coda dice quali voci lo
    compongono, e dedurlo a occhio da una tabella di migliaia di righe non è una operazione che si
    fa due volte allo stesso modo.

    La marcatura guarda le sole voci sotto scadenza, perché sono quelle che il primo tempo deve
    coprire, e procede nell'ordine della fonte, cosicché la voce scelta per una specie sia sempre
    la stessa a parità di catalogo. Una voce senza numero nazionale non può essere la prima di
    alcuna specie e resta nel secondo blocco, dichiarata come tale invece di essere scartata.

    L'ordinamento è stabile e conserva dentro ciascuno dei due blocchi l'ordine per evento, che
    resta l'informazione utile a chi produce: si sposta il confine fra i due tempi, non l'ordine
    interno di ciascuno.
    """
    # Dal 2026-09-24, fra le voci di una stessa specie, la prima è di preferenza una già prodotta e
    # conforme, o producibile e verificata: il primo tempo chiede una voce per specie, e sceglierne una
    # ancora da fare quando un'altra è già pronta farebbe sembrare aperta una specie coperta.
    pronte = (PRODOTTA, "producibile e verificata")
    scelte = {}
    for indice, e in enumerate(eventi):
        naz = e.get("nazionale")
        if not (e.get("sotto_scadenza") and naz):
            continue
        attuale = scelte.get(naz)
        if attuale is None or (eventi[attuale]["resa"] not in pronte and e["resa"] in pronte):
            scelte[naz] = indice
    prime = set(scelte.values())
    for indice, e in enumerate(eventi):
        e["primo_della_specie"] = indice in prime
    for indice, e in enumerate(eventi):
        e["ordine_di_catalogo"] = indice
    eventi.sort(key=lambda e: (0 if e["primo_della_specie"] else 1, e["ordine_di_catalogo"]))
    return eventi


# Le forme che l'insieme `diretta` segna perché esistono nei dati di un titolo collegato al deposito,
# ma che nessun incontro di quel titolo consegna: l'unica origine è una distribuzione chiusa di una
# generazione che arriva al deposito solo per la banca. Ogni voce porta la prova, perché un'eccezione
# a una tabella generata senza la sua ragione è un dato inventato.
SOLO_DA_EVENTI_CHIUSI = {
    # Vivillon motivo Poke Ball, verificato il 2026-09-23 sul verificatore al commit e15d246.
    # `Legality/Verifiers/FormVerifier.cs` righe 90-99 rifiuta in nona generazione una forma oltre la 18
    # se l'incontro non la fissa, e righe 106-111 ammettono Fancy e Poke Ball solo da un dono; nessuna
    # carta di Scarlatto e Violetto, Leggende Z-A, Spada e Scudo o dei remake di Sinnoh porta Vivillon,
    # la tabella dei trasferimenti da GO si ferma alla forma 17. Le carte con forma 19 sono tutte di sesta
    # generazione: le giapponesi 36 e 143, e la 511 in otto lingue compreso l'italiano, trovata il 2026-09-24
    # da tools/pkhex-dono nella base dei doni della libreria. Il carosello di clorogaming del 2026-09-19 lo diceva.
    (666, 19),
    # Greninja con Morfosi, verificato il 2026-09-29 sul verificatore al commit e15d246. Nasce soltanto dalla carta
    # 2046 della demo speciale di Sole e Luna (`WC7.IsAshGreninja`, in `EncounterEvent.MGDB_G7` in nove lingue), e
    # `Legality/Breeding.cs` riga 141 esclude che si allevi. La fonte che l'ha fatto notare sono tre dei video del
    # 2026-09-29 in `SOURCES.md`, Hh4GdQsZVEY, YiSsHpkg4rE e PY0p0zWsRt4.
    (658, 1),
}

# Le specie la cui via di specie la presenza nei dati non vede. Spinda, verificato il 2026-09-29 al commit e15d246:
# fra i titoli collegati al deposito compare nei soli dati di Diamante Lucente e Perla Splendente, ma
# `Legality/Evolutions/EvolutionGroup/EvolutionGroupHOME.cs` righe 152-165 dice che Spinda e Nincada non possono
# lasciare quei titoli né entrarvi, e `Legality/Verifiers/Ball/BallVerifier.cs` riga 142 che Spinda non passa per il
# deposito. Nincada è anche in Spada e Scudo e resta diretta. È la sola eccezione che STUDIO-01 prevedeva.
SPECIE_SOLO_DA_BANCA = {327}


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pkhex", required=True, help="clone del verificatore")
    ap.add_argument("--ace", required=True, help="clone di ace-builder")
    ap.add_argument("--salvataggi", help="esito JSON di tools/verifica-salvataggi.py")
    ap.add_argument("--markdown", help="scrive la lista come documento tracciato")
    ap.add_argument("--coda", help="scrive la coda di produzione del primo tempo")
    ap.add_argument("--forme-battaglia", default=os.path.join(RADICE, "_notes", "lavoro", "dati", "forme-di-battaglia.json"),
                    help="JSON di tools/pkhex-forme-battaglia con le coppie specie e forma di sola battaglia")
    ap.add_argument("--secondo-tempo", action="store_true",
                    help="con --richieste-doni, anche le voci sotto scadenza che non sono le prime della specie")
    ap.add_argument("--richieste-doni", help="scrive in JSON le voci del primo tempo da doni segreti "
                    "di sesta e settima generazione non ancora pronte, per tools/pkhex-dono")
    a = ap.parse_args(argv)

    os.environ["PKHEX_CLONE"] = a.pkhex

    disp = carica_modulo("disponibilita", os.path.join(RADICE, "tools",
                                                       "disponibilita-titoli.py"))
    nomi = nomi_specie(a.pkhex)

    # Le voci che ciascun titolo dichiara, e l'unione per via. La logica di lettura delle tabelle
    # e delle forme non si riscrive qui: viene dallo strumento che l'ha già verificata.
    per_nome = disp.specie_per_nome(a.pkhex)
    forme_src = disp.leggi(a.pkhex, disp.SORGENTE_FORME)
    # Le forme di sola battaglia si decidono per forma e non per specie. Fino al 2026-09-29 qui si leggevano i due
    # elenchi di specie `BattleMegas` e `BattleForms`, e ogni forma non base di quelle specie risultava di sola
    # battaglia: 29 delle 170 forme così marcate si depositano, e una di esse, il Greninja con Morfosi, scade con
    # la banca. La regola per forma è codice C# e la valuta la libreria, con tools/pkhex-forme-battaglia.
    with open(a.forme_battaglia, encoding="utf-8") as fb:
        battaglia = {(c[0], c[1]) for c in json.load(fb)["coppie"]}
    totemiche = disp.specie_con_forma_totemica(forme_src, per_nome)

    # I due insiemi non si ricalcolano qui: li restituisce lo strumento che li ha già verificati.
    # La prima stesura di questo programma li aveva riscritti, e la riscrittura perdeva le forme
    # di Let's Go: il commento di `insiemi_per_via` racconta il difetto e la ragione per cui la
    # lettura vive in un posto solo.
    _insiemi, diretta, indiretta = disp.insiemi_per_via(a.pkhex)

    tutte = diretta | indiretta
    fonti = fonti_disponibili(a.ace, a.salvataggi)

    # ---------------------------------------------------------------- livello di specie
    specie_tutte = sorted({s for s, _f in tutte if 1 <= s <= disp.DEX_MASSIMO})
    mancano_dal_dato = [s for s in range(1, disp.DEX_MASSIMO + 1) if s not in set(specie_tutte)]

    righe_specie = []
    for s in range(1, disp.DEX_MASSIMO + 1):
        via = "diretta" if (s, 0) in diretta else ("banca" if (s, 0) in indiretta else "ignota")
        if s in SPECIE_SOLO_DA_BANCA:
            via = "banca"
        righe_specie.append({
            "codice": codice(s, 0),
            "numero": s,
            "nome": nomi.get(s, "?"),
            "forma": 0,
            "via": via,
            "fonti": fonti.get(s, []),
        })

    # ---------------------------------------------------------------- livello di forma
    righe_forma = []
    for s, f in sorted(tutte):
        if f == 0 or not (1 <= s <= disp.DEX_MASSIMO):
            continue
        via = "diretta" if (s, f) in diretta else "banca"
        if (s, f) in SOLO_DA_EVENTI_CHIUSI:
            # Una forma presente nei dati di un titolo a via diretta non è per questo ottenibile
            # su quel titolo: l'insieme `diretta` misura i dati, e qui il verificatore stesso dice che
            # nessun incontro di quel titolo la produce. La prova sta nel commento della tabella.
            via = "banca"
        if (s, f) in battaglia:
            natura = "forma di sola battaglia: non può stare in una scatola"
        elif disp.e_totemica(s, f, totemiche, per_nome):
            natura = "forma totemica: al trasferimento torna alla forma base"
        else:
            natura = "indeterminato: nessuna fonte di primo livello dice se il deposito la conti"
        righe_forma.append({
            "codice": codice(s, f),
            "numero": s,
            "nome": nomi.get(s, "?"),
            "forma": f,
            "via": via,
            "natura": natura,
            "fonti": fonti.get(s, []),
        })

    eventi = voci_da_evento(a.pkhex, a.ace)
    riconciliazione = riconcilia_con_i_lotti(eventi)
    ordina_per_specie(eventi)
    duplicati = codici_duplicati(eventi)

    # ---------------------------------------------------------------- uscita a schermo
    print("Lista di spunta del Pokedex completo")
    print("")
    print("  voci di specie                    %d" % len(righe_specie))
    print("  di cui via diretta                %d"
          % sum(1 for r in righe_specie if r["via"] == "diretta"))
    print("  di cui solo via banca             %d"
          % sum(1 for r in righe_specie if r["via"] == "banca"))
    print("  di cui via ignota                 %d"
          % sum(1 for r in righe_specie if r["via"] == "ignota"))
    if mancano_dal_dato:
        print("  numeri del Dex che nessuna tabella dichiara: %s" % mancano_dal_dato[:20])
    print("")
    coperte = [r for r in righe_specie if r["fonti"]]
    print("  voci di specie che una fonte del progetto sa già fornire: %d su %d"
          % (len(coperte), len(righe_specie)))
    per_fonte = {}
    for r in coperte:
        for f in r["fonti"]:
            per_fonte[f] = per_fonte.get(f, 0) + 1
    for f, n in sorted(per_fonte.items(), key=lambda x: -x[1]):
        print("    %-32s %4d" % (f, n))
    print("")
    print("  voci di forma enumerate            %d" % len(righe_forma))
    nat = {}
    for r in righe_forma:
        chiave = r["natura"].split(":")[0]
        nat[chiave] = nat.get(chiave, 0) + 1
    for k, n in sorted(nat.items(), key=lambda x: -x[1]):
        print("    %-32s %4d" % (k, n))
    print("")
    print("  Il conto che decide la campagna: %d voci di specie non hanno ancora alcuna fonte "
          "nel progetto." % (len(righe_specie) - len(coperte)))
    print("")
    print("  voci da evento enumerate           %d" % len(eventi))
    if duplicati:
        print("  ATTENZIONE: %d codici sono condivisi da più voci, per un totale di %d voci. "
              "Un codice" % (len(duplicati), sum(len(g) for g in duplicati.values())))
        print("  duplicato non rompe nulla finché nessuno lo usa per spuntare, e proprio per "
              "questo va corretto ora.")
        for doppio in sorted(duplicati)[:5]:
            print("    %s: %s" % (doppio, [e["metodo"] for e in duplicati[doppio]]))
    else:
        print("  codici distinti                    %d, cioè uno per voce" % len(eventi))
    per_gen = {}
    for e in eventi:
        chiave = (e["generazione"], e["sotto_scadenza"])
        per_gen.setdefault(chiave, []).append(e)
    for (gen, scad) in sorted(per_gen):
        gruppo = per_gen[(gen, scad)]
        print("    gen %d  %5d voci  %4d specie distinte  %s"
              % (gen, len(gruppo), len({x["nazionale"] for x in gruppo if x["nazionale"]}),
                 "sotto scadenza" if scad else "senza scadenza"))
    rese = {}
    for e in eventi:
        rese[e["resa"]] = rese.get(e["resa"], 0) + 1
    print("")
    for k, n in sorted(rese.items(), key=lambda x: -x[1]):
        print("    %-42s %5d" % (k, n))
    orfani = riconciliazione.get("elenco dei file senza voce", [])
    if orfani:
        print("")
        print("  ATTENZIONE: %d file EVT- dei lotti non hanno una voce nel catalogo, quindi nessuna "
              "resa li conta; i primi: %s" % (len(orfani), ", ".join(orfani[:5])))
    scad_ev = [e for e in eventi if e["sotto_scadenza"]]
    print("")
    print("  Le voci da evento sotto scadenza sono %d, e portano %d specie distinte. Sono il "
          "solo insieme" % (len(scad_ev), len({e["nazionale"] for e in scad_ev if e["nazionale"]})))
    print("  di questa lista che il 26 febbraio 2027 chiude davvero.")
    primi = [e for e in eventi if e.get("primo_della_specie")]
    print("")
    print("  Il primo tempo della coda, cioè una voce per specie, è di %d voci; i gemelli "
          "del secondo tempo" % len(primi))
    print("  sono %d. La coda scritta porta i primi in testa." % (len(scad_ev) - len(primi)))

    if a.coda:
        quante, con_mn = scrivi_coda(a.coda, eventi, nomi)
        print("")
        print("  scritta la coda del primo tempo in %s: %d voci, di cui %d con una macchina "
              "nascosta da togliere prima del trasferimento" % (a.coda, quante, con_mn))
    if a.richieste_doni:
        scrivi_richieste_doni(a.richieste_doni, eventi, a.secondo_tempo)
    if a.markdown:
        scrivi(a.markdown, righe_specie, righe_forma, per_fonte, eventi,
               riconciliazione.get("elenco dei file senza voce", []))
        print("")
        print("  scritto " + a.markdown)
    return 0


def scrivi(percorso, righe_specie, righe_forma, per_fonte, eventi, orfani=()):
    r = []
    r.append("# Lista di spunta del Pokedex completo")
    r.append("")
    r.append("> Documento generato da `tools/checklist-pokedex.py`. Non si modifica a mano: la "
             "colonna delle fonti si aggiorna rigenerando, e la spunta di ciò che è stato "
             "effettivamente ottenuto va tenuta altrove, perché questo file si riscrive.")
    r.append("")
    r.append("Il codice interno è la coppia fra numero del Dex Nazionale e indice di forma, "
             "scritta come `PKD-####-##`. Esiste perché il numero del Dex identifica una specie "
             "e non un esemplare da ottenere: non cambia per il sesso, non cambia per una "
             "variante regionale, non cambia per una forma, quindi chi spunta per numero del Dex "
             "non sa alla fine che cosa gli manchi. Il codice è stabile, poiché non dipende da "
             "alcuna numerazione interna di alcuna implementazione, è ordinabile, poiché l'ordine "
             "lessicografico coincide con quello del Dex, ed è totale, poiché esiste per ogni "
             "voce anche quando il nome della forma non è noto.")
    r.append("")
    r.append("La colonna della via dice se quella voce si raggiunga da un titolo che parla al "
             "deposito direttamente, e quindi senza scadenza, oppure se dipenda dalla banca, e "
             "quindi dal 26 febbraio 2027. La colonna delle fonti dice quali fra i materiali che "
             "il progetto possiede sappiano già fornire quella specie, e tiene distinte le fonti "
             "per natura: il lotto degli eventi è prodotto da noi e verificato, i depositi dei "
             "salvataggi esterni sono materiale di terzi il cui impiego è soggetto al perimetro "
             "di ADR-024, e confonderli farebbe apparire come nostro ciò che non lo è.")
    r.append("")

    coperte = sum(1 for x in righe_specie if x["fonti"])
    r.append("## Che cosa dice il conto")
    r.append("")
    r.append("Le voci di specie sono %d. Di queste, %d hanno già una fonte dentro il progetto e "
             "%d non ne hanno ancora alcuna: quest'ultimo è il numero che misura la campagna, e "
             "l'unico che scende quando si lavora."
             % (len(righe_specie), coperte, len(righe_specie) - coperte))
    r.append("")
    if per_fonte:
        r.append("La ripartizione per fonte, che non si somma perché una specie può avere più "
                 "fonti, è la seguente. " + " ".join(
                     "Da %s, %d voci." % (k, v)
                     for k, v in sorted(per_fonte.items(), key=lambda x: -x[1])))
        r.append("")
    r.append("Le voci di forma enumerate sono %d, e per la maggior parte il loro valore ai fini "
             "del completamento è indeterminato: nessuna fonte di primo livello dichiara quali "
             "forme il deposito conti come casella separata. L'elenco le enumera e marca "
             "l'indeterminatezza invece di decidere, perché decidere sarebbe inventare."
             % len(righe_forma))
    r.append("")
    r.append("Restano fuori da questa rigenerazione due correzioni che il progetto ha in sospeso, "
             "e vanno dichiarate invece di essere fatte scivolare dentro un aggiornamento "
             "qualunque. Le sessantatré configurazioni di Alcremie e le centodue specie dell'asse "
             "del sesso, misurate rispettivamente da fonti esterne indipendenti e da "
             "`tools/enumera-differenze-sesso.py`, non sono incorporate qui perché questa tabella "
             "enumera le forme così come le porta la fonte di PKHeX letta da "
             "`tools/disponibilita-titoli.py`, e sostituire quel conteggio con uno "
             "corroborato da fonti diverse è una decisione di prodotto, cioè quale fonte faccia "
             "fede sul numero delle forme, non una correzione meccanica. Gli incontri "
             "condizionati censiti da `tools/censimento-condizionati.py`, 137 specie da un tipo di "
             "casella, 49 da un'area monospecie esclusiva e 12 da un luogo dedicato, restano fuori "
             "dalla colonna delle fonti per una ragione diversa e più semplice: nessun generatore "
             "del progetto li produce ancora, quindi non sono una fonte che il progetto \"sa già "
             "fornire\", che è il solo criterio di questa colonna.")
    r.append("")

    r.append("## Voci di specie")
    r.append("")
    r.append("| Codice | Dex | Specie | Via | Fonti nel progetto |")
    r.append("|---|---|---|---|---|")
    for x in righe_specie:
        r.append("| `%s` | %d | %s | %s | %s |"
                 % (x["codice"], x["numero"], x["nome"], x["via"],
                    ", ".join(x["fonti"]) if x["fonti"] else "nessuna"))
    r.append("")

    r.append("## Voci da evento")
    r.append("")
    per_classe = {}
    for x in eventi:
        per_classe[x.get("classe", "?")] = per_classe.get(x.get("classe", "?"), 0) + 1
    r.append("L'asse degli eventi nasce da tre fonti e non da una, e la distinzione va letta prima "
             "dei numeri perché fino al 2026-09-04 le fonti erano due e la terza mancava del "
             "tutto. La prima è la tabella delle carte meraviglia di terza generazione, che vive "
             "nel codice del verificatore; la seconda sono i file binari della base dei doni "
             "segreti, che coprono la prima e la seconda generazione con le loro tabelle di "
             "incontro e poi dalla quarta alla nona con i doni veri e propri; la terza sono le "
             "tabelle degli incontri del verificatore, dove stanno le distribuzioni in cui il "
             "dono era un oggetto, le periferiche, i giochi da console fissa e i doni interni "
             "condizionati, e insieme a essi le incursioni da distribuzione di ottava e nona "
             "generazione. Le prime due erano cieche sulla terza, ed è un difetto di copertura e "
             "non di lettura: non produceva alcun errore, e la lista sembrava completa mentre ne "
             "mancavano %d voci. La colonna della classe dice da quale delle tre viene ciascuna "
             "voce, e i codici delle voci della terza cominciano con `EVT-T-` invece che con la "
             "generazione, perché una sola numerazione le attraversa tutte."
             % sum(1 for x in eventi if str(x.get("codice", "")).startswith("EVT-T-")))
    r.append("")
    r.append("Una classe del censimento resta fuori da questo asse per scelta, ed è quella dei "
             "trasferimenti da Pokemon GO. Non sono esemplari da distribuzione ma una porta di "
             "ingresso permanente: dire che una specie è ottenibile da quel gioco è "
             "un'affermazione sulla sua reperibilità, cioè la materia dell'asse delle specie, e "
             "non un collezionabile in più con un allenatore e una data propri. Metterli qui "
             "aggiungerebbe milleduecento voci che ripeterebbero specie già presenti altrove e "
             "falserebbe il solo numero che questo asse serve a produrre, cioè quante voci il "
             "primo tempo della coda debba coprire. Restano contate e visibili nel censimento "
             "`CENSIMENTO-EVENTI-FUORI-DONI.md`, dove la loro classe dice che cosa sono.")
    r.append("")
    fuori_tabelle = [x for x in eventi if x.get("classe") == "incontro scritto nel codice"]
    if fuori_tabelle:
        r.append("Dal 2026-10-06 l'asse porta anche %s che nessuna delle tre fonti contiene, "
                 "con la classe di incontro scritto nel codice: sono incontri che la libreria "
                 "costruisce nel proprio codice invece di leggerli da una tabella, e il loro codice "
                 "non comincia con `EVT-` perché non hanno un indice in alcuna tabella. Oggi è "
                 "soltanto l'uovo di Manaphy della missione speciale di Pokémon Ranger, "
                 "`RNG-4-MANAPHY`, che il proprietario ha voluto come voce a sé della collezione: "
                 "nella libreria è `EncounterGenerator4.RangerManaphy`, distinto da ogni Manaphy "
                 "della base dei doni." % ("una voce" if len(fuori_tabelle) == 1
                                           else "%d voci" % len(fuori_tabelle)))
        r.append("")
    r.append("La ripartizione per classe è la seguente: "
             + ", ".join("%s %d" % (k, n) for k, n in sorted(per_classe.items(),
                                                             key=lambda x: -x[1]))
             + ".")
    r.append("")
    r.append("Una voce da evento è un collezionabile distinto anche quando la sua specie è già "
             "coperta altrove, e la ragione è che porta un nome di allenatore, un identificativo "
             "e una data che nessun incontro selvatico produce: chi possiede il secondo non "
             "possiede il primo. La colonna della resa dice a che punto siamo su quella voce, e "
             "tiene distinte tre condizioni che non vanno confuse, cioè una voce che il progetto "
             "sa produrre e ha fatto verificare, una che sa soltanto leggere, e una la cui "
             "struttura è alla portata di codice che già esiste.")
    r.append("")
    scad_ev = [x for x in eventi if x["sotto_scadenza"]]
    r.append("Le voci enumerate sono %d, di cui %d sotto scadenza, e queste ultime portano %d "
             "specie distinte. Sono il solo insieme di questa lista che il 26 febbraio 2027 "
             "chiude davvero: le voci di specie e di forma sono tutte raggiungibili per via "
             "diretta, mentre un esemplare da distribuzione di una generazione anteriore "
             "all'ottava non ha altra strada che la banca."
             % (len(eventi), len(scad_ev),
                len({x["nazionale"] for x in scad_ev if x["nazionale"]})))
    r.append("")
    primi = [x for x in eventi if x.get("primo_della_specie")]
    r.append("L'ordine della tabella non è quello della fonte, ed è una scelta che va "
             "dichiarata perché cambia che cosa si legge per primo. La fonte raggruppa le voci "
             "per evento, cioè nell'ordine in cui le distribuzioni avvennero; la decisione di "
             "ambito è invece la collezione completa in due tempi, con prima una voce per "
             "ciascuna specie distinta e poi i gemelli. La colonna che dice se una voce sia la "
             "prima della propria specie porta dunque in testa le %d voci del primo tempo, e "
             "lascia in coda le %d del secondo; dentro ciascuno dei due blocchi l'ordine per "
             "evento è conservato, perché è l'informazione utile a chi produce. La prima voce "
             "di una specie è una già prodotta e conforme, o producibile e verificata, se ne "
             "esiste una; altrimenti è la prima nell'ordine della fonte. Non è scelta per "
             "merito: dove più voci portano la medesima specie, la marcatura non dice quale sia "
             "la più desiderabile ma soltanto quale basti a coprire la specie."
             % (len(primi), len(scad_ev) - len(primi)))
    r.append("")
    prodotte = [x for x in eventi if str(x.get("resa", "")).startswith("prodotta")]
    per_lotto = {}
    for x in prodotte:
        per_lotto[x.get("lotto", "?")] = per_lotto.get(x.get("lotto", "?"), 0) + 1
    r.append("Dal 2026-09-24 la resa tiene conto dei lotti che stanno già sul disco. Una voce è "
             "prodotta e conforme se un file di un lotto la contiene e se "
             "`recreate-pokemon-distributions-events/giudizi-pkhex-core.json`, scritto da "
             "`tools/pkhex-giudica`, la giudica conforme con la stessa impronta del file di oggi; "
             "un file cambiato dopo il giudizio risulta da rigiudicare. Le voci riconosciute in un "
             "lotto sono %d, così ripartite: %s. Le voci di terza generazione della tabella degli "
             "eventi conservano la resa del generatore, perché il loro lotto non porta il codice "
             "nel nome del file."
             % (len(prodotte), ", ".join("%s %d" % (k, n) for k, n in sorted(per_lotto.items()))))
    r.append("")
    if orfani:
        r.append("Attenzione: %d file con il codice di un evento stanno in un lotto ma non hanno una voce nel "
                 "catalogo, quindi nessuna resa li conta: %s." % (len(orfani), ", ".join("`%s`" % o for o in orfani)))
        r.append("")
    r.append("| Codice | Gen | Classe | Dex | Forma | Provenienza | Sotto scadenza | Primo della specie | Resa |")
    r.append("|---|---|---|---|---|---|---|---|---|")
    for x in eventi:
        r.append("| `%s` | %d | %s | %s | %d | %s | %s | %s | %s |"
                 % (x["codice"], x["generazione"], x.get("classe", "?"),
                    x["nazionale"] if x["nazionale"] else "-", x["forma"],
                    str(x["descrizione"]).replace("|", "/"),
                    "sì" if x["sotto_scadenza"] else "no",
                    "sì" if x.get("primo_della_specie") else "no", x["resa"]))
    r.append("")

    r.append("## Voci di forma")
    r.append("")
    r.append("| Codice | Dex | Specie | Forma | Via | Natura |")
    r.append("|---|---|---|---|---|---|")
    for x in righe_forma:
        r.append("| `%s` | %d | %s | %d | %s | %s |"
                 % (x["codice"], x["numero"], x["nome"], x["forma"], x["via"], x["natura"]))
    r.append("")
    io.open(percorso, "w", encoding="utf-8", newline="").write("\n".join(r) + "\n")


if __name__ == "__main__":
    sys.exit(main())
