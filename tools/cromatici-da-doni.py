"""Le specie e forme che dopo la chiusura di Bank non hanno nessuna via cromatica (misura di `pkhex-cromatici-solo-3ds`)
ma che una carta dono dalla terza alla settima generazione dava cromatiche, confrontate con i cromatici in HOME.

Perché esiste. La misura dei cromatici escludeva le carte dono, e il 2026-12-02 la pagina «Bank-Exclusive Entities» ha
mostrato il caso del Pikachu con il berretto Compagno, che la carta di Ultrasole e Ultraluna ammette cromatico (ADR-161).
Le carte vengono da `tools/pkhex-statici-per-gioco --cromatici-da-doni`, in `_notes/lavoro/cromatici-da-doni.json`.

Uso:  python tools/cromatici-da-doni.py [--scrivi]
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

DONI = os.path.join(RADICE, "_notes", "lavoro", "cromatici-da-doni.json")
CROMATICI = os.path.join(RADICE, "pokedex-home-completo", "data", "cromatici-solo-3ds.json")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "cromatici-da-doni.json")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scrivi", action="store_true")
    a = p.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    cr = collections.Counter((x["numero"], x.get("forma_n", 0)) for _, x in in_home.esemplari_in_home(giudizio) if x["cromatico"])
    per = collections.defaultdict(list)
    for g in json.load(open(DONI, encoding="utf-8"))["doni"]:
        per[(g["numero"], g["forma_n"])].append(g)
    senza = [x for x in json.load(open(CROMATICI, encoding="utf-8"))["voci"] if not x["ottenibile_cromatico_dopo_bank"] and not x["solo_go"]]
    esito = []
    for x in senza:
        k = (x["numero"], x["forma_n"])
        esito.append({"numero": x["numero"], "specie": x["specie"], "forma_n": x["forma_n"], "forma": x.get("forma_en") or "",
                      "carte_che_ammettono_il_cromatico": [g["carta"] for g in per.get(k, [])][:5], "cromatici_in_home": cr.get(k, 0),
                      "mancante": cr.get(k, 0) == 0 and bool(per.get(k))})
    m = [e for e in esito if e["mancante"]]
    print("specie e forme senza via cromatica dopo Bank: %d; con una carta dono cromatica possibile e nessun cromatico in HOME: %d" % (len(esito), len(m)))
    for e in m:
        print("  %s forma %d (%s): %s" % (e["specie"], e["forma_n"], e["forma"], "; ".join(e["carte_che_ammettono_il_cromatico"][:2])))
    if a.scrivi:
        json.dump({"nota": "Generato da tools/cromatici-da-doni.py --scrivi sul giudizio %s, 2026-12-02, ADR-161." % os.path.basename(in_home.GIUDIZIO_CORRENTE),
                   "voci": esito}, open(USCITA, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
        print("scritto", os.path.relpath(USCITA, RADICE))


if __name__ == "__main__":
    main()
