"""I giri pronti sono davvero quelli giudicati, e tutti conformi.

Nato dall'audit delle correzioni del 2026-12-10, famiglia «esemplari che HOME o il gioco
rifiutano»: i presidi stavano nel passo di produzione e nessuno li ripeteva prima del commit.
Una copia rifatta dopo il giudizio, o un giudizio con un esemplare non conforme, passava
senza errore fino alla console.

Per ogni copia dei giri pronti (l'elenco `GIRI` di `tools/doppioni-nei-giri.py`, senza le copie sostituite e senza i
gruppi già «in HOME» in `STATO_GRUPPO` di `tools/stampa-collezione.py`) controlla:
- che ogni esemplare del giudizio sia conforme;
- che il file della copia esista e non sia più recente del giudizio;
- che la sua impronta SHA-256 completa sia scritta in `pokedex-home-completo/RUNBOOK-PASSO-2.md`, su una
  riga che nomina anche la cartella della copia e che non la dichiara «da non usare» o superata, cioè
  che il runbook dia al proprietario la stessa copia che è stata giudicata. Fino al 2026-12-23 bastavano
  i primi 8 caratteri in qualunque punto del testo, e passava anche la copia di partenza del giro 23,
  scritta alla riga «da non usare» ed esclusa soltanto dalla voce SALTA dell'altro strumento;
- che quella stessa riga dica il numero di esemplari del giudizio, così che il conteggio dato al proprietario
  sia quello della copia giudicata.

    python tools/giri-pronti.py --check
    python tools/giri-pronti.py --autotest
"""
import hashlib
import importlib.util
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
RUNBOOK = os.path.join(RADICE, "pokedex-home-completo", "RUNBOOK-PASSO-2.md")

spec = importlib.util.spec_from_file_location("dng", os.path.join(QUI, "doppioni-nei-giri.py"))
dng = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dng)
# i gruppi già «in HOME» non sono più giri pronti (dal 2026-12-23, `dng.salta`); si leggono da STATO_GRUPPO e non da
# in_home.py, che sotto HOME_SIMULA_GIRO conterebbe in HOME anche i gruppi simulati
_s = importlib.util.spec_from_file_location("stampa_collezione", os.path.join(QUI, "stampa-collezione.py"))
_sc = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_sc)
IN_HOME = frozenset(g for g, (_, t) in _sc.STATO_GRUPPO.items() if t == "in HOME")
SCARTATA = re.compile(r"da non usare|superat[oa]", re.I)


def nel_runbook(h, cartella, runbook, n=None):
    """Il problema dell'impronta `h` nel runbook, oppure None se una riga la dà per buona.

    Con `n`, la riga che porta impronta e cartella deve dire anche il numero di esemplari del giudizio, come la
    tabella e le frasi «La copia da usare» fanno già: così un conteggio del runbook che non è quello della copia
    giudicata si ferma qui."""
    righe = [r for r in runbook.splitlines() if h in r]
    if not righe:
        return f"l'impronta {h[:8]}… della copia non è nel runbook"
    if any(SCARTATA.search(r) for r in righe):
        return f"l'impronta {h[:8]}… sta in una riga del runbook che dice di non usare la copia"
    buone = [r for r in righe if cartella in r]
    if not buone:
        return f"l'impronta {h[:8]}… sta nel runbook senza il nome della cartella {cartella}"
    if n is not None and not any(re.search(rf"(?<![\d.]){n}(?![\d.])", r) for r in buone):
        return f"l'impronta {h[:8]}… sta nel runbook su una riga che non dice {n} esemplari"
    return None


def autotest():
    h = "ab" * 32
    assert nel_runbook(h, "giro-1", f"| giro-1/main | {h} |") is None
    assert "non è nel" in nel_runbook(h, "giro-1", f"| giro-1/main | {h[:8]}… |"), "il prefisso basta ancora"
    assert "non usare" in nel_runbook(h, "giro-1", f"| giro-1/main | {h} | la copia di partenza, da non usare |")
    assert "non usare" in nel_runbook(h, "giro-1", f"La copia giro-1, superata, era {h}.")
    assert "cartella" in nel_runbook(h, "giro-1", f"La copia da usare è {h}.")
    assert nel_runbook(h, "giro-1", f"| giro-1/main | Ultraluna | 892 | {h} |", 892) is None
    assert "892 esemplari" in nel_runbook(h, "giro-1", f"| giro-1/main | Ultraluna | 897 | {h} |", 892)
    assert "892 esemplari" in nel_runbook(h, "giro-1", f"| giro-1/main | Ultraluna | 1892 | {h} |", 892)
    print("giri-pronti: autotest verde (8 casi)")


def main():
    if "--autotest" in sys.argv:
        return autotest()
    runbook = open(RUNBOOK, encoding="utf-8").read()
    problemi, viste, saltati = [], 0, []
    for nome in dng.GIRI:
        p = os.path.join(dng.GIUDIZI, nome)
        if not os.path.exists(p):
            saltati.append(nome)
            continue
        for c in json.load(open(p, encoding="utf-8"))["copie"]:
            if dng.salta(nome, c["gruppo"], IN_HOME):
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
            pr = nel_runbook(h, os.path.basename(os.path.dirname(f)), runbook, len(c["esemplari"]))
            if pr:
                problemi.append(f"{nome} {c['gruppo']}: {pr}")
    for x in problemi:
        print("giri-pronti:", x)
    if saltati:
        print("giri-pronti: giudizi assenti (clone?), saltati:", ", ".join(saltati))
    if problemi:
        sys.exit(1)
    print(f"giri-pronti: {viste} copie dei giri pronti, tutte giudicate, conformi e nel runbook")


if __name__ == "__main__":
    main()
