#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Si ferma se la scheda del fuoco o la ROADMAP portano come correnti totali della catena di HOME che il registro non dice.

Perché esiste
-------------
Il 2026-12-22 il registro delle pendenze ha portato la catena a 7653, 7374, 7984, 8001 e 8639, con 361 posti e 1426 posti
chiesti dai giri 23 e 24. L'indice della memoria è stato controllato da quel giorno (`tools/indice-aggiornato.py`), ma la
scheda del fuoco e la ROADMAP no: l'audit del 2026-12-23 ha trovato la catena del 2026-12-21 (8646, 7650, 7371, 7981,
7998, 8636, 1423 posti) nel primo paragrafo di «Dove siamo» della scheda e in una nota della ROADMAP, senza nessuna marca
di storia, con tutti i controlli verdi.

Che cosa fa
-----------
L'insieme dei totali ammessi non sta nello strumento: si legge dalle voci (1)-(6) del gruppo A di `.claude/memory/pending.md`
con la stessa funzione di `tools/indice-aggiornato.py`, così che alla prossima foto di HOME basti aggiornare il registro.
Nei testi guarda soltanto la parte che descrive lo stato di oggi: il primo paragrafo di «Dove siamo» della scheda
`sub-pokedex-home-completo.md` e la prima sezione «La roadmap al» della ROADMAP, che prevale sulle altre. Lì cerca i
numeri che una frase dà come stato della catena («HOME a N», «HOME è a N», «la catena diventa N, N e N», «chiedono N
posti», «restano N posti», «N posti liberi»), e si ferma se uno non è nell'insieme. Una frase che si dichiara storia
(«allora», «superat...», «storico») non conta.

    python tools/catena-home.py --check
    python tools/catena-home.py --autotest
"""
import importlib.util
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
REGISTRO = RADICE / ".claude" / "memory" / "pending.md"
SCHEDA = RADICE / ".claude" / "context" / "sub-pokedex-home-completo.md"
ROADMAP = RADICE / "pokedex-home-completo" / "ROADMAP.md"

_s = importlib.util.spec_from_file_location("indice_aggiornato", RADICE / "tools" / "indice-aggiornato.py")
_ia = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_ia)

AFFERMAZIONI = [re.compile(p) for p in (
    r"HOME (?:è )?a (\d{4})\b",
    r"catena (?:diventa |è |dice |di |a )?((?:\d{4}(?:,\s*|\s+e\s+))*\d{4})\b",
    r"chiedono (\d{3,4}) posti",
    r"restano (\d{3,4}) posti",
    r"\b(\d{3,4}) posti liberi",
)]
STORIA = re.compile(r"\ballora\b|superat[oaie]|\bstoric[oaie]\b", re.I)
FRASE = re.compile(r"(?<=[.;])\s+(?=[A-ZÀ-Ýa-z])")


def corrente_scheda(testo):
    """Il primo paragrafo sotto «## Dove siamo»: gli altri si dichiarano storia o superati."""
    m = re.search(r"^## Dove siamo.*?$\n(.*?)(?=^## |\Z)", testo, re.S | re.M)
    if not m:
        return None
    return next((r for r in m.group(1).splitlines() if r.strip()), "")


def corrente_roadmap(testo):
    """La prima sezione «## La roadmap al», che prevale su quelle sotto."""
    m = re.search(r"^## La roadmap al .*?(?=^## |\Z)", testo, re.S | re.M)
    return m.group(0) if m else None


def estranei(nome, testo, ammessi):
    """I numeri dati come stato corrente della catena che l'insieme del registro non contiene."""
    out = []
    pulito = re.sub(r"`[^`]*`", " ", testo)
    for frase in FRASE.split(pulito):
        if STORIA.search(frase):
            continue
        for p in AFFERMAZIONI:
            for m in p.finditer(frase):
                for n in re.findall(r"\d{3,4}", m.group(1)):
                    if n not in ammessi:
                        out.append("%s: «%s» porta %s, che le voci (1)-(6) del registro non dicono (ammessi: %s)" % (
                            nome, m.group(0)[:80], n, ", ".join(sorted(ammessi, key=int)) or "nessuno"))
    return out


def problemi(registro, testi):
    ammessi = _ia.totali_registro(registro)
    out = []
    if not ammessi:
        out.append("il registro non dà nessun totale della catena nelle voci (1)-(6) del gruppo A: forma cambiata?")
    for nome, estrai, testo in testi:
        parte = estrai(testo)
        if parte is None:
            out.append("%s: non trovo la parte che descrive lo stato di oggi" % nome)
            continue
        out += estranei(nome, parte, ammessi)
    return out


def autotest():
    reg = ("A. Prima. (1) Tu: libera fino a 7653; la foto dice 8644 (senza sarebbe 8649). (2) Tu: HOME a 7374. "
           "(3) Tu: HOME a 7984. (4) Tu: HOME a 8001. (5) Tu: HOME a 8639, restano 361 posti. "
           "(6) Tu: i giri 23 e 24 (1787 Pokémon) chiedono 1426 posti. (7) Tu: altro 1964.\n")
    scheda = ("# S\n\n## Dove siamo, in cinque righe\n\n"
              "Aggiornamento del 2026-12-22: HOME è a 8644; la catena diventa 7653, 7374, 7984, 8001 e 8639, "
              "e i giri 23 e 24 chiedono 1426 posti.\n\n"
              "Aggiornamento del 2026-12-21, superato: HOME è a 8646 e la catena diventa 7650.\n\n## Altro\n")
    roadmap = "## La roadmap al 2099-01-01\n\n| 1 | Giro 20, 610 Pokémon | voce A(3) |\n\n## La roadmap al 2026-11-07\n\nHOME a 6223.\n"
    t = lambda s, r: [("scheda", corrente_scheda, s), ("roadmap", corrente_roadmap, r)]
    casi = [
        ("i totali del registro passano", problemi(reg, t(scheda, roadmap)) == []),
        ("un paragrafo successivo superato non conta", "8646" not in " ".join(problemi(reg, t(scheda, roadmap)))),
        ("una sezione della roadmap che non prevale non conta", "6223" not in " ".join(problemi(reg, t(scheda, roadmap)))),
        ("la catena del 2026-12-21 nel primo paragrafo si ferma", any("7650" in p for p in problemi(
            reg, t(scheda.replace("7653, 7374", "7650, 7374"), roadmap)))),
        ("i posti superati si fermano", any("1423" in p for p in problemi(
            reg, t(scheda.replace("chiedono 1426", "chiedono 1423"), roadmap)))),
        ("HOME a un totale superato nella roadmap che prevale si ferma", any("8646" in p for p in problemi(
            reg, t(scheda, roadmap.replace("| voce A(3) |", "| HOME a 8646 |"))))),
        ("una frase che si dichiara storia non si ferma", problemi(
            reg, t(scheda, roadmap.replace("| voce A(3) |", "| allora HOME a 8646 |"))) == []),
        ("una scheda senza «Dove siamo» si ferma", any("non trovo" in p for p in problemi(reg, t("# S\n", roadmap)))),
    ]
    for nome, ok in casi:
        print(("  ok   " if ok else "  FALLITO ") + nome)
    falliti = sum(not ok for _, ok in casi)
    print("catena-home: autotest %s (%d casi)" % ("verde" if not falliti else "rosso", len(casi)))
    return 1 if falliti else 0


def main():
    if "--autotest" in sys.argv:
        return autotest()
    testi = [(p.relative_to(RADICE).as_posix(), f, p.read_text(encoding="utf-8"))
             for p, f in ((SCHEDA, corrente_scheda), (ROADMAP, corrente_roadmap)) if p.exists()]
    pr = problemi(REGISTRO.read_text(encoding="utf-8"), testi)
    for p in pr:
        print("catena-home:", p)
    if pr:
        print("catena-home: ricopiare i totali dal gruppo A del registro, oppure marcare la frase come storia")
        return 1
    print("catena-home: la catena di HOME nella scheda del fuoco e nella ROADMAP è quella del registro (%d testi)" % len(testi))
    return 0


if __name__ == "__main__":
    sys.exit(main())
