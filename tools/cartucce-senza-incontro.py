"""Le coppie voce-cartuccia per cui la libreria del verificatore non ha nessun incontro: pedigree che non esistono.

Perché esiste. La misura per singola cartuccia (ADR-163, ADR-164) nasce dal campo `cartucce_mancanti` delle misure
d'origine, che dividono una famiglia di giochi in tutte le sue cartucce. Per un incontro esclusivo di una versione la
divisione inventa un pedigree: Kyogre di HeartGold e SoulSilver si prende solo in HeartGold (tabella della libreria
`Encounters4HGSS.cs`), il Jirachi di Wishmaker si riceveva solo in Rubino e Zaffiro, uno scambio o un premio del Casinò
di Rosso Fuoco può esistere solo in Verde Foglia. Il 2026-12-09 la produzione dei 2523 esemplari di ADR-164 ne ha
trovati 90, 88 dal foglio di greenpangolin17 e 2 dalle decompilazioni: il proprietario li ha letti come lotti mancanti,
ed erano invece voci impossibili.

Che cosa fa. Rilegge il rapporto di `tools/pkhex-produci-elenco` e le richieste da cui è nato, e scrive le voci per
cartuccia il cui motivo è «nessun incontro della libreria nei giochi ammessi»: con la richiesta ristretta al solo gioco
della cartuccia, è la libreria a dire che quell'incontro in quel gioco non c'è. `tools/elenco-giro20.py` le toglie dalla
misura per cartuccia e le conta a parte. I rifiuti per altri motivi non entrano: sono difetti da correggere o incontri
che in HOME non si distinguono, e restano nella misura.

Uso:  python tools/cartucce-senza-incontro.py RICHIESTE.json RAPPORTO.json
"""
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "cartucce-senza-incontro.json")
MOTIVO = "nessun incontro della libreria nei giochi ammessi"


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    richieste = json.load(open(sys.argv[1], encoding="utf-8"))["esemplari"]
    esiti = json.load(open(sys.argv[2], encoding="utf-8"))["esiti"]
    if len(richieste) != len(esiti):
        sys.exit("richieste %d ed esiti %d non si corrispondono" % (len(richieste), len(esiti)))
    voci = []
    for q, e in zip(richieste, esiti):
        if e["voci"] != q["voci"]:
            sys.exit("ordine diverso fra richieste ed esiti alla voce %r" % q["voci"])
        if q["categoria"] == "cartuccia" and e["esito"] != "conforme" and MOTIVO in (e.get("motivo") or ""):
            voci.append({"chiave": q["chiave"], "voce": q["voci"][0], "giochi": q["giochi"]})
    voci.sort(key=lambda v: v["chiave"])
    json.dump({"nota": "Generato da tools/cartucce-senza-incontro.py: coppie voce-cartuccia senza nessun incontro della libreria in quel gioco, tolte dalla misura per cartuccia (2026-12-09).",
               "voci": voci}, open(USCITA, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("voci per cartuccia senza incontro nella libreria: %d; scritto %s" % (len(voci), os.path.relpath(USCITA, RADICE)))


if __name__ == "__main__":
    main()
