"""Gli incontri condizionati dalla quarta alla settima generazione, misurati contro gli esemplari in HOME.

Perché esiste. ADR-050 (2026-09-09) mette nel perimetro di produzione gli incontri che una condizione sblocca, cioè
le specie che in un gioco si prendono solo da un tipo di casella condizionato (zona safari, sciame, grotta nascosta,
gara di scarabei, albero del miele, colpo di testa, spaccaroccia) o da un'area che ospita una specie sola. Per la terza
generazione sono stati prodotti; per la quarta e la quinta nessuna misura li controllava, e la tabella degli obblighi di
`CONTROLLO-PRIMA-DI-BANK.md` parte da ADR-106. Il buco è emerso il 2026-12-02, quando il proprietario ha chiesto se il
living dex chiedesse ancora un lotto prima della chiusura di Bank.

Che cosa misura. Le righe di `pokedex-home-completo/data/condizionati.csv` dei titoli di quarta e quinta generazione si
fondono in voci distinte: per un tipo di casella la coppia specie e condizione, per un'area la coppia specie e luogo.
Una voce di casella è coperta se un esemplare in HOME di quella specie, con origine in un gioco di quarta o quinta
generazione, porta nell'incontro riconosciuto dalla libreria (campo `evento` del giudizio) la parola chiave della
condizione; una voce di luogo è coperta se un esemplare di quella specie ha quel luogo d'incontro. I nomi dei luoghi
vengono dalle tabelle italiane della libreria nel clone `_notes/fonti/cloni/pkhex`.

Sesta e settima generazione (aggiunte lo stesso giorno, ADR-160). Il censimento in CSV si fermava alla quinta,
dichiarando a torto che dalla sesta la scadenza non si pone: X, Y, Rubino Omega, Zaffiro Alpha, Sole, Luna, Ultrasole e
Ultraluna passano da Bank. Le voci di queste generazioni le produce `tools/pkhex-condizionati-67` in
`_notes/lavoro/condizionati-67-voci.json` (specie e forme che allo stato selvatico vengono solo da orda, Safari Amici,
spaccaroccia o richiamo d'aiuto); una voce e' coperta se un esemplare in HOME di quella specie e forma, con origine di
sesta o settima generazione, porta nell'incontro della libreria quel tipo di slot.

Limite dichiarato. La misura vale quanto l'etichetta dell'incontro che la libreria assegna: un esemplare preso da uno
sciame ma riconosciuto dalla libreria come incontro d'erba ordinario non conta. Lo sciame di quarta generazione, in
particolare, la libreria lo distingue solo dove la tabella lo separa.

Uso:  python tools/condizionati-in-home.py            riepilogo
      python tools/condizionati-in-home.py --scrivi   anche `pokedex-home-completo/data/condizionati-in-home.json`
      python tools/condizionati-in-home.py --check    esce con 1 se quel file non è allineato, senza scrivere
"""
import argparse
import collections
import csv
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, QUI)
import in_home  # noqa: E402
import rigenera_sicuro  # noqa: E402

CSV = os.path.join(RADICE, "pokedex-home-completo", "data", "condizionati.csv")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "condizionati-in-home.json")
VOCI_37 = os.path.join(RADICE, "_notes", "lavoro", "condizionati-3-7-voci.json")
GIOCHI_GEN = {3: {"R", "S", "E", "FR", "LG", "CXD"}, 4: {"D", "P", "Pt", "HG", "SS"}, 5: {"B", "W", "B2", "W2"},
              6: {"X", "Y", "OR", "AS"}, 7: {"SN", "MN", "US", "UM"}}
LUOGHI = os.path.join(RADICE, "_notes", "fonti", "cloni", "pkhex", "PKHeX.Core", "Resources", "text", "locations")
# titoli di gruppo della libreria: il Safari Amici è di X e di Y, alcune voci di terza generazione valgono per tre giochi
TITOLI_GRUPPO = {"XY": ["X", "Y"], "RSE": ["R", "S", "E"], "XD": ["CXD"]}
GIOCHI_45 = {"D", "P", "Pt", "HG", "SS", "B", "W", "B2", "W2"}
TITOLI = {"Diamante": "gen4", "Perla": "gen4", "Platino": "gen4", "Oro HeartGold": "gen4", "Argento SoulSilver": "gen4",
          "Nero": "gen5", "Bianco": "gen5", "Nero 2": "gen5", "Bianco 2": "gen5"}
CHIAVI = {"zona safari": "Safari", "sciame": "Swarm", "grotta nascosta": "HiddenGrotto", "gara di scarabei": "BugContest",
          "albero del miele": "HoneyTree", "colpo di testa": "Headbutt", "spaccaroccia": "RockSmash"}


def luoghi():
    leggi = lambda p: open(os.path.join(LUOGHI, p), encoding="utf-8").read().splitlines()
    return {"gen4": leggi("gen4/text_hgss_00000_it.txt"), "gen5": leggi("gen5/text_bw2_00000_it.txt")}


def misura():
    nomi = luoghi()
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    per_specie = collections.defaultdict(list)
    for _, x in in_home.esemplari_in_home(giudizio):
        if x["gioco"] in GIOCHI_45:
            per_specie[x["numero"]].append(x)
    voci = {}
    for r in csv.DictReader(open(CSV, encoding="utf-8")):
        if r["titolo"] not in TITOLI:
            continue
        dex = int(r["dex"])
        if r["criterio"] == "tipo di casella":
            chiave = ("casella", dex, r["specie"])
            voce = voci.setdefault(chiave, {"titoli": set(), "richiesta": set(), "condizioni": set()})
            voce["richiesta"].update(v for k, v in CHIAVI.items() if k in r["condizione"])
            voce["condizioni"].add(r["condizione"])
        else:
            chiave = ("luogo", dex, r["specie"])
            voce = voci.setdefault(chiave, {"titoli": set(), "richiesta": set(), "condizioni": set()})
            voce["richiesta"].add(nomi[TITOLI[r["titolo"]]][int(r["luogo"])])
            voce["condizioni"].add("%s, %s" % (r["criterio"], r["condizione"]) if r["condizione"] else r["criterio"])
        voce["titoli"].add(r["titolo"])
    esito = []
    for (tipo, dex, specie), v in sorted(voci.items(), key=lambda kv: (kv[0][1], kv[0][0])):
        xs = per_specie.get(dex, [])
        if tipo == "casella":
            trovati = [x for x in xs if any(k in (x.get("evento") or "") for k in v["richiesta"])]
        else:
            trovati = [x for x in xs if x["luogo"] in v["richiesta"]]
        esito.append({"tipo": tipo, "numero": dex, "specie": specie, "titoli": sorted(v["titoli"]),
                      "richiesta": sorted(v["richiesta"]), "condizioni": sorted(v["condizioni"]),
                      "coperta": bool(trovati),
                      "esemplare": ("%s %s, %s" % (trovati[0]["gioco"], trovati[0]["luogo"], trovati[0].get("evento"))) if trovati else None})
    return esito


# Caselle della Zona Safari di HeartGold e SoulSilver che dopo il trasferimento non si distinguono dall'erba o dall'Amo
# Buono della stessa zona: tools/pkhex-produci-elenco ha provato tutti i livelli della casella, e nella forma di HOME la
# libreria sceglie sempre l'altra casella (2026-12-07). Gli esemplari prodotti da quelle caselle sono comunque nel giro 20.
SAFARI_INDISTINGUIBILI = {(4, 189, "Safari_Surf"), (4, 284, "Safari_Surf"), (4, 341, "Safari_Super_Rod"), (4, 355, "Safari_Surf")}


def misura_37():
    """Le voci di `tools/pkhex-condizionati` (terza-settima generazione, i tre criteri del censimento) contro HOME.

    La terza e la quarta generazione arrivano in HOME dal Parco Amici e dal Pokétrasferitore, che riscrivono il luogo
    d'incontro (nel giudizio tutti i loro esemplari hanno lo stesso luogo): per loro una voce di casella e' coperta se
    l'incontro che la libreria riconosce porta quel tipo, e le voci di area monospecie e di luogo dedicato, che sono solo
    un luogo, non sono rappresentabili in HOME e si contano a parte. Dalla quinta il luogo resta: una voce di casella
    chiede il tipo e uno dei luoghi, le altre il luogo.
    """
    if not os.path.exists(VOCI_37):
        raise SystemExit("manca %s: lanciare prima tools/pkhex-condizionati" % os.path.relpath(VOCI_37, RADICE))
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    es = [x for _, x in in_home.esemplari_in_home(giudizio)]
    esito = []
    for v in json.load(open(VOCI_37, encoding="utf-8"))["voci"]:
        gen = v["generazione"]
        luogo_perso = gen in (3, 4)
        # Vivillon del Safari Amici: la libreria segna la forma 30, cioè il disegno del paese della console, che in HOME è
        # uno dei disegni veri; vale qualunque disegno (stessa scelta di tools/giro20-richieste.py)
        cand = [x for x in es if x["numero"] == v["numero"] and (v["forma_n"] == 0 or (v["numero"] == 666 and v["forma_n"] == 30) or x.get("forma_n", 0) == v["forma_n"])
                and x["gioco"] in GIOCHI_GEN[gen]]
        if v["criterio"] == "casella":
            segno = v["chiave"].replace("_", " ")
            cand = [x for x in cand if segno in (x.get("evento") or "")] if v["chiave"] != "PokeSpot" else []
            if not luogo_perso:
                cand = [x for x in cand if x["luogo"] in v["luoghi"]]
            stato = "coperta" if cand else ("non rappresentabile" if v["chiave"] == "PokeSpot" or (gen, v["numero"], v["chiave"]) in SAFARI_INDISTINGUIBILI else "mancante")
        else:
            cand = [] if luogo_perso else [x for x in cand if x["luogo"] in v["luoghi"]]
            stato = "non rappresentabile" if luogo_perso else ("coperta" if cand else "mancante")
        esito.append({"generazione": gen, "criterio": v["criterio"], "numero": v["numero"], "specie": v["specie"],
                      "forma_n": v["forma_n"], "chiave": v["chiave"], "titoli": v["giochi"], "luoghi": v["luoghi"],
                      "stato": stato, "coperta": stato == "coperta",
                      # ADR-163: un esemplare per cartuccia fra i titoli della voce (Diamante e Perla sono due pedigree)
                      "cartucce_mancanti": [] if stato == "non rappresentabile" else sorted(g for t in v["giochi"] for g in TITOLI_GRUPPO.get(t, [t]) if not any(x["gioco"] == g for x in cand)),
                      "esemplare": ("%s %s, %s" % (cand[0]["gioco"], cand[0]["luogo"], cand[0].get("evento"))) if cand else None})
    return esito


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
    esito = misura()
    coperte = sum(e["coperta"] for e in esito)
    per_tipo = collections.Counter(e["tipo"] for e in esito if not e["coperta"])
    print("incontri condizionati di quarta e quinta generazione: %d voci, coperte %d, mancanti %d (casella %d, luogo %d)"
          % (len(esito), coperte, len(esito) - coperte, per_tipo["casella"], per_tipo["luogo"]))
    esito37 = misura_37()
    conto = collections.Counter((e["generazione"], e["stato"]) for e in esito37)
    for g in (3, 4, 5, 6, 7):
        print("generazione %d: %d voci, coperte %d, mancanti %d, non rappresentabili in HOME %d" % (
            g, sum(n for (gg, _), n in conto.items() if gg == g), conto[(g, "coperta")], conto[(g, "mancante")], conto[(g, "non rappresentabile")]))
    print("TOTALE dalla terza alla settima: mancanti %d" % sum(e["stato"] == "mancante" for e in esito37))
    esito = {"controllo_incrociato_csv_quarta_quinta": esito, "voci": esito37}
    if a.scrivi or a.check:
        testo = json.dumps(dict({"nota": "Generato da tools/condizionati-in-home.py --scrivi sul giudizio %s. ADR-050, ADR-159, ADR-160, ADR-161, misura del 2026-12-02."
                   % os.path.basename(in_home.GIUDIZIO_CORRENTE)}, **esito), ensure_ascii=False, indent=1)
        return confronta_o_scrivi(USCITA, testo, a.check, "tools/condizionati-in-home.py --scrivi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
