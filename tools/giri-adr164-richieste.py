"""Richieste di produzione per i 2523 esemplari di ADR-164: uno per ogni singola cartuccia e i simboli d'origine per specie.

Perché esiste. Il 2026-12-09 il proprietario ha detto sì a un esemplare per ogni singola cartuccia (Rubino distinto da
Zaffiro, Diamante da Perla) e a un esemplare per ogni simbolo d'origine mancante di ogni specie (ADR-164). La misura su
HOME dopo il giro 20, presa con la simulazione di `tools/in_home.py`, sta in due file: l'elenco di
`tools/elenco-giro20.py` rieseguito in simulazione (campo `per_cartuccia`) e l'unione senza doppioni con i simboli che
restano (`restano`), entrambi nella cartella di lavoro privata di quella misura. Questo strumento li traduce in richieste
per `tools/pkhex-produci-elenco`, con le stesse regole di `tools/giro20-richieste.py`: per ogni voce per cartuccia
rilegge la misura d'origine che porta quella cartuccia fra le `cartucce_mancanti` e ne copia i vincoli, ristretti al solo
gioco della cartuccia; per ogni simbolo chiede la specie con i giochi d'origine che danno quel simbolo. Una voce senza
misura d'origine ferma lo strumento invece di sparire.

La produzione e il giudizio li fa la libreria; qui non si decide niente su che cosa sia legale.

Uso:  python tools/giri-adr164-richieste.py ELENCO_DOPO_GIRO20.json UNIONE.json USCITA.json
"""
import importlib.util
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
DATI = os.path.join(RADICE, "pokedex-home-completo", "data")
TESTI = os.path.join(RADICE, "_notes", "fonti", "cloni", "pkhex", "PKHeX.Core", "Resources", "text")


def modulo(nome, file):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(QUI, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


eg = modulo("elenco_giro20", "elenco-giro20.py")
gr = modulo("giro20_richieste", "giro20-richieste.py")

# Giochi d'origine che danno ciascun simbolo (pagina «Bank-Exclusive Entities», ADR-161): nessun simbolo dalla terza alla
# quinta generazione, Kalos da X, Y, Rubino Omega e Zaffiro Alpha, Alola dalla settima, Game Boy dalla Virtual Console.
SIMBOLO_GIOCHI = {
    "nessuno": ["R", "S", "E", "FR", "LG", "CXD", "D", "P", "Pt", "HG", "SS", "B", "W", "B2", "W2"],
    "kalos": ["X", "Y", "OR", "AS"],
    "alola": ["SN", "MN", "US", "UM"],
    "gb": ["RD", "GN", "BU", "YW", "GD", "SI", "C"],
}
SETTIMA = ("SN", "MN", "US", "UM")


def richieste_per_cartuccia():
    carica = lambda n: json.load(open(os.path.join(DATI, n), encoding="utf-8"))
    r = {}

    def metti(k, v):
        r.setdefault(tuple(str(c) for c in k), v)

    for x in carica("condizionati-in-home.json")["voci"]:
        for g in x.get("cartucce_mancanti", []):
            k = ("traccia", x["numero"], x["forma_n"], x["generazione"], x["chiave"], tuple(x["luoghi"][:1]), g)
            v = {"numero": x["numero"], "forma_n": x["forma_n"], "giochi": [g], "classe": "selvatico", "luoghi": x["luoghi"]}
            if x["numero"] == 666 and x["forma_n"] == 30:
                v.pop("forma_n")
            if x["criterio"] == "casella":
                v["tipo_casella"] = x["chiave"]
            metti(k, v)
    for x in carica("verifica-decompilati.json")["voci"]:
        if x["specie"] == "Arceus":
            continue
        cl = eg.tipo(x["classe"])
        for g in x.get("cartucce_mancanti", []):
            metti(("evento", x["numero"], 0, g, cl), {"numero": x["numero"], "giochi": [g], "classe": "uovo" if cl == "uovo" else "fisso"})
    for x in carica("statici-per-gioco.json")["voci"]:
        if x["coperta"] is None:
            continue
        cl = "scambio" if x["classe"].startswith("EncounterTrade") else ("uovo" if x["uovo"] else "dono o fisso")
        for g in x.get("cartucce_mancanti", []):
            k = ("evento", x["numero"], x["forma_n"] if x["numero"] not in (487, 664) else 0, g, cl)
            v = {"numero": x["numero"], "forma_n": x["forma_n"], "giochi": [g], "classe": "uovo" if cl == "uovo" else ("scambio" if cl == "scambio" else "fisso"),
                 "livello": x["livello"], "tipo_libreria": x["classe"]}
            if x["numero"] in (487, 664):
                v.pop("forma_n")
            if cl == "scambio":
                k = ("scambio", x["numero"], g, "" if g in SETTIMA else str(x["id"]).lstrip("0"))
                if g not in SETTIMA and str(x["id"]).strip("0"):
                    v["id_allenatore"] = int(x["id"])
            metti(k, v)
    for x in carica("confronto-foglio-greenpangolin.json")["righe"]:
        if x.get("stato") not in ("coperta", "mancante") or "Demo" in x["gioco"]:
            continue
        cl = eg.tipo(x["categoria"])
        for g in x.get("cartucce_mancanti", []):
            k = ("evento", x["numero"], 0, g, cl)
            v = {"numero": x["numero"], "giochi": [g], "classe": gr.classe_foglio(x["categoria"]), "categoria_foglio": x["categoria"]}
            if cl == "scambio":
                ident = "".join(ch for ch in x["allenatore_id"].partition("/")[2] if ch.isdigit()).lstrip("0")
                k = ("scambio", x["numero"], g, "" if g in SETTIMA else ident)
                if ident:
                    v["id_allenatore"] = int(ident)
                if x.get("soprannome"):
                    v["soprannome"] = x["soprannome"]
            if "JPN" in x["gioco"]:
                v["giapponese"] = True
            if v["classe"] == "fisso" and g in ("RD", "GN", "BU", "YW"):
                v.pop("classe")
            metti(k, v)
    return r


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    elenco = json.load(open(sys.argv[1], encoding="utf-8"))
    unione = json.load(open(sys.argv[2], encoding="utf-8"))
    modelli = richieste_per_cartuccia()
    esemplari, mancanti = [], []
    for v in elenco["per_cartuccia"]:
        k = tuple(v["chiave"])
        if k[0] == "sfida":
            continue  # Cranidos e Shieldon sono le riserve del giro 20, non voci per cartuccia
        r = modelli.get(k)
        if r is None:
            mancanti.append(v["voce"])
            continue
        voce = v["voce"] + (" (Jp)" if r.get("giapponese") else "")
        esemplari.append(dict(r, categoria="cartuccia", regola="per singola cartuccia (ADR-164)", voci=[voce], chiave=list(k)))
    if mancanti:
        sys.exit("voci per cartuccia senza misura d'origine: %d, per esempio %s" % (len(mancanti), mancanti[:3]))
    nomi = [re.sub(r"[^a-z0-9]", "", s.lower()) for s in open(os.path.join(TESTI, "other", "en", "text_Species_en.txt"), encoding="utf-8").read().splitlines()]
    per_simbolo = {}
    for simbolo, specie in unione["restano"].items():
        for s in specie:
            n = nomi.index(s)
            esemplari.append({"numero": n, "giochi": SIMBOLO_GIOCHI[simbolo], "categoria": "simbolo", "regola": "simbolo d'origine per specie (ADR-164)",
                              "voci": ["%s, simbolo %s" % (s, simbolo)], "chiave": ["simbolo", simbolo, str(n)]})
            per_simbolo[simbolo] = per_simbolo.get(simbolo, 0) + 1
    attesi = unione["per_cartuccia"] + sum(unione["simboli"].values()) - sum(len(c) for c in unione["coperti"].values())
    if len(esemplari) != attesi:
        sys.exit("richieste %d, attese %d dall'unione" % (len(esemplari), attesi))
    json.dump({"nota": "Generato da tools/giri-adr164-richieste.py: una richiesta per esemplare di ADR-164, misura su HOME dopo il giro 20.",
               "esemplari": esemplari}, open(sys.argv[3], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("richieste scritte: %d (%d per cartuccia; simboli %s)" % (len(esemplari), unione["per_cartuccia"],
                                                                  ", ".join("%s %d" % kv for kv in sorted(per_simbolo.items()))))


if __name__ == "__main__":
    main()
