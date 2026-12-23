"""L'elenco unico di ciò che deve ancora passare da Bank, senza doppioni, con la fonte di ogni voce (ADR-161, ADR-162).

Perché esiste. Il 2026-12-02 la prova con fonti indipendenti ha prodotto sei misure che si sovrappongono: lo stesso
fossile di Rubino e Zaffiro, per esempio, manca sia nelle decompilazioni sia nel foglio di greenpangolin17. Il verdetto
del controllo prima di Bank le somma; questo strumento le fonde in un elenco di esemplari da produrre, una voce per
esemplare, e dice per ciascuna da quali fonti viene. È l'elenco da cui si produce il giro 20.

Regola delle famiglie. Le misure danno due esiti, per gioco esatto e per famiglia di giochi (Rubino e Zaffiro, Diamante,
Perla e Platino, Nero e Bianco, Sole, Luna, Ultrasole e Ultraluna...). Il progetto ha sempre chiesto un esemplare per
famiglia; l'elenco principale segue quella regola, e le voci in più che chiederebbe il gioco esatto stanno in una
sezione a parte, da decidere dal proprietario.

Regola per versione e misura per cartuccia (ADR-163, 2026-12-03). Il proprietario ha scelto il gioco esatto: il giro 20
è l'elenco per famiglia più le voci in più per versione del gioco (Platino distinto da Diamante e Perla, Smeraldo da
Rubino e Zaffiro, Ultrasole e Ultraluna da Sole e Luna, Nero 2 e Bianco 2 da Nero e Bianco). La stessa regola portata
alla singola cartuccia (Rubino distinto da Zaffiro, Diamante da Perla) si misura qui con il campo `cartucce_mancanti`
delle misure di origine, una voce per coppia voce-cartuccia: non sta nello spazio libero di HOME ed è una decisione
aperta del proprietario, quindi resta una misura e non entra nel giro 20.

Fuori dall'elenco, dichiarati: i simboli d'origine per specie (asse non adottato, da decidere), le voci non
rappresentabili in HOME, gli starter evoluti della demo di Rubino Omega e Zaffiro Alpha (la libreria non ha un incontro
che li renda legali), Arceus di Platino (il Flauto Azzurro non è mai stato distribuito).

Uso:  python tools/elenco-giro20.py [--scrivi | --check]
"""
import argparse
import collections
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, QUI)
import rigenera_sicuro  # noqa: E402
DATI = os.path.join(RADICE, "pokedex-home-completo", "data")
USCITA = os.path.join(DATI, "giro20-elenco.json")
FAMIGLIA = {"RD": "RBY", "GN": "RBY", "BU": "RBY", "YW": "RBY", "GD": "GSC", "SI": "GSC", "C": "GSC", "R": "RS", "S": "RS", "E": "E",
            "FR": "FRLG", "LG": "FRLG", "CXD": "CXD", "D": "DPPt", "P": "DPPt", "Pt": "DPPt", "HG": "HGSS", "SS": "HGSS", "B": "BW", "W": "BW",
            "B2": "B2W2", "W2": "B2W2", "X": "XY", "Y": "XY", "OR": "ORAS", "AS": "ORAS", "SN": "SMUSUM", "MN": "SMUSUM", "US": "SMUSUM", "UM": "SMUSUM"}
NOMI_FAMIGLIA = {"Red/Blue": "RBY", "Pocket Monsters Blue (JPN)": "RBY", "Yellow": "RBY", "Gold/Silver": "GSC", "Crystal": "GSC",
                 "Ruby/Sapphire": "RS", "Emerald": "E", "Firered/Leafgreen": "FRLG", "Heartgold/Soulsilver": "HGSS", "Black/White": "BW",
                 "Black 2/White 2": "B2W2", "Sun/Moon": "SMUSUM", "Ultra Sun/Ultra Moon": "SMUSUM", "Rubino e Zaffiro": "RS", "Smeraldo": "E",
                 "Platino": "DPPt", "HeartGold e SoulSilver": "HGSS", "Rosso Fuoco e Verde Foglia": "FRLG", "Colosseum": "CXD"}
VERSIONE_FAMIGLIA = {"D": "DPPt", "P": "DPPt", "Pt": "DPPt", "DP": "DPPt", "DPPt": "DPPt", "B": "BW", "W": "BW", "BW": "BW", "B2": "B2W2",
                     "W2": "B2W2", "B2W2": "B2W2", "X": "XY", "Y": "XY", "XY": "XY", "OR": "ORAS", "AS": "ORAS", "ORAS": "ORAS", "SN": "SMUSUM",
                     "MN": "SMUSUM", "SM": "SMUSUM", "US": "SMUSUM", "UM": "SMUSUM", "USUM": "SMUSUM"}


def tipo(cat):
    c = (cat or "").lower()
    return "scambio" if "trade" in c or c == "scambio" else ("uovo" if "egg" in c or c == "uovo" else "dono o fisso")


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
    p.add_argument("--check", action="store_true", help="confronta il file generato senza scriverlo")
    a = p.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    carica = lambda n: json.load(open(os.path.join(DATI, n), encoding="utf-8"))
    voci = collections.OrderedDict()
    esatto = collections.OrderedDict()

    def aggiungi(dest, chiave, descr, fonte):
        v = dest.setdefault(chiave, {"voce": descr, "fonti": []})
        if fonte not in v["fonti"]:
            v["fonti"].append(fonte)

    for x in carica("condizionati-in-home.json")["voci"]:
        if x["stato"] == "mancante":
            aggiungi(voci, ("traccia", x["numero"], x["forma_n"], x["generazione"], x["chiave"], tuple(x["luoghi"][:1])),
                     "%s, generazione %d, %s (%s)" % (x["specie"], x["generazione"], x["criterio"], x["chiave"] if x["criterio"] == "casella" else ", ".join(x["luoghi"][:2])),
                     "incontri con traccia unica")
    # Il controllo incrociato sul censimento in CSV (quarta e quinta generazione) vede anche le aree con una specie sola,
    # che la misura della libreria non elenca: in quinta generazione il luogo resta nell'esemplare e in HOME, quindi una
    # voce di luogo scoperta è un esemplare da portare (Litwick della Torre Cielo e Golett della Torre Dragospira, trovati
    # il 2026-12-07). In quarta il trasferimento riscrive il luogo e la voce di luogo non è rappresentabile.
    # Le voci di casella del censimento e quelle di luogo già elencate dalla misura della libreria (stessa specie e stesso
    # luogo) sono lo stesso esemplare con un'altra chiave: si aggiungono solo le altre, per non contarle due volte.
    QUINTA = {"Nero", "Bianco", "Nero 2", "Bianco 2"}
    gia = {(x["numero"], l) for x in carica("condizionati-in-home.json")["voci"] if x["stato"] == "mancante" for l in x["luoghi"]}
    for x in carica("condizionati-in-home.json").get("controllo_incrociato_csv_quarta_quinta", []):
        if not x["coperta"] and x["tipo"] == "luogo" and set(x["titoli"]) <= QUINTA and not any((x["numero"], l) in gia for l in x["richiesta"]):
            aggiungi(voci, ("traccia", x["numero"], 0, 5 if set(x["titoli"]) <= QUINTA else 4, x["tipo"], tuple(x["richiesta"][:1])),
                     "%s, %s (%s)" % (x["specie"], ", ".join(x["titoli"]), ", ".join(x["richiesta"][:2])), "censimento CSV, controllo incrociato")
    for x in carica("verifica-decompilati.json")["voci"]:
        if not x["coperta"] and x["specie"] != "Arceus":
            k = ("evento", x["numero"], 0, NOMI_FAMIGLIA[x["gioco"]], tipo(x["classe"]))
            aggiungi(voci if not x.get("coperta_in_famiglia") else esatto, k, "%s, %s (%s)" % (x["specie"], x["gioco"], x["classe"]), "decompilazioni")
    for x in carica("statici-per-gioco.json")["voci"]:
        if x["coperta"] is False:
            fam = VERSIONE_FAMIGLIA.get(x["versione"], x["versione"])
            cl = "scambio" if x["classe"].startswith("EncounterTrade") else ("uovo" if x["uovo"] else "dono o fisso")
            k = ("evento", x["numero"], x["forma_n"] if x["numero"] not in (487, 664) else 0, fam, cl)
            if cl == "scambio":
                # stessa chiave del foglio: specie, famiglia e ID dell'allenatore; in settima generazione l'ID del foglio è
                # quello a sei cifre e quello della libreria il TID16, e c'è un solo scambio per specie: basta la specie
                k = ("scambio", x["numero"], fam, "" if fam == "SMUSUM" else str(x["id"]).lstrip("0"))
            aggiungi(voci if not x["coperta_in_famiglia"] else esatto, k, "%s forma %d, %s, livello %d, %s (%s)" % (x["specie"], x["forma_n"], x["versione"], x["livello"], x["luogo"], cl), "tabelle della libreria")
    for x in carica("confronto-foglio-greenpangolin.json")["righe"]:
        if x["stato"] != "mancante" or "Demo" in x["gioco"]:
            continue
        fam = NOMI_FAMIGLIA.get(x["gioco"], x["gioco"])
        k = ("evento", x["numero"], 0, fam, tipo(x["categoria"]))
        if tipo(x["categoria"]) == "scambio":
            ident = "".join(ch for ch in x["allenatore_id"].partition("/")[2] if ch.isdigit()).lstrip("0")
            k = ("scambio", x["numero"], fam, "" if fam == "SMUSUM" else ident)
        aggiungi(voci if not x.get("coperta_in_famiglia") else esatto, k, "%s, %s (%s, %s)" % (x["pokemon"], x["gioco"], x["categoria"], x["allenatore_id"]), "foglio di greenpangolin17")
    bex = carica("confronto-bank-exclusives.json")["mancanti"]
    for c in bex["combinazioni di specie e sfera"]:
        aggiungi(voci, ("sfera", c), c, "Bank-Exclusive Entities")
    for c in bex["Mitici e casi speciali"]:
        aggiungi(voci, ("mitico", c), c, "Bank-Exclusive Entities")
    for x in carica("cromatici-da-doni.json")["voci"]:
        if x["mancante"]:
            aggiungi(voci, ("mitico", "Pikachu con il berretto Compagno cromatico") if x["numero"] == 25 else ("cromatico", x["numero"], x["forma_n"]),
                     "%s forma %d cromatico" % (x["specie"], x["forma_n"]), "cromatici da carte dono")
    for s, n in (("Cranidos", 408), ("Shieldon", 410)):
        aggiungi(voci, ("sfida", n), "%s per «Trade Cranidos and Shieldon!» (riserva, se la prova nel GTS fallisce)" % s, "ADR-157")
    # ADR-163: per cartuccia. Le voci non legate a un gioco (sfere, Mitici, cromatici da carte, sfide) restano come sono.
    cart = collections.OrderedDict()
    for x in carica("condizionati-in-home.json")["voci"]:
        for g in x.get("cartucce_mancanti", []):
            aggiungi(cart, ("traccia", x["numero"], x["forma_n"], x["generazione"], x["chiave"], tuple(x["luoghi"][:1]), g),
                     "%s, %s, %s (%s)" % (x["specie"], g, x["criterio"], x["chiave"] if x["criterio"] == "casella" else ", ".join(x["luoghi"][:2])),
                     "incontri con traccia unica")
    for x in carica("verifica-decompilati.json")["voci"]:
        if x["specie"] == "Arceus":
            continue
        for g in x.get("cartucce_mancanti", []):
            aggiungi(cart, ("evento", x["numero"], 0, g, tipo(x["classe"])), "%s, %s (%s)" % (x["specie"], g, x["classe"]), "decompilazioni")
    for x in carica("statici-per-gioco.json")["voci"]:
        if x["coperta"] is None:
            continue
        cl = "scambio" if x["classe"].startswith("EncounterTrade") else ("uovo" if x["uovo"] else "dono o fisso")
        for g in x.get("cartucce_mancanti", []):
            k = ("evento", x["numero"], x["forma_n"] if x["numero"] not in (487, 664) else 0, g, cl)
            if cl == "scambio":
                k = ("scambio", x["numero"], g, "" if g in ("SN", "MN", "US", "UM") else str(x["id"]).lstrip("0"))
            aggiungi(cart, k, "%s forma %d, %s, livello %d, %s (%s)" % (x["specie"], x["forma_n"], g, x["livello"], x["luogo"], cl), "tabelle della libreria")
    for x in carica("confronto-foglio-greenpangolin.json")["righe"]:
        if x.get("stato") not in ("coperta", "mancante") or "Demo" in x["gioco"]:
            continue
        for g in x.get("cartucce_mancanti", []):
            k = ("evento", x["numero"], 0, g, tipo(x["categoria"]))
            if tipo(x["categoria"]) == "scambio":
                ident = "".join(ch for ch in x["allenatore_id"].partition("/")[2] if ch.isdigit()).lstrip("0")
                k = ("scambio", x["numero"], g, "" if g in ("SN", "MN", "US", "UM") else ident)
            aggiungi(cart, k, "%s, %s (%s, %s)" % (x["pokemon"], g, x["categoria"], x["allenatore_id"]), "foglio di greenpangolin17")
    for k, v in voci.items():
        if k[0] in ("sfera", "mitico", "cromatico", "sfida"):
            aggiungi(cart, k, v["voce"], v["fonti"][0])
            for f in v["fonti"][1:]:
                aggiungi(cart, k, v["voce"], f)
    # 2026-12-09: le coppie voce-cartuccia per cui la libreria non ha l'incontro in quel gioco non sono pedigree mancanti
    # ma pedigree inesistenti (Kyogre di SoulSilver, il Jirachi di Wishmaker fuori da Rubino e Zaffiro): si tolgono e si
    # contano a parte; l'elenco lo scrive tools/cartucce-senza-incontro.py dal rapporto della produzione
    f_inesistenti = os.path.join(DATI, "cartucce-senza-incontro.json")
    via = {tuple(v["chiave"]) for v in carica("cartucce-senza-incontro.json")["voci"]} if os.path.isfile(f_inesistenti) else set()
    inesistenti = [k for k in cart if tuple(str(c) for c in k) in via]
    for k in inesistenti:
        del cart[k]
    per_gioco = collections.Counter(k[3] if k[0] == "evento" else (k[6] if k[0] == "traccia" else (k[2] if k[0] == "scambio" else "senza gioco")) for k in cart)
    # gli scambi di Nero 2 e Bianco 2 con l'allenatore Curtis: tabelle della libreria e foglio li chiamano in due modi
    print("ELENCO DEL GIRO 20, regola per famiglia di giochi: %d esemplari" % len(voci))
    for f, n in collections.Counter(tuple(sorted(v["fonti"])) for v in voci.values()).most_common():
        print("  da %s: %d" % (" + ".join(f), n))
    print("in più se si vuole il gioco esatto: %d" % len([k for k in esatto if k not in voci]))
    print("GIRO 20 da produrre, per versione del gioco (ADR-163): %d esemplari" % (len(voci) + len([k for k in esatto if k not in voci])))
    print("misura per singola cartuccia (ADR-164): %d esemplari; tolte %d coppie senza incontro nella cartuccia o indistinguibili" % (len(cart), len(inesistenti)))
    print("  per gioco: " + ", ".join("%s %d" % kv for kv in sorted(per_gioco.items())))
    if a.scrivi or a.check:
        testo = json.dumps({"nota": "Generato da tools/elenco-giro20.py --scrivi, 2026-12-02, ADR-162. Regola per versione del gioco (ADR-163): si producono per_famiglia e in_piu_per_gioco_esatto; per_cartuccia misura la regola portata alla singola cartuccia, decisione aperta.",
                   "regola": "per versione del gioco (ADR-163): da produrre per_famiglia più in_piu_per_gioco_esatto; per_cartuccia è la misura della decisione aperta",
                   "per_cartuccia": [dict(v, chiave=[str(c) for c in k]) for k, v in cart.items()],
                   "per_cartuccia_per_gioco": dict(sorted(per_gioco.items())),
                   "per_cartuccia_senza_incontro": len(inesistenti),
                   "per_famiglia": [dict(v, chiave=[str(c) for c in k]) for k, v in voci.items()],
                   "in_piu_per_gioco_esatto": [dict(v, chiave=[str(c) for c in k]) for k, v in esatto.items() if k not in voci]}, ensure_ascii=False, indent=1)
        return confronta_o_scrivi(USCITA, testo, a.check, "tools/elenco-giro20.py --scrivi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
