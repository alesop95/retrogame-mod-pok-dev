"""Doni, incontri fissi, uova e scambi in gioco letti dalle decompilazioni di terza e quarta generazione, gioco per gioco,
confrontati con gli esemplari in HOME.

Perché esiste. Il 2026-12-02 il proprietario ha chiesto di dimostrare con le decompilazioni e con tutte le fonti del
progetto che dopo gli ultimi giri non manca niente. La misura degli statici di `controllo-prima-di-bank.py` usa le
tabelle della libreria del verificatore e considera gemelli i giochi della stessa famiglia (Rubino e Zaffiro, Diamante,
Perla e Platino); questo strumento è la fonte indipendente: legge gli script dei giochi nelle decompilazioni di pret e
chiede, per ciascun dono, incontro fisso, uovo o scambio, un esemplare in HOME di quella specie con quel gioco d'origine
esatto, nato da un uovo se il gioco dà un uovo e non nato da un uovo altrimenti.

Fonti, cloni in `_notes/fonti/cloni/`: pokeruby (Rubino e Zaffiro), pokeemerald (Smeraldo), pokefirered (Rosso Fuoco e
Verde Foglia), pokeplatinum (Platino), pokeheartgold (HeartGold e SoulSilver). Comandi letti: `givemon`, `giveegg`,
`setwildbattle` e gli scambi `.species` di `src/data/trade.h` in terza generazione; `StartLegendaryBattle`,
`StartWildBattle`, `StartFatefulEncounter`, `StartGiratinaOriginBattle`, `GivePokemon`, `GiveEgg` e `res/npc_trades` in
Platino; `WildBattle`, `RocketTrapBattle`, `GiveMon`, `GiveEgg` in HeartGold. I doni dati con una variabile al posto della
specie (starter e fossili) si aggiungono per nome, e lo strumento lo dichiara.

Limite. Diamante e Perla non hanno una decompilazione completa, la quinta, la sesta e la settima generazione nessuna: per
loro la fonte resta la libreria. Il confronto è per specie e gioco, non per livello, perché il Pokétrasferitore riscrive
il livello d'incontro della terza e quarta generazione. Il nome della libreria per l'incontro (campo `evento` del
giudizio) decide fra uovo e non uovo.

Uso:  python tools/verifica-decompilati.py            riepilogo
      python tools/verifica-decompilati.py --scrivi   anche `pokedex-home-completo/data/verifica-decompilati.json`
      python tools/verifica-decompilati.py --check    esce con 1 se quel file non è allineato, senza scrivere
"""
import argparse
import collections
import glob
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, QUI)
import in_home  # noqa: E402
import rigenera_sicuro  # noqa: E402

CLONI = os.path.join(RADICE, "_notes", "fonti", "cloni")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "verifica-decompilati.json")
SPECIE_EN = os.path.join(CLONI, "pkhex", "PKHeX.Core", "Resources", "text", "other", "en", "text_Species_en.txt")
FOSSILI = {"OMANYTE", "KABUTO", "AERODACTYL", "LILEEP", "ANORITH", "CRANIDOS", "SHIELDON"}


# le famiglie di giochi che il controllo prima di Bank tratta come gemelle (FAMIGLIE di controllo-prima-di-bank.py)
FAMIGLIE = [{"RD", "GN", "BU", "YW"}, {"GD", "SI", "C"}, {"R", "S"}, {"E"}, {"FR", "LG"}, {"CXD"}, {"D", "P", "Pt"}, {"HG", "SS"},
            {"B", "W"}, {"B2", "W2"}, {"X", "Y"}, {"OR", "AS"}, {"SN", "MN", "US", "UM"}]

def numeri():
    righe = open(SPECIE_EN, encoding="utf-8").read().splitlines()
    return {re.sub(r"[^A-Z0-9]", "", n.upper()): i for i, n in enumerate(righe)}


def testo(schema):
    # gli script di prova degli sviluppatori (debug) non sono raggiungibili nel gioco e restano fuori
    return "".join(open(f, encoding="utf-8", errors="ignore").read() for f in glob.glob(os.path.join(CLONI, schema), recursive=True)
                   if "debug" not in os.path.basename(f).lower())


def voci():
    v = []
    def da(schema, pat):
        return {m.group(1) for m in re.finditer(pat, testo(schema))}
    for repo, giochi, nome in (("pokeruby", {"R", "S"}, "Rubino e Zaffiro"), ("pokeemerald", {"E"}, "Smeraldo"),
                               ("pokefirered", {"FR", "LG"}, "Rosso Fuoco e Verde Foglia")):
        for sp in da(repo + "/data/**/*.inc", r"\b(?:givemon|setwildbattle)\s+SPECIES_(\w+)"):
            v.append((nome, sp, "fisso o dono", giochi, False))
        for sp in da(repo + "/data/**/*.inc", r"\bgiveegg\s+SPECIES_(\w+)"):
            v.append((nome, sp, "uovo", giochi, True))
        for sp in da(repo + "/src/data/trade.h", r"\.species\s*=\s*SPECIES_(\w+)"):
            v.append((nome, sp, "scambio", giochi, False))
    pt = "pokeplatinum/res/field/maps/**/*.s"
    for sp in da(pt, r"(?:StartLegendaryBattle|StartWildBattle|StartFatefulEncounter|StartGiratinaOriginBattle|GivePokemon)\s+SPECIES_(\w+)") | FOSSILI | {"TURTWIG", "CHIMCHAR", "PIPLUP"}:
        v.append(("Platino", sp, "fisso o dono", {"Pt"}, False))
    for sp in da(pt, r"GiveEgg\s+SPECIES_(\w+)"):
        v.append(("Platino", sp, "uovo", {"Pt"}, True))
    for f in glob.glob(os.path.join(CLONI, "pokeplatinum", "res", "npc_trades", "*.json")):
        v.append(("Platino", os.path.basename(f)[:-5].split("_", 1)[1].upper(), "scambio", {"Pt"}, False))
    hg = "pokeheartgold/files/fielddata/script/scr_seq/*.s"
    for sp in da(hg, r"(?:WildBattle|RocketTrapBattle|GiveMon)\s+SPECIES_(\w+)") | FOSSILI | {
            "CHIKORITA", "CYNDAQUIL", "TOTODILE", "BULBASAUR", "CHARMANDER", "SQUIRTLE", "TREECKO", "TORCHIC", "MUDKIP"}:
        v.append(("HeartGold e SoulSilver", sp, "fisso o dono", {"HG", "SS"}, False))
    for sp in da(hg, r"GiveEgg\s+SPECIES_(\w+)"):
        v.append(("HeartGold e SoulSilver", sp, "uovo", {"HG", "SS"}, True))
    return v


def confronta_o_scrivi(percorso, testo, check, comando, schema=None):
    """Con --check confronta senza scrivere; altrimenti scrive con rigenera_sicuro.

    Aggiunto il 2026-12-23 nell'audit dei controlli: il documento dice in testa che si rigenera,
    ma nessun controllo se ne accorgeva quando nessuno lo rigenerava. Il --check rifà il testo
    come la scrittura, lo confronta con il file sul disco ed esce con 1 se diverge, dicendo come
    si rigenera; la scrittura archivia prima la versione precedente.
    """
    rel = os.path.relpath(percorso, RADICE)
    if check:
        vecchio = None
        if os.path.exists(percorso):
            with open(percorso, "rb") as f:
                vecchio = f.read().decode("utf-8").replace("\r\n", "\n")
        if vecchio == testo:
            print("allineato: " + rel)
            return 0
        print("disallineato: %s; si rigenera con: python %s" % (rel, comando))
        if vecchio is not None:
            print(rigenera_sicuro.avviso(percorso, vecchio, testo, schema))
        return 1
    if rigenera_sicuro.scrivi(percorso, testo, schema=schema):
        return 1
    print("scritto " + rel)
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scrivi", action="store_true")
    p.add_argument("--check", action="store_true", help="confronta il file generato senza scriverlo")
    a = p.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    num = numeri()
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    es = [x for _, x in in_home.esemplari_in_home(giudizio)]
    esito, ignoti = [], set()
    for gioco, sp, classe, giochi, uovo in voci():
        n = num.get(sp)
        if n is None:
            ignoti.add(sp)
            continue
        ok = [x for x in es if x["numero"] == n and x["gioco"] in giochi
              and (((x.get("evento") or "").startswith("Egg") or (x.get("evento") or "").startswith("Static")) if uovo else not (x.get("evento") or "").startswith("Egg"))]
        altri = collections.Counter("%s %s" % (x["gioco"], x.get("evento") or "") for x in es if x["numero"] == n and x["gioco"] in giochi)
        fam = set().union(*(f for f in FAMIGLIE if f & giochi)) or giochi
        in_famiglia = any(x["numero"] == n and x["gioco"] in fam and ((x.get("evento") or "").startswith("Egg") or (x.get("evento") or "").startswith("Static") if uovo else not (x.get("evento") or "").startswith("Egg")) for x in es)
        esito.append({"gioco": gioco, "specie": sp.title(), "numero": n, "classe": classe, "coperta": bool(ok), "coperta_in_famiglia": bool(ok) or in_famiglia,
                      "in_home_dello_stesso_gioco": dict(altri),
                      # ADR-163: un esemplare per cartuccia (Rubino e Zaffiro sono due pedigree)
                      "cartucce_mancanti": sorted(g for g in giochi if not any(x["gioco"] == g for x in ok))})
    # ordine fisso (2026-12-07): le voci arrivano da insiemi, e senza ordinarle il file cambiava a ogni corsa solo nell'ordine
    esito.sort(key=lambda e: (e["gioco"], e["numero"], e["classe"], e["specie"]))
    manc = [e for e in esito if not e["coperta"]]
    print("decompilazioni di terza e quarta generazione: %d voci, senza un esemplare dello stesso gioco e dello stesso tipo in HOME %d" % (len(esito), len(manc)))
    for e in manc:
        print("  %s, %s (%s): in HOME dallo stesso gioco %s" % (e["gioco"], e["specie"], e["classe"], e["in_home_dello_stesso_gioco"] or "niente"))
    if ignoti:
        print("nomi non riconosciuti:", sorted(ignoti))
    if a.scrivi or a.check:
        testo = json.dumps({"nota": "Generato da tools/verifica-decompilati.py --scrivi sul giudizio %s, 2026-12-02, ADR-161." % os.path.basename(in_home.GIUDIZIO_CORRENTE),
                            "voci": esito}, ensure_ascii=False, indent=1)
        return confronta_o_scrivi(USCITA, testo, a.check, "tools/verifica-decompilati.py --scrivi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
