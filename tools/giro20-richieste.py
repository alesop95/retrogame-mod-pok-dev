"""Traduce l'elenco del giro 20 in richieste di produzione per `tools/pkhex-produci-elenco` (ADR-162, ADR-163).

Perché esiste. `pokedex-home-completo/data/giro20-elenco.json` dice che cosa manca in HOME con una chiave per voce, per
esempio una specie in una casella di Spaccaroccia al Monte Brace, ma non porta i vincoli con cui la libreria del
verificatore deve costruire l'esemplare. Questo strumento rilegge, per ogni chiave, la voce della misura d'origine da cui
la chiave nasce (incontri con traccia unica, tabelle della libreria, decompilazioni, foglio di greenpangolin17, pagina
Bank-Exclusive Entities, carte che ammettono il cromatico) e scrive una richiesta con specie, forma, giochi ammessi,
classe d'incontro, tipo di casella, luoghi, sfera, allenatore dello scambio e livello. Le chiavi si ricostruiscono con le
stesse regole di `tools/elenco-giro20.py`, e una chiave dell'elenco senza voce d'origine ferma lo strumento invece di
sparire.

La produzione vera la fa la libreria: qui non si decide niente su che cosa sia legale.

Uso:  python tools/giro20-richieste.py USCITA.json
"""
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
DATI = os.path.join(RADICE, "pokedex-home-completo", "data")
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("elenco_giro20", os.path.join(QUI, "elenco-giro20.py"))
eg = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(eg)

# Giochi della libreria (GameVersion) per ciascun nome usato dalle misure d'origine.
GIOCHI = {
    "Red/Blue": ["RD", "BU", "GN"], "Pocket Monsters Blue (JPN)": ["BU"], "Yellow": ["YW"], "Gold/Silver": ["GD", "SI"], "Crystal": ["C"],
    "Ruby/Sapphire": ["R", "S"], "Emerald": ["E"], "Firered/Leafgreen": ["FR", "LG"], "Heartgold/Soulsilver": ["HG", "SS"],
    "Black/White": ["B", "W"], "Black 2/White 2": ["B2", "W2"], "Sun/Moon": ["SN", "MN"], "Ultra Sun/Ultra Moon": ["US", "UM"],
    "Rubino e Zaffiro": ["R", "S"], "Smeraldo": ["E"], "Platino": ["Pt"], "HeartGold e SoulSilver": ["HG", "SS"],
    "Rosso Fuoco e Verde Foglia": ["FR", "LG"], "Colosseum": ["CXD"],
    "USUM": ["US", "UM"], "SM": ["SN", "MN"], "BW": ["B", "W"], "B2W2": ["B2", "W2"], "DP": ["D", "P"], "DPPt": ["D", "P", "Pt"],
    "HGSS": ["HG", "SS"], "XY": ["X", "Y"], "ORAS": ["OR", "AS"], "RSE": ["R", "S", "E"], "RS": ["R", "S"], "FRLG": ["FR", "LG"],
}
VALIDI = {"RD", "GN", "BU", "YW", "GD", "SI", "C", "R", "S", "E", "FR", "LG", "CXD", "D", "P", "Pt", "HG", "SS", "B", "W", "B2", "W2",
          "X", "Y", "OR", "AS", "SN", "MN", "US", "UM"}


def giochi(nome):
    g = [nome] if nome in VALIDI else GIOCHI.get(nome)
    if not g:
        sys.exit("nome di gioco senza corrispondenza: %r" % nome)
    return g


def classe_foglio(cat):
    c = cat.lower()
    if "trade" in c:
        return "scambio"
    if "egg" in c:
        return "uovo"
    return "fisso"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    carica = lambda n: json.load(open(os.path.join(DATI, n), encoding="utf-8"))
    elenco = carica("giro20-elenco.json")
    voluti = [(v, "per famiglia") for v in elenco["per_famiglia"]] + [(v, "per gioco esatto") for v in elenco["in_piu_per_gioco_esatto"]]
    chiave = lambda k: tuple(str(c) for c in k)
    richieste = {}

    def metti(k, r):
        richieste.setdefault(chiave(k), r)

    for x in carica("condizionati-in-home.json")["voci"]:
        if x["stato"] != "mancante":
            continue
        k = ("traccia", x["numero"], x["forma_n"], x["generazione"], x["chiave"], tuple(x["luoghi"][:1]))
        r = {"numero": x["numero"], "forma_n": x["forma_n"], "giochi": sorted({g for t in x["titoli"] for g in giochi(t)}),
             "classe": "selvatico", "luoghi": x["luoghi"]}
        if x["numero"] == 666 and x["forma_n"] == 30:
            # Vivillon del Safari Amici: la libreria segna la forma 30, cioè il disegno del paese della console, non un disegno
            r.pop("forma_n")
        if x["criterio"] == "casella":
            r["tipo_casella"] = x["chiave"]
        metti(k, r)
    for x in carica("verifica-decompilati.json")["voci"]:
        if x["coperta"] or x["specie"] == "Arceus":
            continue
        cl = eg.tipo(x["classe"])
        k = ("evento", x["numero"], 0, eg.NOMI_FAMIGLIA[x["gioco"]], cl)
        metti(k, {"numero": x["numero"], "giochi": giochi(x["gioco"]), "classe": "uovo" if cl == "uovo" else "fisso"})
    for x in carica("statici-per-gioco.json")["voci"]:
        if x["coperta"] is not False:
            continue
        fam = eg.VERSIONE_FAMIGLIA.get(x["versione"], x["versione"])
        cl = "scambio" if x["classe"].startswith("EncounterTrade") else ("uovo" if x["uovo"] else "dono o fisso")
        k = ("evento", x["numero"], x["forma_n"] if x["numero"] not in (487, 664) else 0, fam, cl)
        r = {"numero": x["numero"], "forma_n": x["forma_n"], "giochi": giochi(x["versione"]), "classe": "uovo" if cl == "uovo" else ("scambio" if cl == "scambio" else "fisso"),
             "livello": x["livello"], "tipo_libreria": x["classe"]}
        if x["numero"] in (487, 664):
            r.pop("forma_n")
        if cl == "scambio":
            k = ("scambio", x["numero"], fam, "" if fam == "SMUSUM" else str(x["id"]).lstrip("0"))
            if fam != "SMUSUM" and str(x["id"]).strip("0"):
                r["id_allenatore"] = int(x["id"])
        metti(k, r)
    for x in carica("confronto-foglio-greenpangolin.json")["righe"]:
        if x["stato"] != "mancante" or "Demo" in x["gioco"]:
            continue
        fam = eg.NOMI_FAMIGLIA.get(x["gioco"], x["gioco"])
        cl = eg.tipo(x["categoria"])
        k = ("evento", x["numero"], 0, fam, cl)
        r = {"numero": x["numero"], "giochi": giochi(x["gioco"]), "classe": classe_foglio(x["categoria"]), "categoria_foglio": x["categoria"]}
        if cl == "scambio":
            ident = "".join(ch for ch in x["allenatore_id"].partition("/")[2] if ch.isdigit()).lstrip("0")
            k = ("scambio", x["numero"], fam, "" if fam == "SMUSUM" else ident)
            if ident:
                r["id_allenatore"] = int(ident)
            if x.get("soprannome"):
                r["soprannome"] = x["soprannome"]
        if "JPN" in x["gioco"]:
            r["giapponese"] = True
        if r["classe"] == "fisso" and set(r["giochi"]) <= {"RD", "GN", "BU", "YW"}:
            # in prima generazione un dono o un premio non lascia traccia nei dati: un Abra del Casinò di Giallo è un Abra
            # qualsiasi di Giallo, e la libreria tiene i premi propri di Giallo fuori dalle tabelle; il gioco lo scrive Transporter
            r.pop("classe")
        metti(k, r)
    bex = carica("confronto-bank-exclusives.json")["mancanti"]
    for c in bex["combinazioni di specie e sfera"] + bex["Mitici e casi speciali"]:
        cat = "sfera" if c in bex["combinazioni di specie e sfera"] else "mitico"
        if c == "Pikachu con il berretto Compagno cromatico":
            metti((cat, c), {"numero": 25, "forma_n": 7, "cromatico": True, "classe": "evento"})
            continue
        specie, _, sfera = c.partition(" in ")
        forma = 0
        if " forma " in specie:
            specie, _, f = specie.partition(" forma ")
            forma = int(f)
        r = {"specie_en": specie, "sfera_en": sfera}
        if forma:
            # la pagina nomina la forma solo quando conta, come Rattata di Alola; altrimenti va bene qualunque forma (Unown)
            r["forma_n"] = forma
        metti((cat, c), r)
    for s, n in (("Cranidos", 408), ("Shieldon", 410)):
        metti(("sfida", n), {"numero": n, "giochi": ["US", "UM"], "estratto_da": "ultraluna-giro-20"})

    esemplari = []
    mancanti = []
    for v, regola in voluti:
        k = tuple(v["chiave"])
        r = richieste.get(k)
        if r is None:
            mancanti.append(v["voce"])
            continue
        # una voce giapponese va in una copia di console giapponese: pkhex-produci-elenco la riconosce da «(Jp)» nella voce
        voce = v["voce"] + (" (Jp)" if r.get("giapponese") else "")
        esemplari.append(dict(r, categoria=k[0], regola=regola, voci=[voce], chiave=list(k)))
    if mancanti:
        sys.exit("chiavi dell'elenco senza voce d'origine: %d, per esempio %s" % (len(mancanti), mancanti[:3]))
    json.dump({"nota": "Generato da tools/giro20-richieste.py da pokedex-home-completo/data/giro20-elenco.json: una richiesta per esemplare del giro 20.",
               "esemplari": esemplari}, open(sys.argv[1], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("richieste scritte: %d (%d per famiglia, %d per gioco esatto)" % (len(esemplari), len(elenco["per_famiglia"]), len(elenco["in_piu_per_gioco_esatto"])))


if __name__ == "__main__":
    main()
