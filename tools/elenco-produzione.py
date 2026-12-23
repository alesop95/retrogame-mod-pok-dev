#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""L'elenco unico di produzione dei giri dedicati prima della chiusura di Bank, e quanti esemplari chiede.

Perché esiste
-------------
Le voci da produrre sono nate in quattro decisioni successive, ADR-108, ADR-109, ADR-110 e ADR-111, e ciascuna ha
il suo documento: le caselle in `COPERTURA-LOTTI.md`, le sfide in `SFIDE-BANK.md`, sfere e fiocchi nei due documenti
di ADR-110, gli assi da collezionista nel foglio «Bank Closing». Il proprietario ha chiesto il 2026-11-04 un elenco
solo, e ha posto la condizione che i posti di HOME bastino. Questo strumento mette insieme tutte le voci, toglie
quelle che le copie per HOME coprono già, e misura quanti esemplari servono.

Il conto degli esemplari è una stima, e si dichiara tale. Un esemplare solo chiude più voci quando i vincoli sono
compatibili: la stessa specie e forma, giochi d'origine che si intersecano, la stessa sfera o nessun vincolo di
sfera, lo stesso stato cromatico. Lo strumento fonde le voci per scelta golosa su questi soli vincoli; non chiede alla
libreria se la combinazione sia legale, quindi la stima può essere ottimista. Il tetto, cioè una voce un esemplare,
non lo è. Le voci che sono un incontro preciso (uno scambio in gioco, un dono, un esemplare della cartuccia, una
riga delle stelle o dei livelli minimi, il Fiocco Maestro) restano un esemplare ciascuna, e possono assorbire una
casella della stessa specie. Le mosse non hanno una specie: si assegnano dopo a un esemplare che le impari, e si
contano a parte, fra zero e una per mossa.

Le coperture degli assi sono misurate dove i dati delle copie lo permettono: l'origine sul gioco, gli scambi
sull'incontro di scambio, gli altri esemplari unici sul gioco e su un incontro non selvatico, i livelli minimi sul
livello. Il sesso e la forma per origine e le stelle del Master Dex non hanno un campo corrispondente nelle copie, e
si contano tutte da produrre, dichiarandolo.

Uso
---
    python tools/elenco-produzione.py            riepilogo
    python tools/elenco-produzione.py --scrivi   scrive pokedex-home-completo/ELENCO-PRODUZIONE.md e
                                                 _notes/lavoro/elenco-produzione.json
    python tools/elenco-produzione.py --check    esce con 1 se il documento non è allineato, senza scrivere niente
"""

import argparse
import collections
import csv
import importlib.util
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rigenera_sicuro  # noqa: E402

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LAVORO = os.path.join(RADICE, "_notes", "lavoro", "giudizi-copie")
ASSI = os.path.join(RADICE, "_notes", "fonti", "raccolte", "fogli-sfide-bank-2026-11-03", "assi")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "ELENCO-PRODUZIONE.md")
USCITA_JSON = os.path.join(RADICE, "_notes", "lavoro", "elenco-produzione.json")
POSTI_HOME = 9000
LOTTI = os.path.join(RADICE, "_notes", "lotti")
PROVE = os.path.join(RADICE, "_notes", "salvataggi", "prove", "per-home")
# Le copie scritte dalla produzione del 2026-11-04 e i rapporti della produzione: una voce e' chiusa anche quando il suo
# esemplare e' stato prodotto da tools/pkhex-produci-elenco e scritto in una di queste copie.
# Dal 2026-11-26 le copie non sono piu' un elenco fisso: tre dei quattro nomi di prima erano stati sostituiti dalle copie
# rifatte (oras-giro-5-carte-mn5, ultraluna-giro-2-fin7, luna-giappone-3), lo strumento li saltava in silenzio e la
# produzione gia' in HOME tornava «da produrre». Ora sono le copie di tutti i gruppi in HOME del giudizio corrente
# (`tools/in_home.py`), e un rapporto che manca ferma lo strumento.
def _copie_in_home():
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import in_home
    g = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    return [os.path.basename(os.path.dirname(c["copia"])) for c in g if c["gruppo"] in in_home.GRUPPI_IN_HOME]


COPIE_PRODUZIONE = _copie_in_home()
RAPPORTI_PRODUZIONE = ["lotto-elenco-produzione", "lotto-elenco-produzione/vc-rifatti", "lotto-elenco-produzione/vc-rifatti-2",
                       "lotto-elenco-produzione/giro-2", "lotto-elenco-produzione/giro-3", "lotto-elenco-produzione/giro-3-raichu",
                       "lotto-elenco-produzione/giro-4", "lotto-elenco-produzione/giro-5", "lotto-elenco-produzione/giro-6",
                       "lotto-elenco-produzione/giro-7", "lotto-elenco-produzione/giro-8", "lotto-elenco-produzione/giro-9",
                       "lotto-elenco-produzione/giro-9-giallo", "lotto-elenco-produzione/giro-10", "lotto-elenco-produzione/giro-12", "lotto-elenco-produzione/giro-14", "lotto-elenco-produzione/giro-15",
                       "lotto-livelli-minimi-hgss"]  # ADR-147: Electivire 15 e Magmortar 14 da HeartGold, per il giro 18
# ADR-106, tools/pkhex-conta-incontri: 2371 era il tetto degli statici ancora da fare il 2026-11-05; dal giro 10 sono nelle
# copie, quindi dal 2026-11-26 non si sommano una seconda volta alle copie fatte.
TETTO_STATICI = 0


def modulo(nome):
    spec = importlib.util.spec_from_file_location(nome.replace("-", "_"), os.path.join(RADICE, "tools", nome + ".py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


# I giochi del foglio, scritti come li scrive il foglio, nei codici di gioco delle copie.
CODICI = {"RBY": {"RD", "GN", "BU", "YW"}, "RB": {"RD", "GN", "BU"}, "RG": {"RD", "GN"}, "B": {"B"}, "W": {"W"},
          "Yellow": {"YW"}, "Y": {"YW"}, "Blue (Jp)": {"BU"}, "GSC": {"GD", "SI", "C"}, "GS": {"GD", "SI"},
          "G": {"GD"}, "Gold": {"GD"}, "Crystal": {"C"}, "C": {"C"}, "HGSS": {"HG", "SS"}, "HG": {"HG"}, "SS": {"SS"},
          "RSE": {"R", "S", "E"}, "RS": {"R", "S"}, "E": {"E"}, "Emerald": {"E"}, "FRLG": {"FR", "LG"}, "FR": {"FR"},
          "LG": {"LG"}, "ORAS": {"OR", "AS"}, "OR": {"OR"}, "AS": {"AS"}, "DPPt": {"D", "P", "Pt"}, "DP": {"D", "P"},
          "Pt": {"Pt"}, "BW": {"B", "W"}, "B2W2": {"B2", "W2"}, "BWB2W2": {"B", "W", "B2", "W2"},
          "BWB2W3": {"B", "W", "B2", "W2"}, "B2": {"B2"}, "W2": {"W2"}, "XY": {"X", "Y"}, "SM": {"SN", "MN"},
          "USUM": {"US", "UM"}, "SMUSUM": {"SN", "MN", "US", "UM"}, "US": {"US"}, "UM": {"UM"},
          "Colosseum": {"CXD"}, "XD: Gale of Darkness": {"CXD"}, "Dream Radar": {"B2", "W2"},
          # i dischi bonus di Colosseum consegnano i loro doni a Rubino e Zaffiro, non a Colosseum
          "Colosseum Bonus Disc": {"R", "S"}, "JP Colosseum Bonus Disc": {"R", "S"},
          "My Pokémon Ranch": {"D", "P", "Pt"}, "Battle Revolution": {"D", "P", "Pt"}}


def giochi_foglio(testo):
    """I codici di gioco di una cella del foglio, o None se la cella non vincola (Any) o non è riconosciuta."""
    testo = (testo or "").strip()
    if not testo or testo == "Any":
        return None
    if testo in CODICI:
        return set(CODICI[testo])
    out = set()
    for parte in testo.replace("+", " ").split():
        if parte in CODICI:
            out |= CODICI[parte]
    return out or None


def nota(testo, n):
    """Una nota del foglio, senza le formule e gli indirizzi d'immagine che il foglio vi incolla, tagliata a n caratteri."""
    testo = re.sub(r'=image\([^)]*\)|https?://\S+', "", testo or "", flags=re.I).strip()
    return testo[:n]


def id_scambio(testo):
    """L'ID dell'allenatore scritto nel foglio come «Ash/131017», o None se il foglio dice «random ID»."""
    m = re.search(r"/\s*(\d{1,6})\b", testo or "")
    return int(m.group(1)) if m else None


def num(x):
    try:
        return int(float(x))
    except (TypeError, ValueError):
        return None


def righe(nome):
    with open(os.path.join(ASSI, nome), encoding="utf-8") as f:
        return list(csv.reader(f))


def voce(categoria, testo, numero=None, forma_n=0, giochi=None, sfera=None, cromatico=None, unico=False,
         coperta=False, misurata=True, sesso=None, classe=None, livello_max=None, abilita=None):
    # classe, livello_max e abilita servono al generatore, tools/pkhex-produci-elenco: la classe d'incontro richiesta
    # (scambio o fisso), il livello più alto ammesso e l'abilità in inglese, come la scrive la libreria.
    return {"categoria": categoria, "voce": testo, "numero": numero, "forma_n": forma_n,
            "giochi": sorted(giochi) if giochi else None, "sfera": sfera, "cromatico": cromatico, "sesso": sesso,
            "unico": unico, "coperta": coperta, "misurata": misurata, "classe": classe, "livello_max": livello_max,
            "abilita": abilita}


def raccogli():
    cop = modulo("copertura-lotti")
    sfi = modulo("sfide-bank")
    fes = modulo("fiocchi-e-sfere-prima-di-bank")
    attese = json.load(open(cop.ATTESE, encoding="utf-8"))
    # Dal 2026-12-07 gli esemplari in HOME sono quelli di `tools/in_home.py`, non i gruppi il cui nome comincia per HOME:
    # quel filtro lasciava fuori RIDATA1 e RIDATA2, che portano i sostituti delle 996 voci da liberare, e dopo la
    # liberazione avrebbe dato 35 voci «da produrre» che invece sono in HOME (misurato con HOME_SIMULA_LIBERATI).
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import in_home
    copie = [x for _, x in in_home.esemplari_in_home(json.load(open(cop.COPIE, encoding="utf-8"))["copie"])]
    nomi = {v["numero"]: v["specie"] for v in attese if v["forma_n"] == 0}
    nomi_forma = {(v["numero"], v["forma_n"]): v["forma"] for v in attese}
    home = {(x["numero"], x["forma_n"]) for x in copie}
    voci = []

    # ADR-109: le caselle fino alla settima generazione che le copie non coprono.
    for v in attese:
        if cop.escluso(v["numero"], v["forma_n"]):
            continue
        if (v["numero"], v["forma_n"]) not in home:
            voci.append(voce("caselle", "casella %s%s" % (v["specie"], " " + v["forma"] if v["forma_n"] else ""),
                             v["numero"], v["forma_n"]))

    # ADR-108: le sfide di HOME che dipendono da Bank, una voce per specie mancante con l'origine richiesta.
    for t in sfi.SFIDE:
        testo, specie, giochi, cromatico = t[:4]
        forme = t[5] if len(t) > 5 else None
        eventi = t[6] if len(t) > 6 else None
        for n in specie:
            if not any(sfi.soddisfa(x, n, giochi, cromatico, forme, eventi) for x in copie):
                voci.append(voce("sfide", "%s, per «%s»" % (nomi.get(n, n), testo), n, 0, giochi,
                                 cromatico=True if cromatico else None, unico=bool(eventi)))

    # ADR-108: i cromatici bloccati, ottenibili solo da Bank.
    for n in (151, 251, 327, 772, 804):
        if not any(x["numero"] == n and x["cromatico"] for x in copie):
            voci.append(voce("cromatici", "%s cromatico" % nomi.get(n, n), n, 0, cromatico=True))
    # Dal video `yyIa9611uZk`, trascritto in locale il 2026-11-04: cromatici che il video dà bloccati dietro Bank e che le
    # copie non hanno. Il video non dice se siano legali; la libreria lo decide prima della produzione.
    for n in (386, 490, 491):
        if not any(x["numero"] == n and x["cromatico"] for x in copie):
            voci.append(voce("cromatici", "%s cromatico, dal video yyIa9611uZk, legalità da verificare con la libreria"
                             % nomi.get(n, n), n, 0, cromatico=True))

    # ADR-110: le abilità registrabili solo da Bank.
    for n, f, ab in ((74, 1, "Galvanize"), (88, 1, "Power of Alchemy")):
        if not any(x["numero"] == n and x["forma_n"] == f and x.get("abilita_en") == ab for x in copie):
            voci.append(voce("abilità", "%s di Alola con %s" % (nomi.get(n, n), ab), n, f, abilita=ab))

    # ADR-110: le combinazioni di specie e sfera perse dall'eredità e quelle precise del foglio.
    sfere = json.load(open(fes.SFERE, encoding="utf-8"))
    nelle = {(x["numero"], x["forma_n"], x["sfera"]) for x in copie}
    for v in sfere["voci"]:
        for s in v["sfere_perse"]:
            if (v["numero"], v["forma_n"], s) not in nelle:
                voci.append(voce("sfere", "%s%s in %s" % (v["specie"], " " + v["forma"] if v["forma_n"] else "", s),
                                 v["numero"], v["forma_n"], sfera=s))
    for n, nome, crom, s, gioco in fes.COPPIE_FOGLIO:
        if not any(x["numero"] == n and x["sfera"] == s and x["cromatico"] == crom for x in copie):
            voci.append(voce("coppie precise", "%s%s in %s, da %s" % (nome, " cromatico" if crom else "", s, gioco),
                             n, 0, sfera=s, cromatico=crom, unico=True))

    # Dal post r/BankBallExchange 1vsgu6l, letto il 2026-11-04: tre mitici si catturano, nel loro gioco, in qualunque sfera
    # che il giocatore lancia, e dopo Bank quelle coppie non arrivano più. La misura per eredità non li vede, perché non si
    # allevano. Una voce per sfera del gioco, tolte quelle che le copie o il foglio coprono già.
    G3 = ["Master Ball", "Ultra Ball", "Mega Ball", "Poké Ball", "Rete Ball", "Sub Ball", "Minor Ball", "Bis Ball",
          "Timer Ball", "Chic Ball", "Premier Ball"]
    G4 = G3 + ["Scuro Ball", "Cura Ball", "Velox Ball"]
    gia = {(n, s_) for n, _, crom, s_, _ in fes.COPPIE_FOGLIO if not crom}
    for n, giochi_, sfere_, dove in ((151, {"E"}, G3, "Smeraldo"), (491, {"D", "P", "Pt"}, G4, "Diamante, Perla e Platino"),
                                    (494, {"B", "W"}, G4, "Nero e Bianco")):
        for s_ in sfere_:
            if (n, s_) in gia or any(x["numero"] == n and x["sfera"] == s_ and x["gioco"] in giochi_ for x in copie):
                continue
            voci.append(voce("sfere dei mitici", "%s in %s, da %s" % (nomi.get(n, n), s_, dove), n, 0, giochi_, sfera=s_,
                             cromatico=False, unico=True))

    # ADR-110: il Fiocco Maestro, da una delle 18 specie Ombra che arrivano in tutti i giochi con fiocchi.
    voci.append(voce("Fiocco Maestro", "Fiocco Maestro da una specie Ombra di Colosseum o XD, `FIOCCHI-PRIMA-DI-BANK.md`",
                     None, None, {"CXD"}, unico=True))

    # ADR-110: gli esemplari conformi della cartuccia originale di Smeraldo.
    cart = json.load(open(os.path.join(LAVORO, "cartucce-originali.json"), encoding="utf-8"))["copie"]
    for c in cart:
        if c["gruppo"] != "SMERALDO":
            continue
        for x in c["esemplari"]:
            if x["conforme"]:
                voci.append(voce("Smeraldo", "%s della cartuccia, box %d posto %d" % (x["specie"], x["box"], x["posto"]),
                                 x["numero"], x["forma_n"], {"E"}, unico=True))

    # ADR-111: i sei assi del foglio «Bank Closing».
    def presente(n, giochi, cond=lambda x: True):
        return any(x["numero"] == n and (giochi is None or x["gioco"] in giochi) and cond(x) for x in copie)

    for r in righe("asse-origine.csv"):
        n = num(r[4]) if len(r) > 8 else None
        if n:
            g = giochi_foglio(r[8])
            voci.append(voce("asse origine", "%s con origine %s" % (nomi.get(n, r[5]), r[8]), n, 0, g,
                             coperta=presente(n, g)))
    # Il sesso e la forma regionale si misurano sulle copie; le altre forme del foglio sono scritte in inglese e non
    # hanno un numero di forma, quindi restano voci a sé, non misurate.
    for r in righe("asse-sesso-forma-origine.csv"):
        n = num(r[4]) if len(r) > 9 else None
        if not n:
            continue
        g = giochi_foglio(r[8])
        testo = "%s %s, origine %s" % (nomi.get(n, r[5]), nota(r[9], 60) or "forma", r[8])
        if r[9] in ("♂", "♀"):
            sx = "M" if r[9] == "♂" else "F"
            voci.append(voce("asse sesso e forma", testo, n, 0, g, sesso=sx,
                             coperta=presente(n, g, lambda x: x["sesso"] == sx)))
        elif r[9] == "Alolan Form":
            voci.append(voce("asse sesso e forma", testo, n, 1, g, coperta=presente(n, g, lambda x: x["forma_n"] == 1)))
        else:
            voci.append(voce("asse sesso e forma", testo, n, None, g, unico=True, misurata=False))
    for r in righe("asse-scambi-altro-ot.csv"):
        n = num(r[2]) if len(r) > 6 else None
        if n:
            g = giochi_foglio(r[1])
            if g and "CXD" in g:  # i doni dei dischi bonus di Colosseum arrivano in Rubino e Zaffiro
                g = g | {"R", "S"}
            # lo Shellos che il Ranch regala e' del Mare Est (EncounterTrade4RanchGift, Form = 1): ne nasce un Gastrodon Est
            voci.append(voce("asse scambi", "%s «%s» di %s, %s" % (nomi.get(n, r[3]), r[5], r[6], r[1]), n, 1 if (n == 423 and "Ranch" in r[1]) else 0, g,
                             unico=True, classe="scambio",
                             # coperta se una copia ha lo scambio in gioco, oppure lo stesso allenatore con lo stesso ID,
                             # che e' il caso dei doni con allenatore fisso, come l'Ash-Greninja della demo
                             coperta=presente(n, g, lambda x: "Trade" in x.get("evento", ""))
                             or (id_scambio(r[6]) is not None and any(x["numero"] == n and x["id"] == id_scambio(r[6]) for x in copie))))
    # I nomi che il foglio scrive in inglese diversamente dalla tabella, e i gruppi di starter, che valgono tre voci.
    ALIAS = {"Type:Null": [772], "Type: Null": [772], "Wobbuffett": [202], "Kanto starters": [1, 4, 7],
             "Johto starters": [152, 155, 158], "Hoenn starters": [252, 255, 258], "Sinnoh starters": [387, 390, 393],
             "Unova starters": [495, 498, 501]}
    for r in righe("asse-altri-unici.csv")[1:]:
        if len(r) > 5 and r[4] and r[4] != "Games" and r[1].strip() in ALIAS:
            g = giochi_foglio(r[4])
            for n in ALIAS[r[1].strip()]:
                voci.append(voce("asse altri unici", "%s (%s), %s: %s" % (r[1], nomi.get(n, n), r[4], nota(r[5], 80)), n, 0, g,
                                 unico=True, classe="non-uovo", coperta=presente(n, g, lambda x: not x.get("evento", "").startswith("Wild"))))
    for r in righe("asse-altri-unici.csv")[1:]:
        if len(r) > 5 and r[4] and r[4] != "Games" and r[1].strip() not in ALIAS:
            nome = r[1].split(" x")[0].strip()
            n = num(r[0]) or next((k for k, v in nomi.items() if v == nome), None)
            # il foglio scrive a volte altro testo accanto al nome, «Dialga/Palkia/Giratina» o «Pinsir x3»: si prende la
            # prima specie il cui nome compare come parola
            if not n:
                n = next((k for k, v in sorted(nomi.items()) if re.search(r"(?<![A-Za-z])" + re.escape(v) + r"(?![a-z])", r[1])), None)
            g = giochi_foglio(r[4])
            voci.append(voce("asse altri unici", "%s, %s: %s" % (r[1], r[4], nota(r[5], 80)), n, None, g, unico=True,
                             classe="non-uovo",
                             coperta=bool(n) and presente(n, g, lambda x: not x.get("evento", "").startswith("Wild"))))
    for r in righe("asse-stelle-master-dex.csv"):
        n = num(r[4]) if len(r) > 11 else None
        if n:
            gs = giochi_foglio(r[8])
            if gs and "CXD" in gs:  # i doni di Colosseum, come Ho-Oh del Monte Battaglia, arrivano anche in Rubino e Zaffiro
                gs = gs | {"R", "S"}
            voci.append(voce("asse stelle", "%s, %s, %s: %s" % (nomi.get(n, r[5]), r[11], r[8], nota(r[9], 70)), n, 0,
                             gs, unico=True, misurata=False))
    for r in righe("asse-livelli-minimi.csv"):
        n = num(r[0]) if len(r) > 5 else None
        if n:
            g = giochi_foglio(r[4])
            lv = num(r[5]) or 100
            # Correzioni misurate il 2026-11-05 (`_notes/lavoro/livelli-minimi-2026-11-05.md`, ADR-116): in Ultrasole e
            # Ultraluna ogni Raticate selvatico e' di Alola; i Prati Ondulati con la pioggia sono di Spada, non di Rubino
            # Omega, quindi Nuzleaf e Shiftry di livello 7 sono voci per Switch
            forma_lm = 1 if (n == 20 and "USUM" in r[4]) else 0
            # Correzione misurata il 2026-11-26 (ADR-147): l'Electabuzz di livello 15 e il Magmar di livello 14 sono
            # selvatici di HeartGold e SoulSilver (Percorso 10 e luogo 206 della libreria), non di DPPt; il foglio scrive
            # DPPt perche' Electivire e Magmortar nascono da un'evoluzione per scambio di quarta generazione. La misura
            # del 2026-11-05 aveva letto le sole tabelle di DPPt e le aveva dichiarate impossibili.
            if n in (466, 467) and g == CODICI["DPPt"]:
                g = CODICI["DPPt"] | CODICI["HGSS"]
            gioco_lm = "SwSh (Rolling Fields; il foglio scrive %s)" % r[4].strip() if "Rolling Fields" in r[7] or (n == 275 and lv == 7) else r[4]
            voci.append(voce("asse livelli minimi", "%s al livello %s, %s" % (nomi.get(n, r[1]), r[5], gioco_lm), n, forma_lm, g,
                             unico=True, livello_max=lv, coperta=presente(n, g, lambda x: x["livello"] <= lv)))

    # ADR-116, decisione del proprietario del 2026-11-05: per ogni voce che si chiude evolvendo su Switch un Pokemon nato
    # prima di Bank, un esemplare in piu' della pre-evoluzione, dedicato all'evoluzione, cosi' che l'altro resti com'e'.
    # (voce per Switch, numero della pre-evoluzione, giochi come li scrive il foglio, livello massimo, classe)
    for testo, n, gs, lv, classe in [
            ("Annihilape «» di Curtis/54118, BWB2W2", 57, "BWB2W2", None, "scambio"),
            ("Kingambit «Pierce» di Punky/03447, XY", 625, "XY", None, "scambio"),
            ("Kleavor, Bronze, RBY: ★27", 123, "RBY", None, None),
            ("Annihilape, Bronze, RBY: ★28", 57, "RBY", None, None),
            ("Wyrdeer, Bronze, GSC: ★40", 234, "GSC", None, None),
            ("Ursaluna, Bronze, GSC: ★41", 217, "GSC", None, None),
            ("Farigiraf, Bronze, GSC: ★42", 203, "GSC", None, None),
            ("Dudunsparce, Bronze, GSC: ★43", 206, "GSC", None, None),
            ("Dudunsparce, Platinum, GSC: ★3: forma a tre segmenti", 206, "GSC", None, None),
            ("Mr. Rime, Bronze, DPPt: ★54", 439, "DPPt", None, None),
            ("Kingambit, Bronze, BWB2W2: ★82", 625, "BWB2W2", None, None),
            ("Crobat al livello 10.0, Pt + PLA", 42, "Pt", 10, None),
            ("Magnezone al livello 5.0, C+RB+SwSh-IoA", 81, "C", 5, None),
            ("Ursaluna al livello 25.0, Crystal + PLA", 217, "Crystal", 25, None)]:
        voci.append(voce("pre-evoluzioni per Switch", "pre-evoluzione da evolvere su Switch per: " + testo, n, 0,
                         giochi_foglio(gs), unico=True, classe=classe, livello_max=lv, coperta=False))

    # ADR-110: le mosse che esistono fino alla settima generazione e che nessuna copia conosce.
    mosse = json.load(open(os.path.join(LAVORO, "mosse-fino-gen7-mancanti.json"), encoding="utf-8"))["mancanti_fino_gen7"]
    return voci, mosse, nomi, nomi_forma


def forma_unown(voci):
    """La forma di Unown scritta nel testo del foglio, «S Form» o «? Form», come numero di forma della libreria."""
    for v in voci:
        m = re.search(r"\b([A-Z!?]) Form\b", v["voce"]) if v["numero"] == 201 else None
        if m:
            v["forma_n"] = "ABCDEFGHIJKLMNOPQRSTUVWXYZ!?".index(m.group(1))
            v["unico"] = True


def prodotte():
    """Le voci e le mosse chiuse dalla produzione: prodotte conformi e scritte in una copia, lette dai rapporti."""
    scritti = set()
    for c in COPIE_PRODUZIONE:
        p = os.path.join(PROVE, c, "main.rapporto.json")
        if not os.path.exists(p):
            raise SystemExit("rapporto della copia assente: %s" % p)
        scritti |= {v["origine"] for v in json.load(open(p, encoding="utf-8"))["voci"]}
    voci, mosse = set(), set()
    for rel in RAPPORTI_PRODUZIONE:
        p = os.path.join(LOTTI, rel, "rapporto.json")
        if not os.path.exists(p):
            continue
        for x in json.load(open(p, encoding="utf-8"))["esiti"]:
            if x.get("esito") != "conforme":
                continue
            chiave = "/".join(t for t in (rel, x.get("cartella"), x["file"]) if t)
            if chiave in scritti:
                voci |= set(x["voci"])
    p = os.path.join(LOTTI, "lotto-mosse-produzione", "rapporto.json")
    if os.path.exists(p):
        for x in json.load(open(p, encoding="utf-8"))["esiti"]:
            if x.get("esito") == "conforme" and "lotto-mosse-produzione/%s/%s" % (x["cartella"], x["file"]) in scritti:
                mosse |= set(x["mosse"])
    p = os.path.join(LOTTI, "lotto-smeraldo-cartuccia", "rapporto.json")
    if os.path.exists(p):
        for x in json.load(open(p, encoding="utf-8"))["voci"]:
            if x.get("file") and "lotto-smeraldo-cartuccia/" + x["file"] in scritti:
                voci.add("%s della cartuccia, box %d posto %d" % (x["specie"], x["box"], x["posto"]))
    return voci, mosse, len(scritti)


def compatibili(a, b):
    if a["numero"] != b["numero"] or a["forma_n"] != b["forma_n"] or a["numero"] is None:
        return False
    if a["giochi"] and b["giochi"] and not set(a["giochi"]) & set(b["giochi"]):
        return False
    if a["sfera"] and b["sfera"] and a["sfera"] != b["sfera"]:
        return False
    if a["cromatico"] is not None and b["cromatico"] is not None and a["cromatico"] != b["cromatico"]:
        return False
    if a.get("sesso") and b.get("sesso") and a["sesso"] != b["sesso"]:
        return False
    return True


def fondi(voci):
    """Scelta golosa: prima gli incontri precisi, ciascuno un esemplare; poi le altre voci, ciascuna nel primo
    esemplare compatibile o in uno nuovo. Un incontro preciso assorbe solo voci senza vincolo di sfera né di cromatico."""
    esemplari = []
    for v in sorted(voci, key=lambda v: not v["unico"]):
        for e in esemplari:
            if e["unico"] and v["unico"]:
                continue
            if e["unico"] and (v["sfera"] or v["cromatico"]):
                continue
            if compatibili(e, v):
                e["voci"].append(v["voce"])
                for k in ("giochi", "sfera", "cromatico", "sesso", "abilita"):
                    if v[k] and not e[k]:
                        e[k] = v[k]
                if e["giochi"] and v["giochi"]:
                    e["giochi"] = sorted(set(e["giochi"]) & set(v["giochi"]))
                break
        else:
            esemplari.append(dict(v, voci=[v["voce"]]))
    return esemplari


def confronta_o_scrivi(percorso, testo, check, comando, schema=None):
    """Con --check confronta senza scrivere; altrimenti scrive con rigenera_sicuro.

    Aggiunto il 2026-12-23 nell'audit dei controlli: il documento dice in testa che si rigenera,
    ma nessun controllo se ne accorgeva quando nessuno lo rigenerava. Il --check rifà il testo
    come la scrittura, lo confronta con il file sul disco ed esce con 1 se diverge, dicendo come
    si rigenera; la scrittura archivia prima la versione precedente.
    """
    rel = os.path.relpath(percorso, RADICE)
    if check:
        vecchio = None
        if os.path.exists(percorso):
            with open(percorso, "rb") as f:
                vecchio = f.read().decode("utf-8").replace("\r\n", "\n")
        if vecchio == testo:
            print("allineato: " + rel)
            return 0
        print("disallineato: %s; si rigenera con: python %s" % (rel, comando))
        if vecchio is not None:
            print(rigenera_sicuro.avviso(percorso, vecchio, testo, schema))
        return 1
    if rigenera_sicuro.scrivi(percorso, testo, schema=schema):
        return 1
    print("scritto " + rel)
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scrivi", action="store_true")
    p.add_argument("--check", action="store_true", help="confronta il documento generato senza scrivere niente")
    a = p.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    voci, mosse, nomi, nomi_forma = raccogli()
    forma_unown(voci)
    fatte, mosse_fatte, scritti = prodotte()
    for v in voci:
        if v["voce"] in fatte:
            v["coperta"], v["prodotta"] = True, True
        # ADR-110: cio' che esiste solo su Switch non va nei lotti di Bank. Sono le specie oltre la 809, Meltan e Melmetal,
        # che nascono solo da GO e da Let's Go, e le voci del foglio che nominano un gioco per Switch per l'evoluzione:
        # nei lotti c'e' la pre-evoluzione con l'origine giusta, e l'evoluzione si fa su Switch dopo Bank.
        elif not v["coperta"] and v["categoria"] != "pre-evoluzioni per Switch" and ((v["numero"] or 0) > 809 or v["numero"] in (808, 809)
                                   or re.search(r"\bPLA\b|SwSh|LGPE|Gigantamax", v["voce"])):
            v["switch"] = True
    mosse = [m for m in mosse if m not in mosse_fatte]
    copie_fatte = sum(len(c["esemplari"]) for c in json.load(open(modulo("copertura-lotti").COPIE, encoding="utf-8"))["copie"])
    per = collections.OrderedDict()
    for v in voci:
        c = per.setdefault(v["categoria"], {"totale": 0, "coperte": 0, "non_misurate": 0})
        c["totale"] += 1
        c["coperte"] += bool(v["coperta"])
        c["non_misurate"] += not v["misurata"]
    da = [v for v in voci if not v["coperta"] and not v.get("switch")]
    su_switch = [v for v in voci if v.get("switch")]
    esemplari = fondi(da)
    tetto = len(da) + len(mosse)
    stima = len(esemplari)
    print("voci: %d, coperte dalle copie per HOME: %d, da produrre: %d; mosse senza specie: %d" %
          (len(voci), len(voci) - len(da), len(da), len(mosse)))
    for k, c in per.items():
        print("  %-20s totale %4d  coperte %4d  da produrre %4d%s" % (k, c["totale"], c["coperte"], c["totale"] - c["coperte"],
              ("  (%d senza misura possibile)" % c["non_misurate"]) if c["non_misurate"] else ""))
    print("esemplari: stima con fusione %d, tetto senza fusione %d (con le mosse a uno per mossa)" % (stima, tetto))
    for nome, n in (("stima", stima), ("tetto", tetto)):
        tot = copie_fatte + TETTO_STATICI + n
        print("posti di HOME, %s: %d copie + %d statici + %d = %d su %d, restano %d" %
              (nome, copie_fatte, TETTO_STATICI, n, tot, POSTI_HOME, POSTI_HOME - tot))
    if not (a.scrivi or a.check):
        return 0
    # il JSON di lavoro sotto _notes/ non è tracciato e serve agli strumenti di produzione: il --check non lo scrive
    if a.scrivi:
        os.makedirs(os.path.dirname(USCITA_JSON), exist_ok=True)
        with open(USCITA_JSON, "w", encoding="utf-8", newline="\n") as f:
            json.dump({"voci": voci, "mosse": mosse, "esemplari": esemplari}, f, ensure_ascii=False, indent=1)
    r = ["# L'elenco unico di produzione prima della chiusura di Bank", "",
         "> Documento generato da `tools/elenco-produzione.py --scrivi`. Non si modifica a mano: si rigenera dopo ogni copia "
         "nuova e dopo ogni decisione che aggiunge voci. Mette insieme le voci di ADR-108, ADR-109, ADR-110 e ADR-111, toglie "
         "quelle che le copie per HOME coprono già (`tools/pkhex-elenco-copie`, PKHeX 26.10.18) e stima quanti esemplari "
         "servono. Lo stato di ciascuna voce e il suo perché stanno nei documenti di dettaglio citati in "
         "`DA-PORTARE-PRIMA-DI-BANK.md`; qui sta l'elenco da produrre.", "",
         "## Il conto", "",
         "| Categoria | Voci | Coperte dalle copie per HOME | Da produrre |", "|---|---|---|---|"]
    for k, c in per.items():
        cop = ("%d, e %d voci senza misura possibile" % (c["coperte"], c["non_misurate"])) if c["non_misurate"] else c["coperte"]
        r.append("| %s | %d | %s | %d |" % (k, c["totale"], cop, c["totale"] - c["coperte"]))
    r.append("| mosse senza specie | %d | 0 | %d, da assegnare a un esemplare che le impari |" % (len(mosse), len(mosse)))
    r += ["", "Voci da produrre: %d, più %d mosse. Esemplari stimati con la fusione delle voci compatibili: %d. Tetto, una "
          "voce un esemplare e una mossa un esemplare: %d. La stima non chiede alla libreria se una fusione sia legale, e "
          "può quindi essere ottimista; il tetto non lo è." % (len(da), len(mosse), stima, tetto), "",
          "I posti di HOME sono %d. Con le %d copie già fatte e il tetto di %d statici di ADR-106, che si sovrappone in parte "
          "agli altri esemplari unici e alle sfide, la stima porta a %d posti e il tetto a %d. Restano rispettivamente %d e "
          "%d posti per il lavoro su Switch dopo Bank." % (POSTI_HOME, copie_fatte, TETTO_STATICI,
                                                          copie_fatte + TETTO_STATICI + stima, copie_fatte + TETTO_STATICI + tetto,
                                                          POSTI_HOME - copie_fatte - TETTO_STATICI - stima,
                                                          POSTI_HOME - copie_fatte - TETTO_STATICI - tetto), "",
          "Le coperture degli assi sono misurate sul gioco d'origine, sull'incontro di scambio, su un incontro non selvatico, "
          "sul livello, sul sesso e sulla forma di Alola, secondo l'asse. Le altre forme dell'asse del sesso e della forma, "
          "scritte in inglese nel foglio, e le stelle del Master Dex non hanno un campo corrispondente nelle copie e sono "
          "contate tutte da produrre.", "",
          "## Gli esemplari da produrre, con le voci che ciascuno chiude", "",
          "| Specie | Forma | Giochi d'origine | Sfera | Cromatico | Voci chiuse |", "|---|---|---|---|---|---|"]
    for e in sorted(esemplari, key=lambda e: (e["numero"] or 9999, e["forma_n"] or 0)):
        nome = nomi.get(e["numero"], "da scegliere") if e["numero"] else "da scegliere"
        forma = nomi_forma.get((e["numero"], e["forma_n"]), "") if e["forma_n"] else ""
        r.append("| %s | %s | %s | %s | %s | %s |" % (
            ("%d %s" % (e["numero"], nome)) if e["numero"] else nome, forma, ", ".join(e["giochi"] or []) or "qualunque",
            e["sfera"] or "", "sì" if e["cromatico"] else "", "; ".join(x.replace("|", "/") for x in e["voci"])))
    r += ["", "## Le voci che si completano su Switch, dopo Bank (ADR-110)", "",
          "Esistono solo nei giochi per Switch, o la voce del foglio chiede un'evoluzione che si fa solo lì: nei lotti c'è la "
          "pre-evoluzione con l'origine giusta, e l'evoluzione si fa su Switch. Sono %d:" % len(su_switch), ""]
    r += ["- %s" % v["voce"].replace("\n", " ") for v in su_switch]
    r += ["", "## Le mosse che su 3DS non si imparano", "", ", ".join(mosse) + "."]
    return confronta_o_scrivi(USCITA, "\n".join(r) + "\n", a.check, "tools/elenco-produzione.py --scrivi",
                              schema=r"^#{1,6} ")


if __name__ == "__main__":
    sys.exit(main())
