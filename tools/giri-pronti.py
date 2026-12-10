"""I giri pronti sono davvero quelli giudicati, e tutti conformi.

Nato dall'audit delle correzioni del 2026-12-10, famiglia «esemplari che HOME o il gioco
rifiutano»: i presidi stavano nel passo di produzione e nessuno li ripeteva prima del commit.
Una copia rifatta dopo il giudizio, o un giudizio con un esemplare non conforme, passava
senza errore fino alla console.

Per ogni copia dei giri pronti (l'elenco `GIRI` di `tools/doppioni-nei-giri.py`) controlla:
- che ogni esemplare del giudizio sia conforme;
- che il file della copia esista e non sia più recente del giudizio;
- che l'inizio della sua impronta SHA-256 sia scritto in `pokedex-home-completo/RUNBOOK-PASSO-2.md`,
  cioè che il runbook dia al proprietario la stessa copia che è stata giudicata.

    python tools/giri-pronti.py --check
"""
import hashlib
import importlib.util
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
RUNBOOK = os.path.join(RADICE, "pokedex-home-completo", "RUNBOOK-PASSO-2.md")

spec = importlib.util.spec_from_file_location("dng", os.path.join(QUI, "doppioni-nei-giri.py"))
dng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dng)


def main():
    runbook = open(RUNBOOK, encoding="utf-8").read()
    problemi, viste, saltati = [], 0, []
    for nome in dng.GIRI:
        p = os.path.join(dng.GIUDIZI, nome)
        if not os.path.exists(p):
            saltati.append(nome)
            continue
        for c in json.load(open(p, encoding="utf-8"))["copie"]:
            if c["gruppo"] in dng.SALTA.get(nome, set()):
                continue
            viste += 1
            non = [x for x in c["esemplari"] if not x.get("conforme")]
            if non:
                problemi.append(f"{nome} {c['gruppo']}: {len(non)} non conformi, il primo {non[0].get('specie')} box {non[0].get('box')} posto {non[0].get('posto')}")
            f = c["copia"]
            if not os.path.exists(f):
                problemi.append(f"{nome} {c['gruppo']}: la copia {f} non esiste")
                continue
            if os.path.getmtime(f) > os.path.getmtime(p) + 1:
                problemi.append(f"{nome} {c['gruppo']}: la copia è più recente del giudizio, va rigiudicata")
            h = hashlib.sha256(open(f, "rb").read()).hexdigest()
            if h[:8] not in runbook:
                problemi.append(f"{nome} {c['gruppo']}: l'impronta {h[:8]}… della copia non è nel runbook")
    for x in problemi:
        print("giri-pronti:", x)
    if saltati:
        print("giri-pronti: giudizi assenti (clone?), saltati:", ", ".join(saltati))
    if problemi:
        sys.exit(1)
    print(f"giri-pronti: {viste} copie dei giri pronti, tutte giudicate, conformi e nel runbook")


if __name__ == "__main__":
    main()
