"""Nessun foglio e nessun registro chiede al proprietario una cosa che ha già fatto.

Nato dall'audit delle correzioni del 2026-12-10: lo stampabile del 2026-12-09 chiedeva lo
Xerneas cromatico e il Vivillon motivo Poké Ball già riscattati, perché lo stato «fatto»
stava solo in una frase del registro e nessun controllo lo confrontava con il foglio.

L'elenco delle cose fatte è `pokedex-home-completo/data/gia-fatti.json`. Lo strumento
divide in frasi il registro delle pendenze e il sorgente del foglio da stampare, e si
ferma se una frase che nomina una cosa fatta non dice anche che è fatta.

    python tools/gia-fatti.py --check
    python tools/gia-fatti.py --autotest
"""
import json
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
ELENCO = RADICE / "pokedex-home-completo" / "data" / "gia-fatti.json"
# dal 2026-12-11 il foglio a mano DA-FARE.tex è ritirato: pagina e PDF del Desktop si generano da pending.md
TESTI = [RADICE / ".claude" / "memory" / "pending.md"]
FATTO = re.compile(r"CORREZIONE|fatt[oaie]|riscattat|complet|chius[oaie]|già|gia'|in HOME|FATT", re.I)


def frasi(testo):
    for riga in testo.splitlines():
        for f in re.split(r"(?<=[.;!?])\s+|\\item\b", riga):
            if f.strip():
                yield f


def problemi(voci, testi):
    out = []
    for nome, testo in testi:
        for f in frasi(testo):
            for v in voci:
                if any(p.lower() in f.lower() for p in v["parole"]) and not FATTO.search(f):
                    out.append((nome, v["voce"], f.strip()[:160]))
    return out


def autotest():
    voci = [{"voce": "X", "parole": ["Xerneas"]}]
    assert problemi(voci, [("t", "Riscatta lo Xerneas cromatico con il codice.")])
    assert not problemi(voci, [("t", "Xerneas cromatico: già riscattato il 23 novembre.")])
    assert not problemi(voci, [("t", "Niente da fare qui. Altro.")])
    print("gia-fatti: autotest verde (3 casi)")


def main():
    if "--autotest" in sys.argv:
        return autotest()
    voci = json.loads(ELENCO.read_text(encoding="utf-8"))["voci"]
    testi = [(p.relative_to(RADICE).as_posix(), p.read_text(encoding="utf-8")) for p in TESTI if p.exists()]
    saltati = [p.relative_to(RADICE).as_posix() for p in TESTI if not p.exists()]
    pr = problemi(voci, testi)
    for nome, voce, f in pr:
        print(f"{nome}: chiede «{voce}», già fatto: {f}")
    if saltati:
        print("gia-fatti: non presenti (clone?), saltati:", ", ".join(saltati))
    if pr:
        sys.exit(1)
    print(f"gia-fatti: {len(voci)} cose fatte, nessuna richiesta di nuovo in {len(testi)} testi")


if __name__ == "__main__":
    main()
