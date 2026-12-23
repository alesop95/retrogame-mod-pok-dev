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
  commit che non esiste (2026-12-18);
- la parte corrente della riga «Data snapshot» (la prima frase) o della riga «Fuoco corrente» (il primo
  «AGGIORNAMENTO») porta un totale della catena di HOME che il registro non dice (2026-12-23). L'insieme
  ammesso è chiuso e si legge dalle voci (1)-(6) del gruppo A di `pending.md`: il totale dopo «fino a»,
  quelli dopo «HOME a», la foto («dice N», «sarebbe N»), i Pokémon dei giri 23 e 24 («(N Pokémon») e i
  posti («restano N posti», «chiedono N posti»). Il 2026-12-22 l'indice portava 7650, 8636 e 1423 mentre
  il registro diceva già 7653, 8639 e 1426, e i tre controlli sopra erano verdi: lo stesso difetto di
  L-024, spostato dalla data ai numeri. Ogni numero deve appartenere all'insieme, così si ferma anche un
  indice che affianca il valore vecchio a quello nuovo.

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
REGISTRO = RADICE / ".claude" / "memory" / "pending.md"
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


VOCE = re.compile(r"\((\d+)[a-z]?\) ")
# i totali della catena che il registro dichiara, uno schema per forma; i posti hanno tre o quattro cifre
TOTALI = [re.compile(p) for p in (
    r"fino a (\d{4})\b", r"HOME a (\d{4})\b", r"\bdice (\d{4})\b", r"\bsarebbe (\d{4})\b",
    r"\((\d{4}) Pokémon", r"restano (\d{3,4}) posti", r"chiedono (\d{3,4}) posti")]
# nell'indice: i numeri di quattro cifre e quelli davanti a «posti», tolte date e spezzoni fra apici inversi
NUMERO_INDICE = re.compile(r"\b(\d{4})\b|\b(\d{3,4}) posti\b")


def totali_registro(registro):
    """L'insieme chiuso dei totali della catena, letto dalle voci (1)-(6) del gruppo A del registro."""
    riga = next((r for r in registro.splitlines() if r.startswith("A. ")), "")
    pezzi = VOCE.split(riga)
    out = set()
    # split con un gruppo: [testa, numero, testo, numero, testo, ...]
    for i in range(1, len(pezzi) - 1, 2):
        if 1 <= int(pezzi[i]) <= 6:
            for p in TOTALI:
                out.update(p.findall(pezzi[i + 1]))
    return out


def parte_corrente(indice):
    """Le parti dell'indice che descrivono lo stato di oggi: la prima frase della riga «Data snapshot» e il
    primo «AGGIORNAMENTO» della riga «Fuoco corrente». Il resto delle due righe è storia datata."""
    out = []
    for r in indice.splitlines():
        if r.startswith("Data snapshot:"):
            out.append(("Data snapshot", re.split(r"\.\s+(?=[A-ZÈ])", r.split(":", 1)[1], maxsplit=1)[0]))
        elif r.startswith("Fuoco corrente:"):
            m = re.search(r"AGGIORNAMENTO .*?(?=\s+AGGIORNAMENTO |\s+Stato al |$)", r)
            if m:
                out.append(("Fuoco corrente", m.group(0)))
    return out


def totali_estranei(indice, registro):
    """I numeri della parte corrente dell'indice che il registro non dice."""
    ammessi = totali_registro(registro)
    out = []
    for dove, testo in parte_corrente(indice):
        pulito = DATA.sub(" ", re.sub(r"`[^`]*`", " ", testo))
        for m in NUMERO_INDICE.finditer(pulito):
            n = m.group(1) or m.group(2)
            if n not in ammessi:
                out.append(f"la riga «{dove}» porta {n}, che le voci (1)-(6) del registro non dicono "
                           f"(ammessi: {', '.join(sorted(ammessi, key=int)) or 'nessuno'}): ricopiare i totali dal registro")
    return out


def autotest():
    reg = ("A. Prima. (1) Tu: libera fino a 7653; la foto dice 8644 (senza sarebbe 8649). (2) Tu: HOME a 7374. "
           "(2b) Io: confronto. (3) Tu: HOME a 7984. (4) Tu: HOME a 8001. (5) Tu: HOME a 8639, restano 361 posti. "
           "(6) Tu: i giri 23 e 24 (1787 Pokémon) chiedono 1426 posti. (7) Tu: altro 1964.\n")
    assert totali_registro(reg) == {"7653", "8644", "8649", "7374", "7984", "8001", "8639", "361", "1787", "1426"}
    buono = ("Data snapshot:         2026-12-22 sera: foto HOME 8644; catena 7653, 7374, 7984, 8001, 8639 (361 posti), "
             "giri 23 e 24 chiedono 1426 posti. Prima, 2026-12-10: HOME 8646 e 7650.\n"
             "Fuoco corrente: x. AGGIORNAMENTO 2026-12-22: 7653 e 8639, `giro-20-v7` 1787 Pokémon. "
             "AGGIORNAMENTO 2026-12-10: 7650, 8636.\n")
    assert totali_estranei(buono, reg) == [], totali_estranei(buono, reg)
    vecchio = buono.replace("catena 7653", "catena 7650")
    assert [p for p in totali_estranei(vecchio, reg) if "7650" in p], "un totale superato non si ferma"
    affiancati = buono.replace("catena 7653", "catena 7653 (prima 7650)")
    assert [p for p in totali_estranei(affiancati, reg) if "7650" in p], "il valore vecchio accanto al nuovo passa"
    posti = buono.replace("chiedono 1426 posti. Prima", "chiedono 1423 posti. Prima")
    assert [p for p in totali_estranei(posti, reg) if "1423" in p], "i posti superati non si fermano"
    fuoco = buono.replace("AGGIORNAMENTO 2026-12-22: 7653", "AGGIORNAMENTO 2026-12-22: 8636")
    assert [p for p in totali_estranei(fuoco, reg) if "8636" in p], "il fuoco corrente non si guarda"
    tab ="| A.md | x | abc1234 | ok |\n| B.md | y | def5678 | ok |\n| C.md | z | 1234567 | ok |\n"
    schede = {"A.md": "last-verified-commit: abc1234\n", "B.md": "last-verified-commit: 9999999\n"}
    pr = schede_disallineate(tab, schede.get, lambda c: c != "abc1234")
    assert len(pr) == 3 and "assente" in pr[0] and "9999999" in pr[1] and "C.md" in pr[2], pr
    assert schede_disallineate(tab.splitlines()[0], schede.get, lambda c: False) == [
        "la tabella delle schede dice abc1234 per A.md, commit assente nel repository"]
    ind = "Commit di riferimento: abc1234, x\nData snapshot:         2026-12-03: vecchio\n"
    assert len(problemi(ind, "## 2026-12-10, sera\n", ["f00 Giro 22 pronto"])) == 2
    assert not problemi(ind.replace("2026-12-03", "2026-12-10"), "## 2026-12-10\n", ["f00 Strumenti di progetto aggiornati"])
    print("indice-aggiornato: autotest verde (9 casi)")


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
    pr += totali_estranei(indice, REGISTRO.read_text(encoding="utf-8"))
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
