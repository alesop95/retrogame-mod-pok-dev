#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controlla, a ogni apertura di sessione, se le fonti vive da cui dipendono i lotti di Bank sono cambiate.

Perché esiste
-------------
Il proprietario ha chiesto il 2026-11-04 che ogni fonte abbia un controllo che dica se si è aggiornata. Fino a quel
giorno il controllo esisteva per le sole cinque fonti degli eventi, in `tools/controlla-eventi-nuovi.py`. Le decisioni
ADR-108, ADR-109, ADR-110 e ADR-111 poggiano su altre fonti che cambiano nel tempo: le pagine di Bulbapedia sui
fiocchi, sulle sfide e sul Pokédex di HOME, i fogli comunitari sulla chiusura di Bank, i post di Reddit che li
collegano, i dati di ribbons.guide, la pagina delle sfide di Serebii e il manuale di Athis. Se una di queste cambia e
nessuno se ne accorge, l'elenco di produzione resta indietro in silenzio.

Che cosa sorveglia e come
-------------------------
L'elenco sta in `pokedex-home-completo/data/fonti-sorvegliate.json`, tracciato, insieme allo stato censito di ogni
fonte. Ogni tipo ha la sua misura, scelta perché non cambi da sola fra due letture identiche: per Bulbapedia il
numero di revisione dall'API, per un repository di GitHub l'ultimo commit del ramo principale, letto con `git ls-remote`, per un foglio di Google l'impronta dei
valori delle celle dell'esportazione, non del file, che porta date proprie; per un post di Reddit l'impronta del testo
e il numero di commenti come li conserva Arctic Shift, che è un archivio e può arrivare in ritardo; per una pagina web
l'impronta del testo senza marcatori. Le fonti che non cambiano, cioè video, tweet e fotografie dello schermo, e quelle
che da qui non si leggono, come PokéOS e IGN, sono elencate nel file con il motivo, così che l'assenza di un controllo
sia dichiarata e non dimenticata.

Una fonte che non risponde dice «non verificabile» ed esce con zero, come il controllo degli eventi: un controllo di
apertura non blocca una sessione, ma non fa passare il silenzio per un esito. A lettura fatta della fonte cambiata si
registra lo stato con `--segna`.

Un riferimento di Bulbapedia può portare più pagine, e la misura è allora l'elenco delle revisioni nell'ordine dei
titoli restituiti dall'API, senza i titoli. Fino al 2026-12-23 il rapporto di una fonte così cambiata stampava le
due stringhe intere e l'indirizzo della prima pagina del riferimento, e chi leggeva le posizioni nell'ordine del nome
le attribuiva alla pagina sbagliata: la revisione 4678583 era della Safari Ball e non della Sport Ball (registro
delle pendenze e work log). Ora, quando la misura differisce, il rapporto confronta le due stringhe posizione per
posizione contro i titoli ordinati e stampa per ogni pagina cambiata il titolo e il suo indirizzo. Il formato di
«censito» resta lo stesso, quindi nessuna voce risulta cambiata per il solo nuovo rapporto.

Uso
---
    python tools/controlla-fonti-vive.py            rapporto completo
    python tools/controlla-fonti-vive.py --breve    poche righe, per l'hook SessionStart
    python tools/controlla-fonti-vive.py --segna    fonti lette: tutte allo stato corrente
    python tools/controlla-fonti-vive.py --autotest
"""

import argparse
import datetime
import hashlib
import html
import io
import json
import os
import re
import sys
import urllib.parse
import urllib.request

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGISTRO = os.path.join(RADICE, "pokedex-home-completo", "data", "fonti-sorvegliate.json")
UA = "retrogame-mod-pok-dev (controllo fonti, sola lettura)"
BULBA_API = "https://bulbapedia.bulbagarden.net/w/api.php"
BULBA_WIKI = "https://bulbapedia.bulbagarden.net/wiki/"
ARCTIC = "https://arctic-shift.photon-reddit.com/api/posts/ids?ids="


def scarica(url, timeout=20, binario=False):
    with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=timeout) as r:
        dati = r.read()
    return dati if binario else dati.decode("utf-8", errors="replace")


def impronta(testo):
    return hashlib.sha256(testo.encode("utf-8")).hexdigest()[:16]


def misura(f, titoli=None):
    """La misura della fonte. Per Bulbapedia, se `titoli` è una lista, vi aggiunge i titoli delle pagine nell'ordine
    della misura."""
    tipo, rif = f["tipo"], f["riferimento"]
    if tipo == "bulbapedia":
        q = urllib.parse.urlencode({"action": "query", "prop": "revisions", "rvprop": "ids|timestamp", "titles": rif,
                                    "format": "json"})
        # piu' pagine si possono sorvegliare insieme, con i titoli separati da «|», come l'API li accetta
        pagine = sorted(json.loads(scarica(BULBA_API + "?" + q))["query"]["pages"].values(), key=lambda x: x["title"])
        if titoli is not None:
            titoli.extend(p["title"] for p in pagine)
        return ", ".join("revisione %s del %s" % (p["revisions"][0]["revid"], p["revisions"][0]["timestamp"][:10]) for p in pagine)
    if tipo == "github":
        # git ls-remote non ha il limite di richieste dell'API anonima di GitHub, che una sessione supererebbe
        import subprocess
        r = subprocess.run(["git", "ls-remote", "https://github.com/%s" % rif, "HEAD"], capture_output=True, text=True,
                           timeout=60)
        if r.returncode != 0 or not r.stdout.strip():
            raise OSError(r.stderr.strip()[:80] or "nessuna risposta")
        return "commit %s" % r.stdout.split()[0][:7]
    if tipo == "foglio":
        import openpyxl
        dati = scarica("https://docs.google.com/spreadsheets/d/%s/export?format=xlsx" % rif, timeout=60, binario=True)
        wb = openpyxl.load_workbook(io.BytesIO(dati), read_only=True)
        h = hashlib.sha256()
        for ws in wb.worksheets:
            h.update(ws.title.encode("utf-8"))
            for riga in ws.iter_rows(values_only=True):
                # Una formula matriciale arriva come oggetto, e il suo repr porta l'indirizzo in memoria, diverso a ogni
                # corsa: fino al 2026-11-09 il foglio FRLG Seeds risultava cambiato a ogni apertura senza nessuna cella
                # diversa. Si impronta il testo della formula e la sua area.
                riga = tuple(("formula", v.ref, v.text) if hasattr(v, "text") and hasattr(v, "ref") else v for v in riga)
                h.update(repr(riga).encode("utf-8"))
        return "celle %s, %d schede" % (h.hexdigest()[:16], len(wb.worksheets))
    if tipo == "reddit":
        d = json.loads(scarica(ARCTIC + rif))["data"][0]
        return "testo %s, %d commenti" % (impronta(d.get("selftext", "")), d.get("num_comments", 0))
    if tipo == "pagina":
        testo = re.sub(r"<script.*?</script>|<style.*?</style>", " ", scarica(rif), flags=re.S | re.I)
        testo = html.unescape(re.sub(r"<[^>]+>", " ", testo))
        return "testo " + impronta(" ".join(testo.split()))
    raise ValueError("tipo sconosciuto: " + tipo)


def indirizzo(titolo):
    return BULBA_WIKI + urllib.parse.quote(titolo.replace(" ", "_"), safe="_()'!,")


def pagine_cambiate(censito, ora, titoli):
    """Le pagine di un gruppo di Bulbapedia la cui revisione è cambiata: [(titolo, era, ora)]. None se le due misure non
    si possono confrontare posizione per posizione (una pagina in più o in meno)."""
    prima, dopo = censito.split(", "), ora.split(", ")
    if not (len(prima) == len(dopo) == len(titoli)):
        return None
    return [(t, a, b) for t, a, b in zip(titoli, prima, dopo) if a != b]


def descrivi(f, ora, titoli):
    """La riga del rapporto per una fonte cambiata."""
    if f["tipo"] == "bulbapedia" and len(titoli) > 1:
        diff = pagine_cambiate(f["censito"], ora, titoli)
        if diff is not None:
            return "%s: %s" % (f["nome"], "; ".join("%s, era «%s», ora «%s» (%s)" % (t, a, b, indirizzo(t))
                                                      for t, a, b in diff))
    return "%s: era «%s», ora «%s» (%s)" % (f["nome"], f["censito"], ora, f["url"])


def autotest():
    titoli = ["Beast Ball", "Dream Ball", "Moon Ball", "Safari Ball", "Sport Ball"]
    censito = ", ".join("revisione %d del 2026-10-0%d" % (n, i) for i, n in enumerate((1, 2, 3, 4, 5), 1))
    ora = censito.replace("revisione 2 ", "revisione 22 ").replace("revisione 4 ", "revisione 44 ")
    d = pagine_cambiate(censito, ora, titoli)
    assert [t for t, _, _ in d] == ["Dream Ball", "Safari Ball"], d
    riga = descrivi({"tipo": "bulbapedia", "nome": "Sfere", "censito": censito, "url": BULBA_WIKI + "Dream_Ball"}, ora, titoli)
    assert "Safari Ball" in riga and "Safari_Ball" in riga and "Sport Ball" not in riga, riga
    assert pagine_cambiate(censito, ora, titoli[:4]) is None, "una pagina in meno non si confronta per posizione"
    assert indirizzo("Hayley's trades") == BULBA_WIKI + "Hayley's_trades"
    assert indirizzo("My Pokémon Ranch") == BULBA_WIKI + "My_Pok%C3%A9mon_Ranch"
    print("controlla-fonti-vive: autotest verde (5 casi)")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--breve", action="store_true")
    ap.add_argument("--segna", action="store_true")
    ap.add_argument("--autotest", action="store_true")
    a = ap.parse_args()
    if a.autotest:
        return autotest()
    sys.stdout.reconfigure(encoding="utf-8")
    reg = json.load(io.open(REGISTRO, encoding="utf-8"))
    cambiate, nuove, mute = [], [], []
    for f in reg["sorvegliate"]:
        titoli = []
        try:
            ora = misura(f, titoli)
        except Exception as e:  # una fonte che non risponde non blocca, ma si dice
            mute.append("%s (%s)" % (f["nome"], type(e).__name__))
            continue
        if a.segna:
            f["censito"], f["segnato_il"] = ora, datetime.date.today().isoformat()
        elif not f.get("censito"):
            nuove.append("%s: %s" % (f["nome"], ora))
        elif f["censito"] != ora:
            cambiate.append(descrivi(f, ora, titoli))
    if a.segna:
        with io.open(REGISTRO, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(reg, fh, ensure_ascii=False, indent=1)
            fh.write("\n")
        print("Fonti vive: %d segnate allo stato corrente, %d non verificabili %s" %
              (len(reg["sorvegliate"]) - len(mute), len(mute), mute))
        return 0
    n = len(reg["sorvegliate"])
    if a.breve:
        print("=== Fonti vive dei lotti di Bank (tools/controlla-fonti-vive.py), %d sorvegliate ===" % n)
        if cambiate:
            print("CAMBIATE, da rileggere prima di produrre: " + "; ".join(cambiate))
        if nuove:
            print("Mai censite: %d, da segnare con --segna dopo averle lette." % len(nuove))
        if mute:
            print("Non verificabili ora: " + ", ".join(mute))
        if not (cambiate or nuove or mute):
            print("Nessuna fonte cambiata dall'ultimo censimento.")
        return 0
    print("Fonti sorvegliate: %d. Cambiate: %d. Mai censite: %d. Non verificabili: %d." %
          (n, len(cambiate), len(nuove), len(mute)))
    for r in cambiate + nuove + mute:
        print("  " + r)
    print("Senza controllo, con il motivo: %d fonti (vedi `non_sorvegliate` nel registro)." % len(reg["non_sorvegliate"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
