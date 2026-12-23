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

Una scheda di Bulbapedia descrive una specie, anche quando più specie condividono la stessa carta (la WC8 1 ha tre
schede, Articuno, Zapdos e Moltres). Fino al 2026-12-23 il confronto guardava solo la coppia (base, carta), e una
scheda risultava «nel lotto scelto» se il lotto teneva un'altra specie della stessa carta: 15 schede su 220 lo erano
senza esserlo. Ora la chiave è la tripla (base, carta, numero di specie), con il numero letto dal manifesto, e una
carta presente con un'altra specie ha l'esito proprio «carta nel lotto, specie no». La forma non si confronta, perché
le schede non la portano: delle cinque schede di Flabébé basta un colore nel lotto. I nomi si confrontano dopo aver
tolto accenti e apostrofi tipografici (il file della libreria scrive «Sirfetch’d», il wikitesto «Sirfetch'd»), e un
nome che non si risolve ha l'esito «specie non riconosciuta», non quello di una carta assente. Una scheda senza
numero di carta si abbina a una carta della stessa specie con lo stesso allenatore; se nessuna lo ha, perché il
rapporto porta l'allenatore nella lingua della copia generata («L. Corona» dove Bulbapedia scrive «Crown»), si
abbina per titolo della carta, togliendo le carte già prese da un'altra scheda della stessa specie, e solo se ne
resta una. Il ripiego di prima, la prima carta della specie qualunque fossero allenatore e titolo, è tolto dal
2026-12-23, e una scheda che non si abbina così ha l'esito «carta non individuata».

Uso
---
    python tools/confronta-eventi-switch.py [CARTELLA_GREZZO]
    python tools/confronta-eventi-switch.py --check     esce con 1 se una carta o una specie delle liste manca dal lotto scelto
    python tools/confronta-eventi-switch.py --scelta MANIFESTO --check   confronta con un altro manifesto, per provarlo
    python tools/confronta-eventi-switch.py --autotest
"""
import collections
import glob
import json
import os
import re
import sys
import unicodedata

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


def normale(nome):
    """Il nome senza accenti, con l'apostrofo dritto e in minuscolo."""
    nome = nome.replace("\u2019", "'").replace("\u2018", "'")
    return "".join(c for c in unicodedata.normalize("NFKD", nome) if not unicodedata.combining(c)).strip().lower()


# gli esiti che `--check` ferma
DA_ESAMINARE = ("assente dalla libreria", "solo nel lotto completo", "nessun esemplare conforme",
                "carta nel lotto, specie no", "specie non riconosciuta", "carta non individuata")


def classifica(voci, rapporto, scelta, nomi):
    indice = {}
    for i, n in enumerate(nomi):
        indice.setdefault(normale(n), i)
    carte = collections.defaultdict(lambda: [0, set()])
    per_specie = collections.defaultdict(set)
    for e in rapporto:
        if e.get("carta") is None:
            continue
        carte[(e["base"], e["carta"])][0] += 1 if e["conforme"] else 0
        carte[(e["base"], e["carta"])][1].add(e.get("motivo") or "")
        if e["conforme"]:
            per_specie[(e["base"], e["numero"])].add((e["carta"], e.get("allenatore") or "", e.get("titolo") or ""))
    in_scelta, specie_scelte = set(), set()
    for e in scelta:
        m = re.match(r"(W[A-Z]\d)/W[A-Z]\d-(\d+)-(\d+)-", e["file"])
        if m:
            in_scelta.add((m.group(1), int(m.group(2))))
            specie_scelte.add((m.group(1), int(m.group(2)), int(e.get("numero", m.group(3)))))
    # schede senza numero di carta: prima per allenatore, poi per titolo fra le carte non ancora prese
    prese = collections.defaultdict(set)
    sospese = []
    for v in voci:
        v["_n"] = indice.get(normale(v["specie"]), -1)
        if v["scambio"] or v["wcid"] is not None or v["_n"] < 0:
            continue
        cand = sorted(per_specie.get((v["base"], v["_n"]), set()))
        stesso = sorted({c[0] for c in cand if c[1] == v["allenatore"]})
        if stesso:
            v["carta_trovata"] = stesso[0]
            prese[(v["base"], v["_n"])].add(stesso[0])
        else:
            sospese.append((v, cand))
    for v, cand in sospese:
        titolo = sorted({c[0] for c in cand if v["titolo"] and c[2] == v["titolo"]})
        libere = [c for c in titolo if c not in prese[(v["base"], v["_n"])]] or titolo
        if len(libere) == 1:
            v["carta_trovata"] = libere[0]
            prese[(v["base"], v["_n"])].add(libere[0])
    for v in voci:
        if v["scambio"]:
            v["esito"] = "scambio di persona"
            continue
        n = v.pop("_n")
        k = (v["base"], v["wcid"] if v["wcid"] is not None else v.get("carta_trovata"))
        if v["wcid"] is None and n >= 0 and k[1] is None and per_specie.get((v["base"], n)):
            v["esito"] = "carta non individuata"
            continue
        if k in RICEVUTE:
            v["esito"] = "assente dalla libreria, già ricevuta"
        elif n < 0:
            v["esito"] = "specie non riconosciuta"
        elif k[1] is None or k not in carte:
            v["esito"] = "assente dalla libreria"
        elif carte[k][0] == 0:
            v["esito"] = "nessun esemplare conforme"
        elif (k[0], k[1], n) in specie_scelte:
            v["esito"] = "nel lotto scelto"
        elif k in in_scelta:
            v["esito"] = "carta nel lotto, specie no"
        else:
            v["esito"] = "solo nel lotto completo"
    return voci


def autotest():
    nomi = ["Egg", "Bulbasaur", "Pikachu", "Sirfetch\u2019d", "Flab\u00e9b\u00e9"]
    def s(specie, wcid=None, ot="", base="WC8", t=""):
        return {"base": base, "wcid": wcid, "specie": specie, "allenatore": ot, "scambio": False, "titolo": t}
    def r(carta, numero, ot="", conforme=True, base="WC8", t=""):
        return {"base": base, "carta": carta, "numero": numero, "allenatore": ot, "conforme": conforme, "titolo": t}
    rapporto = [r(1, 1, "A"), r(1, 2, "A"), r(2, 3, "B"), r(3, 4), r(4, 2, "C"), r(5, 1, "Z. Uno", t="Dono"),
                r(6, 1, "Ignoto", t="Festa"), r(7, 1, "Ignoto2", t="Festa"), r(8, 1, "Q", t="Festa")]
    scelta = [{"file": "WC8/WC8-0001-0001-0-0001.pk8", "numero": 1}, {"file": "WC8/WC8-0002-0003-0-0002.pk8", "numero": 3},
              {"file": "WC8/WC8-0003-0004-0-0003.pk8", "numero": 4}]
    v = classifica([s("Bulbasaur", 1), s("Pikachu", 1), s("Sirfetch'd", 2), s("Flabebe", 3), s("Mew", 1),
                    s("Pikachu", None, "X"), s("Pikachu", None, "C")], rapporto, scelta, nomi)
    esiti = [x["esito"] for x in v]
    assert esiti[0] == "nel lotto scelto", esiti
    assert esiti[1] == "carta nel lotto, specie no", "la carta basta ancora: " + esiti[1]
    assert esiti[2] == "nel lotto scelto", "l'apostrofo tipografico non si normalizza"
    assert esiti[3] == "nel lotto scelto", "gli accenti non si normalizzano"
    assert esiti[4] == "specie non riconosciuta", esiti[4]
    assert esiti[5] == "carta non individuata", "il ripiego sulla prima carta della specie c'è ancora"
    assert esiti[6] == "solo nel lotto completo", esiti[6]
    assert all(e in DA_ESAMINARE for e in esiti[1:2] + esiti[4:]), "un esito nuovo non ferma --check"
    # per titolo quando l'allenatore è in un'altra lingua; carte già prese tolte; ambiguità dichiarata
    t = classifica([s("Bulbasaur", None, "One", t="Dono"), s("Bulbasaur", None, "Q", t="Festa"),
                    s("Bulbasaur", None, "", t="Festa")], rapporto, scelta, nomi)
    assert [x.get("carta_trovata") for x in t] == [5, 8, None], [x.get("carta_trovata") for x in t]
    assert t[2]["esito"] == "carta non individuata" and t[2]["esito"] in DA_ESAMINARE, t[2]["esito"]
    print("confronta-eventi-switch: autotest verde (10 casi)")


def scrivi(voci, n_scelta):
    conto = collections.Counter(v["esito"] for v in voci)
    per_gioco = collections.Counter((v["base"], v["esito"]) for v in voci)
    r = ["# Confronto delle liste di eventi di Bulbapedia con i lotti per Switch", "",
         "> Documento generato da `tools/confronta-eventi-switch.py` dalle liste di Bulbapedia lette con l'API il 2026-12-18 (`tools/fetch-bulbapedia.py`, 14 pagine, copia in `_notes/fonti/raccolte/bulbapedia-eventi-switch-2026-12-18/`), dal rapporto del lotto completo `_notes/lotti/lotto-eventi-switch-completo/` e dal manifesto del lotto scelto (%d esemplari). Non si modifica a mano: si rigenera." % n_scelta, "",
         "## Che cosa si conta", "",
         "Le schede dei Pokémon delle liste di eventi di Spada e Scudo, Scarlatto e Violetto, Diamante Lucente e Perla Splendente, Leggende Arceus, Leggende Z-A e Let's Go, comprese quelle della Cina continentale e degli scambi di persona dell'ottava generazione: %d in tutto. Le liste degli oggetti non portano Pokémon e non si contano; i regali di HOME stanno in `DONI-HOME.md`. Una scheda con il numero di carta si cerca per numero; una senza, per specie e allenatore nella stessa base e, se l'allenatore non trova la carta, per specie e titolo, preferendo le carte non ancora abbinate, purché ne resti una sola. Una scheda è nel lotto scelto se il lotto tiene la sua carta con la sua specie; «carta nel lotto, specie no» vuol dire che il lotto tiene la carta con un'altra specie. La forma non si confronta, perché le schede non la portano." % len(voci), "",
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
    if "--autotest" in sys.argv:
        return autotest()
    argv = sys.argv[1:]
    scelta = SCELTA
    if "--scelta" in argv:
        i = argv.index("--scelta")
        scelta = argv[i + 1]
        del argv[i:i + 2]
    args = [a for a in argv if not a.startswith("--")]
    cartella = args[0] if args else GREZZO
    nomi = open(NOMI, encoding="utf-8").read().splitlines()
    voci = classifica(schede(cartella), json.load(open(COMPLETO, encoding="utf-8"))["esemplari"],
                      json.load(open(scelta, encoding="utf-8"))["esemplari"], nomi)
    mancano = [v for v in voci if v["esito"] in DA_ESAMINARE]
    if "--check" in sys.argv:
        for v in mancano:
            # la carta abbinata, non il numero della scheda: una scheda senza numero stamperebbe None (2026-12-23)
            carta = v["wcid"] if v["wcid"] is not None else v.get("carta_trovata")
            print("manca dal lotto scelto: %s %s %s (%s)" % (v["base"], carta if carta is not None else "senza carta", v["specie"], v["esito"]))
        print("confronta-eventi-switch: %d schede, %d da esaminare" % (len(voci), len(mancano)))
        sys.exit(1 if mancano else 0)
    n_scelta = len(json.load(open(scelta, encoding="utf-8"))["esemplari"])
    open(USCITA, "w", encoding="utf-8", newline="\n").write(scrivi(voci, n_scelta))
    print("confronta-eventi-switch: %d schede, %s; scritto %s" % (len(voci), dict(collections.Counter(v["esito"] for v in voci)), os.path.relpath(USCITA, RADICE)))


if __name__ == "__main__":
    main()
