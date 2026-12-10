"""Richieste per le voci per cartuccia che restano dopo la simulazione di HOME con i giri 20-24 (ADR-164, 2026-12-09 notte).

Perché esiste. La chiave delle voci «evento» della misura per cartuccia (`tools/elenco-giro20.py`) è specie, forma, gioco
e classe, senza livello e senza luogo: un gioco con due incontri fissi della stessa specie, come il Cranidos di Bianco del
Bosco Intramondo al livello 10 e il fossile di Zefiropoli al livello 25, dà due voci con la stessa chiave, e
`tools/giri-adr164-richieste.py` ne ha fatto una richiesta sola, con il modello della prima. La simulazione dopo il giro 24
le ha mostrate ancora mancanti. Questo strumento rilegge le voci rimaste nell'elenco della simulazione e chiede, per
ciascuna, il modello della sua chiave con il livello e il luogo che la voce scrive.

Restano fuori le voci che la libreria non distingue da un'altra (`tools/cartucce-senza-incontro.py`, terza classe) e le
riserve della sfida di Cranidos e Shieldon, che sono nel giro 20.

Uso:  python tools/giri-adr164-residui.py ELENCO_SIMULATO.json USCITA.json
"""
import importlib.util
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)


def modulo(nome, file):
    spec = importlib.util.spec_from_file_location(nome, os.path.join(QUI, file))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    gr = modulo("giri_adr164_richieste", "giri-adr164-richieste.py")
    csi = modulo("cartucce_senza_incontro", "cartucce-senza-incontro.py")
    modelli = gr.richieste_per_cartuccia()
    elenco = json.load(open(sys.argv[1], encoding="utf-8"))
    esemplari, fuori, senza = [], 0, []
    for v in elenco["per_cartuccia"]:
        k = tuple(v["chiave"])
        if k[0] == "sfida" or csi.indistinguibile(v["voce"], v["chiave"]):
            fuori += 1
            continue
        r = modelli.get(k)
        if r is None:
            senza.append(v["voce"])
            continue
        r = dict(r)
        m = re.search(r"livello (\d+), (.+) \(", v["voce"])
        if m:
            r["livello"] = int(m.group(1))
            r["luoghi"] = [m.group(2)]
        esemplari.append(dict(r, categoria="cartuccia", regola="per singola cartuccia (ADR-164), voce con il suo livello", voci=[v["voce"]], chiave=list(k)))
    if senza:
        sys.exit("voci senza modello: %d, per esempio %s" % (len(senza), senza[:3]))
    json.dump({"nota": "Generato da tools/giri-adr164-residui.py: voci per cartuccia rimaste dopo la simulazione dei giri 20-24.", "esemplari": esemplari},
              open(sys.argv[2], "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("richieste %d; fuori %d (sfida o indistinguibili)" % (len(esemplari), fuori))


if __name__ == "__main__":
    main()
