#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Confronta le liste di eventi di Bulbapedia dei giochi per Switch con i lotti degli eventi per Switch del progetto.

Perché esiste
-------------
Il registro delle pendenze teneva aperta dal 2026-11 una voce dell'agente, il confronto integrale delle liste di
Bulbapedia di ottava e nona generazione con i lotti per Switch. I lotti nascono dalla base dei doni della libreria del
verificatore (`tools/pkhex-eventi-switch`), e una carta che la libreria non conosce non entra in nessun lotto senza che
niente lo segnali: la sola misura che lo vede è un confronto con una fonte scritta da altri.

Che cosa fa
-----------
Legge il wikitesto delle liste salvato da `tools/fetch-bulbapedia.py`, ne estrae le schede dei Pokémon (modelli
`SwShevent`, `SVevent`, `BDSPevent`, `LAevent`, `ZAevent`, `PEevent`) con numero di carta, specie, allenatore e date, e
cerca ciascuna nel rapporto del lotto completo e nel manifesto del lotto scelto: per numero di carta quando la scheda lo
porta, per specie e allenatore quando non lo porta. Le schede della lista degli scambi di persona non sono carte e si
contano a parte. Scrive `pokedex-home-completo/CONFRONTO-EVENTI-SWITCH.md`.

Uso
---
    python tools/confronta-eventi-switch.py [CARTELLA_GREZZO]
    python tools/confronta-eventi-switch.py --check     esce con 1 se una carta delle liste manca dal lotto scelto
"""
import collections
import glob
import json
import os
import re
import sys

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GREZZO = os.path.join(RADICE, "_notes", "fonti", "raccolte", "bulbapedia-eventi-switch-2026-12-18", "grezzo")
COMPLETO = os.path.join(RADICE, "_notes", "lotti", "lotto-eventi-switch-completo", "rapporto.json")
SCELTA = os.path.join(RADICE, "_notes", "lotti", "lotto-eventi-switch-scelta", "manifesto.json")
NOMI = os.path.join(RADICE, "_notes", "fonti", "cloni", "pkhex", "PKHeX.Core", "Resources", "text", "other", "en", "text_Species_en.txt")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "CONFRONTO-EVENTI-SWITCH.md")
MODELLI = {"SwShevent": "WC8", "SVevent": "WC9", "BDSPevent": "WB8", "LAevent": "WA8", "ZAevent": "WA9", "PEevent": "WB7"}
GIOCO = {"WC8": "Spada e Scudo", "WC9": "Scarlatto e Violetto", "WB8": "Diamante Lucente e Perla Splendente",
         "WA8": "Leggende Arceus", "WA9": "Leggende Z-A", "WB7": "Let's Go"}
# Le carte che la libreria non conosce ancora e che il proprietario ha già ricevuto sul gioco vero: non chiedono
# niente, e restano qui finché una release della libreria non le aggiunge (2026-12-18).
RICEVUTE = {("WA9", 1614): "lo Yveltal cromatico di Leggende Z-A, dal 10 dicembre 2026, già ricevuto dal proprietario"}


def schede(cartella):
    out = []
    for f in sorted(glob.glob(os.path.join(cartella, "*.wikitext"))):
        testo = open(f, encoding="utf-8").read()
        scambi = "traded-event" in os.path.basename(f)
        for m in re.finditer(r"\{\{(\w+?)/head(.*?)\}\}\s*((?:\{\{G\d+event/entrybottom[^\n]*\n?)*)", testo, re.S):
            modello, corpo, fondo = m.groups()
            if modello not in MODELLI:
                continue
            def campo(k):
                x = re.search(r"\|%s=([^\n]*)" % k, corpo)
                if not x:
                    return ""
                # {{tt|testo|spiegazione}} si legge come il suo testo; la scheda si taglia al primo «}}», quindi può mancare la chiusura
                return re.sub(r"\{\{tt\|([^|}]*)(\|[^}]*)?(\}\})?", r"\1", x.group(1)).split("|")[0].strip()
            wcid = campo("wcid")
            date = re.findall(r"\|([^|{}]*\d{4})\}\}", fondo)
            out.append({"pagina": os.path.basename(f), "base": MODELLI[modello], "wcid": int(wcid) if wcid.isdigit() else None,
                        "titolo": campo("wctitle"), "specie": campo("pokemon"), "allenatore": campo("ot"),
                        "date": date[-1] if date else "", "scambio": scambi})
    return out


def classifica(voci, rapporto, scelta, nomi):
    carte = collections.defaultdict(lambda: [0, set()])
    per_specie = collections.defaultdict(set)
    for e in rapporto:
        if e.get("carta") is None:
            continue
        carte[(e["base"], e["carta"])][0] += 1 if e["conforme"] else 0
        carte[(e["base"], e["carta"])][1].add(e.get("motivo") or "")
        if e["conforme"]:
            per_specie[(e["base"], e["numero"])].add((e["carta"], e.get("allenatore") or ""))
    in_scelta = set()
    for e in scelta:
        m = re.match(r"(W[A-Z]\d)/W[A-Z]\d-(\d+)-", e["file"])
        if m:
            in_scelta.add((m.group(1), int(m.group(2))))
    for v in voci:
        if v["scambio"]:
            v["esito"] = "scambio di persona"
            continue
        k = (v["base"], v["wcid"])
        if v["wcid"] is None:
            n = nomi.index(v["specie"]) if v["specie"] in nomi else -1
            cand = sorted(per_specie.get((v["base"], n), set()))
            stesso = [c for c in cand if c[1] == v["allenatore"]] or cand
            if stesso:
                k = (v["base"], stesso[0][0])
                v["carta_trovata"] = stesso[0][0]
        if k in RICEVUTE:
            v["esito"] = "assente dalla libreria, già ricevuta"
        elif k[1] is None or k not in carte:
            v["esito"] = "assente dalla libreria"
        elif carte[k][0] == 0:
            v["esito"] = "nessun esemplare conforme"
        elif k in in_scelta:
            v["esito"] = "nel lotto scelto"
        else:
            v["esito"] = "solo nel lotto completo"
    return voci


def scrivi(voci, n_scelta):
    conto = collections.Counter(v["esito"] for v in voci)
    per_gioco = collections.Counter((v["base"], v["esito"]) for v in voci)
    r = ["# Confronto delle liste di eventi di Bulbapedia con i lotti per Switch", "",
         "> Documento generato da `tools/confronta-eventi-switch.py` dalle liste di Bulbapedia lette con l'API il 2026-12-18 (`tools/fetch-bulbapedia.py`, 14 pagine, copia in `_notes/fonti/raccolte/bulbapedia-eventi-switch-2026-12-18/`), dal rapporto del lotto completo `_notes/lotti/lotto-eventi-switch-completo/` e dal manifesto del lotto scelto (%d esemplari). Non si modifica a mano: si rigenera." % n_scelta, "",
         "## Che cosa si conta", "",
         "Le schede dei Pokémon delle liste di eventi di Spada e Scudo, Scarlatto e Violetto, Diamante Lucente e Perla Splendente, Leggende Arceus, Leggende Z-A e Let's Go, comprese quelle della Cina continentale e degli scambi di persona dell'ottava generazione: %d in tutto. Le liste degli oggetti non portano Pokémon e non si contano; i regali di HOME stanno in `DONI-HOME.md`. Una scheda con il numero di carta si cerca per numero; una senza, per specie e allenatore nella stessa base." % len(voci), "",
         "| Esito | Schede |", "|---|---|"]
    for e, n in conto.most_common():
        r.append("| %s | %d |" % (e, n))
    r += ["", "## Per gioco", "", "| Gioco | Nel lotto scelto | Altro |", "|---|---|---|"]
    for b in ("WC8", "WC9", "WB8", "WA8", "WA9", "WB7"):
        altro = ", ".join("%s %d" % (e, n) for (bb, e), n in sorted(per_gioco.items()) if bb == b and e != "nel lotto scelto")
        r.append("| %s | %d | %s |" % (GIOCO[b], per_gioco[(b, "nel lotto scelto")], altro or "nessuno"))
    r += ["", "## Le schede che non sono nel lotto scelto", ""]
    fuori = [v for v in voci if v["esito"] != "nel lotto scelto"]
    if not fuori:
        r.append("Nessuna.")
    else:
        r += ["| Gioco | Carta | Specie | Allenatore | Date | Esito |", "|---|---|---|---|---|---|"]
        for v in fuori:
            r.append("| %s | %s | %s | %s | %s | %s |" % (GIOCO[v["base"]], v["wcid"] or "", v["specie"], v["allenatore"].replace("|", "/"), v["date"], v["esito"]))
    r += ["", "## Che cosa ne segue", "",
          "Gli scambi di persona sono esemplari passati da una persona reale a un giocatore, con l'allenatore di chi li dava: per il verificatore sono catture ordinarie con quell'allenatore, non hanno una carta e non si ricreano come eventi. Una carta assente dalla libreria non si genera finché una release della libreria non la aggiunge: `tools/controlla-eventi-nuovi.py` sorveglia le release e, quando ne arriva una nuova, si rigenerano il lotto completo e questo confronto.", ""]
    for (b, w), testo in RICEVUTE.items():
        r.append("La carta %d di %s è %s." % (w, GIOCO[b], testo))
    return "\n".join(r) + "\n"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    cartella = args[0] if args else GREZZO
    nomi = open(NOMI, encoding="utf-8").read().splitlines()
    voci = classifica(schede(cartella), json.load(open(COMPLETO, encoding="utf-8"))["esemplari"],
                      json.load(open(SCELTA, encoding="utf-8"))["esemplari"], nomi)
    mancano = [v for v in voci if v["esito"] in ("assente dalla libreria", "solo nel lotto completo", "nessun esemplare conforme")]
    if "--check" in sys.argv:
        for v in mancano:
            print("manca dal lotto scelto: %s %s %s (%s)" % (v["base"], v["wcid"], v["specie"], v["esito"]))
        print("confronta-eventi-switch: %d schede, %d da esaminare" % (len(voci), len(mancano)))
        sys.exit(1 if mancano else 0)
    n_scelta = len(json.load(open(SCELTA, encoding="utf-8"))["esemplari"])
    open(USCITA, "w", encoding="utf-8", newline="\n").write(scrivi(voci, n_scelta))
    print("confronta-eventi-switch: %d schede, %s; scritto %s" % (len(voci), dict(collections.Counter(v["esito"] for v in voci)), os.path.relpath(USCITA, RADICE)))


if __name__ == "__main__":
    main()
