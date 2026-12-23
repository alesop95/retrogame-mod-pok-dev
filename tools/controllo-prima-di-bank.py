"""Il controllo complessivo di ciò che deve passare da Bank prima della chiusura, su ciò che è davvero in HOME.

Perché esiste. Il 2026-11-25, con l'ultima cartuccia in HOME (giro 16, 7892), il proprietario ha chiesto un controllo
completo di tutto ciò che va chiuso come lotto prima che Bank chiuda il 2027-02-26, perché dopo non si potrà più. Le
misure c'erano, ma sparse in strumenti diversi e su giudizi vecchi. Questo strumento le rifà tutte sullo stesso giudizio,
contando i soli esemplari passati a HOME (`tools/in_home.py`), e scrive un documento solo che dice che cosa manca.

Che cosa misura, e da dove.
1. Caselle di specie e forma, sfide di Bank, fiocchi e sfere persi con Bank: lancia `copertura-lotti.py`,
   `sfide-bank.py` e `fiocchi-e-sfere-prima-di-bank.py` e ne riporta il riepilogo.
2. Eventi della libreria fino alla settima generazione: `pkhex-produci-elenco --carte` sulle copie in HOME; ogni gruppo
   scoperto si cerca nei rapporti dei lotti, per dire se è stato prodotto ed è in HOME sotto una carta gemella.
3. Varianti d'allenatore dei doni di terza generazione dei Pokémon Center giapponesi e di New York (ADR-118):
   `pkhex-produci-elenco --varianti-gen3`, con i nomi validi della libreria.
4. Eventi dell'Eventdex di Serebii dell'epoca di Bank (copia del 2026-11-04) per specie, allenatore e ID, con una sonda
   che distingue le differenze di trascrizione dalle mancanze vere.
5. Sfide dell'app di HOME che si chiudono con Pokémon dell'epoca del 3DS: contatori letti dalle schermate del proprietario
   (`pokedex-home-completo/data/sfide-home-app-20261125.json`).
6. Cromatici che si perdono con Bank (dal 2026-12-01, dopo il caso del Rattata di Alola del 2026-11-30, L-018): legge la
   misura di `tools/pkhex-cromatici-solo-3ds`, cioè per ogni specie e forma le vie cromatiche che restano dopo la
   chiusura, e conta sugli esemplari in HOME i cromatici che si hanno solo dal 3DS e quelli che dopo la chiusura restano
   soltanto da GO o da uno scambio con un personaggio di Let's Go, cioè mai catturati né nati in un gioco.
7. Le liste pubbliche su ciò che si perde con Bank, voce per voce (controllo finale del 2026-12-01): legge l'esito di
   ogni voce da `pokedex-home-completo/data/controllo-finale-esterno.json` e scrive le voci che non sono coperte da una
   misura, cioè da decidere, smentite, fuori dagli assi adottati o indipendenti da Bank.

Uso:
    python tools/controllo-prima-di-bank.py            riepilogo
    python tools/controllo-prima-di-bank.py --scrivi   scrive anche pokedex-home-completo/CONTROLLO-PRIMA-DI-BANK.md
"""
import argparse
import importlib.util
import collections
import glob
import json
import os
import re
import subprocess
import sys
import unicodedata

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import in_home  # noqa: E402

RADICE = in_home.RADICE
QUI = os.path.dirname(os.path.abspath(__file__))
LAVORO = os.path.join(RADICE, "_notes", "lavoro", "controllo-prima-di-bank")
ESEGUIBILE = os.path.join(RADICE, "tools", "pkhex-produci-elenco", "bin", "Release", "net10.0", "pkhex-produci-elenco.exe")
EVENTDEX = os.path.join(RADICE, "_notes", "fonti", "raccolte", "serebii-eventdex-2026-11-04", "serebii-eventdex-eventi.json")
SFIDE_APP = os.path.join(RADICE, "pokedex-home-completo", "data", "sfide-home-app-20261125.json")
# le sfide della scheda «Trades», registrate per la prima volta il 2026-11-26
SFIDE_SCAMBI = os.path.join(RADICE, "pokedex-home-completo", "data", "sfide-home-scambi-20261126.json")
# Il lotto delle sfide prodotto da tools/pkhex-sfide-app, privato: se c'è, il giro 17 conta i suoi esemplari, che sono meno
# delle mancanze perché un esemplare conta per tutte le sfide che soddisfa.
LOTTO_SFIDE = os.path.join(RADICE, "_notes", "lotti", "lotto-sfide-app", "rapporto.json")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "CONTROLLO-PRIMA-DI-BANK.md")
# la misura dei cromatici, scritta da tools/pkhex-cromatici-solo-3ds (2026-11-30)
MISURA_CROMATICI = os.path.join(RADICE, "pokedex-home-completo", "data", "cromatici-solo-3ds.json")
# il confronto voce per voce con le liste pubbliche su ciò che si perde con Bank, controllo finale del 2026-12-01
ESTERNO = os.path.join(RADICE, "pokedex-home-completo", "data", "controllo-finale-esterno.json")
# le vie cromatiche dopo la chiusura che non danno un'origine dei giochi principali: GO e lo scambio di Let's Go
VIE_DEBOLI = {"EncounterSlot7GO", "EncounterSlot8GO", "EncounterTrade7b"}
# i cromatici che servono e che passano con un giro già preparato ma non ancora in HOME
CROMATICI_IN_GIRO = {(19, 1): "giro 19", (20, 1): "giro 19"}
GIOCHI_BANK = ("Ruby", "Sapphire", "Emerald", "FireRed", "LeafGreen", "Colosseum", "XD", "Diamond", "Pearl", "Platinum",
               "HeartGold", "SoulSilver", "Black", "White", "X", "Y", "OmegaRuby", "AlphaSapphire", "Sun", "Moon", "Ultra",
               "Ranger", "Battle Revolution")


# Gli eventi che la sonda non ritrova e che si sono verificati a mano, con l'esito (2026-11-25).
_WCS14 = ("in HOME con allenatore WCS14K e ID 07054, HOME3 box 23: Serebii scrive WCSK14 07064 per tutti e sei i doni coreani "
          "del WCS 2014, la libreria (carte di sesta generazione) ne ha tre con 07064 e tre con 07054, e gli esemplari sono conformi")
VERIFICATI_A_MANO = {(127, "WCSK14"): _WCS14, (248, "WCSK14"): _WCS14, (310, "WCSK14"): _WCS14}


def riepilogo(strumento):
    r = subprocess.run([sys.executable, os.path.join(RADICE, "tools", strumento)], capture_output=True, text=True,
                       encoding="utf-8", cwd=RADICE)
    if r.returncode != 0:
        raise SystemExit("%s fallito: %s" % (strumento, r.stderr[-500:]))
    return [r for r in r.stdout.splitlines() if r.strip() and not r.startswith((" ", "[nascosta]", "Register", "Deposit"))]


def misura_libreria(copie):
    os.makedirs(LAVORO, exist_ok=True)
    carte = os.path.join(LAVORO, "carte.json")
    varianti = os.path.join(LAVORO, "varianti-gen3.json")
    vcarte = os.path.join(LAVORO, "varianti-carte.json")
    for modo, uscita in (("--carte", carte), ("--varianti-gen3", varianti), ("--varianti-carte", vcarte)):
        r = subprocess.run([ESEGUIBILE, modo, uscita] + copie, capture_output=True, text=True, encoding="utf-8")
        if r.returncode != 0:
            raise SystemExit("pkhex-produci-elenco %s fallito: %s" % (modo, r.stdout[-500:] + r.stderr[-500:]))
    return [json.load(open(x, encoding="utf-8")) for x in (carte, varianti, vcarte)]


# Dal 2026-11-26 (ADR-146): ogni obbligo di produzione delle decisioni ha qui la sua misura sugli esemplari in HOME, anche
# quelli che nessun altro strumento rifà sul giudizio corrente. Gli statici si misurano con `--statici`, che produce in una
# cartella di lavoro ciò che non trova; un gruppo non riconosciuto si conta coperto se in HOME c'è la stessa specie, dello
# stesso gioco e dello stesso livello d'incontro, perché la libreria attribuisce spesso l'esemplare a un incontro gemello.
STATICI_ESCLUSI = "Let's Go, che va in HOME da Switch, e il Pichu dalle orecchie a punta, che non si trasferisce (ADR-119)"
FAMIGLIE = {"RBY": ("RD", "GN", "BU", "YW"), "GSC": ("GD", "SI", "C"), "HG": ("HG", "SS"), "SS": ("HG", "SS"),
            "SN": ("SN", "MN", "US", "UM"), "US": ("SN", "MN", "US", "UM"), "R": ("R", "S"), "S": ("R", "S"), "E": ("E",),
            "FR": ("FR", "LG"), "LG": ("FR", "LG"), "D": ("D", "P", "Pt"), "Pt": ("D", "P", "Pt"), "X": ("X", "Y"), "OR": ("OR", "AS")}
OBBLIGHI = [
    # dal 2026-12-02 (ADR-161): le decisioni che chiedono di portare esemplari e che prima non avevano una riga
    ("ADR-041, ADR-155, ADR-161", "i cromatici come asse misurato, Rattata e Raticate di Alola, i cromatici che solo una carta dono dava", "cromatici che Bank toglie; cromatici da carte dono"),
    ("ADR-096, ADR-146, ADR-147, ADR-148", "scambi in gioco di sesta e settima generazione, copia giapponese, giro 18, Electivire 15 e Magmortar 14", "statici per gioco esatto; foglio di greenpangolin17; voci del foglio"),
    ("ADR-123, ADR-124, ADR-125, ADR-130, ADR-131, ADR-136, ADR-140", "giri di bonifica e delle cartucce, già eseguiti", "giri in HOME della ROADMAP"),
    # dal 2026-12-09 (ADR-164): il si' del proprietario alla singola cartuccia e ai simboli d'origine, che non stanno nei posti di HOME
    ("ADR-164", "un esemplare per ogni singola cartuccia, i simboli d'origine per specie, le voci cromatiche con lo scanner QR", "elenco per cartuccia (`per_cartuccia` di giro20-elenco.json); simboli d'origine (Bank-Exclusive Entities); dove metterli e procedura QR da misurare"),
    # dal 2026-12-22 (ADR-165): chiude la parte aperta di ADR-164, cioè dove mettere i giri 23 e 24; non chiede esemplari nuovi
    # ma posti, quindi la misura è quella dei posti e non un elenco da produrre
    ("ADR-165", "niente secondo account di HOME: posti per i giri 23 e 24 dal parcheggio in Violetto e dalla liberazione delle 279 copie doppie", "copie secondarie da parcheggiare (`tools/censimento-parcheggio.py`, `tools/pkhex-parcheggio-switch`); copie doppie da liberare (`tools/elenco-da-liberare.py`)"),
    ("ADR-105, ADR-157, ADR-158, ADR-159, ADR-160, ADR-161, ADR-162, ADR-163", "prima si chiude tutto ciò che passa da Bank: il giro 20 e la prova con fonti indipendenti", "incontri con traccia unica; decompilazioni; statici per gioco esatto; foglio di greenpangolin17; Bank-Exclusive Entities; cromatici da carte dono"),
    # dal 2026-12-02 le decisioni da ADR-001 ad ADR-105, passate da un subagente e verificate dall'agente (ADR-159)
    ("ADR-031, ADR-045", "tutti gli esemplari da distribuzione, un esemplare per ogni allenatore dichiarato", "eventi della libreria; varianti delle carte; Eventdex di Serebii"),
    ("ADR-035, ADR-047", "le forme ottenibili e conservabili, le quattro forme di Deoxys", "caselle di specie e forma"),
    ("ADR-040", "le voci coreane di quarta generazione", "eventi della libreria"),
    ("ADR-049", "ciò la cui sola via non esiste più, fra cui le 181 voci del Dream Radar (26 specie)", "eventi della libreria; statici, doni e uova; Dream Radar 26 specie su 26, verificate il 2026-12-02"),
    ("ADR-050, ADR-051", "si produce tutto: scambi in gioco, incontri condizionati, fissi, doni e vaganti", "statici, doni e uova; voci del foglio (asse scambi); incontri condizionati dalla quarta alla settima generazione"),
    ("ADR-076, ADR-080, ADR-099", "la terza generazione completa su Smeraldo e Rubino; un solo ID segreto", "voci del foglio (Smeraldo)"),
    ("ADR-106, ADR-119", "statici tipici, doni, vaganti, premi e uova", "statici, doni e uova"),
    ("ADR-107", "tutte le sfide di HOME", "sfide di Bank; sfide della scheda Pokémon dell'app; sfide degli scambi, da misurare"),
    ("ADR-108", "ciò che Bank porta con sé: mosse, abilità, cromatici bloccati", "mosse; abilità; cromatici bloccati"),
    ("ADR-109", "ogni casella di specie e forma fino alla settima generazione", "caselle di specie e forma"),
    ("ADR-110", "sfere, fiocchi, abilità, mosse, esemplari della cartuccia", "sfere e fiocchi; voci del foglio (Smeraldo)"),
    ("ADR-111", "i sei assi da collezionista del foglio «Bank Closing»", "voci del foglio «Bank Closing»"),
    ("ADR-113, ADR-114", "il Kyogre di blisy", "Kyogre"),
    ("ADR-115, ADR-116, ADR-117", "eventi della libreria, comunità RNG, pre-evoluzioni, livelli del Flauto Bianco", "eventi della libreria; voci del foglio (pre-evoluzioni, livelli minimi); comunità RNG chiusa da ADR-117: 8 prodotti, 2 che non esistono con la specifica"),
    ("ADR-118", "eventi senza carta e varianti per allenatore o ID", "Eventdex di Serebii; varianti di terza generazione; varianti delle carte"),
    ("ADR-120", "il marchio Game Boy", "marchio Game Boy"),
    ("ADR-121, ADR-122", "i 117 di FINALE in HOME", "eventi della libreria (HOME10); i doni dell'epoca Game Boy vanno sulle cartucce dopo Bank (ADR-117)"),
    ("ADR-126, ADR-128", "date d'incontro nelle finestre; giorno di Poké Transfer", "ADR-126 fatta (giri 12 e 13); ADR-128 sui 1964 già in HOME rimandata dal proprietario (ADR-143) e lasciata fuori dal giro 19, da ricordare fino alla chiusura (ADR-156)"),
    ("ADR-141", "il Training Ribbon", "fiocchi"),
    ("ADR-142, ADR-143, ADR-144", "varianti di terza generazione, sfide dell'app, i tre di ウッツー", "varianti di terza generazione; sfide dell'app; giro 17 in HOME"),
    ("ADR-145", "le sfide degli scambi", "da misurare: sezione qui sotto"),
]
NON_IMPARABILI = {"Struggle", "Light of Ruin", "Zippy Zap", "Splishy Splash", "Floaty Fall", "Pika Papow", "Bouncy Bubble", "Buzzy Buzz",
                  "Sizzly Slide", "Glitzy Glow", "Baddy Bad", "Sappy Seed", "Freezy Frost", "Sparkly Swirl", "Veevee Volley", "Double Iron Bash"}
CROMATICI = (("Mew", 151), ("Celebi", 251), ("Spinda", 327), ("Tipo Zero", 772), ("Naganadel", 804), ("Pikachu", 25), ("Silvally", 773),
             ("Poipole", 803), ("Deoxys", 386), ("Manaphy", 490), ("Darkrai", 491))


def misura_statici(copie, esemplari):
    uscita = os.path.join(LAVORO, "statici.json")
    allenatore = os.path.join(RADICE, "recreate-pokemon-distributions-events", "allenatore.json")
    r = subprocess.run([ESEGUIBILE, "--statici", allenatore, uscita, os.path.join(LAVORO, "statici-pk")] + copie,
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("pkhex-produci-elenco --statici fallito: %s" % (r.stdout[-500:] + r.stderr[-500:]))
    d = json.load(open(uscita, encoding="utf-8"))
    conto, residuo = collections.Counter(), []
    for x in d["esiti"]:
        if x["esito"] != "prodotto":
            conto["non producibili (epoca Game Boy)"] += 1
            continue
        lv = int(x["gruppo"].split("|")[5] or 0)
        fam = FAMIGLIE.get(x["versione"], (x["versione"],))
        if any(e["specie"] == x["specie"] and e["gioco"] in fam and (x["versione"] in ("RBY", "GSC") or lv in (e["livello_incontro"], e["livello"]))
               for _, e in esemplari):
            conto["in HOME sotto un incontro gemello"] += 1
        elif x["versione"] in ("GP", "GE") or (x["specie"] == "Pichu" and x["versione"] == "HG"):
            conto["esclusi"] += 1
        else:
            residuo.append(x)
    return d, conto, residuo


# Le decisioni che non chiedono di portare esemplari in HOME prima di Bank, classificate il 2026-12-02 (ADR-161): da
# ADR-001 ad ADR-105 da un subagente in sola lettura e verificate dall'agente, le successive dall'agente. Ogni decisione
# nuova deve finire qui o in OBBLIGHI: `--check-obblighi` si ferma altrimenti, ed è in tools/controlli-progetto.txt, così
# che chiudi non lasci passare una decisione senza misura (il buco degli incontri condizionati di ADR-050).
NON_PRODUZIONE = set(range(2, 31)) | {32, 33, 34, 36, 37, 38, 39, 42, 43, 44, 46, 48, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62,
                  63, 64, 65, 66, 67, 68, 69, 70, 71, 72, 73, 74, 75, 77, 78, 79, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92,
                  93, 94, 95, 97, 98, 100, 101, 102, 103, 104, 112, 127, 129, 132, 133, 134, 135, 137, 138, 139, 149, 150, 151,
                  152, 153, 154,
                  # 2026-12-22: ADR-166 rimanda la fase Switch (iniezione, sfide con una metà da Switch, raid) a dopo Bank e
                  # vieta di portare Pokémon da Violetto in HOME prima; ADR-167 riguarda la pila tampone e le cartucce DS
                  # 2026-12-23: ADR-168 corregge ADR-082 e una frase sul .gitignore, e cambia il criterio del lotto
                  # scelto per Switch, che è della fase dopo Bank e non tocca le misure di questo controllo
                  166, 167, 168,
                  # 2026-12-23: ADR-169 sposta le note dell'agente dentro il vault di Obsidian
                  169}


def controlla_obblighi():
    dec = open(os.path.join(RADICE, ".claude", "memory", "decisions.md"), encoding="utf-8").read()
    tutte = sorted({int(n) for n in re.findall(r"^## ADR-(\d+)", dec, re.M)})
    con_riga = {int(n) for riga in OBBLIGHI for campo in riga for n in re.findall(r"ADR-(\d+)", campo)}
    scoperte = [n for n in tutte if n not in con_riga and n not in NON_PRODUZIONE and n != 1]
    if scoperte:
        print("decisioni senza riga negli obblighi e non classificate come senza produzione: %s" % ", ".join("ADR-%03d" % n for n in scoperte))
        print("aggiungerle a OBBLIGHI con la misura che le verifica, oppure a NON_PRODUZIONE con il motivo, in tools/controllo-prima-di-bank.py")
        return 1
    print("obblighi delle decisioni: tutte le %d decisioni sono classificate" % len(tutte))
    return 0


def obblighi(esemplari):
    """Le verifiche dirette, sui campi del giudizio, degli obblighi che nessuno strumento rifà sul giudizio corrente."""
    es = [e for _, e in esemplari]
    mv = {x for e in es for x in e["mosse_en"]}
    mosse = json.load(open(os.path.join(RADICE, "_notes", "lavoro", "giudizi-copie", "mosse-fino-gen7-mancanti.json"), encoding="utf-8"))
    assenti = [x for x in mosse["mancanti_fino_gen7"] if x not in mv]
    z = set(mosse["mosse_z"])
    altre = [x for x in assenti if x not in z]
    ab = {e["abilita_en"] for e in es}
    crom = collections.Counter(e["numero"] for e in es if e["cromatico"])
    vc = ("RD", "GN", "BU", "YW", "GD", "SI", "C")
    gb = {s: sum(1 for e in es if e["numero"] == n and e["gioco"] in vc and (f is None or e["forma_n"] == f)) for s, n, f in
          (("Raichu di Alola", 26, 1), ("Exeggutor di Alola", 103, 1), ("Marowak di Alola", 105, 1), ("Meowth", 52, None), ("Butterfree", 12, None))}
    gb["Dunsparce con la costante multipla di 100"] = sum(1 for e in es if e["numero"] == 206 and e["gioco"] in vc and int(e["ec"], 16) % 100 == 0)
    kyogre = sum(1 for e in es if e["numero"] == 382 and e["cromatico"] and e["allenatore"] == "blisy" and e["iv"] == [31] * 6)
    # dal 2026-12-02 (ADR-159, ADR-160): gli incontri condizionati di ADR-050 dalla quarta alla settima generazione, che la
    # tabella degli obblighi, partita da ADR-106, non misurava; la misura e' di tools/condizionati-in-home.py
    _cs = importlib.util.spec_from_file_location("condizionati_in_home", os.path.join(RADICE, "tools", "condizionati-in-home.py"))
    _cm = importlib.util.module_from_spec(_cs)
    _cs.loader.exec_module(_cm)
    c37 = _cm.misura_37()
    per = collections.Counter((x["generazione"], x["stato"]) for x in c37)
    m37 = sum(x["stato"] == "mancante" for x in c37)
    # dal 2026-12-02 (ADR-161): le due fonti indipendenti chieste dal proprietario, lette dai file che i loro strumenti scrivono
    # con --scrivi (tools/verifica-decompilati.py e tools/confronta-bank-exclusives.py), da rigenerare insieme a questo
    dec = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "verifica-decompilati.json"), encoding="utf-8"))["voci"]
    dec_m = [x for x in dec if not x.get("coperta_in_famiglia", x["coperta"])]
    dec_esatto = [x for x in dec if not x["coperta"]]
    bex = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "confronto-bank-exclusives.json"), encoding="utf-8"))["mancanti"]
    simboli = {k: len(v) for k, v in bex.items() if k.startswith("specie ")}
    spg = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "statici-per-gioco.json"), encoding="utf-8"))["voci"]
    spg_m = [x for x in spg if x["coperta"] is False and not x["coperta_in_famiglia"]]
    fgp = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "confronto-foglio-greenpangolin.json"), encoding="utf-8"))["righe"]
    fgp_m = [x for x in fgp if x["stato"] == "mancante" and not x.get("coperta_in_famiglia")]
    cdd = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "cromatici-da-doni.json"), encoding="utf-8"))["voci"]
    cdd_m = [x for x in cdd if x["mancante"]]
    righe_fonti = [
        ("Incontri fissi, doni, uova e scambi di Diamante, Perla, Platino e quinta-settima generazione, per famiglia di giochi (ADR-161)",
         "%d voci; mancanti per famiglia %d (per gioco esatto %d)" % (len(spg), len(spg_m), sum(1 for x in spg if x["coperta"] is False)), len(spg_m)),
        ("Foglio di greenpangolin17: scambi in gioco, doni, uova, interagibili, per famiglia di giochi (ADR-161)",
         "%d righe; mancanti per famiglia %d (per gioco esatto %d)" % (len(fgp), len(fgp_m), sum(1 for x in fgp if x["stato"] == "mancante")), len(fgp_m)),
        ("Cromatici che solo una carta dono dava (ADR-161)", "mancanti %d: %s" % (len(cdd_m), "; ".join("%s forma %d" % (x["specie"], x["forma_n"]) for x in cdd_m)), len(cdd_m)),
        ("Doni, incontri fissi, uova e scambi dalle decompilazioni di terza e quarta generazione, per famiglia di giochi (ADR-161)",
         "%d voci; mancanti per famiglia %d: %s (per gioco esatto %d)" % (len(dec), len(dec_m), "; ".join("%s %s" % (x["gioco"], x["specie"]) for x in dec_m), len(dec_esatto)), len(dec_m)),
        ("Sfere, Mitici e mosse della pagina «Bank-Exclusive Entities» (ADR-161)",
         "mosse mancanti %d; combinazioni di specie e sfera mancanti %d; Mitici e casi speciali mancanti %d (%s)" % (
             len(bex["mosse del Move Dex di HOME che chiedono un trasferimento"]), len(bex["combinazioni di specie e sfera"]),
             len(bex["Mitici e casi speciali"]), "; ".join(bex["Mitici e casi speciali"])),
         len(bex["mosse del Move Dex di HOME che chiedono un trasferimento"]) + len(bex["combinazioni di specie e sfera"]) + len(bex["Mitici e casi speciali"])),
        ("Simboli d'origine per specie della stessa pagina, asse NON adottato, decisione del proprietario (ADR-161)",
         "; ".join("%s: %d" % kv for kv in simboli.items()), 0),
    ]
    return righe_fonti + [
        ("Incontri selvatici con traccia unica dalla terza alla settima generazione (ADR-050, ADR-159, ADR-160, ADR-161)",
         "%d voci; mancanti %d (%s); non rappresentabili in HOME %d, perché il Parco Amici e il Pokétrasferitore riscrivono il luogo della terza e quarta generazione (`pokedex-home-completo/data/condizionati-in-home.json`)" % (
             len(c37), m37, ", ".join("generazione %d: %d" % (g, per[(g, "mancante")]) for g in (3, 4, 5, 6, 7)), sum(x["stato"] == "non rappresentabile" for x in c37)),
         m37),
        ("Mosse del Pokédex delle mosse fino alla settima generazione (ADR-108)",
         "%d assenti dalle 184 che il 2026-11-03 nessuna copia conosceva: %d mosse Z e %s, che sul 3DS non si imparano" % (len(assenti), len(assenti) - len(altre), ", ".join(altre)),
         len([x for x in altre if x not in NON_IMPARABILI])),
        ("Abilità Galvanize e Power of Alchemy (ADR-108)", ", ".join("%s %s" % (a, "sì" if a in ab else "NO") for a in ("Galvanize", "Power of Alchemy")),
         sum(a not in ab for a in ("Galvanize", "Power of Alchemy"))),
        ("Cromatici bloccati e Deoxys, Manaphy, Darkrai cromatici (ADR-108)", ", ".join("%s %d" % (s, crom[n]) for s, n in CROMATICI),
         sum(1 for _, n in CROMATICI if not crom[n])),
        ("Kyogre cromatico 6 IV di blisy (ADR-113, ADR-114)", "%d" % kyogre, int(kyogre == 0)),
        ("Marchio Game Boy che si perde con Bank (ADR-120)", ", ".join("%s %d" % kv for kv in gb.items()), sum(1 for v in gb.values() if not v)),
    ]


def gemelli(scoperti, esemplari):
    """Per ogni gruppo scoperto dalla libreria: epoca Game Boy, prodotto e in HOME, prodotto e non in HOME, mai prodotto."""
    pid_home = {x["pid"] for _, x in esemplari}
    prodotti = collections.defaultdict(list)
    for r in glob.glob(os.path.join(RADICE, "_notes", "lotti", "*", "rapporto.json")):
        try:
            d = json.load(open(r, encoding="utf-8"))
        except (OSError, ValueError):
            continue
        for v in (d.get("voci") or d.get("esiti") or []) if isinstance(d, dict) else []:
            if isinstance(v, dict) and v.get("gruppo") and v.get("pid"):
                prodotti[v["gruppo"]].append(v["pid"])
    esito = []
    for v in scoperti:
        k = v["gruppo"]
        if "GBEra" in k:
            stato = "epoca Game Boy"
        elif any(p in pid_home for p in prodotti.get(k, [])):
            stato = "in HOME sotto una carta gemella"
        elif prodotti.get(k):
            stato = "prodotto, non in HOME"
        else:
            stato = "mai prodotto"
        esito.append((stato, v))
    return esito


def misura_cromatici(esemplari):
    """Per ogni specie e forma della misura, quanti cromatici ci sono negli esemplari in HOME, e chi manca fra quelli che
    Bank toglie: i solo 3DS e quelli che dopo la chiusura restano solo da GO o dallo scambio di Let's Go."""
    d = json.load(open(MISURA_CROMATICI, encoding="utf-8"))
    cr = collections.Counter((x["numero"], x.get("forma_n") or 0) for _, x in esemplari if x.get("cromatico"))
    per_specie = collections.Counter()
    for (n, _), k in cr.items():
        per_specie[n] += k
    solo3ds, deboli, solo_go = [], [], []
    for v in d["voci"]:
        k = per_specie[v["numero"]] if v.get("forma_cambiabile_in_gioco") else cr[(v["numero"], v["forma_n"])]
        nome = "%s %s%s" % (v["numero"], v["specie"], " " + v["forma_en"] if v["forma_n"] else "")
        if v.get("categoria") == "solo-3ds":
            solo3ds.append((nome, k, (v["numero"], v["forma_n"])))
        elif v["ottenibile_cromatico_dopo_bank"]:
            classi = {p["classe"] for p in v["prove"]}
            if classi <= VIE_DEBOLI:
                (solo_go if classi <= {"EncounterSlot7GO", "EncounterSlot8GO"} else deboli).append((nome, k, (v["numero"], v["forma_n"])))
    return d, solo3ds, deboli, solo_go


def norma(s):
    return unicodedata.normalize("NFKC", str(s)).casefold().replace(" ", "").replace("－", "ー").replace("-", "ー")


def serebii(esemplari):
    """Ogni evento dell'Eventdex dell'epoca di Bank contro gli esemplari in HOME, variante d'allenatore per variante."""
    ev = json.load(open(EVENTDEX, encoding="utf-8"))
    per_specie = collections.defaultdict(list)
    for _, x in esemplari:
        per_specie[x["numero"]].append(x)

    def varianti(x):
        ot, i = x.get("ot", ""), x.get("id", "")
        ots = ot if isinstance(ot, list) else [ot]
        ids = i if isinstance(i, list) else [i] * len(ots)
        return list(zip(ots, ids))

    def stesso_ot(e, ot):
        o, a = norma(ot), norma(e["allenatore"])
        # «Yours» e «Player» sono l'allenatore di chi riceve; i nomi lunghi in HOME sono troncati al limite del gioco
        return o in ("", "??", "?") or "player" in o or "your" in o or a == o or (len(a) >= 5 and o.startswith(a))

    def stesso_id(e, t):
        t = str(t)
        if t in ("", "??", "?") or "-" in t or "your" in t.lower() or "player" in t.lower():
            return True
        try:
            return int(e["id"]) in (int(t), int(t[-5:]), int(t[-6:]))
        except ValueError:
            return True

    conto = collections.Counter()
    trascrizione, parziali = [], []
    tutti = [x for _, x in esemplari]
    for x in ev:
        if not any(g in x.get("giochi", "") for g in GIOCHI_BANK):
            conto["fuori dall'epoca di Bank"] += 1
            continue
        cand = per_specie.get(x["numero"], [])
        vs = varianti(x)
        presenti = [v for v in vs if any(stesso_ot(e, v[0]) and stesso_id(e, v[1]) for e in cand)]
        if len(presenti) == len(vs):
            conto["in HOME"] += 1
        elif presenti:
            conto["in HOME, non tutte le varianti d'allenatore"] += 1
            parziali.append((x, [v for v in vs if v not in presenti]))
        else:
            ot, t = vs[0]
            if any(stesso_ot(e, ot) for e in cand):
                spiega = "stessa specie e allenatore, ID diverso da quello trascritto"
            elif any(stesso_id(e, t) and str(t).strip("0") for e in cand):
                spiega = "stessa specie e ID, allenatore scritto in un'altra lingua o grafia"
            elif any(stesso_ot(e, ot) and stesso_id(e, t) for e in tutti):
                spiega = "stesso allenatore e ID su un'altra specie: evoluzione per scambio o voce sulla forma evoluta"
            elif (x["numero"], str(ot)) in VERIFICATI_A_MANO:
                spiega = VERIFICATI_A_MANO[(x["numero"], str(ot))]
            else:
                spiega = "DA VERIFICARE a mano"
            conto["in HOME con una differenza di trascrizione" if spiega != "DA VERIFICARE a mano" else "da verificare"] += 1
            trascrizione.append((x, spiega))
    return conto, trascrizione, parziali


SIMBOLO_GIOCHI = {
    "nessuno": ["R", "S", "E", "FR", "LG", "CXD", "D", "P", "Pt", "HG", "SS", "B", "W", "B2", "W2"],
    "kalos": ["X", "Y", "OR", "AS"],
    "alola": ["SN", "MN", "US", "UM"],
    "gb": ["RD", "GN", "BU", "YW", "GD", "SI", "C"],
}
SIMBOLO_VOCE = {"nessuno": "specie senza simbolo d'origine", "kalos": "specie con il simbolo di Kalos", "alola": "specie con il simbolo di Alola", "gb": "specie con il simbolo Game Boy"}


def gioco_della_voce(k):
    return {"traccia": k[-1], "evento": k[3] if len(k) > 3 else None, "scambio": k[2] if len(k) > 2 else None}.get(k[0])


def esito_unico(lotto, varianti, obblighi_aperti, cromi_mancano):
    """L'esito unico prima di Bank (ADR-164): somma senza doppioni tutto ciò che deve ancora passare da Bank e risponde
    con una riga sola. La misura per singola cartuccia di `tools/elenco-giro20.py` comprende quelle per famiglia e per
    gioco esatto (ogni voce per famiglia vi compare almeno una volta, sfere, mitici e sfide comprese); i simboli d'origine
    di `confronto-bank-exclusives.json` si tolgono quando una voce per cartuccia della stessa specie viene da un gioco che
    dà quel simbolo. Il conto vale sui file come li ha lasciati l'ultimo `--scrivi`, e su HOME com'è nei giudizi, quindi un
    giro preparato e non ancora fatto conta ancora come mancante. Esce con 0 solo se tutto è a zero."""
    g = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "giro20-elenco.json"), encoding="utf-8"))
    bex = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "confronto-bank-exclusives.json"), encoding="utf-8"))["mancanti"]
    nomi = [re.sub(r"[^a-z0-9]", "", x.lower()) for x in open(os.path.join(RADICE, "_notes", "fonti", "cloni", "pkhex", "PKHeX.Core", "Resources", "text", "other", "en", "text_Species_en.txt"), encoding="utf-8").read().splitlines()]
    # le riserve della sfida «Trade Cranidos and Shieldon!» sono nel giro 20 e restano voci finché la sfida non è fatta nel
    # GTS: non sono esemplari da produrre, e si dicono a parte; così le due voci di Bianco che la libreria ammette solo da
    # una promozione coreana, che aspettano una decisione del proprietario
    sfida = [v for v in g["per_cartuccia"] if v["chiave"][0] == "sfida"]
    coreani = [v for v in g["per_cartuccia"] if v["chiave"][:4] in (["evento", "384", "0", "W"], ["evento", "189", "0", "W"])]
    cart = [v for v in g["per_cartuccia"] if v not in sfida and v not in coreani]
    simboli = 0
    for sim, giochi in SIMBOLO_GIOCHI.items():
        chiave = next(k for k in bex if k.startswith(SIMBOLO_VOCE[sim]))
        coperte = {int(v["chiave"][1]) for v in cart if v["chiave"][0] in ("traccia", "evento", "scambio") and gioco_della_voce(v["chiave"]) in giochi}
        simboli += sum(1 for sp in bex[chiave] if sp in nomi and nomi.index(sp) not in coperte)
    parti = [("per singola cartuccia", len(cart)), ("simboli d'origine", simboli), ("varianti di terza generazione e sfide dell'app", lotto),
             ("varianti d'allenatore delle carte", varianti), ("obblighi delle decisioni fuori dall'elenco unico", obblighi_aperti), ("cromatici che Bank toglie", len(cromi_mancano))]
    totale = sum(n for _, n in parti)
    fuori = "%s%s" % ("; a parte, la sfida di Cranidos e Shieldon da fare nel GTS con le riserve del giro 20 (%d voci)" % len(sfida) if sfida else "",
                      "; a parte, %d voci di Bianco che la libreria ammette solo con un allenatore coreano, da decidere" % len(coreani) if coreani else "")
    if totale == 0:
        print("ESITO: completo. Nessun esemplare deve più passare da Bank%s." % fuori)
        return 0
    print("ESITO: mancano %d esemplari prima di Bank (%s)%s." % (totale, ", ".join("%s %d" % p for p in parti if p[1]), fuori))
    return 1


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--scrivi", action="store_true")
    p.add_argument("--check-obblighi", action="store_true")
    p.add_argument("--esito", action="store_true", help="una riga sola, «completo» o «mancano N», e codice d'uscita 0 solo se completo")
    a = p.parse_args()
    if a.check_obblighi:
        sys.exit(controlla_obblighi())
    if a.scrivi:
        # le misure di ADR-161 si rigenerano qui, così che il verdetto non legga mai un file vecchio
        for s in ("condizionati-in-home.py", "verifica-decompilati.py", "confronta-bank-exclusives.py", "confronta-foglio-greenpangolin.py",
                  "statici-per-gioco.py", "cromatici-da-doni.py", "elenco-giro20.py"):
            rr = subprocess.run([sys.executable, os.path.join(QUI, s), "--scrivi"], capture_output=True, text=True, encoding="utf-8")
            if rr.returncode != 0:
                raise SystemExit("%s --scrivi fallito: %s" % (s, (rr.stdout + rr.stderr)[-600:]))
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    giudizio = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    esemplari = in_home.esemplari_in_home(giudizio)
    copie = [c["copia"] for c in giudizio if c["gruppo"] in in_home.GRUPPI_IN_HOME]
    gruppi = sorted(in_home.GRUPPI_IN_HOME)

    misure = {t: riepilogo(t) for t in ("copertura-lotti.py", "sfide-bank.py", "fiocchi-e-sfere-prima-di-bank.py", "elenco-produzione.py")}
    carte, var3, vcar = misura_libreria(copie)
    stat, conto_stat, residuo_stat = misura_statici(copie, esemplari)
    righe_obblighi = obblighi(esemplari)
    aperti_obblighi = sum(r[2] for r in righe_obblighi) + len(residuo_stat)
    gem = gemelli(carte["voci"], esemplari)
    conto_gem = collections.Counter(s for s, _ in gem)
    conto_s, trascr, parz = serebii(esemplari)
    mancanti3 = [v for v in var3["voci"] if v["esito"] != "gia' in una copia"]
    per_dist = collections.Counter("%s %s" % (v["tipo"], v["distribuzione"]) for v in mancanti3)
    app = json.load(open(SFIDE_APP, encoding="utf-8"))
    ditto = sum(1 for _, x in esemplari if x["numero"] == 132)
    sfere = collections.Counter(x["sfera"] for _, x in esemplari)
    righe_app = []
    for s in app["sfide"]:
        oggi = s["app"] if s["app"] is not None else ditto
        servono = max(0, s["soglia"] - oggi)
        nelle_copie = sfere.get(s["sfera"]) if "sfera" in s else (ditto if s.get("specie") == 132 else None)
        righe_app.append((s, oggi, servono, nelle_copie))
    servono_app = sum(r[2] for r in righe_app)
    prodotti_app = json.load(open(LOTTO_SFIDE, encoding="utf-8"))["prodotti"] if os.path.exists(LOTTO_SFIDE) else None
    # il lotto delle sfide conta solo finché l'app dice che mancano esemplari: dopo il giro 17 sono tutte d'oro
    esemplari_app = (prodotti_app or servono_app) if servono_app else 0
    scambi = json.load(open(SFIDE_SCAMBI, encoding="utf-8")) if os.path.exists(SFIDE_SCAMBI) else None
    cromi, solo3ds, deboli, solo_go = misura_cromatici(esemplari)
    cromi_mancano = [x for x in solo3ds + deboli if not x[1]]

    print("esemplari in HOME dai giudizi: %d in %d gruppi" % (len(esemplari), len(gruppi)))
    for t, r in misure.items():
        print("%s: %s" % (t, " | ".join(r[:3])))
    print("eventi della libreria: %d gruppi, coperti %d, scoperti %d: %s" % (
        carte["eventi"], carte["gruppi_coperti"], carte["gruppi_scoperti"], dict(conto_gem)))
    print("varianti d'allenatore di terza generazione: %d combinazioni, presenti %d, mancanti %d" % (
        var3["combinazioni"], var3["presenti"], len(mancanti3)))
    print("varianti d'allenatore delle carte dalla quarta alla settima generazione: %d su %d carte, presenti %d, mancanti %d" % (
        vcar["varianti"], vcar["carte"], vcar["presenti"], vcar["mancanti"]))
    print("statici, doni e uova (ADR-106, ADR-119): %d gruppi, %d riconosciuti; degli altri %s; residuo %d" % (
        stat["gruppi_coperti"] + stat["gruppi_da_produrre"], stat["gruppi_coperti"], dict(conto_stat), len(residuo_stat)))
    if residuo_stat:
        print("  residuo: %s" % "; ".join(str(x)[:160] for x in residuo_stat))
    for t, esito, aperti in righe_obblighi:
        print("%s: %s%s" % (t, esito, "" if not aperti else " -> APERTI %d" % aperti))
    print("Eventdex di Serebii: %s" % dict(conto_s))
    print("sfide dell'app chiudibili con l'epoca del 3DS: %d esemplari da aggiungere" % servono_app)
    print("cromatici che Bank toglie: solo 3DS %d, mancanti %d; solo GO o scambio di Let's Go %d, mancanti %d: %s" % (
        len(solo3ds), sum(1 for x in solo3ds if not x[1]), len(deboli), sum(1 for x in deboli if not x[1]),
        ", ".join("%s (%s)" % (x[0], CROMATICI_IN_GIRO.get(x[2], "da produrre")) for x in cromi_mancano) or "nessuno"))

    if a.esito:
        # le righe degli obblighi di ADR-161 sono gli ingressi dell'elenco unico di elenco-giro20.py, quindi già nella misura per cartuccia
        sys.exit(esito_unico(len(mancanti3) + esemplari_app, vcar["mancanti"], sum(x[2] for x in righe_obblighi if "ADR-161" not in x[0]) + len(residuo_stat), cromi_mancano))
    if not a.scrivi:
        return
    lotto = len(mancanti3) + esemplari_app
    giro20 = json.load(open(os.path.join(RADICE, "pokedex-home-completo", "data", "giro20-elenco.json"), encoding="utf-8"))
    r = ["# Controllo prima della chiusura di Bank: che cosa è in HOME e che cosa deve ancora passare", "",
         "> Documento generato da `tools/controllo-prima-di-bank.py --scrivi`. Non si modifica a mano: si rigenera dopo ogni giro. Conta i soli esemplari passati a HOME, letti dal giudizio `%s` attraverso `tools/in_home.py`: %d esemplari in %d gruppi (%s). Il totale dell'app, 8557 il 2026-11-26 dopo il giro 17, comprende anche i 34 che erano in HOME prima del giro 1 e quelli arrivati da GO, che i giudizi non leggono, e i 996 vecchi da liberare, che hanno un sostituto identico salvo la data." % (os.path.basename(in_home.GIUDIZIO_CORRENTE), len(esemplari), len(gruppi), ", ".join(gruppi)), "",
         "## Il verdetto", "",
         (("Prima del 2027-02-26 deve passare da Bank un altro giro. Senza doppioni fra le misure, l'elenco unico di `tools/elenco-giro20.py` (`pokedex-home-completo/data/giro20-elenco.json`) conta %d esemplari per famiglia di giochi più %d per versione del gioco, cioè il giro 20 da produrre secondo ADR-163, che ha scelto il gioco esatto; la stessa regola portata alla singola cartuccia (Rubino distinto da Zaffiro, Diamante da Perla) ne chiede %d, che il proprietario ha voluto il 2026-12-09 (ADR-164) insieme ai simboli d'origine e che passano a giri dal giro 22, con il parcheggio nei giochi per Switch (`PARCHEGGIO-SWITCH.md`); le coppie voce-cartuccia per cui la libreria non ha l'incontro in quel gioco sono tolte da `tools/cartucce-senza-incontro.py`. Le misure, ciascuna con i suoi doppioni con le altre, sommano %d esemplari: %d varianti d'allenatore dei doni di terza generazione dei Pokémon Center giapponesi e di New York che ADR-118 vuole tutte, %d varianti d'allenatore delle carte dalla quarta alla settima generazione, %d esemplari che chiudono le sfide dell'app di HOME raggiungibili con i giochi del 3DS e %d voci aperte nella tabella degli obblighi qui sotto (%s)." % (len(giro20["per_famiglia"]), len(giro20["in_piu_per_gioco_esatto"]), len(giro20["per_cartuccia"]), lotto + vcar["mancanti"] + aperti_obblighi, len(mancanti3), vcar["mancanti"], esemplari_app, aperti_obblighi, "; ".join("%s: %d" % (x[0], x[2]) for x in righe_obblighi if x[2]) or "statici, doni e uova"))
          if lotto + vcar["mancanti"] + aperti_obblighi else
          ("Prima del 2027-02-26 deve passare da Bank il %s, con %d cromatici che dopo la chiusura non si potranno più catturare né far nascere in un gioco della serie principale: %s. Tutte le altre misure di questo documento sono complete sugli esemplari in HOME." % (
              " e ".join(sorted({CROMATICI_IN_GIRO.get(x[2], "giro ancora da preparare") for x in cromi_mancano})), len(cromi_mancano), ", ".join(x[0] for x in cromi_mancano)))
          if cromi_mancano else
          "Tutte le misure di questo documento sono complete sugli esemplari in HOME: caselle di specie e forma, sfide di Bank, fiocchi e sfere, voci del foglio «Bank Closing», statici, doni e uova, mosse e abilità, cromatici bloccati, Kyogre di blisy, marchio Game Boy, eventi della libreria contati sia per carta sia per allenatore e ID, varianti di terza generazione, Eventdex di Serebii e sfide della scheda Pokémon dell'app. La tabella «Gli obblighi delle decisioni» dice, per ogni decisione che ha chiesto di produrre qualcosa prima di Bank, quale misura la verifica.") +
         " Restano fuori dalle misure, e sono scritte sotto: le sfide della scheda «Trades» dell'app, che dal 2026-12-02 si chiudono tutte nel GTS dando una metà e ricevendo l'altra, anche con metà ricevute da altri giocatori (ADR-158), e non chiedono lotti; la ridatazione dei 1964 esemplari di terza e quarta generazione già in HOME con la data del 2026 (ADR-128), che il proprietario ha rimandato il 2026-11-26 alla fine, se avanza tempo (ADR-143), il 2026-12-01 ha lasciato fuori dal giro 19 dubitando di arrivare in tempo (ADR-156), e che dopo la chiusura non si potrà più fare. Una misura vede soltanto ciò per cui è scritta: il 2026-11-25 le varianti di terza generazione erano sfuggite a ogni misura che contava per carta, e il 2026-11-26 si è aggiunta quella per allenatore e ID delle generazioni successive.", "",
         "## Le misure complete", "",
         "| Misura | Esito | Strumento |", "|---|---|---|"]
    for t, righe in misure.items():
        r.append("| %s | %s | `tools/%s` |" % ({"copertura-lotti.py": "Caselle di specie e forma fino alla settima generazione",
                                                 "sfide-bank.py": "Sfide di HOME che dipendono da Bank",
                                                 "fiocchi-e-sfere-prima-di-bank.py": "Sfere e fiocchi che si perdono con Bank",
                                                 # dal 2026-11-26: le voci degli assi del foglio «Bank Closing all possible things checklist» (ADR-108-111)
                                                 "elenco-produzione.py": "Voci del foglio comunitario «Bank Closing» per origine, scambi, sesso e forma, livelli minimi, stelle"}[t],
                                                "; ".join(x.strip() for x in righe[:1 if t == "elenco-produzione.py" else 3]).replace("|", "/") +
                                                ("; delle 4 voci rimaste, il Mew in Cura Ball non esiste: il foglio lo segna come abbinamento estetico fra sfera e Pokémon, e il generatore non trova nessun incontro di Mew in Cura Ball in nessun gioco fino alla settima generazione (ADR-116); Electivire al livello 15 e Magmortar al 14 vengono dall'Electabuzz e dal Magmar selvatici di HeartGold e SoulSilver a quei livelli, sono prodotti conformi in `lotto-livelli-minimi-hgss` ed entrano nel giro 18 (ADR-147, che corregge ADR-116); la voce dell'anziano di Batikopoli in X e Y chiede un Pokémon riavuto con l'affetto al massimo, e il formato di HOME nella libreria non ha il campo dell'affetto, quindi in HOME non resta niente che la distingua (ADR-147); le 50 mosse sono quelle che sul 3DS non si imparano e vanno alla fase Switch (`ELENCO-PRODUZIONE.md`)" if t == "elenco-produzione.py" else ""), t))
    r.append("| Eventi che la libreria PKHeX conosce fino alla settima generazione | %d gruppi, %d riconosciuti negli esemplari in HOME; dei %d scoperti, %d sono in HOME sotto una carta gemella con dati identici, %d sono doni dell'epoca Game Boy, %d prodotti e non in HOME, %d mai prodotti | `pkhex-produci-elenco --carte` |" % (
        len(set(v["gruppo"] for v in carte["voci"])) + carte["gruppi_coperti"], carte["gruppi_coperti"], carte["gruppi_scoperti"],
        conto_gem["in HOME sotto una carta gemella"], conto_gem["epoca Game Boy"], conto_gem["prodotto, non in HOME"], conto_gem["mai prodotto"]))
    r.append("| Varianti d'allenatore e ID delle carte dalla quarta alla settima generazione (ADR-045, ADR-118) | %d varianti su %d carte, %d con più varianti: presenti %d, mancanti %d | `pkhex-produci-elenco --varianti-carte` |" % (
        vcar["varianti"], vcar["carte"], vcar["carte_con_piu_varianti"], vcar["presenti"], vcar["mancanti"]))
    r.append("| Statici, doni e uova fino alla settima generazione (ADR-106, ADR-119) | %d gruppi: %d riconosciuti dalla libreria negli esemplari in HOME, %d in HOME sotto un incontro gemello (stessa specie, gioco e livello), %d doni dell'epoca Game Boy, %d esclusi (%s), residuo %d | `pkhex-produci-elenco --statici` |" % (
        stat["gruppi_coperti"] + stat["gruppi_da_produrre"], stat["gruppi_coperti"], conto_stat["in HOME sotto un incontro gemello"],
        conto_stat["non producibili (epoca Game Boy)"], conto_stat["esclusi"], STATICI_ESCLUSI, len(residuo_stat)))
    for t, esito, aperti in righe_obblighi:
        r.append("| %s | %s%s | questo strumento, sul giudizio |" % (t, esito, "" if not aperti else "; APERTI %d" % aperti))
    r.append("| Eventi dell'Eventdex di Serebii dell'epoca di Bank | %s | questo strumento |" % "; ".join("%s %d" % (k, n) for k, n in conto_s.most_common()))
    c = cromi["conteggi"]
    r.append("| Cromatici che si perdono con Bank, su %d specie e forme che HOME deposita (dal 2026-12-01) | %d si avranno cromatici anche dopo la chiusura da un incontro su Switch o da GO; %d non hanno nessuna via cromatica, perché bloccati o solo da eventi chiusi, che la riga degli eventi della libreria copre; %d si hanno cromatici solo dai giochi del 3DS, in HOME %d; %d dopo la chiusura restano cromatici solo dallo scambio di Let's Go o da GO, cioè mai catturati né nati da un uovo in un gioco della serie principale, in HOME %d; %d (%s) vengono solo da GO e non sono mai passati dal 3DS | `pkhex-cromatici-solo-3ds`, contato qui sugli esemplari in HOME |" % (
        c["universo"], c["ottenibili_dopo_bank"], c["senza_via_cromatico"], len(solo3ds), sum(1 for x in solo3ds if x[1]),
        len(deboli), sum(1 for x in deboli if x[1]), len(solo_go), ", ".join(x[0] for x in solo_go)))
    r += ["", "I doni dell'epoca Game Boy non passano da Bank per costruzione: esistono solo su cartuccia e il Trasportatore non li riceve, e vanno sulle cartucce dopo la sostituzione della pila (ADR-117).", ""]
    resto = [(s, v) for s, v in gem if s in ("prodotto, non in HOME", "mai prodotto")]
    if resto:
        r += ["Gruppi della libreria prodotti e non in HOME, o mai prodotti:", ""]
        r += ["- %s: %s." % (v["descrizione"], s) for s, v in resto]
        r += ["", "Lo Skitty dell'uovo del PokéPark (allenatore ポケパーク, ID 50318, con Rollout) è in HOME, HOME1 box 6 posto 10, dal lotto degli eventi di terza generazione: la libreria lo attribuisce a una voce gemella della stessa tabella, quindi la sua voce risulta scoperta ma l'esemplare c'è.", ""]
    r += ["## Le varianti d'allenatore di terza generazione, da produrre", "",
          "La libreria conosce %d doni dei Pokémon Center giapponesi («Gotta Catch 'Em All», 2005-2006) e del Pokémon Center di New York (2003-2005), con %d combinazioni di dono e nome d'allenatore valido: in Giappone il nome è la città del negozio (Sapporo esclusa dalla sesta distribuzione), a New York la macchina, PCNYb, PCNYc o PCNYd secondo la settimana (`Distribution3JPN.cs`, `Distribution3NY.cs`; PCNYa non è mai esistito). Le copie ne avevano %d, perché la libreria genera questi doni con un nome solo. ADR-118 vuole tutte le varianti che differiscono per allenatore: ne mancano %d, elencate una per riga in `_notes/lavoro/controllo-prima-di-bank/varianti-gen3.json`." % (var3["doni"], var3["combinazioni"], var3["presenti"], len(mancanti3)), "",
          "| Distribuzione | Varianti mancanti |", "|---|---|"]
    r += ["| %s | %d |" % (k, n) for k, n in sorted(per_dist.items())]
    r += ["", "## Le sfide dell'app di HOME che si chiudono con i giochi del 3DS", "",
          "I contatori dell'app coincidono con gli esemplari delle copie in HOME nella stessa sfera: l'app conta anche i Pokémon arrivati da Bank, un deposito per esemplare. Le sfide sotto si chiudono quindi con esemplari prodotti nei giochi dalla quarta alla settima generazione e portati con il giro 17. Fonte dei contatori: le schermate del proprietario del 2026-11-25; soglie da Bulbapedia, «Challenge (HOME)».", "",
          "| Sfida | Nell'app | Nelle copie in HOME | Soglia d'oro | Da aggiungere |", "|---|---|---|---|---|"]
    for s, oggi, servono, nc in righe_app:
        r.append("| %s | %d%s | %s | %d | %d |" % (s["sfida"], oggi, " (stima dalla barra)" if s.get("stima") else "", "" if nc is None else nc, s["soglia"], servono))
    r += ["", "Totale delle mancanze: %d. Un esemplare conta per tutte le sfide che soddisfa, quindi `tools/pkhex-sfide-app` mette i Ditto e gli esemplari con le condizioni al massimo dentro le sfere che hanno ancora un bisogno, e dà a dieci esemplari tutte e cinque le condizioni e la lucentezza a 255, che chiudono insieme le sei sfide di gara. La lucentezza si accumula soltanto con i Pokémelle di terza generazione e i Poffin di quarta (`ContestStatInfo.GetContestStatRestriction` della libreria), quindi quei dieci sono catture di Smeraldo; la sfida della lucentezza è aperta per il proprietario (2026-11-26) e il contatore, non fotografato, si prende a zero.%s" % (servono_app, "" if prodotti_app is None else " Il lotto prodotto ne contiene %d." % prodotti_app), "",
          "Si chiudono solo su Switch, e restano alla fase Switch: " + "; ".join(app["solo_switch"]) + ".", "",
          "## Eventi di Serebii con una differenza di trascrizione", "",
          "Il confronto per specie, allenatore e ID manca %d eventi; la sonda li ritrova tutti in HOME con una differenza nella trascrizione di Serebii, salvo quelli segnati da verificare." % len(trascr), "",
          "| Specie | Evento | Allenatore e ID di Serebii | Esito |", "|---|---|---|---|"]
    for x, spiega in trascr:
        r.append("| %s %s | %s | %s %s | %s |" % (x["numero"], x["specie"], x["evento"].replace("|", "/"), x["ot"], x["id"], spiega))
    r += ["", "## Eventi di Serebii con più nomi d'allenatore", "",
          "%d eventi hanno in HOME solo una parte dei nomi che Serebii elenca. Per la terza generazione le varianti vere sono quelle della libreria, contate sopra: Serebii elenca anche PCNYa, che non è mai esistito, e Sapporo nella sesta distribuzione. Per le generazioni successive la misura per allenatore e ID delle carte della libreria, qui sopra, dice se manca una variante vera; i nomi che seguono non sono carte della libreria, ma grafie di Serebii di carte che in HOME ci sono (per esempio «ふめやすみ» per la carta «ふゆやすみ» 12270, «ETE2012» per «ÉTÉ2012», «Sunset» e «Moonset» per «Eclipse» 100419). Fino al 2026-11-26 questa frase diceva che ADR-045 conta un nome tradotto come un allenatore solo: era sbagliata, perché ADR-118 vuole tutte le varianti che differiscono per allenatore o per ID." % len(parz), ""]
    altri = [(x, m) for x, m in parz if "Gotta Catch" not in x["evento"] and "Pkmn Centre NY" not in x["evento"]]
    r += ["- %s %s, %s: mancano %s." % (x["numero"], x["specie"], x["evento"], ", ".join("%s %s" % v for v in m)) for x, m in altri]
    r += ["", "## Gli obblighi delle decisioni, e la misura che li verifica", "",
          "Ogni decisione che ha chiesto di produrre qualcosa prima di Bank, e dove si misura. Ricognizione del 2026-11-26 sulle decisioni da ADR-106 ad ADR-145 (ADR-146), estesa il 2026-12-02 alle decisioni da ADR-001 ad ADR-105 (ADR-159), dopo che gli incontri condizionati di ADR-050 erano rimasti fuori da ogni misura.", "",
          "| Decisione | Che cosa chiede | Misura |", "|---|---|---|"]
    r += ["| %s | %s | %s |" % t for t in OBBLIGHI]
    if scambi:
        r += ["", "## Le sfide degli scambi dell'app, da misurare", "",
              scambi["nota"], "",
              "| Sfida | Soglie | Stato il %s |" % scambi["data"], "|---|---|---|"]
        r += ["| %s | %s | %s |" % (c["sfida"], "/".join(str(x) for x in c["soglie"]) if c["soglie"] else "una volta", c["stato"]) for c in scambi["contatori"]]
        r += ["", "Coppie con entrambe le metà nei giochi del 3DS (%d): %s." % (len(scambi["coppie_entrambe_3ds"]), "; ".join(scambi["coppie_entrambe_3ds"])),
              "", "Coppie con una sola metà nei giochi del 3DS (%d), l'altra su Switch: %s." % (len(scambi["coppie_una_meta_3ds"]), "; ".join("%s (con %s)" % (c["3ds"], c["switch"]) for c in scambi["coppie_una_meta_3ds"])),
              "", "Coppie della sola Switch (%d): %s." % (len(scambi["coppie_solo_switch"]), "; ".join(scambi["coppie_solo_switch"]))]
    if os.path.exists(ESTERNO):
        est = json.load(open(ESTERNO, encoding="utf-8"))
        conto_e = collections.Counter(v["esito"] for v in est["voci"])
        lette = sum(1 for f in est["fonti"] if f.get("letta"))
        r += ["", "## Le liste della comunità, voce per voce", "",
              "Controllo finale del %s, chiesto dal proprietario prima del giro 19 perché a ogni giro emergeva qualcosa di nuovo. Un agente ha cercato sul web ogni lista, guida, video e discussione su ciò che si perde con la chiusura di Bank: %d fonti trovate, %d lette, %d non leggibili (blocchi anti-bot, video senza sottotitoli) e dichiarate tali in `pokedex-home-completo/data/controllo-finale-esterno.json`, dove sta l'esito di ogni voce con il suo motivo. Le %d voci estratte sono confrontate con le misure di questo documento e con riscontri diretti sugli esemplari in HOME: %s." % (
                  est["letto_il"], len(est["fonti"]), lette, len(est["fonti"]) - lette, len(est["voci"]), "; ".join("%s %d" % (k, n) for k, n in conto_e.most_common())), ""]
        for esito in ("da decidere dal proprietario", "smentita dalla libreria", "fuori dagli assi adottati", "non dipende da Bank"):
            voci = [v for v in est["voci"] if v["esito"] == esito]
            if voci:
                motivi = []
                for v in voci:
                    if v["motivo"] not in motivi:
                        motivi.append(v["motivo"])
                r.append("- %s (%d): %s." % (esito[0].upper() + esito[1:], len(voci), " ".join(m[0].upper() + m[1:] + ("" if m.endswith(".") else ".") for m in motivi).rstrip(".")))
    r += ["", "## I cromatici che si perdono con Bank", "",
          "La misura nasce il 2026-11-30, quando il video di Methodical «These Shinies are About to Become Impossible» ha nominato il Rattata di Alola cromatico e il proprietario ha fatto notare che i cromatici erano stati coperti solo dove una fonte ne nominava uno (L-018). `tools/pkhex-cromatici-solo-3ds` chiede alla libreria PKHeX, per ogni specie e forma, se dopo la chiusura resta un incontro non bloccato che dia un cromatico legale su Switch o in GO. Per Deoxys e Silvally la forma si cambia in gioco anche su Switch, quindi conta un cromatico di qualunque forma. La regola dell'universo: %s." % cromi["regola_universo"], "",
          "| Specie e forma | Perché si perde | Cromatici in HOME |", "|---|---|---|"]
    r += ["| %s | solo dai giochi del 3DS | %d |" % (n, k) for n, k, _ in solo3ds]
    r += ["| %s | dopo la chiusura solo dallo scambio di Let's Go o da GO, mai catturati né nati da un uovo in un gioco della serie principale | %s |" % (n, k if k else "0, " + CROMATICI_IN_GIRO.get(chiave, "da produrre")) for n, k, chiave in deboli]
    r += ["", "## Che cosa resta fuori da Bank, per scelta o perché non esiste fino al 3DS", "",
          "Gli eventi di Scarlatto e Violetto, che il proprietario non ha, si recuperano scambiando con la comunità dopo la chiusura di Bank, a cominciare dal Dragapult con il marchio dell'Imbattibile; le sfide della sola Switch qui sopra; le forme e i fiocchi che si prendono solo giocando su Switch (`COPERTURA-LOTTI.md`, `FIOCCHI-PRIMA-DI-BANK.md`). La loro sorte è in `pending.md`, nelle voci da ricordare sempre.", ""]
    with open(USCITA, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(r) + "\n")
    print("scritto", USCITA)


if __name__ == "__main__":
    main()
