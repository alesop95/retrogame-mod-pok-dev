#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Si ferma se un giro non ancora passato in HOME porta un doppione.

Perché esiste
-------------
Il 2026-12-10 il proprietario ha trovato che i giri preparati portavano in HOME esemplari che poi si sarebbero dovuti
liberare: 27 nei giri 20 e 22, e la verifica dello stesso giorno ne ha trovati altri 5 nel giro 23. La causa misurata è
che ogni controllo del progetto chiedeva se mancasse qualcosa, e nessuno se qualcosa fosse già presente identico: ogni
voce produceva il proprio esemplare anche quando un'altra voce, o un giro precedente, ne aveva già uno uguale (279 copie
doppie in HOME, 166 nate dentro lo stesso lotto). Questo controllo è la domanda che mancava, posta sui giri pronti.

Che cosa fa. Simula HOME dopo la liberazione e tutti i giri pronti (`GIRI` qui sotto, un giudizio di
`tools/pkhex-elenco-copie` per copia) e raggruppa gli esemplari con la chiave verificata di
`tools/censimento-parcheggio.py`. Un esemplare di un giro pronto che ha un gemello, in HOME o in un giro, è un doppione:
lo strumento lo elenca ed esce con 1. Si toglie con `tools/pkhex-togli-posti` in una copia nuova, che si giudica e si
mette al posto della vecchia in `GIRI` e nel runbook. I 91 esemplari del giro 18 per le sfide di scambio non sono
contati, perché `in_home` li tiene fuori dalla collezione.

Uso
---
    python tools/doppioni-nei-giri.py --check
"""
import importlib.util
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
GIUDIZI = os.path.join(RADICE, "_notes", "lavoro", "giudizi-copie")
# i giudizi dei giri pronti, nell'ordine in cui si fanno; si aggiorna quando un giro cambia copia. Un giro passato in HOME
# non va tolto a mano: dal 2026-12-23 un gruppo segnato «in HOME» in STATO_GRUPPO di stampa-collezione.py non è più un giro
# pronto (`salta` qui sotto, e `in_home.py` lo toglie dalla simulazione), con lo stesso gesto del punto 18.
GIRI = ["sim-giri20-22-senza-doppioni.json", "giro23-v2-20261210.json", "giri23-24-20261209.json"]
SALTA = {"giri23-24-20261209.json": {"GIRO23"}}  # la copia del giro 23 in quel giudizio è la vecchia, sostituita dalla v2


def salta(nome, gruppo, gruppi_in_home):
    """Vero se la copia di quel gruppo, nel giudizio `nome` di GIRI, non è un giro pronto: sostituita o già in HOME."""
    return gruppo in SALTA.get(nome, ()) or gruppo in gruppi_in_home

if __name__ == "__main__":
    copie = []
    for nome in GIRI:
        p = os.path.join(GIUDIZI, nome)
        if not os.path.exists(p):
            print("doppioni-nei-giri: giudizio assente (%s), controllo saltato: in un clone i giudizi non ci sono" % nome)
            sys.exit(0)
        copie += [c for c in json.load(open(p, encoding="utf-8"))["copie"] if c["gruppo"] not in SALTA.get(nome, ())]
    sim = os.path.join(os.environ.get("TEMP", GIUDIZI), "doppioni-nei-giri.json")
    json.dump({"copie": copie}, open(sim, "w", encoding="utf-8"), ensure_ascii=False)
    os.environ["HOME_SIMULA_GIRO"] = "GIRO20=" + sim
    os.environ["HOME_SIMULA_LIBERATI"] = "1"
    os.environ.pop("HOME_SIMULA_TOLTI", None)
    sys.path.insert(0, QUI)
    import in_home  # noqa: E402  (prima di censimento-parcheggio, che altrimenti fisserebbe la sua simulazione)
    s = importlib.util.spec_from_file_location("censimento_parcheggio", os.path.join(QUI, "censimento-parcheggio.py"))
    cp = importlib.util.module_from_spec(s)
    s.loader.exec_module(cp)
    tutte = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    # i giri pronti sono i gruppi che la simulazione aggiunge davvero: un gruppo già in HOME ne esce da solo
    copie = [c for c in copie if c["gruppo"] in in_home.GRUPPI_SIMULATI]
    pronti = {c["copia"] for c in copie}
    esemplari = [(c["copia"], x) for c in tutte for x in c["esemplari"] if in_home.in_home(c["gruppo"], x)]
    doppi = [(g, x, m[0]) for m in cp.gruppi(esemplari) for g, x in m[1:] if g in pronti]
    if doppi:
        for g, x, t in doppi:
            print("DOPPIONE: %s box %d posto %d %s, gemello in %s box %d posto %d" % (
                g.replace("\\", "/").split("/")[-2], x["box"], x["posto"], x["specie"], t[0].replace("\\", "/").split("/")[-2], t[1]["box"], t[1]["posto"]))
        print("doppioni-nei-giri: %d doppioni nei giri pronti; toglierli con tools/pkhex-togli-posti prima di consegnare il giro" % len(doppi))
        sys.exit(1)
    print("doppioni-nei-giri: nessun doppione in %d esemplari dei giri pronti" % sum(len(c["esemplari"]) for c in copie))
