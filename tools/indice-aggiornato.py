"""L'indice della memoria non resta indietro rispetto al lavoro.

Nato dall'audit delle correzioni del 2026-12-10. Due volte il proprietario ha fermato uno
stato vecchio letto dall'indice: i recap del 2026-11-18 e 2026-11-20 davano Diamante «in
attesa della banca» perché la riga «Data snapshot» era ferma al mattino del 2026-11-17, e il
2026-12-10 la stessa riga era ferma al 2026-12-03 («giro 20 da produrre») con il commit di
riferimento indietro di 12 commit (L-024).

Si ferma se:
- la prima data della riga «Data snapshot» di `.claude/memory/index.md` è più vecchia della
  voce più recente di `.claude/memory/progress.md`;
- dopo il «Commit di riferimento» ci sono commit che non sono allineamenti dal template;
- una riga della tabella delle schede non dice il `last-verified-commit` della scheda, o nomina un
  commit che non esiste (2026-12-18).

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


RIGA_SCHEDA = re.compile(r"^\| ([\w.-]+\.md) \| [^|]* \| ([0-9a-f]{7,40}) \|", re.M)
VERIFICATA = re.compile(r"^last-verified-commit: ([0-9a-f]{7,40})", re.M)


def schede_disallineate(indice, leggi_scheda, esiste):
    """Le righe della tabella «Stato di verifica delle schede» che non dicono il commit della scheda o che nominano un
    commit assente. Il 2026-12-18 la tabella portava ancora 7d96648, cancellato dalla sanatura della storia del
    2026-12-07, mentre le schede dicevano già 82afbe1: nessun controllo confrontava le due cose."""
    out = []
    for nome, c in RIGA_SCHEDA.findall(indice):
        testo = leggi_scheda(nome)
        if testo is None:
            out.append(f"la tabella delle schede nomina {nome}, che non esiste in .claude/context/")
            continue
        m = VERIFICATA.search(testo)
        if m and not (m.group(1).startswith(c) or c.startswith(m.group(1))):
            out.append(f"la tabella delle schede dice {c} per {nome}, la scheda dice {m.group(1)}")
        elif not esiste(c):
            out.append(f"la tabella delle schede dice {c} per {nome}, commit assente nel repository")
    return out


def autotest():
    tab = "| A.md | x | abc1234 | ok |\n| B.md | y | def5678 | ok |\n| C.md | z | 1234567 | ok |\n"
    schede = {"A.md": "last-verified-commit: abc1234\n", "B.md": "last-verified-commit: 9999999\n"}
    pr = schede_disallineate(tab, schede.get, lambda c: c != "abc1234")
    assert len(pr) == 3 and "assente" in pr[0] and "9999999" in pr[1] and "C.md" in pr[2], pr
    assert schede_disallineate(tab.splitlines()[0], schede.get, lambda c: False) == [
        "la tabella delle schede dice abc1234 per A.md, commit assente nel repository"]
    ind = "Commit di riferimento: abc1234, x\nData snapshot:         2026-12-03: vecchio\n"
    assert len(problemi(ind, "## 2026-12-10, sera\n", ["f00 Giro 22 pronto"])) == 2
    assert not problemi(ind.replace("2026-12-03", "2026-12-10"), "## 2026-12-10\n", ["f00 Strumenti di progetto aggiornati"])
    print("indice-aggiornato: autotest verde (4 casi)")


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
    contesto = RADICE / ".claude" / "context"

    def leggi(nome):
        f = contesto / nome
        return f.read_text(encoding="utf-8") if f.exists() else None

    def esiste(c):
        return subprocess.run(["git", "cat-file", "-e", f"{c}^{{commit}}"], cwd=RADICE, capture_output=True).returncode == 0

    pr += schede_disallineate(indice, leggi, esiste)
    # la scheda del fuoco corrente: la prima data dopo «AL» nel campo stato non resta più di due giorni
    # dietro lo snapshot (il 2026-12-10 era ferma al 2026-12-07 con la copia sbagliata del giro 20)
    m = re.search(r"^Fuoco corrente: ([\w-]+)", indice, re.M)
    if m:
        scheda = RADICE / ".claude" / "context" / f"sub-{m.group(1)}.md"
        if scheda.exists():
            st = next((r for r in scheda.read_text(encoding="utf-8").splitlines() if r.startswith("stato:")), "")
            d = re.search(r"AL (\d{4}-\d{2}-\d{2})", st)
            ds = data_snapshot(indice)
            if ds and d:
                from datetime import date
                if (date.fromisoformat(ds) - date.fromisoformat(d.group(1))).days > 2:
                    pr.append(f"la scheda {scheda.name} dice «AL {d.group(1)}», lo snapshot è al {ds}: aggiornare il suo stato")
    for p in pr:
        print("indice-aggiornato:", p)
    if pr:
        sys.exit(1)
    print(f"indice-aggiornato: snapshot al {data_snapshot(indice)}, commit di riferimento {rif} a HEAD")


if __name__ == "__main__":
    main()
