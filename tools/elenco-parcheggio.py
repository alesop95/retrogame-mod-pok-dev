#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Il foglio da stampare delle copie doppie da liberare in più.

Perché esiste
-------------
Il 2026-12-10 il proprietario ha chiesto se nella liberazione in HOME ci fosse altro di davvero doppio. `tools/censimento-parcheggio.py`
lo dice con una chiave verificata contro il controllo prima di Bank; questo strumento ne fa il foglio che il proprietario usa
davanti a HOME. I gruppi uguali si danno con quanti ne hai e quanti ne liberi, perché quali non importa; l'etichetta
«Bank N» di HOME è il box della copia da cui l'esemplare è passato (verificato dal proprietario il 2026-11-16). I 91 esemplari del giro 18 fatti per le sfide di scambio
(ADR-146) non sono mai candidati né gemelli, perché `in_home` li conta fuori dalla collezione. La prima versione dello stesso giorno era il foglio del
parcheggio delle 707 copie della chiave larga, che la verifica ha smentito.

Uso
---
    python tools/elenco-parcheggio.py    scrive _notes/stampa/parcheggio/DOPPIONI.md e .pdf (non tracciati)
"""
import collections
import importlib.util
import io
import os
import subprocess
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
_s = importlib.util.spec_from_file_location("censimento_parcheggio", os.path.join(QUI, "censimento-parcheggio.py"))
cp = importlib.util.module_from_spec(_s)
_s.loader.exec_module(cp)

USCITA = os.path.join(RADICE, "_notes", "stampa", "parcheggio")
DS = os.path.join(RADICE, "pokedex-home-completo", "design-system")
SV = cp.SV
# I gruppi dei giri simulati e il loro nome vengono da `in_home` (dal 2026-12-23): fino a quel giorno la prova era
# `gruppo == "GIRO20"`, e dopo il punto 18 del giro 20 i Pokémon veri del giro, in HOME, sarebbero finiti fra i doppi
# «dopo i giri» da liberare. Un giro segnato «in HOME» esce dalla simulazione e da questo foglio da solo.
SIMULATI = cp.in_home.GRUPPI_SIMULATI
_n = cp.in_home.numeri_simulati()
DOPO_GIRI = ("dopo i giri " + ", ".join(map(str, _n[:-1])) + " e " + str(_n[-1])) if len(_n) > 1 else (
    "dopo il giro %d" % _n[0] if _n else "dopo i giri simulati")
DOPO_BREVE = "dopo i " + cp.in_home.nome_giri_simulati() if len(_n) > 1 else DOPO_GIRI
GIOCHI = {"RD": "Rosso", "GN": "Verde", "BU": "Blu", "YW": "Giallo", "GD": "Oro", "SI": "Argento", "C": "Cristallo",
          "R": "Rubino", "S": "Zaffiro", "E": "Smeraldo", "FR": "Rosso Fuoco", "LG": "Verde Foglia", "CXD": "Colosseum o XD",
          "D": "Diamante", "P": "Perla", "Pt": "Platino", "HG": "HeartGold", "SS": "SoulSilver", "B": "Nero", "W": "Bianco",
          "B2": "Nero 2", "W2": "Bianco 2", "X": "X", "Y": "Y", "OR": "Rubino Omega", "AS": "Zaffiro Alpha", "SN": "Sole",
          "MN": "Luna", "US": "Ultrasole", "UM": "Ultraluna", "GO": "GO"}

def dati():
    copie = cp.json.load(open(cp.in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    esemplari = cp.in_home.esemplari_in_home(copie)
    return [m for m in cp.gruppi(esemplari) if len(m) > 1]


def riga(membri, dove):
    """Un gruppo di copie uguali, con quante ne restano e quante si liberano in quel momento."""
    x = membri[0][1]
    da_togliere = [m for m in membri[1:] if not m[0].startswith(cp.ORIGINALI) and (m[0] in SIMULATI) == (dove == "giri")]
    presenti = [m for m in membri if dove == "giri" or m[0] not in SIMULATI]
    nome = x["specie"] + (" (%s)" % x["forma"] if x["forma"] else "")
    segni = ("★ " if x["cromatico"] else "") + {"M": "♂", "F": "♀"}.get(x["sesso"], "")
    return {"numero": x["numero"], "nome": nome, "segni": segni, "gioco": GIOCHI.get(x["gioco"], x["gioco"]), "sfera": x["sfera"],
            "livelli": sorted({m[1]["livello"] for m in presenti}), "allenatore": "%s %s" % (x["allenatore"], x["id"]),
            "hai": len(presenti), "libera": len(da_togliere), "etichette": sorted({m[1]["box"] for m in presenti}),
            "originale": GIOCHI.get(membri[0][1]["gioco"]) if membri[0][0].startswith(cp.ORIGINALI) else None,
            "evento": not x["evento"].startswith(cp.DAL_GIOCO)}


def tex(s):
    return (s.replace("\\", "/").replace("&", r"\&").replace("%", r"\%").replace("#", r"\#").replace("_", r"\_")
            .replace("★", r"$\bigstar$").replace("♂", "maschio").replace("♀", "femmina"))


def voce(r):
    tieni = r" \textbullet\ \textbf{tieni quello di %s}" % tex(r["originale"]) if r["originale"] else ""
    return r"\V{\textbf{%d %s} %s \textbullet\ %s \textbullet\ %s \textbullet\ liv. %s \textbullet\ %s \textbullet\ ne hai %d, \textbf{libera %d}%s \textbullet\ {\scriptsize %s}}" % (
        r["numero"], tex(r["nome"]), tex(r["segni"]), tex(r["gioco"]), tex(r["sfera"]), ", ".join(map(str, r["livelli"])),
        tex(r["allenatore"]), r["hai"], r["libera"], tieni, ", ".join("Bank %d" % e for e in r["etichette"]))


def main():
    gruppi = dati()
    ora = sorted((r for r in (riga(m, "ora") for m in gruppi) if r["libera"]), key=lambda r: (r["numero"], r["nome"], r["gioco"]))
    dopo = sorted((r for r in (riga(m, "giri") for m in gruppi) if r["libera"]), key=lambda r: (r["numero"], r["nome"], r["gioco"]))
    n_ora, n_dopo = sum(r["libera"] for r in ora), sum(r["libera"] for r in dopo)
    os.makedirs(USCITA, exist_ok=True)
    md = ["# Copie doppie da liberare in più, foglio del 2026-12-10", "",
          "Da `tools/elenco-parcheggio.py` sul censimento verificato di `tools/censimento-parcheggio.py`: %d da liberare adesso in %d gruppi, %d %s in %d gruppi." % (n_ora, len(ora), n_dopo, DOPO_BREVE, len(dopo)), "",
          "| Quando | N. | Pokémon | Gioco | Sfera | Livelli | Allenatore | Ne hai | Libera | Etichette |", "|---|---|---|---|---|---|---|---|---|---|"]
    for quando, righe in (("adesso", ora), (DOPO_BREVE, dopo)):
        for r in righe:
            md.append("| %s | %d | %s %s | %s | %s | %s | %s | %d | %d | %s |" % (quando, r["numero"], r["nome"], r["segni"], r["gioco"], r["sfera"],
                      ", ".join(map(str, r["livelli"])), r["allenatore"], r["hai"], r["libera"], ", ".join("Bank %d" % e for e in r["etichette"])))
    io.open(os.path.join(USCITA, "DOPPIONI.md"), "w", encoding="utf-8", newline="\n").write("\n".join(md) + "\n")

    car = os.path.join(RADICE, "_notes", "design-system", "caratteri").replace("\\", "/") + "/"
    t = [r"""\documentclass[8pt,a4paper]{extarticle}
\usepackage[top=8mm,bottom=10mm,left=12mm,right=8mm]{geometry}
\def\DScaratteri{%s}
\input{%s}
\usepackage[italian]{babel}
\usepackage{amssymb}
\usepackage{multicol}
\setlength{\parindent}{0pt}
\setlength{\columnsep}{5mm}
\setlength{\columnseprule}{0.3pt}
\pagestyle{plain}
\newcommand{\V}[1]{\par\hangindent=4mm\hangafter=1\noindent$\square$\,#1\par}
\begin{document}
""" % (car, os.path.join(DS, "collezione-stile.tex").replace("\\", "/")),
         r"{\DStitoli\bfseries\fontsize{15}{18}\selectfont\color{DSrosso} Copie doppie da liberare in più}\hfill{\DSdati\small 10 dicembre 2026 \textbullet\ \textbf{%d} da liberare}\par\smallskip" % n_ora,
         r"{\footnotesize \textbf{Che cosa sono.} Pokémon generati che in HOME hanno un gemello uguale in tutto ciò che la collezione conta: stessa specie, forma, sesso, gioco, sfera, luogo, allenatore, mosse, abilità e fiocchi; cambiano solo i valori nascosti, la natura e la data. Gli eventi, invece, sono qui solo se sono uguali anche nei valori nascosti. \textbf{Verificato}: ho rifatto il controllo prima di Bank senza tutti questi, e il risultato è identico. \textbf{Come.} In HOME cerca la specie nell'etichetta \textbf{Bank N} indicata; ne hai \emph{Ne hai}, ne liberi \emph{Libera}, \textbf{quali non importa}. Dove è scritto \emph{tieni quello di \dots} c'è anche il tuo originale catturato in quel gioco: quello non si tocca. $\bigstar$ = cromatico. A fine lista mandami la foto del totale: deve essere quello di prima meno %d.}\par\smallskip\hrule\smallskip" % n_ora,
         r"{\DStitoli\bfseries\small Dopo la liberazione dei 996}\par\smallskip\begin{multicols}{2}\footnotesize"]
    t += [voce(r) for r in ora]
    if dopo:
        t.append(r"\end{multicols}\smallskip\hrule\smallskip{\DStitoli\bfseries\small %s: arrivano con i giri}\par\smallskip{\footnotesize Le etichette sono quelle del giro: Bank 1-32 del giro in cui arrivano.}\par\begin{multicols}{2}\footnotesize" % (DOPO_GIRI[0].upper() + DOPO_GIRI[1:]))
        t += [voce(r) for r in dopo]
    t.append(r"\end{multicols}\end{document}")
    io.open(os.path.join(USCITA, "DOPPIONI.tex"), "w", encoding="utf-8", newline="\n").write("\n".join(t) + "\n")
    for _ in range(2):
        r = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", "DOPPIONI.tex"], cwd=USCITA,
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise SystemExit("lualatex non ha compilato il foglio: " + r.stdout[-800:])
    print("adesso %d in %d gruppi, dopo i giri %d in %d gruppi; scritto %s" % (n_ora, len(ora), n_dopo, len(dopo), os.path.join(USCITA, "DOPPIONI.pdf")))


if __name__ == "__main__":
    main()
