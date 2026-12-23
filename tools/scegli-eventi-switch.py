#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Ricostruisce il lotto scelto degli eventi per Switch dal rapporto del lotto completo.

Perché esiste
-------------
Il lotto `_notes/lotti/lotto-eventi-switch-scelta/` è la parte del lotto completo destinata a HOME, e fino al
2026-12-23 nessuno strumento tracciato lo produceva: la selezione era stata fatta a mano, sessione per sessione,
con il criterio «un esemplare per carta di dono», formulato dall'agente il 2026-10-01 e mai deciso dal
proprietario. Quel criterio toglie dal lotto le specie che una carta consegna oltre la prima: l'audit del
2026-12-23 ne ha contate 34 tuple distinte per specie, forma e cromatico, su 12 carte, fra cui Articuno e Zapdos di
Galar cromatici (carta WC8 1), Koraidon cromatico (WC9 1540) e 15 motivi di Spewpa (WA9 1615). ADR-118 vuole invece
tutte le varianti, cromatici compresi.

Il criterio
-----------
Per le carte di dono (basi W*) un esemplare per carta, specie, forma e cromatico; per le distribuzioni senza
carta (Dist9, Might9, Outbreak9, Static8ND) uno per tipo di distribuzione, specie e forma, come prima. Solo
esemplari conformi. Fra le copie con la stessa chiave si preferisce l'italiano, poi l'inglese, poi l'ordine
del rapporto.

Lo strumento non rifà le scelte già fatte: una voce del manifesto attuale la cui chiave il criterio produce resta
identica, file e impronta compresi, perché le copie del lotto completo cambiano a ogni rigenerazione (il seme
casuale del generatore) e una copia già scelta non va sostituita senza motivo. Aggiunge soltanto le chiavi che
mancano, copiando il file dal lotto completo. Una voce del manifesto la cui chiave il completo non produce più non
si toglie in silenzio: la scrittura si ferma e la elenca, e solo `--forza` procede tenendola.

Prima di sovrascrivere, il manifesto attuale si copia in `manifesto.json.vecchio`.

Uso
---
    python tools/scegli-eventi-switch.py --check             esce con 1 se il manifesto non segue il criterio
    python tools/scegli-eventi-switch.py                     aggiorna il lotto scelto
    python tools/scegli-eventi-switch.py --uscita CARTELLA   scrive un lotto nuovo altrove, per provarlo
    python tools/scegli-eventi-switch.py --autotest

Il lotto vive sotto `_notes/`, che Git esclude: in un clone del repository `--check` si ferma.
"""
import argparse
import datetime
import hashlib
import json
import os
import shutil
import sys

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COMPLETO = os.path.join(RADICE, "_notes", "lotti", "lotto-eventi-switch-completo")
SCELTA = os.path.join(RADICE, "_notes", "lotti", "lotto-eventi-switch-scelta")
CRITERIO = ("un esemplare per carta di dono, specie, forma e cromatico (preferita la lingua italiana, poi l'inglese) "
            "e uno per tipo di distribuzione, specie e forma; l'archivio completo resta in lotto-eventi-switch-completo; "
            "scritto da tools/scegli-eventi-switch.py")
# identificativi di lingua della libreria: 4 italiano, 2 inglese
PREFERENZA = {4: 0, 2: 1}


def chiave(e):
    if e["base"].startswith("W"):
        return (e["base"], e.get("carta"), e["numero"], e["forma"], bool(e.get("cromatico")))
    return (e["base"], e["numero"], e["forma"])


def scegli(completo, attuale):
    """Restituisce (esemplari del nuovo manifesto, voci aggiunte, voci orfane).

    `completo` sono gli esemplari del rapporto del lotto completo, `attuale` quelli del manifesto di oggi."""
    gruppi = {}
    for i, e in enumerate(completo):
        if e.get("conforme") and e.get("file"):
            gruppi.setdefault(chiave(e), []).append((PREFERENZA.get(e.get("lingua"), 2), i, e))
    tenute, orfane, viste = [], [], set()
    for v in attuale:
        k = chiave(v)
        if k in gruppi and k not in viste:
            tenute.append(v)
            viste.add(k)
        else:
            orfane.append(v)
    aggiunte = []
    for k, g in gruppi.items():
        if k not in viste:
            aggiunte.append(dict(min(g, key=lambda t: (t[0], t[1]))[2]))
    return tenute + aggiunte, aggiunte, orfane


def sha(percorso):
    with open(percorso, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def leggi(percorso):
    with open(percorso, encoding="utf-8") as f:
        return json.load(f)


def controlla(nuovi, aggiunte, orfane, cartella):
    pr = []
    for v in aggiunte:
        pr.append(f"manca la chiave {chiave(v)}: {v['specie']} {v['file']}")
    for v in orfane:
        pr.append(f"la voce {v['file']} ({v['specie']}) ha una chiave che il lotto completo non produce, o doppia")
    nuove = {id(x) for x in aggiunte}
    for v in nuovi:
        if id(v) in nuove:
            continue
        p = os.path.join(cartella, v["file"])
        if not os.path.exists(p):
            pr.append(f"il file {v['file']} del manifesto non c'è")
        elif sha(p) != v["sha256"]:
            pr.append(f"il file {v['file']} non ha l'impronta del manifesto")
    return pr


def scrivi(nuovi, aggiunte, uscita, quando):
    os.makedirs(uscita, exist_ok=True)
    stessa = os.path.normcase(os.path.abspath(uscita)) == os.path.normcase(os.path.abspath(SCELTA))
    nuove = {id(x) for x in aggiunte}
    for v in nuovi:
        nuovo = id(v) in nuove
        sorgente = os.path.join(COMPLETO if nuovo else SCELTA, v["file"])
        dest = os.path.join(uscita, v["file"])
        if not nuovo and stessa:
            continue
        if nuovo and os.path.exists(dest) and sha(dest) != v["sha256"]:
            sys.exit(f"scegli-eventi-switch: {v['file']} esiste già nel lotto con un contenuto diverso, mi fermo")
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        shutil.copyfile(sorgente, dest)
        if sha(dest) != v["sha256"]:
            sys.exit(f"scegli-eventi-switch: la copia di {v['file']} non ha l'impronta attesa, mi fermo")
        if nuovo:
            v["aggiunto"] = f"{quando}, criterio per carta, specie, forma e cromatico"
    man = os.path.join(uscita, "manifesto.json")
    if os.path.exists(man):
        shutil.copyfile(man, man + ".vecchio")
    with open(man, "w", encoding="utf-8", newline="\n") as f:
        json.dump({"criterio": CRITERIO, "esemplari": nuovi}, f, ensure_ascii=False, indent=2)
        f.write("\n")


def autotest():
    def e(base, carta, numero, forma=0, crom=False, lingua=None, f="x", conforme=True):
        return {"base": base, "carta": carta, "numero": numero, "forma": forma, "cromatico": crom, "lingua": lingua,
                "file": f, "conforme": conforme, "specie": str(numero), "sha256": f}
    completo = [e("WC8", 1, 146, 1, True, 1, "a"), e("WC8", 1, 146, 1, True, 4, "b"), e("WC8", 1, 144, 1, True, 2, "c"),
                e("WC8", 1, 145, 1, True, 5, "d"), e("WC8", 1, 145, 1, True, 2, "e"), e("Dist9", None, 94, 0, False, None, "g"),
                e("Dist9", None, 94, 0, False, None, "h"), e("WC9", 2, 25, 0, False, 4, "i", conforme=False)]
    attuale = [dict(completo[0], file="vecchio-a", sha256="vecchio-a"), dict(completo[6])]
    nuovi, agg, orf = scegli(completo, attuale)
    assert not orf and [v["file"] for v in nuovi] == ["vecchio-a", "h", "c", "e"], [v["file"] for v in nuovi]
    assert [v["file"] for v in agg] == ["c", "e"], "l'italiano, poi l'inglese"
    _, agg2, orf2 = scegli(completo, attuale + [e("WC8", 9, 1, f="z")])
    assert [v["file"] for v in orf2] == ["z"], "una voce orfana deve emergere"
    _, _, orf3 = scegli(completo, attuale + [dict(attuale[1], file="h2")])
    assert [v["file"] for v in orf3] == ["h2"], "una chiave doppia deve emergere"
    assert scegli([completo[7]], [])[0] == [], "un esemplare non conforme non entra"
    print("scegli-eventi-switch: autotest verde (5 casi)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--autotest", action="store_true")
    ap.add_argument("--forza", action="store_true", help="scrive anche con voci orfane, tenendole")
    ap.add_argument("--uscita", default=SCELTA)
    a = ap.parse_args()
    if a.autotest:
        return autotest()
    rapporto = os.path.join(COMPLETO, "rapporto.json")
    manifesto = os.path.join(SCELTA, "manifesto.json")
    for p in (rapporto, manifesto):
        if not os.path.exists(p):
            sys.exit(f"scegli-eventi-switch: manca {os.path.relpath(p, RADICE)} (clone del repository?)")
    attuale = leggi(manifesto)["esemplari"]
    nuovi, aggiunte, orfane = scegli(leggi(rapporto)["esemplari"], attuale)
    if a.check:
        pr = controlla(nuovi, aggiunte, orfane, SCELTA)
        for p in pr:
            print("scegli-eventi-switch:", p)
        if pr:
            print(f"scegli-eventi-switch: {len(pr)} problemi; si riscrive il lotto con python tools/scegli-eventi-switch.py")
            sys.exit(1)
        print(f"scegli-eventi-switch: {len(nuovi)} esemplari, il manifesto segue il criterio")
        return
    if orfane and not a.forza:
        for v in orfane:
            print(f"scegli-eventi-switch: voce orfana {v['file']} ({v['specie']})")
        sys.exit("scegli-eventi-switch: ci sono voci orfane, non scrivo; --forza le tiene")
    if orfane:
        nuovi = nuovi[:len(nuovi) - len(aggiunte)] + orfane + aggiunte
    scrivi(nuovi, aggiunte, a.uscita, datetime.date.today().isoformat())
    print(f"scegli-eventi-switch: {len(nuovi)} esemplari ({len(aggiunte)} aggiunti, {len(orfane)} orfani tenuti), "
          f"scritto {a.uscita}")


if __name__ == "__main__":
    main()
