#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Censimento delle copie secondarie di HOME che si possono parcheggiare in Scarlatto o Violetto prima dei giri 23 e 24.

Perché esiste
-------------
Il 2026-12-10 il proprietario ha deciso di parcheggiare in Scarlatto o Violetto «i Pokémon meno importanti, che sono solo
copie secondarie». Nessun gioco Pokémon per Switch ha la copia dei salvataggi nel cloud, quindi un esemplare parcheggiato
non ha copia di riserva (`PARCHEGGIO-SWITCH.md`, verifica del 2026-12-10): conviene che sia un esemplare la cui perdita non
tolga niente alla collezione, cioè uno che in HOME ha un gemello uguale in tutto ciò che il progetto misura.

Una copia è secondaria se in HOME resta un gemello con la stessa chiave: uguali in tutto salvo i valori casuali, la
posizione e le date (PID, valori individuali, natura, impronta, box, posto, date d'incontro e d'uovo), cioè con specie, forma,
sesso, cromatico, gioco, sfera, luogo, livello d'incontro, incontro, fiocchi, allenatore, ID, lingua, mosse, abilità, formato,
generazione e oggetto uguali. Due eccezioni la stringono: un esemplare d'evento (una carta, cioè un incontro che non è
selvatico, uovo, statico, scambio di gioco, Console Virtuale, Bosco Intrecciato, Pokéwalker, Radar dei Sogni o dono del gioco)
deve avere uguali anche PID, costante di cifratura, valori individuali, natura e livello, perché le carte gemelle si
riconoscono da quelli; un Dunsparce deve avere uguale la costante di cifratura, che decide il Dudunsparce a tre segmenti.
Resta in HOME l'originale catturato dal proprietario se c'è (Verde Foglia, Diamante, Smeraldo, Rubino), altrimenti il primo
nell'ordine dei giri; gli originali non sono mai candidati.

La chiave non è un'ipotesi: il 2026-12-10 il controllo prima di Bank simulato senza le copie secondarie (`HOME_SIMULA_TOLTI`
di `tools/in_home.py`) ha dato lo stesso esito di prima, con le stesse mosse, gli stessi eventi e lo stesso marchio Game
Boy. Le chiavi più larghe provate lo stesso giorno non reggevano: senza le date e senza la protezione degli eventi
(854 copie) 50 eventi passavano da «in HOME sotto una carta gemella» a «prodotto, non in HOME»; senza mosse (932 copie, e le
707 della prima versione di questo strumento) si perdevano 41 mosse, il Dunsparce della costante multipla di 100 e 42
obblighi delle decisioni.

Il gioco accetta o no un esemplare secondo `PersonalTable.SV.IsPresentInGame` di PKHeX.Core, letto da
`tools/pkhex-parcheggio-switch` con il secondo argomento.

Uso
---
    python tools/censimento-parcheggio.py            stampa il conto e scrive pokedex-home-completo/data/censimento-parcheggio.json
    python tools/censimento-parcheggio.py --check    esce con 1 se il file scritto non è allineato
"""
import collections
import json
import os
import subprocess
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
GIUDIZI = os.path.join(RADICE, "_notes", "lavoro", "giudizi-copie")
# HOME come sarà dopo la liberazione e i giri 20, 21 e 22, cioè al momento del primo parcheggio
os.environ["HOME_SIMULA_GIRO"] = "GIRO20=" + os.path.join(GIUDIZI, "sim-giri20-22-senza-doppioni.json")
os.environ["HOME_SIMULA_LIBERATI"] = "1"
sys.path.insert(0, QUI)
import in_home  # noqa: E402

USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "censimento-parcheggio.json")
PARCHEGGIO = os.path.join(QUI, "pkhex-parcheggio-switch")
SV = "Scarlatto o Violetto"
# HOME dopo il giro 22 con le copie senza doppioni e le 279 liberate: 8639, 8636 dal 2026-12-20 dopo i 3 Tatsugiri portati in
# Leggende Z-A, 8639 dal 2026-12-22 dopo i 3 doni di Z-A ritirati da HOME (restano 361 posti); il giro 23 ne porta 892 (copia v2 senza 5 doppioni), il 24 con coda e copia giapponese 895
SERVONO = {"prima del giro 23": 531, "prima del giro 24": 895}


ORIGINALI = ("VERDEFOGLIA", "DIAMANTE", "SMERALDO", "RUBINO")
DAL_GIOCO = ("Wild Encounter", "Egg", "Static Encounter", "Virtual Console Transfer", "Entree Forest", "In-game Trade",
             "Pokéwalker", "Dream Radar", "Gift Encounter", "Trade Encounter", "Shadow")


def chiave(x):
    k = (x["numero"], x["forma_n"], x["sesso"], x["cromatico"], x["gioco"], x["sfera"], x["luogo"], x["livello_incontro"],
         x["evento"], tuple(sorted(x["fiocchi"])), x["allenatore"], x["id"], x.get("sid"), x["lingua"],
         tuple(x.get("mosse_en", [])), x.get("abilita_en"), x.get("formato_lotto"), x.get("generazione"), x.get("oggetto"))
    if x["numero"] == 206:
        k += (x["ec"],)
    if not x["evento"].startswith(DAL_GIOCO):
        k += (x["pid"], x["ec"], tuple(x["iv"]), x["natura"], x["livello"])
    return k


def gruppi(esemplari):
    """Gli esemplari di HOME divisi per chiave, con l'originale del proprietario in testa quando c'è."""
    g = collections.OrderedDict()
    for gr, x in esemplari:
        g.setdefault(chiave(x), []).append((gr, x))
    return [sorted(m, key=lambda gx: not gx[0].startswith(ORIGINALI)) for m in g.values()]


def accettati(esemplari):
    coppie = sorted({(x["numero"], x["forma_n"]) for _, x in esemplari})
    ingresso = os.path.join(in_home._tempfile.gettempdir() if hasattr(in_home, "_tempfile") else os.environ.get("TEMP", "."),
                            "censimento-parcheggio-ingresso.json")
    uscita = ingresso.replace("ingresso", "uscita")
    json.dump({"home": coppie, "nuovi": []}, open(ingresso, "w", encoding="utf-8"))
    r = subprocess.run(["dotnet", "run", "-c", "Release", "--no-build", "--project", PARCHEGGIO, "--", ingresso, uscita],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("pkhex-parcheggio-switch fallito: " + r.stdout[-400:] + r.stderr[-400:])
    return {(a["specie"], a["forma"]): a["giochi"] for a in json.load(open(uscita, encoding="utf-8"))}


def censimento():
    copie = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    esemplari = in_home.esemplari_in_home(copie)
    giochi = accettati(esemplari)
    voci = []
    for m in gruppi(esemplari):
        t = m[0]
        for g, x in m[1:]:
            if g.startswith(ORIGINALI):
                continue
            voci.append({"dove": "nei giri 20-22" if g == "GIRO20" else "in HOME", "gruppo": g, "box": x["box"], "posto": x["posto"],
                         "impronta": x["impronta"], "specie": x["specie"], "forma": x["forma"], "gioco": x["gioco"], "sfera": x["sfera"],
                         "livello": x["livello"], "data_incontro": x["data_incontro"], "accetta_sv": SV in giochi.get((x["numero"], x["forma_n"]), []),
                         "gemello": {"gruppo": t[0], "box": t[1]["box"], "posto": t[1]["posto"]}})
    voci.sort(key=lambda v: (v["dove"], v["gruppo"], v["box"], v["posto"]))
    conta = collections.Counter(v["dove"] for v in voci)
    return {"perimetro": "HOME simulata dopo la liberazione e i giri 20, 21 e 22 (%d esemplari in HOME); %s secondo "
                         "PersonalTable.SV di PKHeX.Core" % (len(esemplari), SV),
            "in_home": conta["in HOME"], "nei_giri": conta["nei giri 20-22"], "accettate_sv": sum(v["accetta_sv"] for v in voci),
            "servono": SERVONO, "totale": len(voci), "copie": voci}


def main():
    c = censimento()
    testo = json.dumps(c, ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        vecchio = open(USCITA, encoding="utf-8").read() if os.path.exists(USCITA) else ""
        if vecchio != testo:
            print("censimento-parcheggio.json disallineato: python tools/censimento-parcheggio.py")
            return 1
        print("censimento del parcheggio allineato: %d copie secondarie" % c["totale"])
        return 0
    open(USCITA, "w", encoding="utf-8", newline="\n").write(testo)
    print("copie secondarie: %d (in HOME %d, nei giri 20-22 %d), accettate da %s %d; posti che servono ai giri 23 e 24: %d" % (
        c["totale"], c["in_home"], c["nei_giri"], SV, c["accettate_sv"], sum(SERVONO.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
