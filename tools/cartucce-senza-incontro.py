"""Le coppie voce-cartuccia per cui la libreria del verificatore non ha nessun incontro: pedigree che non esistono.

Perché esiste. La misura per singola cartuccia (ADR-163, ADR-164) nasce dal campo `cartucce_mancanti` delle misure
d'origine, che dividono una famiglia di giochi in tutte le sue cartucce. Per un incontro esclusivo di una versione la
divisione inventa un pedigree: Kyogre di HeartGold e SoulSilver si prende solo in HeartGold (tabella della libreria
`Encounters4HGSS.cs`), il Jirachi di Wishmaker si riceveva solo in Rubino e Zaffiro, uno scambio o un premio del Casinò
di Rosso Fuoco può esistere solo in Verde Foglia. Il 2026-12-09 la produzione dei 2523 esemplari di ADR-164 ne ha
trovati 90, 88 dal foglio di greenpangolin17 e 2 dalle decompilazioni: il proprietario li ha letti come lotti mancanti,
ed erano invece voci impossibili.

Che cosa fa. Rilegge il rapporto di `tools/pkhex-produci-elenco` e le richieste da cui è nato, e scrive le voci per
cartuccia il cui motivo è «nessun incontro della libreria nei giochi ammessi»: con la richiesta ristretta al solo gioco
della cartuccia, è la libreria a dire che quell'incontro in quel gioco non c'è. `tools/elenco-giro20.py` le toglie dalla
misura per cartuccia e le conta a parte. Senza --verifiche i rifiuti per altri motivi non entrano: possono essere difetti o
rifiuti casuali, e restano nella misura.

Seconda classe, aggiunta la sera stessa. Con --verifiche CARTELLA lo strumento legge anche i rapporti di più corse
ripetute sulle voci rifiutate per altri motivi (`rapporto-*.json`, la libreria estrae i numeri a caso): una voce rifiutata
in tutte perché la libreria riconosce l'esemplare come un altro incontro è indistinguibile da quell'incontro nei dati,
come un Vaporeon dei Boschi Nascosti di Bianco 2 da un Eevee della stessa grotta fatto evolvere, o lo Skitty dello sciame
di Smeraldo dal dono del PokéPark una volta in HOME. Sono della classe dei non rappresentabili in HOME e si tolgono anche
loro, con la ragione scritta. Una voce riuscita anche una volta sola resta.

Terza classe, della notte del 2026-12-09: le voci il cui gioco la libreria riscrive con quello di un'altra voce (funzione
`indistinguibile`), trovate dalla simulazione di HOME dopo il giro 24.

Uso:  python tools/cartucce-senza-incontro.py RICHIESTE.json RAPPORTO.json [--verifiche CARTELLA] [--altre-richieste FILE ...]
"""
import glob
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "cartucce-senza-incontro.json")
MOTIVO = "nessun incontro della libreria nei giochi ammessi"


def indistinguibile(voce, chiave):
    """Terza classe, del 2026-12-09 notte: voci che la libreria, portando l'esemplare in settima generazione, scrive con
    il gioco di un'altra voce, quindi in HOME non si distinguono. Il Blu non giapponese diventa Rosso nel Pokétrasferitore
    (`PK1.ConvertToPK7`: «version == BU && !Japanese → RD»); il Celebi di AGETO e il Pikachu di コロシアム del disco bonus
    giapponese di Colosseum portano sempre Rubino (`EncounterGift3Colo.IsJapaneseBonusDisk`, che rifiuta un altro gioco)."""
    gioco = chiave[3] if chiave[0] == "evento" and len(chiave) > 3 else chiave[2] if chiave[0] == "scambio" else chiave[-1]
    if gioco == "BU" and "(Jp)" not in voce and "トレーナ" not in voce:
        return "Blu non giapponese: Poké Transporter lo scrive come Rosso"
    if ("アゲト" in voce or "コロシアム" in voce) and gioco != "R":
        return "disco bonus giapponese di Colosseum: sempre Rubino"
    # righe del foglio di greenpangolin17 scritte per la coppia di giochi ma esclusive di una versione nella libreria
    # (`Encounters5BW.cs` righe 89-96, `Encounters5B2W2.cs` righe 75, 84, 120-121): la voce per l'altra cartuccia non esiste
    for nome, g in (("Petilil, W2 (In-game trade", "W2"), ("Cottonee, B2 (In-game trade", "B2"), ("Shiny Dratini, B2", "B2"),
                    ("Shiny Gible, W2", "W2"), ("Blue-Striped Basculin, B (", "B"), ("Red-Striped Basculin, W (", "W"),
                    ("Petilil, W (In-game trade", "W"), ("Cottonee, B (In-game trade", "B")):
        if voce.startswith(nome) and gioco == g:
            return "esclusiva dell'altra versione nella libreria"
    return None


def main():
    arg = sys.argv[1:]
    verifiche = None
    if "--verifiche" in arg:
        i = arg.index("--verifiche")
        verifiche = arg[i + 1]
        arg = arg[:i] + arg[i + 2:]
    altre = []
    while "--altre-richieste" in arg:
        i = arg.index("--altre-richieste")
        altre.append(arg[i + 1])
        arg = arg[:i] + arg[i + 2:]
    if len(arg) != 2:
        sys.exit(__doc__)
    sys.argv = [sys.argv[0]] + arg
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    richieste = json.load(open(sys.argv[1], encoding="utf-8"))["esemplari"]
    esiti = json.load(open(sys.argv[2], encoding="utf-8"))["esiti"]
    if len(richieste) != len(esiti):
        sys.exit("richieste %d ed esiti %d non si corrispondono" % (len(richieste), len(esiti)))
    voci = []
    for q, e in zip(richieste, esiti):
        if e["voci"] != q["voci"]:
            sys.exit("ordine diverso fra richieste ed esiti alla voce %r" % q["voci"])
        if q["categoria"] == "cartuccia" and e["esito"] != "conforme" and MOTIVO in (e.get("motivo") or ""):
            voci.append({"chiave": q["chiave"], "voce": q["voci"][0], "giochi": q["giochi"], "classe": "senza incontro nella cartuccia"})
    for f in altre:  # richieste nate dopo, come quelle di tools/giri-adr164-residui.py: contano per la terza classe
        richieste = richieste + json.load(open(f, encoding="utf-8"))["esemplari"]
    for q in richieste:
        perche = q["categoria"] == "cartuccia" and indistinguibile(q["voci"][0], q["chiave"])
        if perche:
            voci.append({"chiave": q["chiave"], "voce": q["voci"][0], "giochi": q["giochi"], "classe": "esclusiva dell'altra versione" if perche.startswith("esclusiva") else "gioco scritto come un altro", "motivo": perche})
    if verifiche:
        corse = {}
        for f in sorted(glob.glob(os.path.join(verifiche, "rapporto-*.json"))):
            for e in json.load(open(f, encoding="utf-8"))["esiti"]:
                corse.setdefault(e["voci"][0], []).append(e)
        per_voce = {q["voci"][0]: q for q in richieste}
        for v, es in sorted(corse.items()):
            q = per_voce[v]
            if q["categoria"] == "cartuccia" and all(e["esito"] != "conforme" and "riconosce come" in (e.get("motivo") or "") for e in es):
                voci.append({"chiave": q["chiave"], "voce": v, "giochi": q["giochi"], "classe": "indistinguibile da un altro incontro",
                             "motivo": es[-1]["motivo"], "corse": len(es)})
        print("corse di verifica lette: %d voci" % len(corse))
    unici = {}
    for v in voci:  # una voce chiesta due volte (richieste e residui) si conta una volta
        unici.setdefault((tuple(v["chiave"]), v["voce"]), v)
    voci = list(unici.values())
    voci.sort(key=lambda v: v["chiave"])
    json.dump({"nota": "Generato da tools/cartucce-senza-incontro.py: coppie voce-cartuccia senza nessun incontro della libreria in quel gioco, o indistinguibili da un altro incontro in tutte le corse di verifica, tolte dalla misura per cartuccia (2026-12-09).",
               "voci": voci}, open(USCITA, "w", encoding="utf-8", newline="\n"), ensure_ascii=False, indent=1)
    print("voci tolte dalla misura per cartuccia: %d (%s); scritto %s" % (len(voci), ", ".join("%s %d" % (c, sum(1 for v in voci if v["classe"] == c)) for c in sorted({v["classe"] for v in voci})), os.path.relpath(USCITA, RADICE)))


if __name__ == "__main__":
    main()
