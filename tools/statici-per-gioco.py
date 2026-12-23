"""Incontri fissi, doni, uova e scambi in gioco di Diamante, Perla, Platino e della quinta, sesta e settima generazione,
confrontati con HOME per gioco esatto e per famiglia di giochi.

Perché esiste. ADR-161: la misura degli statici del controllo prima di Bank considera gemelli i giochi della stessa
famiglia e si fida dell'incontro che la libreria assegna; per i giochi senza decompilazione completa le voci vengono
dalla libreria, estratte da `tools/pkhex-statici-per-gioco` in `_notes/lavoro/statici-per-gioco-voci.json`.

Regola. Una voce è coperta per gioco esatto se in HOME c'è un esemplare della stessa specie (e della stessa forma, se la
voce ne fissa una diversa dalla base), con quel gioco d'origine; se non è un uovo, con il livello d'incontro della voce
dalla quinta generazione in poi (il Pokétrasferitore riscrive quello della quarta) e non nato da un uovo; se è un uovo,
nato da un uovo o regalato come tale; se è uno scambio, con l'etichetta d'incontro di uno scambio. È coperta per
famiglia se lo stesso vale con un gioco qualsiasi della sua famiglia.

Uso:  python tools/statici-per-gioco.py [--scrivi | --check]
"""
import argparse
import collections
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, QUI)
import in_home  # noqa: E402
import rigenera_sicuro  # noqa: E402

VOCI = os.path.join(RADICE, "_notes", "lavoro", "statici-per-gioco-voci.json")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "statici-per-gioco.json")
ESPANDI = {"D": {"D"}, "P": {"P"}, "Pt": {"Pt"}, "DP": {"D", "P"}, "DPPt": {"D", "P", "Pt"}, "B": {"B"}, "W": {"W"}, "BW": {"B", "W"},
           "B2": {"B2"}, "W2": {"W2"}, "B2W2": {"B2", "W2"}, "Gen5": {"B", "W", "B2", "W2"}, "X": {"X"}, "Y": {"Y"}, "XY": {"X", "Y"},
           "OR": {"OR"}, "AS": {"AS"}, "ORAS": {"OR", "AS"}, "SN": {"SN"}, "MN": {"MN"}, "SM": {"SN", "MN"}, "US": {"US"},
           "UM": {"UM"}, "USUM": {"US", "UM"}, "Gen7": {"SN", "MN", "US", "UM"}, "Gen6": {"X", "Y", "OR", "AS"}, "Gen4": {"D", "P", "Pt"}}
FAMIGLIE = [{"D", "P", "Pt"}, {"B", "W"}, {"B2", "W2"}, {"X", "Y"}, {"OR", "AS"}, {"SN", "MN", "US", "UM"}]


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
    if not os.path.exists(VOCI):
        raise SystemExit("manca %s: lanciare prima tools/pkhex-statici-per-gioco" % os.path.relpath(VOCI, RADICE))
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    es = [x for _, x in in_home.esemplari_in_home(giudizio)]
    per = collections.defaultdict(list)
    for x in es:
        per[x["numero"]].append(x)
    visti, esito, ignote = set(), [], collections.Counter()
    for v in json.load(open(VOCI, encoding="utf-8"))["voci"]:
        chiave = (v["classe"], v["numero"], v["forma_n"], v["versione"], v["livello"], v["luogo"], v["uovo"], v["id"])
        if chiave in visti:
            continue
        visti.add(chiave)
        giochi = ESPANDI.get(v["versione"])
        if giochi is None:
            ignote[v["versione"]] += 1
            continue
        scambio = v["classe"].startswith("EncounterTrade")
        if (v["numero"] in (105, 743, 752, 777) and v["forma_n"] > 0 and v["livello"] in (25, 35, 50) and v["luogo"].startswith("Spiaggia di Kantai"))                 or (v["numero"] == 25 and 1 <= v["forma_n"] <= 6 and v["versione"] == "ORAS"):
            esito.append(dict(v, coperta=None, coperta_in_famiglia=None, nota="non depositabile in HOME (Totem o Pikachu Cosplay)"))
            continue

        def filtra(gs):
            # Giratina Origine torna Alterata uscendo dal gioco; lo Scatterbug di Ultrasole e Ultraluna ha la forma casuale
            forma_libera = v["forma_n"] == 0 or v["numero"] in (487, 664)
            # uno scambio che evolve all'arrivo, come Graveler di Alola o Phantump, arriva in HOME come l'evoluzione, che ha il
            # numero seguente; l'etichetta di scambio e il livello dell'incontro, filtrati sotto, lo tengono legato allo scambio
            specie = per.get(v["numero"], []) + (per.get(v["numero"] + 1, []) if scambio and not v["uovo"] else [])
            c = [x for x in specie if x["gioco"] in gs and (forma_libera or x.get("forma_n", 0) == v["forma_n"])]
            ev = lambda x: x.get("evento") or ""
            if "RanchGifts" in v["tabella"]:
                # i doni del Ranch di Hayley arrivano come uova o come scambi: decide l'ID 1000 dell'allenatore
                return [x for x in c if str(x.get("id")) in ("1000", "01000") or "Ranch" in ev(x)]
            if v["uovo"]:
                c = [x for x in c if ev(x).startswith("Egg") or ev(x).startswith("Static")]
            else:
                c = [x for x in c if not ev(x).startswith("Egg")]
                if v["generazione"] >= 5:
                    c = [x for x in c if x.get("livello_incontro") == v["livello"]]
            if scambio and not v["uovo"]:
                c = [x for x in c if "Trade" in ev(x)]
            return c

        ok = filtra(giochi)
        fam = set().union(*(f for f in FAMIGLIE if f & giochi)) or giochi
        # ADR-163: un esemplare per cartuccia, cioè per ciascun gioco del gruppo (Diamante e Perla sono due pedigree)
        esito.append(dict(v, coperta=bool(ok), coperta_in_famiglia=bool(ok) or bool(filtra(fam)),
                          cartucce_mancanti=sorted(g for g in giochi if not filtra({g}))))
    m = [e for e in esito if e["coperta"] is False]
    mf = [e for e in m if not e["coperta_in_famiglia"]]
    print("statici, doni, uova e scambi di Diamante, Perla, Platino e quinta-settima generazione: %d voci distinte; mancanti per gioco esatto %d, anche per famiglia %d" % (len(esito), len(m), len(mf)))
    for t, n in collections.Counter(e["tabella"].split(".")[1] for e in mf).most_common():
        print("  %s: %d" % (t, n))
    if ignote:
        print("versioni non espanse:", dict(ignote))
    if a.scrivi or a.check:
        testo = json.dumps({"nota": "Generato da tools/statici-per-gioco.py --scrivi sul giudizio %s, 2026-12-02, ADR-161." % os.path.basename(in_home.GIUDIZIO_CORRENTE),
                            "voci": esito}, ensure_ascii=False, indent=1)
        return confronta_o_scrivi(USCITA, testo, a.check, "tools/statici-per-gioco.py --scrivi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
