"""Il foglio di greenpangolin17 (scambi in gioco, doni, uova, esemplari interagibili, fossili, premi del Casinò) confrontato
riga per riga con gli esemplari in HOME.

Perché esiste. Il foglio è registrato dal 2026-09-08 come la fonte autorevole su che cosa esista come scambio in gioco,
dono o esemplare interagibile in ogni gioco, con allenatore e ID, ma nessuno lo aveva mai confrontato con HOME riga per
riga (ADR-161). Questo strumento lo fa per le righe dei giochi che passano da Bank: le Virtual Console di prima e seconda
generazione, dalla terza alla settima generazione, e i giochi derivati e di deposito che vi confluiscono.

Regola del confronto, per ogni riga: un esemplare in HOME della stessa specie (e della forma di Alola se la riga la
nomina), con il gioco d'origine fra quelli della riga; per uno scambio in gioco con un allenatore dichiarato, anche
l'allenatore o l'ID; per un uovo, un esemplare nato da un uovo; per le altre categorie, uno non nato da un uovo. I doni
di Stadium e Stadium 2 restano sulle cartucce Game Boy e non passano da Bank; quelli di HOME non dipendono da Bank: si
contano a parte.

Uso:  python tools/confronta-foglio-greenpangolin.py [--foglio XLSX] [--scrivi | --check]
      predefinito: _notes/fonti/raccolte/reddit-1ya8lld-fonti-2026-12-02/foglio-scambi-doni.xlsx (scaricato il 2026-12-02)
"""
import argparse
import collections
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
sys.path.insert(0, QUI)
import in_home  # noqa: E402
import rigenera_sicuro  # noqa: E402

FOGLIO = os.path.join(RADICE, "_notes", "fonti", "raccolte", "reddit-1ya8lld-fonti-2026-12-02", "foglio-scambi-doni.xlsx")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "confronto-foglio-greenpangolin.json")
SPECIE_EN = os.path.join(RADICE, "_notes", "fonti", "cloni", "pkhex", "PKHeX.Core", "Resources", "text", "other", "en", "text_Species_en.txt")
GEN3 = {"R", "S", "E", "FR", "LG"}
GEN4 = {"D", "P", "Pt", "HG", "SS"}
GIOCHI = {
    "Red/Blue": {"RD", "GN", "BU"}, "Pocket Monsters Blue (JPN)": {"BU", "RD", "GN"}, "Yellow": {"YW"}, "Gold/Silver": {"GD", "SI"},
    "Crystal": {"C"}, "Ruby/Sapphire": {"R", "S"}, "Firered/Leafgreen": {"FR", "LG"}, "Emerald": {"E"},
    "Diamond / Pearl / Platinum": {"D", "P", "Pt"}, "Heartgold/Soulsilver": {"HG", "SS"}, "Black/White": {"B", "W"},
    "Black 2/White 2": {"B2", "W2"}, "X/Y": {"X", "Y"}, "Omega Ruby / Alpha Sapphire": {"OR", "AS"}, "Sun/Moon": {"SN", "MN"},
    "Ultra Sun/Ultra Moon": {"US", "UM"},
    "Colosseum": {"CXD"} | GEN3, "XD Gale of Darkness": {"CXD"}, "Channel": GEN3, "GameCube Interactive Multi-Game Demo Disc 14 or 16": GEN3,
    "Battle Revolution": GEN4, "Pokémon Ranger": GEN4, "Dream Radar": {"B2", "W2"},
    "Omega Ruby and Alpha Sapphire Demo": {"OR", "AS"}, "Sun and Moon Demo": {"SN", "MN"},
    "Pokémon Box: Ruby and Sapphire": GEN3, "My Pokémon Ranch": {"D", "P", "Pt"},
}
FUORI = ("Stadium", "Pokémon HOME")
# righe con più specie, con una forma o con il cromatico, scritte in prosa nel foglio
STARTER = {"kanto": ["Bulbasaur", "Charmander", "Squirtle"], "johto": ["Chikorita", "Cyndaquil", "Totodile"],
           "hoenn": ["Treecko", "Torchic", "Mudkip"], "evolved": ["Grovyle", "Combusken", "Marshtomp"], "sinnoh": ["Turtwig", "Chimchar", "Piplup"], "unova": ["Snivy", "Tepig", "Oshawott"]}
FORME = {"red-striped basculin": ("Basculin", 0), "blue-striped basculin": ("Basculin", 1), "west sea shellos": ("Shellos", 0),
         "east sea shellos": ("Shellos", 1), "n's zorua": ("Zorua", None), "wobbuffett": ("Wobbuffet", None), "eevee egg": ("Eevee", None),
         "darmanitan x5": ("Darmanitan", 0)}
# che non lasciano il loro gioco (Pikachu Cosplay di Rubino Omega e Zaffiro Alpha, Pichu dalle orecchie a punta) o che
# la riga descrive come categoria e non come Pokémon (gli altri della grotta nascosta, misurati da tools/pkhex-condizionati)
NON_TRASFERIBILI = ("cosplay pikachu", "spiky eared pichu", "other hidden grotto", "any pokémon")
# scambi che stanno nella tabella del gioco ma che nessun personaggio offre: i disassemblati li segnano «unused»
# (_notes/fonti/cloni/pokered e pokeyellow, data/events/trades.asm) e la libreria del verificatore non li ha fra gli
# scambi di Rosso, Blu e Giallo (Encounters1.cs); verificato il 2026-12-07, non si possono ottenere
SCAMBI_MAI_USATI = {"CHIKUCHIKU", "チクチク", "STINGER", "MARTY", "BART"}
ALLENATORE_GENERICO = {"trainer", "トレーナー", "allenatore", "dresseur", "entrenador"}


# le famiglie di giochi che il controllo prima di Bank tratta come gemelle (FAMIGLIE di controllo-prima-di-bank.py)
FAMIGLIE = [{"RD", "GN", "BU", "YW"}, {"GD", "SI", "C"}, {"R", "S"}, {"E"}, {"FR", "LG"}, {"CXD"}, {"D", "P", "Pt"}, {"HG", "SS"},
            {"B", "W"}, {"B2", "W2"}, {"X", "Y"}, {"OR", "AS"}, {"SN", "MN", "US", "UM"}]

def chiave_gioco(g):
    g = g.split("\n")[0].split("↓")[0].strip()
    for k in sorted(GIOCHI, key=len, reverse=True):
        if g.startswith(k):
            return k
    return g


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
    p.add_argument("--foglio", default=FOGLIO)
    p.add_argument("--scrivi", action="store_true")
    p.add_argument("--check", action="store_true", help="confronta il file generato senza scriverlo")
    a = p.parse_args()
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    import openpyxl
    nomi = [re.sub(r"[^a-z0-9]", "", s.lower()) for s in open(SPECIE_EN, encoding="utf-8").read().splitlines()]
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    es = [x for _, x in in_home.esemplari_in_home(giudizio)]
    norm = lambda s: re.sub(r"[\s.\-'’]", "", (s or "")).casefold()
    wb = openpyxl.load_workbook(a.foglio, read_only=True)
    esito = []
    for scheda in ("Pre-Switch era", "Spin-offs", "Storage games"):
        gioco = None
        for r in list(wb[scheda].iter_rows(values_only=True))[1:]:
            if r[0]:
                gioco = str(r[0])
            if not r[1]:
                continue
            nome = str(r[1]).split("\n")[0].strip()
            cat = (r[5] or "").strip().lower()
            ot = str(r[3] or "")
            k = chiave_gioco(gioco)
            voce = {"scheda": scheda, "gioco": k, "pokemon": nome, "soprannome": str(r[2] or "").split("\n")[0], "allenatore_id": ot.replace("\n", " "), "categoria": r[5]}
            if any(k.startswith(f) for f in FUORI) or k not in GIOCHI:
                voce["stato"] = "fuori da Bank" if any(k.startswith(f) for f in FUORI) else "gioco non riconosciuto"
                esito.append(voce)
                continue
            low = nome.lower()
            if any(low.startswith(z) for z in NON_TRASFERIBILI):
                voce["stato"] = "non trasferibile o già misurata altrove"
                esito.append(voce)
                continue
            if k == "Omega Ruby and Alpha Sapphire Demo" and cat == "gift pokémon":
                # Grovyle, Combusken e Marshtomp si usano solo dentro la demo: verso il gioco completo passano soltanto Glalie e
                # Steelix, le sole due carte della demo nella libreria del verificatore (WC6 «Simulated ORAS Demo»)
                voce["stato"] = "non trasferibile o già misurata altrove"
                esito.append(voce)
                continue
            if cat == "in-game trade" and voce["soprannome"].strip() in SCAMBI_MAI_USATI and k in ("Red/Blue", "Pocket Monsters Blue (JPN)", "Yellow"):
                voce["stato"] = "scambio mai usato dal gioco"
                esito.append(voce)
                continue
            cromatico = low.startswith("shiny ")
            low = re.sub(r"^shiny\s+", "", low)
            forma = 1 if low.startswith("alolan ") else None
            low = re.sub(r"^alolan\s+", "", low)
            if low in FORME:
                specie_riga = [FORME[low][0]]
                forma = FORME[low][1] if FORME[low][1] is not None else forma
            elif low.endswith(" starters") and low.split()[0] in STARTER:
                specie_riga = STARTER[low.split()[0]]
            else:
                specie_riga = [s.strip() for s in re.split(r"→|,", low) if s.strip()][:1] if "→" in low else [s.strip() for s in low.split(",")]
            numeri_riga = []
            for s in specie_riga:
                s = re.sub(r"\s*x\d+$", "", s.lower().strip())
                if "nidoran" in s and "♀" in s:
                    numeri_riga.append(29)
                elif "nidoran" in s and "♂" in s:
                    numeri_riga.append(32)
                else:
                    pulito = re.sub(r"[^a-z0-9]", "", re.sub(r"\(.*?\)|[♀♂]", "", s))
                    if pulito not in nomi and " " in s.strip():
                        # «Wishmaker Jirachi», «Shadow Togepi», «Therian Tornadus»: la specie è l'ultima parola
                        pulito = re.sub(r"[^a-z0-9]", "", s.split()[-1])
                        if s.startswith("therian "):
                            forma = 1
                    numeri_riga.append(nomi.index(pulito) if pulito in nomi else None)
            if not numeri_riga or None in numeri_riga:
                voce["stato"] = "specie non riconosciuta"
                esito.append(voce)
                continue
            if len(numeri_riga) > 1:
                # una riga per specie, così che ciascuna abbia il suo esito
                for n2, s2 in zip(numeri_riga, specie_riga):
                    figlia = dict(voce, pokemon=s2.title())
                    c2 = [x for x in es if x["numero"] == n2 and x["gioco"] in GIOCHI[k] and not (x.get("evento") or "").startswith("Egg")]
                    figlia["numero"] = n2
                    figlia["stato"] = "coperta" if c2 else "mancante"
                    figlia["cartucce_mancanti"] = sorted(g for g in GIOCHI[k] if not any(x["gioco"] == g for x in c2))
                    esito.append(figlia)
                continue
            n = numeri_riga[0]
            # «Machoke → Machamp»: lo scambio consegna la specie che si evolve all'arrivo, e in HOME arriva l'evoluzione
            catena = {n}
            if "→" in low:
                for s in low.split("→")[1:]:
                    pulito = re.sub(r"[^a-z0-9]", "", s)
                    if pulito in nomi:
                        catena.add(nomi.index(pulito))
            if cat == "in-game trade" and "/" in ot and "player" not in ot.lower() and k not in ("Red/Blue", "Pocket Monsters Blue (JPN)", "Yellow"):
                # con allenatore e ID propri lo scambio si riconosce anche evoluto: Graveler di Alola di Hepa (ID 610602)
                # evolve all'arrivo e in HOME c'è come Golem di Alola. In prima generazione l'allenatore è generico e il
                # numero seguente sarebbe un altro scambio (Nidoran femmina e Nidorina), quindi lì vale solo la freccia
                catena.add(n + 1)
            ev = lambda x: x.get("evento") or ""

            def filtra(giochi):
                c = [x for x in es if x["numero"] in catena and x["gioco"] in giochi and (forma is None or x.get("forma_n", 0) == forma)
                     and (not cromatico or x["cromatico"])]
                if k == "My Pokémon Ranch":
                    # gli scambi di Hayley sono a volte uova: qui decide solo l'allenatore (nome tradotto o ID 1000)
                    return [x for x in c if x["allenatore"] in ("Hayley", "ユカリ", "Eulalia", "EULALIE", "EUKALIA", "GIULIA", "Eulalie", "Eukalia", "Giulia")
                            or str(x.get("id")) in ("1000", "01000")] or c if k == "My Pokémon Ranch" and not ("/" in ot) else                            [x for x in c if x["allenatore"] in ("Hayley", "ユカリ", "Eulalia", "EULALIE", "EUKALIA", "GIULIA", "Eulalie", "Eukalia", "Giulia")
                            or str(x.get("id")) in ("1000", "01000")]
                if cat == "egg":
                    # PKHeX classifica le uova regalate come incontri fissi con un luogo d'uovo: valgono entrambe le etichette
                    c = [x for x in c if ev(x).startswith("Egg") or ev(x).startswith("Static") or "Virtual Console" in ev(x) or ev(x).startswith("Event Gift")]
                elif cat in ("gift pokémon", "interactable pokémon", "fossil", "in-game trade", "game corner prize"):
                    c = [x for x in c if not ev(x).startswith("Egg")]
                if cat == "in-game trade" and "/" in ot and "player" not in ot.lower() and k in ("Red/Blue", "Pocket Monsters Blue (JPN)", "Yellow"):
                    c = [x for x in c if norm(x["allenatore"]) in ALLENATORE_GENERICO]
                elif cat == "in-game trade" and "/" in ot and "player" not in ot.lower():
                    alln, _, ident = ot.partition("/")
                    nomi_ot = {norm(x) for x in re.split(r"[\n]", alln) if x.strip()} | {norm(alln)}
                    ident = re.sub(r"\D", "", ident)
                    c = [x for x in c if norm(x["allenatore"]) in nomi_ot or any(o and o in norm(x["allenatore"]) for o in nomi_ot)
                         or (ident and str(x.get("id")) == ident.lstrip("0"))]
                return c

            giochi_riga = GIOCHI[k]
            if k == "Gold/Silver" and n == 142:
                # Aerodactyl di Kim: un allenatore femmina non esiste in Oro e Argento della Console Virtuale («OT from Virtual
                # Console games other than Crystal cannot be female», PKHeX 26.12.02, prova del 2026-12-07): lo scambio arriva
                # in HOME soltanto da Cristallo
                giochi_riga = {"C"}
            cand = filtra(giochi_riga)
            voce["numero"] = n
            voce["stato"] = "coperta" if cand else "mancante"
            # ADR-163: un esemplare per cartuccia (Rosso e Blu, Oro e Argento... sono pedigree distinti)
            voce["cartucce_mancanti"] = sorted(g for g in giochi_riga if not any(x["gioco"] == g for x in cand))
            if not cand:
                fam = set().union(*(f for f in FAMIGLIE if f & GIOCHI[k])) or GIOCHI[k]
                voce["coperta_in_famiglia"] = bool(filtra(fam))
            # senza il nome dell'allenatore: nel file tracciato non entrano nomi di persone (anonimizzazione)
            voce["in_home_stesso_gioco"] = sorted({"%s %s" % (x["gioco"], (x.get("evento") or "")[:30]) for x in es
                                                   if x["numero"] == n and x["gioco"] in GIOCHI[k]})[:6]
            esito.append(voce)
    conto = collections.Counter(e["stato"] for e in esito)
    print("foglio di greenpangolin17: %d righe; %s" % (len(esito), dict(conto)))
    for e in esito:
        if e["stato"] in ("mancante", "specie non riconosciuta", "gioco non riconosciuto"):
            print("  %s | %s | %s | %s | %s | in HOME dallo stesso gioco: %s" % (e["stato"], e["gioco"], e["pokemon"], e["categoria"], e["allenatore_id"], "; ".join(e.get("in_home_stesso_gioco", [])) or "niente"))
    if a.scrivi or a.check:
        testo = json.dumps({"nota": "Generato da tools/confronta-foglio-greenpangolin.py --scrivi sul giudizio %s, 2026-12-02, ADR-161." % os.path.basename(in_home.GIUDIZIO_CORRENTE),
                   "righe": esito}, ensure_ascii=False, indent=1)
        return confronta_o_scrivi(USCITA, testo, a.check, "tools/confronta-foglio-greenpangolin.py --scrivi")
    return 0


if __name__ == "__main__":
    sys.exit(main())
