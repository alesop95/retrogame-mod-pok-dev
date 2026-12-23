"""Le classi della pagina «Bank-Exclusive Entities» di altissimo1, confrontate con gli esemplari in HOME.

Perché esiste. Il 2026-12-02 il proprietario ha indicato il post di r/PokemonHome `1ya8lld` («Which Pokémon are must gets
before the bank shutdown»), che rimanda alla pagina https://altissimo1.github.io/General/bank-exclusives.html, mai
entrata fra le fonti del progetto. La pagina elenca per classi ciò che dopo la chiusura di Bank non arriva più in HOME:
specie, forme, cromatici, voci cromatiche del Pokédex, fiocchi, mosse, sfere, simboli d'origine, nomi, sfide e Mitici.
Questo strumento misura ogni classe misurabile sui dati del giudizio corrente; quelle che non stanno nei dati di un
esemplare (voci del Pokédex registrate con i codici QR, nomi di soli spazi) le elenca a parte.

La copia della pagina usata sta in `_notes/fonti/raccolte/reddit-1ya8lld-fonti-2026-12-02/bank-exclusives.html`, letta
il 2026-12-02; i nomi delle sfere vengono tradotti con le tabelle degli oggetti del clone di PKHeX.

Uso:  python tools/confronta-bank-exclusives.py [--scrivi | --check]
"""
import argparse
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, QUI)
import in_home  # noqa: E402
import rigenera_sicuro  # noqa: E402

TESTI = os.path.join(RADICE, "_notes", "fonti", "cloni", "pkhex", "PKHeX.Core", "Resources", "text")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "confronto-bank-exclusives.json")
G3_5 = {"R", "S", "E", "FR", "LG", "CXD", "D", "P", "Pt", "HG", "SS", "B", "W", "B2", "W2"}
G6 = {"X", "Y", "OR", "AS"}
G7 = {"SN", "MN", "US", "UM"}
GB = {"RD", "GN", "BU", "YW", "GD", "SI", "C"}
APRICORN = ["Heavy Ball", "Lure Ball", "Friend Ball", "Love Ball", "Level Ball", "Fast Ball", "Moon Ball"]
MOSSE = ("Assist,Bestow,Captivate,Chip Away,Embargo,Flame Burst,Grass Whistle,Heal Order,Heart Stamp,Ion Deluge,Lucky Chant,"
         "Mat Block,Me First,Miracle Eye,Mirror Shot,Natural Gift,Needle Arm,Powder,Punishment,Rototiller,Sky Drop,Smelling Salts,"
         "Spotlight,Steamroller,Synchronoise,Telekinesis,Trump Card,Wake-Up Slap,Wring Out").split(",")
COMBI = [("Rattata", 0, ["Safari Ball", "Dream Ball"] + APRICORN),
         ("Rattata", 1, ["Net Ball", "Dive Ball", "Nest Ball", "Repeat Ball", "Timer Ball", "Luxury Ball", "Dusk Ball", "Heal Ball",
                         "Quick Ball", "Premier Ball", "Beast Ball"] + APRICORN),
         ("Spearow", 0, ["Safari Ball", "Dream Ball", "Beast Ball"] + APRICORN), ("Paras", 0, ["Sport Ball", "Dream Ball", "Beast Ball"] + APRICORN),
         ("Meowth", 1, ["Master Ball"]), ("Ledyba", 0, ["Safari Ball", "Dream Ball", "Beast Ball"] + APRICORN), ("Unown", None, APRICORN),
         ("Wurmple", 0, ["Sport Ball", "Dream Ball"] + APRICORN), ("Taillow", 0, ["Dream Ball", "Beast Ball"] + APRICORN),
         ("Skitty", 0, ["Dream Ball"]), ("Castform", 0, ["Dream Ball", "Beast Ball"] + APRICORN),
         ("Clamperl", 0, ["Dream Ball", "Beast Ball"] + APRICORN), ("Bidoof", 0, ["Dream Ball"] + APRICORN),
         ("Burmy", None, ["Dream Ball"] + APRICORN), ("Glameow", 0, ["Dream Ball"]), ("Chatot", 0, ["Dream Ball"] + APRICORN),
         ("Darumaka", 0, ["Master Ball"]), ("Darmanitan", 0, ["Master Ball"])]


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
    en = open(os.path.join(TESTI, "items", "text_Items_en.txt"), encoding="utf-8").read().splitlines()
    it = open(os.path.join(TESTI, "items", "text_Items_it.txt"), encoding="utf-8").read().splitlines()
    sfera = {e: i for e, i in zip(en, it) if e.endswith("Ball")}
    nomi = [re.sub(r"[^a-z0-9]", "", s.lower()) for s in open(os.path.join(TESTI, "other", "en", "text_Species_en.txt"), encoding="utf-8").read().splitlines()]
    num = lambda s: nomi.index(re.sub(r"[^a-z0-9]", "", s.lower()))
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    es = [x for _, x in in_home.esemplari_in_home(giudizio)]

    def ha(sp, ball=None, shiny=None, giochi=None, forma=None):
        return any(x["numero"] == num(sp) and (ball is None or x["sfera"] == sfera.get(ball, ball)) and (shiny is None or x["cromatico"] == shiny)
                   and (giochi is None or x["gioco"] in giochi) and (forma is None or x.get("forma_n", 0) == forma) for x in es)

    out = {}
    mosse = {m for x in es for m in x.get("mosse_en", [])}
    out["mosse del Move Dex di HOME che chiedono un trasferimento"] = [m for m in MOSSE if m not in mosse]
    out["combinazioni di specie e sfera"] = ["%s%s in %s" % (sp, "" if not f else " forma %d" % f, b) for sp, f, bs in COMBI for b in bs
                                             if not any(x["numero"] == num(sp) and (f is None or x.get("forma_n", 0) == f) and x["sfera"] == sfera.get(b, b) for x in es)]
    manca = lambda lim, gs: sorted(set(range(1, lim + 1)) - {x["numero"] for x in es if x["gioco"] in gs})
    out["specie senza simbolo d'origine (1-649, dal GBA al DS)"] = [nomi[k] for k in manca(649, G3_5)]
    out["specie con il simbolo di Kalos (1-721, X Y Rubino Omega Zaffiro Alpha)"] = [nomi[k] for k in manca(721, G6)]
    out["specie con il simbolo di Alola (801 delle prime 807)"] = [nomi[k] for k in sorted(set(manca(807, G7)) - {num(s) for s in ("Unown", "Deoxys", "Keldeo", "Genesect", "Diancie", "Volcanion")})]
    out["specie con il simbolo Game Boy (1-251)"] = [nomi[k] for k in manca(251, GB)]
    reg = ([("Eevee", G3_5), ("Litwick", G3_5)] + [(s, {"R", "S", "E"}) for s in ("Groudon", "Kyogre", "Rayquaza")]
           + [(s, {"D", "P", "Pt"}) for s in ("Turtwig", "Chimchar", "Piplup", "Dialga", "Palkia", "Giratina")]
           + [(s, {"HG", "SS"}) for s in ("Ho-Oh", "Lugia")] + [(s, {"B", "W"}) for s in ("Reshiram", "Zekrom")]
           + [(s, {"B2", "W2"}) for s in ("Reshiram", "Zekrom", "Kyurem")] + [(s, {"X", "Y"}) for s in ("Xerneas", "Yveltal", "Diancie")]
           + [(s, {"OR", "AS"}) for s in ("Treecko", "Grovyle", "Sceptile", "Torchic", "Combusken", "Blaziken", "Mudkip", "Marshtomp", "Swampert", "Groudon", "Kyogre", "Rayquaza")]
           + [(s, G7) for s in ("Cosmog", "Cosmoem", "Solgaleo", "Lunala", "Necrozma")]
           + [(s, {"SN", "MN"}) for s in ("Solgaleo", "Lunala")] + [(s, {"US", "UM"}) for s in ("Solgaleo", "Lunala", "Necrozma")]
           + [(s, {"RD", "GN", "BU", "YW"}) for s in ("Venusaur", "Charizard", "Blastoise", "Pikachu")] + [(s, {"GD", "SI", "C"}) for s in ("Suicune", "Ho-Oh", "Lugia")])
    out["sfide di registrazione per gioco d'origine"] = ["%s da %s" % (s, "/".join(sorted(g))) for s, g in reg if not ha(s, giochi=g)]
    mit = ["Mew in " + b for b in ("Great Ball", "Ultra Ball", "Master Ball", "Net Ball", "Dive Ball", "Nest Ball", "Repeat Ball", "Timer Ball", "Luxury Ball", "Premier Ball") if not ha("Mew", b)]
    prove = [("Mew cromatico", ha("Mew", shiny=True)), ("Mew in Cherish Ball", ha("Mew", "Cherish Ball")), ("Celebi cromatico", ha("Celebi", shiny=True)),
             ("Celebi in Poké Ball", ha("Celebi", "Poké Ball")), ("Jirachi cromatico", ha("Jirachi", shiny=True)), ("Phione in Cherish Ball", ha("Phione", "Cherish Ball")),
             ("Manaphy cromatico in Poké Ball", ha("Manaphy", "Poké Ball", True)), ("Shaymin in Cherish Ball", ha("Shaymin", "Cherish Ball")),
             ("Arceus in Cherish Ball", ha("Arceus", "Cherish Ball")), ("Arceus cromatico in Cherish Ball", ha("Arceus", "Cherish Ball", True)),
             ("Meloetta non cromatico in Cherish Ball", ha("Meloetta", "Cherish Ball", False)), ("Genesect cromatico", ha("Genesect", shiny=True)),
             ("Diancie cromatico", ha("Diancie", shiny=True)), ("Diancie in Cherish Ball", ha("Diancie", "Cherish Ball")), ("Hoopa in Cherish Ball", ha("Hoopa", "Cherish Ball")),
             ("Magearna in Cherish Ball", ha("Magearna", "Cherish Ball")), ("Zeraora non cromatico in Cherish Ball", ha("Zeraora", "Cherish Ball", False)),
             ("Pikachu con il berretto Compagno cromatico", ha("Pikachu", shiny=True, forma=7)),
             ("Type: Null o Silvally cromatico", ha("Type: Null", shiny=True) or ha("Silvally", shiny=True)),
             ("Poipole o Naganadel cromatico", ha("Poipole", shiny=True) or ha("Naganadel", shiny=True)), ("Spinda", ha("Spinda")),
             ("Greninja di Ash", ha("Greninja", forma=1) or ha("Greninja", forma=2))]
    mit += [c for c, ok in prove if not ok]
    mit += ["Deoxys in " + b for b in ("Dusk Ball", "Heal Ball", "Quick Ball") if not ha("Deoxys", b)]
    mit += ["Victini di Nero e Bianco in " + b for b in ("Poké Ball", "Great Ball", "Ultra Ball", "Master Ball", "Net Ball", "Dive Ball", "Nest Ball", "Repeat Ball",
                                                       "Timer Ball", "Luxury Ball", "Premier Ball", "Dusk Ball", "Heal Ball", "Quick Ball") if not ha("Victini", b, giochi={"B", "W"})]
    out["Mitici e casi speciali"] = mit
    out["non misurabili sui dati di un esemplare"] = [
        "voci cromatiche del Pokédex di HOME registrate con lo scanner QR di Sole, Luna, Ultrasole e Ultraluna: Victini, Greninja di Ash, Floette Fiore Eterno, Hoopa vincolato e libero",
        "nomi fatti di soli spazi, possibili solo nelle Virtual Console di Rosso, Verde, Blu e Giallo"]
    for k, v in out.items():
        print("%s: %d%s" % (k, len(v), (": " + "; ".join(v[:60])) if v else ""))
    if a.scrivi or a.check:
        testo = json.dumps({"nota": "Generato da tools/confronta-bank-exclusives.py --scrivi sul giudizio %s, 2026-12-02. Fonte: altissimo1, Bank-Exclusive Entities, letta il 2026-12-02." % os.path.basename(in_home.GIUDIZIO_CORRENTE),
                   "mancanti": out}, ensure_ascii=False, indent=1)
        return confronta_o_scrivi(USCITA, testo, a.check, "tools/confronta-bank-exclusives.py --scrivi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
