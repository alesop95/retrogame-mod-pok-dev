"""Nessun foglio e nessun registro chiede al proprietario una cosa che ha già fatto.

Nato dall'audit delle correzioni del 2026-12-10: lo stampabile del 2026-12-09 chiedeva lo
Xerneas cromatico e il Vivillon motivo Poké Ball già riscattati, perché lo stato «fatto»
stava solo in una frase del registro e nessun controllo lo confrontava con il foglio.

L'elenco delle cose fatte è `pokedex-home-completo/data/gia-fatti.json`. Lo strumento
divide in frasi il registro delle pendenze, da cui si generano il foglio e la pagina da
stampare, e dal 2026-12-23 la ROADMAP, e si ferma se una frase che nomina una cosa fatta
non dice anche che è fatta.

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
# Dal 2026-12-23 anche la ROADMAP, che elenca i passi del proprietario: chiedeva ancora lo Yveltal cromatico ricevuto il
# 2026-12-10, con il controllo verde. PARCHEGGIO-SWITCH.md e la scheda del fuoco restano fuori: provati lo stesso giorno,
# davano due falsi positivi su frasi che raccontano e non chiedono («può comprare Scarlatto o Violetto» in una richiesta
# datata del 2026-12-10, «la lista degli Alfa è in ALFA-ZA.md»), e il RUNBOOK ne dava otto sugli ordini dei box.
TESTI = [RADICE / ".claude" / "memory" / "pending.md", RADICE / "pokedex-home-completo" / "ROADMAP.md"]
# Solo marcatori di stato espliciti. Fino al 2026-12-23 bastavano «già», «in HOME» e «complet»
# da soli, e passavano frasi che chiedevano di nuovo la cosa («Porta lo Xerneas in HOME.»,
# «la lista completa è sotto», «la prova di Z-A già in sospeso»). Un «già» seguito da un
# participio («già ritirati», «già ricevuto») resta coperto dal participio stesso.
FATTO = re.compile(
    r"CORREZIONE|\bfatt[oaie]\b|\bchius[oaie]\b|riscattat[oaie]|ritirat[oaie]|ricevut[oaie]"
    r"|completat[oaie]|liberat[oaie]|depositat[oaie]",
    re.I,
)


def fatta(f, v):
    """La frase dice che la voce è fatta: un marcatore di stato o la data fatto_il della voce.

    La data non vale quando apre o chiude una finestra («dal 2026-12-10 al 2027-02-04», «fino al 2026-12-10»): la
    ROADMAP chiedeva lo Yveltal cromatico con la finestra dell'evento, che comincia proprio il giorno in cui è stato
    ricevuto, e la data della finestra passava per la data del fatto (2026-12-23)."""
    if FATTO.search(f):
        return True
    d = v.get("fatto_il")
    if not d:
        return False
    for m in re.finditer(re.escape(d), f):
        prima, dopo = f[:m.start()], f[m.end():]
        if re.match(r"\s+al\s+\d{4}-\d{2}-\d{2}", dopo) or re.search(r"\bal\s+\d{4}-\d{2}-\d{2}\s+al\s+$|fino\s+al\s+$", prima):
            continue
        return True
    return False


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
                if any(p.lower() in f.lower() for p in v["parole"]) and not fatta(f, v):
                    out.append((nome, v["voce"], f.strip()[:160]))
    return out


def autotest():
    voci = [{"voce": "X", "parole": ["Xerneas"]}]
    assert problemi(voci, [("t", "Riscatta lo Xerneas cromatico con il codice.")])
    assert not problemi(voci, [("t", "Xerneas cromatico: già riscattato il 23 novembre.")])
    assert not problemi(voci, [("t", "Niente da fare qui. Altro.")])
    # falsi negativi della FATTO larga, audit del 2026-12-23: devono fermarsi
    assert problemi(voci, [("t", "Porta lo Xerneas cromatico in HOME.")])
    assert problemi(voci, [("t", "Riscatta lo Xerneas, la lista completa è sotto.")])
    assert problemi(voci, [("t", "Riscatta lo Xerneas: è già il momento.")])
    tre = [{"voce": "Alfa", "fatto_il": "2026-12-22", "parole": ["Chikorita, Tepig e Totodile"]}]
    reale = ("Chikorita, Tepig e Totodile Alfa arrivano al primo deposito da Leggende Z-A, cioè con la "
             "prova di Z-A già in sospeso (schermata 388 del 2026-11-26): il proprietario la fa QUANDO "
             "BANK È FINITA")
    assert problemi(tre, [("t", reale)])
    # i veri positivi restano verdi
    assert not problemi(voci, [("t", "Serebii: lo Xerneas già ricevuto, gli oggetti di Pokopia.")])
    assert not problemi(tre, [("t", "Chikorita, Tepig e Totodile Alfa li hai già ritirati, sono in HOME.")])
    assert not problemi(tre, [("t", "Chikorita, Tepig e Totodile Alfa: in HOME dal 2026-12-22.")])
    # la data di una finestra non è la data del fatto (la ROADMAP del 2026-12-22 chiedeva lo Yveltal così)
    yv = [{"voce": "Yveltal", "fatto_il": "2026-12-10", "parole": ["Yveltal"]}]
    assert problemi(yv, [("t", "| 9 | lo Yveltal cromatico di Leggende Z-A con la parola d'ordine, dal 2026-12-10 al 2027-02-04 |")])
    assert problemi(yv, [("t", "Riscatta lo Yveltal, valido fino al 2026-12-10.")])
    assert not problemi(yv, [("t", "Lo Yveltal è arrivato il 2026-12-10 alle 18:43.")])
    print("gia-fatti: autotest verde (13 casi)")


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
