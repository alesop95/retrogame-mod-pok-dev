#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Lega ogni esemplare con la data fuori finestra al suo sostituto e compone l'elenco stampabile di ciò che va liberato in HOME.

Perché esiste
--------------
Il 2026-11-16 il proprietario ha deciso di rigenerare i doni da carta con una data di incontro fuori dalla finestra
dell'evento (ADR-126). `tools/pkhex-ridata` ha scritto gli esemplari con la data nuova, e `tools/pkhex-scrivi-salvataggio`
li ha messi nelle copie RIDATA1 (Rubino Omega) e RIDATA2 (Ultraluna), insieme ai due Jirachi cromatici di terza
generazione, che non sostituiscono nessuno. In HOME restano intanto gli esemplari vecchi, che vanno liberati a mano,
uno per uno, e il proprietario vuole stamparne l'elenco con tutto ciò che serve a riconoscere ciascuno e con il totale
di HOME atteso a ogni passo.

Questo strumento lega ogni posto delle copie nuove al posto della copia vecchia da cui viene, attraverso il nome del
file d'origine che il rapporto della copia conserva (GRUPPO-bBOX-pPOSTO-SPECIE), e scrive:
`pokedex-home-completo/data/sostituzioni-ridata.json`, che `tools/stampa-collezione.py` usa per lo stato dei pedigree;
`pokedex-home-completo/data/esito-ridata.json`, l'esito di `tools/pkhex-ridata` per ogni esemplare del piano;
e, con `--stampa`, l'elenco per etichetta in `_notes/stampa/da-liberare/`, in Markdown e in PDF da stampare. L'elenco non
entra in Git e non si tiene: il proprietario lo stampa e lo cancella, perché si rigenera dai dati (2026-11-16).

In HOME l'etichetta «Bank N» corrisponde al box N della copia da cui l'esemplare è passato: verificato dal proprietario il
2026-11-16 sul Pumpkaboo di HOME2, box 23, che sta sotto «Bank 23». Al momento della liberazione in HOME ci sono sia il
vecchio sia il sostituto, uguali in tutto salvo la data di incontro: il vecchio si riconosce dall'etichetta e dalla data.

Uso
---
    python tools/elenco-da-liberare.py            scrive i file tracciati
    python tools/elenco-da-liberare.py --stampa   e scrive l'elenco Markdown e il PDF da stampare
    python tools/elenco-da-liberare.py --check    esce con 1 se i file tracciati non sono allineati
    python tools/elenco-da-liberare.py --foto N   dal totale N di una foto di HOME, quanti risultano liberati (dedotto)
"""

import argparse
import collections
import importlib.util
import io
import json
import os
import re
import subprocess
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
import rigenera_sicuro  # noqa: E402

RADICE = os.path.dirname(QUI)
GIUDIZIO_NUOVE = os.path.join(RADICE, "_notes", "lavoro", "giudizi-copie", "ridata-20261116b.json")
MANIFESTO = os.path.join(RADICE, "_notes", "lotti", "lotto-ridata-20261116c", "manifesto.json")
USCITA_JSON = os.path.join(RADICE, "pokedex-home-completo", "data", "sostituzioni-ridata.json")
USCITA_ESITI = os.path.join(RADICE, "pokedex-home-completo", "data", "esito-ridata.json")
USCITA_MD = os.path.join(RADICE, "_notes", "stampa", "da-liberare", "DA-LIBERARE-IN-HOME.md")
USCITA_PDF = os.path.join(RADICE, "_notes", "stampa", "da-liberare")
DS = os.path.join(RADICE, "pokedex-home-completo", "design-system")
ORIGINE = re.compile(r"/(?:pk6|pk7)/([A-Z0-9]+)-b(\d+)-p(\d+)-\d+\.pk[67]$")
AGGIUNTI = "lotto-jirachi-cromatico-"

# Il totale di HOME, letto dalla foto del proprietario del 2026-11-13, e la sequenza dei giri di ADR-126. Gli esemplari
# di Verde Foglia vengono dopo la liberazione, in un giro loro (correzione del proprietario del 2026-11-16), e qui non si contano.
HOME_OGGI = 6223
GIRO_RIDATA = {"RIDATA2": 12, "RIDATA1": 13}
# Il giro 14, DIAMANTE1 (ADR-130, ADR-131), è entrato in HOME il 2026-11-17 prima che cominciasse la liberazione:
# foto del proprietario con 7466, cioè 7221 più 245. I suoi esemplari non sono voci dell'elenco, ma spostano i totali.
GIRO14_DIAMANTE = 245
# Il giro 15, VERDEFOGLIA1 (ADR-140), è entrato in HOME il 2026-11-24, anch'esso prima della liberazione: foto del
# proprietario con 7825, cioè 7466 più 359.
GIRO15_VERDEFOGLIA = 359
# Il giro 16, ZAFFIRO1 (ADR-140, ADR-141), è entrato in HOME il 2026-11-25, prima della liberazione: foto del
# proprietario con 7892, cioè 7825 più 67.
GIRO16_ZAFFIRO = 67
# Il giro 17, GIRO17 (ADR-142, ADR-143, ADR-144), è entrato in HOME il 2026-11-26, prima della liberazione: foto del
# proprietario con 8557, cioè 7892 più 665.
GIRO17_CHIUSURA = 665
# Il giro 18, GIRO18 (ADR-146, ADR-147), è entrato in HOME il 2026-11-30, dopo i tre «ウッツ?» e prima delle altre voci:
# foto del proprietario con 8647, cioè 8554 più 93. I 91 degli scambi lasciano HOME uno per uno con uno scambio, che porta
# in cambio un altro Pokémon, quindi non spostano il totale.
GIRO18_SCAMBI = 93
# Il giro 19, GIRO19 (ADR-155), è entrato in HOME il 2026-12-02, prima della liberazione: foto del proprietario con 8649,
# cioè 8647 più Rattata e Raticate di Alola cromatici.
GIRO19_CROMATICI = 2
# Il 2026-12-20 il proprietario ha portato da HOME in Leggende Z-A tre Tatsugiri, uno per forma, per una missione
# secondaria (foto del 2026-12-20, ore 21:02): Adagiata giapponese di みお livello 75, Tesa coreana di 피스맛쥐오 livello 51,
# Arcuata giapponese di すやあ livello 40. Non sono esemplari dei giri; il totale di HOME scende di 3.
USCITI_ZA = 3
# Il 2026-12-22 il proprietario ha ritirato dai Regali misteriosi di HOME i tre doni del collegamento con Leggende Z-A,
# Chikorita, Tepig e Totodile (foto del 2026-12-22 ore 14:38, HOME a 8644 con i tre gia' dentro). Il totale sale di 3.
REGALI_ZA = 3
# Da liberare anche fuori dalla ridatazione (ADR-144): i tre Pokémon dello staff del Daisuki Club passati il 2026-11-07
# con l'allenatore «ウッツ?», perché la libreria scriveva «?» al posto del trattino largo della fonte. I sostituti, con
# «ウッツー» e le date degli scambi GTS, sono nel giro 17. In HOME il vecchio sta sotto «Bank 19», il nuovo sotto «Bank 23».
# I tre sono stati liberati dal proprietario il 2026-11-27, prima delle altre voci: foto con HOME a 8554, cioè 8557 meno 3.
ALTRI_LIBERATI = "2026-11-27"
ALTRI_DA_LIBERARE = [
    {"specie": "129 Magikarp", "sesso": "F", "livello": 5, "allenatore": "ウッツ?", "id": "01256", "data": "2026-11-07",
     "copia": "HOME9", "box": 19, "posto": 6, "sostituto": "Bank 23, GIRO17 box 23 posto 3, ウッツー, maschio, data 2013-02-20"},
    {"specie": "420 Cherubi", "sesso": "F", "livello": 1, "allenatore": "ウッツ?", "id": "43393", "data": "2026-11-07",
     "copia": "HOME9", "box": 19, "posto": 11, "sostituto": "Bank 23, GIRO17 box 23 posto 5, ウッツー, data 2012-05-02"},
    {"specie": "214 Heracross", "sesso": "M", "livello": 38, "allenatore": "ウッツ?", "id": "43393", "data": "2026-11-07",
     "copia": "HOME9", "box": 19, "posto": 22, "sostituto": "Bank 23, GIRO17 box 23 posto 4, ウッツー, data 2011-09-07"},
]

_s = importlib.util.spec_from_file_location("cdi", os.path.join(QUI, "controlla-date-incontro.py"))
cdi = importlib.util.module_from_spec(_s)
_s.loader.exec_module(cdi)

SESSO = {"M": "♂", "F": "♀"}


def livello(r):
    m = re.match(r"(\d+)", r["Livello"])
    return m.group(1) if m else r["Livello"]


def componi():
    vecchi = {(r["_gruppo"], int(r["Box"]), int(r["Posto"])): r for r in cdi.leggi_pedigree()}
    sostituzioni, aggiunti, per_copia = [], [], collections.Counter()
    for copia in json.load(open(GIUDIZIO_NUOVE, encoding="utf-8"))["copie"]:
        per_copia[copia["gruppo"]] = len(copia["esemplari"])
        for e in copia["esemplari"]:
            if AGGIUNTI in e["origine"]:
                aggiunti.append((copia["gruppo"], e))
                continue
            m = ORIGINE.search(e["origine"])
            if not m:
                raise SystemExit("origine non riconosciuta in %s: %s" % (copia["gruppo"], e["origine"]))
            chiave = (m.group(1), int(m.group(2)), int(m.group(3)))
            r = vecchi.get(chiave)
            if r is None:
                raise SystemExit("posto d'origine assente dai pedigree: %s" % (chiave,))
            sostituzioni.append({
                "gruppo_vecchio": chiave[0], "box_vecchio": chiave[1], "posto_vecchio": chiave[2],
                "impronta_vecchia": r["Impronta"], "data_vecchia": r["Data"],
                "gruppo_nuovo": copia["gruppo"], "box_nuovo": e["box"], "posto_nuovo": e["posto"],
                "impronta_nuova": e["impronta"], "data_nuova": e["data_incontro"], "gioco_nuovo": e["gioco"],
                "specie": r["Specie"], "forma": r["Forma"], "sesso": r["Sesso"], "cromatico": r["Cromatico"],
                "livello": livello(r), "sfera": r["Sfera"], "natura": r["Natura"], "abilita": r["Abilità"],
                "mosse": r["Mosse"], "oggetto": r["Oggetto"], "lingua": r["Lingua"], "allenatore": r["Allenatore"],
                "luogo": r["Luogo"], "gioco_vecchio": r["Gioco d'origine"], "evento": r["Evento"],
                "stato_vecchio": r["_stato"],
            })
    sostituzioni.sort(key=lambda s: (s["box_vecchio"], s["specie"], s["gruppo_vecchio"], s["posto_vecchio"]))
    per_etichetta = collections.defaultdict(list)
    for s in sostituzioni:
        per_etichetta[s["box_vecchio"]].append(s)

    dopo12 = HOME_OGGI + per_copia["RIDATA2"]
    dopo13 = dopo12 + per_copia["RIDATA1"]
    dopo14 = dopo13 + GIRO14_DIAMANTE
    dopo15 = dopo14 + GIRO15_VERDEFOGLIA
    dopo16 = dopo15 + GIRO16_ZAFFIRO
    dopo17 = dopo16 + GIRO17_CHIUSURA
    dopo_utz = dopo17 - (len(ALTRI_DA_LIBERARE) if ALTRI_LIBERATI else 0)
    dopo19 = dopo_utz + GIRO18_SCAMBI + GIRO19_CROMATICI
    dopo_za = dopo19 - USCITI_ZA
    inizio = dopo_za + REGALI_ZA  # il totale da cui parte la liberazione delle etichette
    finale = dopo17 + GIRO18_SCAMBI + GIRO19_CROMATICI - USCITI_ZA + REGALI_ZA - len(sostituzioni) - len(ALTRI_DA_LIBERARE)
    o = ["# Esemplari da liberare in HOME dopo i giri 12 e 13", "",
         "> Documento generato da `tools/elenco-da-liberare.py --stampa`, insieme al PDF accanto. Non si modifica a mano e non si tiene: si rigenera. Il legame fra esemplare vecchio e nuovo sta in `pokedex-home-completo/data/sostituzioni-ridata.json`.", "",
         "Ogni voce è un esemplare già in HOME con la data di incontro fuori dalla finestra dell'evento (ADR-126). Il suo sostituto è uguale in tutto, specie, sesso, livello, sfera, natura, abilità, mosse, allenatore, lingua e statistiche, salvo la data di incontro, e arriva in HOME con i giri 12 (RIDATA2, Ultraluna) e 13 (RIDATA1, Rubino Omega). Si libera solo dopo che entrambi i giri sono passati: se un sostituto non arrivasse, il vecchio sarebbe ancora lì.", "",
         "Come si trova il vecchio. In HOME si apre l'etichetta «Bank N» della voce, che è il box N della copia da cui l'esemplare è passato. Si cerca la specie con quel sesso, quel livello e quell'allenatore, e si apre la scheda: la data di incontro deve essere quella da liberare. Se la data è quella da tenere, quello è il sostituto e non si tocca. Il sostituto di solito sta sotto un'altra etichetta, perché nella copia nuova ha un altro box, ma non sempre: la data decide. Si liberano a gruppi fino a 100, spuntando la casella di ogni voce.", "",
         "## Il totale di HOME", "",
         "| Momento | Totale atteso |", "|---|---|",
         "| Prima dei giri | %d |" % HOME_OGGI,
         "| Dopo il giro 12 (RIDATA2, %d esemplari, compreso il Jirachi cromatico WISHMKR) | %d |" % (per_copia["RIDATA2"], dopo12),
         "| Dopo il giro 13 (RIDATA1, %d esemplari, compreso il Jirachi cromatico CHANNEL) | %d |" % (per_copia["RIDATA1"], dopo13),
         "| Dopo il giro 14 (DIAMANTE1, %d esemplari, entrato prima della liberazione) | %d |" % (GIRO14_DIAMANTE, dopo14),
         "| Dopo il giro 15 (VERDEFOGLIA1, %d esemplari, entrato prima della liberazione) | %d |" % (GIRO15_VERDEFOGLIA, dopo15),
         "| Dopo il giro 16 (ZAFFIRO1, %d esemplari, entrato prima della liberazione) | %d |" % (GIRO16_ZAFFIRO, dopo16),
         "| Dopo il giro 17 (GIRO17, %d esemplari, entrato prima della liberazione) | %d |" % (GIRO17_CHIUSURA, dopo17),
         ] + (["| Dopo i %d «ウッツ?», liberati il %s | %d |" % (len(ALTRI_DA_LIBERARE), ALTRI_LIBERATI, dopo_utz)] if ALTRI_LIBERATI else []) + [
         "| Dopo il giro 18 (GIRO18, %d esemplari, entrato il 2026-11-30 prima della liberazione) | %d |" % (GIRO18_SCAMBI, dopo19 - GIRO19_CROMATICI),
         "| Dopo il giro 19 (GIRO19, %d esemplari, entrato il 2026-12-02 prima della liberazione) | %d |" % (GIRO19_CROMATICI, dopo19),
         "| Dopo i %d Tatsugiri portati in Leggende Z-A il 2026-12-20 | %d |" % (USCITI_ZA, dopo_za),
         "| Dopo i %d doni del collegamento con Leggende Z-A ritirati il 2026-12-22 (Chikorita, Tepig, Totodile) | %d |" % (REGALI_ZA, inizio),
         # Dal 2026-12-23 la riga conta solo le voci ancora da liberare: con i «ウッツ?» già liberati scriveva 999, mentre
         # inizio meno finale fa 996, perché i tre sono già sottratti alla riga che li registra.
         ("| Dopo la liberazione delle %d voci rimaste | %d |" % (len(sostituzioni), finale) if ALTRI_LIBERATI else
          "| Dopo la liberazione di tutte le %d voci | %d |" % (len(sostituzioni) + len(ALTRI_DA_LIBERARE), finale)), "",
         "Il totale cresce di %d rispetto a prima dei giri: sono i due Jirachi cromatici, che non sostituiscono nessuno, i %d di Diamante, i %d di Verde Foglia, i %d di Zaffiro, i %d del giro 17, i %d del giro 18 e i %d del giro 19, meno i %d di «ウッツ?» e i %d Tatsugiri portati in Leggende Z-A, più i %d doni di Leggende Z-A ritirati da HOME. Gli scambi del giro 18 non lo cambiano, perché ogni scambio porta un Pokémon in cambio." % (finale - HOME_OGGI, GIRO14_DIAMANTE, GIRO15_VERDEFOGLIA, GIRO16_ZAFFIRO, GIRO17_CHIUSURA, GIRO18_SCAMBI, GIRO19_CROMATICI, len(ALTRI_DA_LIBERARE), USCITI_ZA, REGALI_ZA), "",
         "## Riepilogo per etichetta, nell'ordine di liberazione", "",
         "| Etichetta | Voci | Totale prima | Totale dopo |", "|---|---|---|---|"]
    totale = inizio
    for box in sorted(per_etichetta):
        n = len(per_etichetta[box])
        o.append("| Bank %d | %d | %d | %d |" % (box, n, totale, totale - n))
        totale -= n
    numero = 0
    totale = inizio
    for box in sorted(per_etichetta):
        voci = per_etichetta[box]
        o += ["", "## Etichetta Bank %d" % box, "",
              "Voci: %d. HOME prima di questa etichetta: %d; dopo: %d." % (len(voci), totale, totale - len(voci)), ""]
        totale -= len(voci)
        for s in voci:
            numero += 1
            o.append(("- [ ] %d. %s%s%s%s, livello %s; %s, %s, %s; allenatore %s, %s; %s, %s. "
                      "Data da liberare %s; il sostituto sta sotto «Bank %d» con la data %s (%s, box %d, posto %d). Copia vecchia %s, box %d, posto %d.") % (
                numero, s["specie"], " " + s["forma"] if s["forma"] else "", " " + SESSO.get(s["sesso"], "") if s["sesso"] else "",
                " cromatico" if s["cromatico"] else "", s["livello"], s["sfera"], s["natura"], s["abilita"],
                s["allenatore"].replace("|", "/"), s["lingua"], s["luogo"], s["gioco_vecchio"],
                s["data_vecchia"], s["box_nuovo"], s["data_nuova"], s["gruppo_nuovo"], s["box_nuovo"], s["posto_nuovo"],
                s["gruppo_vecchio"], s["box_vecchio"], s["posto_vecchio"]))
    o += ["", "## Da liberare per l'allenatore «ウッツ?» (ADR-144)", "",
          ("Voci: %d. Liberate il %s, prima delle etichette: HOME da %d a %d." % (len(ALTRI_DA_LIBERARE), ALTRI_LIBERATI, dopo17, dopo_utz)
           if ALTRI_LIBERATI else "Voci: %d. HOME prima: %d; dopo: %d." % (len(ALTRI_DA_LIBERARE), totale, totale - len(ALTRI_DA_LIBERARE))), ""]
    for a in ALTRI_DA_LIBERARE:
        numero += 1
        o.append(("- [x] " if ALTRI_LIBERATI else "- [ ] ") + "%d. %s %s, livello %d; allenatore %s, ID %s; data %s; sotto «Bank %d» (copia %s, box %d, posto %d). Sostituto: %s." % (
            numero, a["specie"], SESSO[a["sesso"]], a["livello"], a["allenatore"], a["id"], a["data"], a["box"], a["copia"], a["box"], a["posto"], a["sostituto"]))
    o += ["", "## Esemplari nuovi che non sostituiscono nessuno", ""]
    for gruppo, e in aggiunti:
        o.append("- %s %s cromatico, allenatore %s, ID %s, %s, giro %d: copia %s, box %d, posto %d." % (
            e["numero"], e["specie"], e["allenatore"], e["id"], e["gioco"], GIRO_RIDATA[gruppo], gruppo, e["box"], e["posto"]))
    o.append("")
    esiti = {v["impronta"]: {k: v.get(k) for k in ("esito", "campo", "data_vecchia", "data_nuova")}
             for v in json.load(open(MANIFESTO, encoding="utf-8"))["voci"]}
    return {"md": "\n".join(o), "json": json.dumps(sostituzioni, ensure_ascii=False, indent=1) + "\n",
            "esiti": json.dumps(esiti, ensure_ascii=False, indent=1, sort_keys=True) + "\n",
            "n": len(sostituzioni), "per_etichetta": per_etichetta, "aggiunti": aggiunti,
            "totali": (HOME_OGGI, dopo12, inizio, finale), "per_copia": per_copia}


def tex(testo):
    sost = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#", "_": r"\_",
            "{": r"\{", "}": r"\}", "~": r"\textasciitilde{}", "^": r"\textasciicircum{}"}
    return "".join(sost.get(c, c) for c in str(testo))


GEN7 = {"Sole", "Luna", "Ultrasole", "Ultraluna"}


def data_home(iso):
    """La data come la mostra HOME in inglese, cioè mese/giorno/anno, che è ciò che il proprietario legge nella scheda."""
    a, m, g = iso.split("-")
    return "%s/%s/%s" % (m, g, a)


def allenatore_home(s):
    """Nome e ID dell'allenatore come li mostra HOME: ID a sei cifre per la settima generazione, a cinque per la sesta."""
    parti = [p.strip() for p in s["allenatore"].split(",")]
    nome, ident = parti[0], next((p[3:] for p in parti if p.startswith("ID ")), "")
    if ident.isdigit():
        ident = ident.zfill(6 if s["gioco_vecchio"] in GEN7 else 5)
    return nome, ident


def numero_specie(s):
    m = re.match(r"(\d+)", s["specie"])
    return int(m.group(1)) if m else 0


def righe_stampate(c):
    """Le righe del foglio: i Pokémon identici nella stessa etichetta stanno su una riga con il loro numero."""
    n = 0
    for voci in c["per_etichetta"].values():
        n += len({(s["specie"], s["forma"], s["sesso"], s["cromatico"], s["livello"]) + allenatore_home(s) + (s["data_vecchia"],)
                  for s in voci})
    return n


def pdf(c):
    """Il foglio da stampare, ridotto a ciò che serve a riconoscere il vecchio in HOME e a sapere dove sta il sostituto.

    Dal 2026-11-17, su richiesta del proprietario: nel minor numero di pagine, con le sole informazioni che distinguono
    un esemplare in HOME (etichetta, numero e specie, forma, sesso, cromatico, livello, allenatore e ID, data da liberare)
    e con l'etichetta di HOME del sostituto, che prima era data solo come copia e box e ha prodotto un equivoco. Le voci
    identiche nella stessa etichetta si uniscono con il loro numero: si liberano tutte, sono indistinguibili.
    """
    g = json.load(io.open(os.path.join(DS, "tokens.json"), encoding="utf-8"))["geometria"]
    caratteri = os.path.join(RADICE, "_notes", "design-system", "caratteri").replace("\\", "/") + "/"
    oggi, dopo12, prima, finale = c["totali"]
    t = [r"""\documentclass[8pt,a4paper]{extarticle}
\usepackage[top=8mm,bottom=10mm,left=%(a)smm,right=8mm]{geometry}
\def\DScaratteri{%(car)s}
\input{%(stile)s}
\usepackage[italian]{babel}
\usepackage{amssymb}
\usepackage{multicol}
\setlength{\parindent}{0pt}
\setlength{\columnsep}{5mm}
\setlength{\columnseprule}{0.3pt}
\pagestyle{plain}
\newcommand{\V}[1]{\par\hangindent=4mm\hangafter=1\noindent$\square$\,#1\par}
\begin{document}
{\DStitoli\bfseries\fontsize{15}{18}\selectfont\color{DSrosso} Da liberare in HOME}\hfill{\DSdati\small %(n)d Pok\'emon in %(righe)d righe \textbullet\ HOME prima di liberare: \textbf{%(d13)d} \textbullet\ a liberazione finita: \textbf{%(fin)d}}\par\smallskip
{\footnotesize\textbf{Come si libera in sicurezza.} 1) In HOME scegli l'etichetta \textbf{Bank N} del riquadro e cerca la specie. 2) Apri la scheda: allenatore, ID e livello devono essere quelli della riga, e la data di incontro (\emph{fateful encounter on\dots}) deve essere la \textbf{data da liberare}. 3) Solo allora libera. Dopo la freccia ci sono l'etichetta e la data del sostituto, identico salvo la data: una scheda con quella data è il sostituto e non si tocca. Dove è scritto \textbf{stessa data}, vecchio e sostituto differiscono solo per il gioco d'origine e decide l'etichetta: si libera quello sotto la Bank del riquadro. Le date sono scritte come le mostra HOME, mese/giorno/anno. Un \textbf{\texttimes 2} significa due esemplari identici nella stessa etichetta: si liberano entrambi, e la riga conta due nel totale. $\bigstar$ = cromatico.}\par\smallskip
\hrule\smallskip
\begin{multicols}{2}\footnotesize
""" % {"a": g["margine_anelli_mm"], "car": caratteri,
       "stile": os.path.join(DS, "collezione-stile.tex").replace("\\", "/"), "n": c["n"],
       "d13": prima, "fin": finale, "righe": righe_stampate(c)}]
    totale = prima
    for box in sorted(c["per_etichetta"]):
        voci = c["per_etichetta"][box]
        gruppi = collections.OrderedDict()
        for s in sorted(voci, key=lambda s: (numero_specie(s), s["forma"], s["sesso"], s["livello"], s["allenatore"], s["data_vecchia"])):
            nome, ident = allenatore_home(s)
            chiave = (s["specie"], s["forma"], s["sesso"], s["cromatico"], s["livello"], nome, ident, s["data_vecchia"])
            gruppi.setdefault(chiave, []).append(s)
        # Dal 2026-12-21, su richiesta del proprietario: il riquadro conta i Pokémon e le righe, perché una riga con
        # il segno di moltiplicazione vale più Pokémon e «voci» lasciava il dubbio su che cosa si contasse.
        t.append(r"\par\smallskip{\setlength{\fboxsep}{1pt}\colorbox{DSgiallo!35}{\parbox{\linewidth}{\DStitoli\bfseries\small Bank %d\hfill{\DSdati\scriptsize %d Pok\'emon in %d %s \textbullet\ HOME da %d a %d}}}}\par\smallskip" % (
            box, len(voci), len(gruppi), "riga" if len(gruppi) == 1 else "righe", totale, totale - len(voci)))
        totale -= len(voci)
        for (specie, forma, sesso, crom, liv, nome, ident, dv), ss in gruppi.items():
            sostituti = collections.Counter((x["box_nuovo"], x["data_nuova"]) for x in ss)
            dove = "; ".join(("Bank %d %s" % (b, data_home(d))) + (r" \texttimes%d" % k if k > 1 else "")
                             for (b, d), k in sorted(sostituti.items()))
            if any(x["data_nuova"] == dv for x in ss):
                # Tre doni coreani del WCS 2014 hanno cambiato solo il gioco d'origine (ADR-126): la data non li distingue.
                dove += r" {\color{DSrosso}\bfseries stessa data}"
            t.append(r"\V{%s{\bfseries %s}%s%s%s Lv%s \textbullet\ %s %s \hfill {\bfseries %s} $\rightarrow$ {\color{DSseppia}%s}}" % (
                r"{\bfseries\texttimes%d}\ " % len(ss) if len(ss) > 1 else "",
                tex(specie), tex(" " + forma) if forma else "", " " + SESSO.get(sesso, "") if sesso else "",
                r" $\bigstar$" if crom else "", liv, tex(nome), ident, data_home(dv), dove))
    t.append(r"\par\smallskip{\setlength{\fboxsep}{1pt}\colorbox{DSgiallo!35}{\parbox{\linewidth}{\DStitoli\bfseries\small Bank 19, allenatore ウッツ?\hfill{\DSdati\scriptsize %d voci \textbullet\ %s}}}}\par\smallskip" % (
        len(ALTRI_DA_LIBERARE), ("liberate il %s" % ALTRI_LIBERATI) if ALTRI_LIBERATI else ("HOME da %d a %d" % (totale, totale - len(ALTRI_DA_LIBERARE)))))
    for a in ALTRI_DA_LIBERARE:
        t.append(r"\V{{\bfseries %s} %s Lv%d \textbullet\ %s %s \hfill {\bfseries %s} $\rightarrow$ {\color{DSseppia}%s}}" % (
            tex(a["specie"]), SESSO[a["sesso"]], a["livello"], tex(a["allenatore"]), a["id"], data_home(a["data"]), tex(a["sostituto"])))
    t.append(r"\end{multicols}")
    t.append(r"\end{document}")
    os.makedirs(USCITA_PDF, exist_ok=True)
    sorgente = os.path.join(USCITA_PDF, "DA-LIBERARE-IN-HOME.tex")
    with io.open(sorgente, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(t) + "\n")
    r = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", os.path.basename(sorgente)],
                       cwd=USCITA_PDF, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        print(r.stdout[-3000:])
        raise SystemExit("lualatex non ha compilato l'elenco da liberare")
    for est in (".aux", ".log"):
        p = os.path.splitext(sorgente)[0] + est
        if os.path.exists(p):
            os.remove(p)
    return os.path.splitext(sorgente)[0] + ".pdf"


CENSIMENTO = os.path.join(RADICE, "pokedex-home-completo", "data", "censimento-parcheggio.json")


def foto(c, n):
    """A che punto è la liberazione secondo il totale di una foto, con le costanti dei movimenti qui sopra (2026-12-23).

    Fino al 2026-12-23 la sottrazione si faceva a mano e si ricopiava nel registro. È un conto dal totale e non dice quali
    voci sono state liberate: un'entrata che le costanti non registrano, da GO o dal GTS, non si distingue da una
    liberazione in meno. Per questo non indica una «prossima voce» e si ferma soltanto quando il totale non è compatibile
    con nessun numero di liberati."""
    inizio, finale = c["totali"][2], c["totali"][3]
    voci = inizio - finale
    doppie = 0
    if os.path.exists(CENSIMENTO):
        doppie = json.load(open(CENSIMENTO, encoding="utf-8"))["in_home"]
    print("Totale atteso senza liberazioni, dalle costanti dei movimenti di questo strumento: %d." % inizio)
    print("Totale della foto: %d." % n)
    if n > inizio:
        print("Il totale della foto supera l'atteso di %d: c'è un'entrata che le costanti non registrano (GO, GTS, un regalo"
              " di HOME), da scrivere qui prima di dedurre i liberati." % (n - inizio))
        return 1
    if n >= finale:
        lib = inizio - n
        print("Liberati dedotti dal totale: %d su %d del foglio «Da liberare in HOME»; ne restano %d, e liberati tutti HOME"
              " arriva a %d." % (lib, voci, voci - lib, finale))
    elif n >= finale - doppie:
        lib = finale - n
        print("Il totale è sotto %d, il traguardo dei %d: se sono tutti liberati, come vuole l'ordine della roadmap, le copie"
              " doppie liberate sono %d su %d, ne restano %d, e liberate tutte HOME arriva a %d." % (
                  finale, voci, lib, doppie, doppie - lib, finale - doppie))
    else:
        print("Il totale è sotto %d, cioè sotto ciò che resta dopo i %d e le %d copie doppie: un'uscita che le costanti non"
              " registrano, da scrivere qui prima di dedurre i liberati." % (finale - doppie, voci, doppie))
        return 1
    print("È un conto dal totale: non dice quali voci sono state liberate, e un'entrata non registrata, da GO o dal GTS,"
          " si confonde con una liberazione in meno. Nel registro va con la provenienza «dedotto dal totale con"
          " elenco-da-liberare.py --foto».")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--stampa", action="store_true",
                    help="scrive anche l'elenco Markdown e compila il PDF da stampare, che non si tengono")
    ap.add_argument("--forza", action="store_true")
    ap.add_argument("--foto", type=int, metavar="N",
                    help="il totale di HOME letto da una foto: dice quanti esemplari risultano liberati, per sottrazione")
    a = ap.parse_args()
    c = componi()
    if a.foto is not None:
        return foto(c, a.foto)
    # Dal 2026-11-16 l'elenco Markdown e il PDF si producono solo a richiesta: il proprietario li stampa e li cancella,
    # perché si rigenerano dai dati. Restano tracciati e controllati soltanto i due file di dati, che i pedigree usano.
    coppie = ((USCITA_JSON, c["json"]), (USCITA_ESITI, c["esiti"]))
    if a.check:
        ok = all(os.path.exists(p) and open(p, encoding="utf-8").read() == t for p, t in coppie)
        print(("elenco da liberare allineato: %d esemplari" if ok else
               "elenco da liberare non allineato: rilanciare tools/elenco-da-liberare.py (%d)") % c["n"])
        return 0 if ok else 1
    if rigenera_sicuro.scrivi(USCITA_JSON, c["json"]) + rigenera_sicuro.scrivi(USCITA_ESITI, c["esiti"]):
        return 1
    print("scritti %s e %s: %d esemplari" % (os.path.relpath(USCITA_JSON, RADICE), os.path.relpath(USCITA_ESITI, RADICE), c["n"]))
    if a.stampa:
        os.makedirs(os.path.dirname(USCITA_MD), exist_ok=True)
        with io.open(USCITA_MD, "w", encoding="utf-8", newline="\n") as f:
            f.write(c["md"])
        print("scritto %s; compilato %s" % (os.path.relpath(USCITA_MD, RADICE), pdf(c)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
