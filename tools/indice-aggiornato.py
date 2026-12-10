"""L'indice della memoria non resta indietro rispetto al lavoro.

Nato dall'audit delle correzioni del 2026-12-10. Due volte il proprietario ha fermato uno
stato vecchio letto dall'indice: i recap del 2026-11-18 e 2026-11-20 davano Diamante «in
attesa della banca» perché la riga «Data snapshot» era ferma al mattino del 2026-11-17, e il
2026-12-10 la stessa riga era ferma al 2026-12-03 («giro 20 da produrre») con il commit di
riferimento indietro di 12 commit (L-024).

Si ferma se:
- la prima data della riga «Data snapshot» di `.claude/memory/index.md` è più vecchia della
  voce più recente di `.claude/memory/progress.md`;
- dopo il «Commit di riferimento» ci sono commit che non sono allineamenti dal template.

    python tools/indice-aggiornato.py --check
    python tools/indice-aggiornato.py --autotest
"""
import re
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
INDICE = RADICE / ".claude" / "memory" / "index.md"
LOG = RADICE / ".claude" / "memory" / "progress.md"
DATA = re.compile(r"\d{4}-\d{2}-\d{2}")
ALLINEAMENTO = "Strumenti di progetto aggiornati"


def data_snapshot(indice):
    for r in indice.splitlines():
        if r.startswith("Data snapshot:"):
            m = DATA.search(r)
            return m.group(0) if m else None
    return None


def commit_riferimento(indice):
    for r in indice.splitlines():
        if r.startswith("Commit di riferimento:"):
            m = re.search(r"\b([0-9a-f]{7,40})\b", r)
            return m.group(1) if m else None
    return None


def ultima_voce(log):
    for r in log.splitlines():
        if r.startswith("## "):
            m = DATA.search(r)
            if m:
                return m.group(0)
    return None


def problemi(indice, log, dopo):
    out = []
    ds, uv = data_snapshot(indice), ultima_voce(log)
    if not ds:
        out.append("manca la riga «Data snapshot» con una data")
    elif uv and ds < uv:
        out.append(f"«Data snapshot» è al {ds}, il work log ha voci del {uv}: riscrivere la riga con lo stato di oggi")
    veri = [c for c in dopo if ALLINEAMENTO not in c]
    if veri:
        out.append(f"il «Commit di riferimento» è indietro di {len(veri)} commit di lavoro (il primo: {veri[-1]}): portarlo a HEAD")
    return out


def autotest():
    ind = "Commit di riferimento: abc1234, x\nData snapshot:         2026-12-03: vecchio\n"
    assert len(problemi(ind, "## 2026-12-10, sera\n", ["f00 Giro 22 pronto"])) == 2
    assert not problemi(ind.replace("2026-12-03", "2026-12-10"), "## 2026-12-10\n", ["f00 Strumenti di progetto aggiornati"])
    print("indice-aggiornato: autotest verde (2 casi)")


def main():
    if "--autotest" in sys.argv:
        return autotest()
    indice = INDICE.read_text(encoding="utf-8")
    rif = commit_riferimento(indice)
    dopo = []
    if rif:
        r = subprocess.run(["git", "log", "--format=%h %s", f"{rif}..HEAD"], cwd=RADICE,
                           capture_output=True, text=True, encoding="utf-8")
        if r.returncode:
            print(f"indice-aggiornato: il commit di riferimento {rif} non esiste nel repository")
            sys.exit(1)
        dopo = [c for c in r.stdout.splitlines() if c.strip()]
    pr = problemi(indice, LOG.read_text(encoding="utf-8"), dopo)
    for p in pr:
        print("indice-aggiornato:", p)
    if pr:
        sys.exit(1)
    print(f"indice-aggiornato: snapshot al {data_snapshot(indice)}, commit di riferimento {rif} a HEAD")


if __name__ == "__main__":
    main()
