"""La lingua delle carte evento dalla quarta alla settima generazione, contro le lingue degli esemplari in HOME (voce 7b delle pendenze).

Perché esiste. L'audit del perimetro del 2026-12-07 ha trovato che la misura delle varianti d'allenatore delle carte
(`pkhex-produci-elenco --varianti-carte`) fonde le carte che differiscono solo per il titolo, cioè per la lingua in cui la
carta fu distribuita, e che i loro esemplari in HOME sono quasi tutti in italiano: un Serperior con allenatore «Geschenk» in
italiano è conforme per la libreria, ma nessun giocatore lo ricevette così. Per la terza generazione il proprietario ha
deciso «tutte le lingue»; per la quarta-settima la decisione è aperta, e questo strumento le dà i numeri esatti.

Che cosa misura. Per ogni variante (generazione, carta, specie, forma, allenatore, ID) legge dal rapporto di
`--varianti-carte` i titoli delle carte con la lingua che dichiarano, e le lingue degli esemplari in HOME. La libreria dichiara
la lingua di poche carte (0, cioè «quella del gioco che la riceve», per 2092 su 2135): per le altre la lingua si deduce dal
titolo, dalla scrittura (kana, hangul, ideogrammi) e da parole tipiche delle cinque lingue latine. Un titolo che non si
decide resta «indeciso» e si conta a parte, non si indovina. Una lingua della carta manca se nessun esemplare della variante
in HOME ha quella lingua; il cinese conta presente con l'una o l'altra scrittura.

Uso:  python tools/lingue-carte.py            scrive pokedex-home-completo/LINGUE-CARTE.md e data/lingue-carte.json
      python tools/lingue-carte.py --check    esce con 1 se i due file non sono allineati al rapporto
      python tools/lingue-carte.py --autotest prova la deduzione della lingua su titoli noti
Il rapporto lo scrive `python tools/controllo-prima-di-bank.py --scrivi` in _notes/lavoro/controllo-prima-di-bank/.
"""
import json
import os
import re
import sys

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAPPORTO = os.path.join(RADICE, "_notes", "lavoro", "controllo-prima-di-bank", "varianti-carte.json")
USCITA_MD = os.path.join(RADICE, "pokedex-home-completo", "LINGUE-CARTE.md")
USCITA_JSON = os.path.join(RADICE, "pokedex-home-completo", "data", "lingue-carte.json")

# LanguageID della libreria
NOMI = {1: "giapponese", 2: "inglese", 3: "francese", 4: "italiano", 5: "tedesco", 7: "spagnolo", 8: "coreano", 9: "cinese", 10: "cinese"}
CODICE = {"giapponese": 1, "inglese": 2, "francese": 3, "italiano": 4, "tedesco": 5, "spagnolo": 7, "coreano": 8, "cinese": 9}

PAROLE = {
    "francese": "chromatique wouah spécial rusé fait sa loi motif casquette fantaisie étincelant étincelle électrique agile apparaît honorable dresseur aux couleurs bonne joyeux fête le la les du des une est arrivé arrive cadeau mystère surprise waouh doré pour avec voici de ton ascension votre spécial événement foudroyant enflammé distribution horreur voilà classique exclusif flamboyant pouvoirs sont mes tels ascendant explosif terre ardente",
    "tedesco": "wirft seinen schatten glänzt im kampf taucht auf schlägt wellen schillerndes blitzt erscheint geschätzter lieber frohe viel glück der die das ein eine einen von ist und hier kommt toll goldenes geschenk geheimgeschehen mit dein für zum zur aufstieg spezial bringt aufwind heiß heißer kappe ashs strahlendes",
    "italiano": "cromatico cromatica paura sfreccia rapido leggiadro lotte incandescenti elettrizzanti oltre ogni confine fantastico appare inarrestabile ardente sommerge nemici misterioso gentile allenatore colori buon buone felice il lo gli di del della dello una è arrivato arrivata dono segreto sorpresa ecco con per tuo ascesa di speciale rovente elettrizzante evento vero talento temibile sorprendente ricchissimo baruffa festiva classico sfavillante fuori comune regalo",
    "spagnolo": "variocolor brillante llega aparece combates estimado entrenador color feliz el los las del una es ha llegado misterioso sorpresa aquí con para tu desafío llamativo electrizante muy especial evento ¡ ¿ gorra radiante",
    "inglese": "timely swift striking storming sizzling shocking shadowy searing scorching mammoth original cap trusted trainer meet battle present mysterious powerful colored dear happy celebrate get the is here has arrived gift event wow shiny of your for with special a an mythical pokémon's distribution fiery dynamic diving deluging celestial brilliant world champions can be any size",
}
LISTE = {l: set(p.split()) for l, p in PAROLE.items()}

# I nomi delle specie nelle cinque lingue latine, dalle tabelle di testo della libreria: un nome che esiste in una lingua sola
# (Dracaufeu, Glurak, Majaspic) decide il titolo. Italiano e inglese hanno quasi sempre lo stesso nome e non decidono.
TESTI_SPECIE = os.path.join(RADICE, "_notes", "fonti", "cloni", "pkhex", "PKHeX.Core", "Resources", "text", "other")
SIGLE = {"francese": "fr", "tedesco": "de", "spagnolo": "es", "inglese": "en", "italiano": "it"}


def _nomi_unici():
    if not os.path.isdir(TESTI_SPECIE):
        raise SystemExit("manca il clone della libreria in %s: serve per i nomi delle specie" % TESTI_SPECIE)
    dove = {}
    for l, sg in SIGLE.items():
        for n in open(os.path.join(TESTI_SPECIE, sg, "text_Species_%s.txt" % sg), encoding="utf-8").read().splitlines():
            n = n.strip().lower()
            if len(n) > 3:
                dove.setdefault(n, set()).add(l)
    return {n: next(iter(ls)) for n, ls in dove.items() if len(ls) == 1}


NOMI_UNICI = None


def lingua_titolo(t):
    """La lingua di un titolo di carta, o None se non si decide."""
    if re.search(r"[぀-ヿ]", t):
        return "giapponese"
    if re.search(r"[가-힯]", t):
        return "coreano"
    if re.search(r"[一-鿿]", t):
        return "cinese"
    s = t.lower()
    if "¡" in s or "¿" in s:
        return "spagnolo"
    global NOMI_UNICI
    if NOMI_UNICI is None:
        NOMI_UNICI = _nomi_unici()
    s = s.replace("’", "'")
    parole = re.findall(r"[a-zàâäçéèêëîïôöùûüßñíóú]+", s)
    punti = {}
    for l, lista in LISTE.items():
        punti[l] = sum(1 for p in parole if p in lista) + 3 * sum(1 for p in parole if NOMI_UNICI.get(p) == l)
    if "'s " in s or s.endswith("'s") or s.startswith("it's "):
        punti["inglese"] += 2
    migliore = max(punti.values())
    if migliore == 0:
        return None
    vincitori = [l for l, v in punti.items() if v == migliore]
    return vincitori[0] if len(vincitori) == 1 else None


def misura():
    d = json.load(open(RAPPORTO, encoding="utf-8"))
    if not d["voci"] or "carte_lingua" not in d["voci"][0]:
        raise SystemExit("il rapporto non ha le lingue: rifare la build di pkhex-produci-elenco e rilanciare controllo-prima-di-bank.py --scrivi")
    righe, indecisi = [], []
    for v in d["voci"]:
        home = {9 if x == 10 else x for x in v["lingue_in_home"]}
        lingue = {}
        for c in v["carte_lingua"]:
            l = NOMI.get(c["lingua"]) if c["lingua"] else lingua_titolo(c["titolo"])
            if l is None:
                indecisi.append({"variante": v["variante"], "specie": v["specie"], "titolo": c["titolo"]})
                continue
            lingue.setdefault(l, c["titolo"])
        mancanti = sorted(l for l in lingue if CODICE[l] not in home)
        righe.append({"variante": v["variante"], "generazione": v["generazione"], "carta": v["carta"], "specie": v["specie"],
                      "allenatore": v["allenatore"], "id": v["id"], "lingue_carta": sorted(lingue),
                      "lingue_in_home": sorted(NOMI[x] for x in home if x in NOMI), "mancanti": mancanti,
                      "titoli_mancanti": [lingue[l] for l in mancanti]})
    return righe, indecisi


def documento(righe, indecisi):
    con = [r for r in righe if r["mancanti"]]
    n_mancanti = sum(len(r["mancanti"]) for r in con)
    per_lingua = {}
    for r in con:
        for l in r["mancanti"]:
            per_lingua[l] = per_lingua.get(l, 0) + 1
    per_gen = {}
    for r in con:
        per_gen[r["generazione"]] = per_gen.get(r["generazione"], 0) + len(r["mancanti"])
    t = ["# La lingua delle carte evento dalla quarta alla settima generazione", "",
         "> Documento generato da `tools/lingue-carte.py` dal rapporto di `pkhex-produci-elenco --varianti-carte` sugli esemplari in HOME. Non si modifica a mano.", "",
         "Ogni variante d'allenatore di una carta (generazione, carta, specie, forma, allenatore, ID) fu distribuita in una o più lingue, che la libreria dichiara di rado e che qui si deducono dal titolo della carta. Una lingua manca quando nessun esemplare di quella variante in HOME ha quella lingua. Serve alla decisione 7b delle pendenze: se il proprietario vuole la lingua della carta anche dalla quarta alla settima generazione, come per la terza, gli esemplari da produrre sono quelli contati qui, uno per riga mancante.", "",
         "Che cosa la misura non dice. Non misura la conformità: la libreria accetta l'esemplare di una carta giapponese o tedesca anche in italiano, perché i giochi del 3DS lasciano scegliere la lingua e la carta, salvo poche, non ne dichiara una; un esemplare italiano di una carta tedesca è quindi conforme, ma non è come lo ricevettero quasi tutti i giocatori. La lingua del titolo è dedotta dalla scrittura, da parole tipiche e dai nomi delle specie che esistono in una lingua sola, e i titoli che non si decidono restano fuori dal conto. Ogni esemplare in più occupa un posto di HOME: il conto va confrontato con i posti liberi dopo il giro 20 prima di decidere.", "",
         "Varianti misurate: %d. Con almeno una lingua mancante: %d, per %d esemplari. Titoli di cui non si decide la lingua: %d, elencati in fondo e non contati." % (len(righe), len(con), n_mancanti, len(indecisi)), "",
         "Per lingua mancante: " + "; ".join("%s %d" % (l, n) for l, n in sorted(per_lingua.items(), key=lambda x: -x[1])) + ".", "",
         "Per generazione: " + "; ".join("quarta %d" % per_gen.get(4, 0) if g == 4 else "%s %d" % ({5: "quinta", 6: "sesta", 7: "settima"}[g], per_gen.get(g, 0)) for g in (4, 5, 6, 7)) + ".", "",
         "| Gen. | Carta | Specie | Allenatore | ID | Lingue della carta | In HOME | Mancano |", "|---|---|---|---|---|---|---|---|"]
    for r in con:
        t.append("| %d | %d | %s | %s | %s | %s | %s | %s |" % (r["generazione"], r["carta"], r["specie"], r["allenatore"].replace("|", "/"), r["id"],
                                                         ", ".join(r["lingue_carta"]), ", ".join(r["lingue_in_home"]) or "nessuna", ", ".join(r["mancanti"])))
    if indecisi:
        t += ["", "## Titoli di cui non si decide la lingua", "", "| Specie | Titolo |", "|---|---|"]
        t += ["| %s | %s |" % (x["specie"], x["titolo"].replace("|", "/")) for x in indecisi]
    return "\n".join(t) + "\n"


def autotest():
    casi = {"Das virtuose Victini!": "tedesco", "Victini le virtuose!": "francese", "Un Victini di vero talento!": "italiano",
            "¡Un Victini muy virtuoso!": "spagnolo", "Virtuoso Victini!": None, "ビクティニ プレゼント": "giapponese",
            "비크티니 선물": "coreano", "特别版 小智版甲贺忍蛙": "cinese", "REGIGIGAS is here!": "inglese",
            "Hier kommt REGIGIGAS!": "tedesco", "L'ascesa di Darkrai": "italiano", "L'ascension de Darkrai": "francese",
            "El desafío de Darkrai": "spagnolo", "Wow! Shiny MILOTIC!": "inglese"}
    errori = [(t, a, lingua_titolo(t)) for t, a in casi.items() if lingua_titolo(t) != a]
    for e in errori:
        print("ERRORE", e)
    print("autotest lingue-carte: %d casi, %d errori" % (len(casi), len(errori)))
    return 1 if errori else 0


def main():
    if "--autotest" in sys.argv:
        sys.exit(autotest())
    righe, indecisi = misura()
    md = documento(righe, indecisi)
    js = json.dumps({"nota": "Generato da tools/lingue-carte.py", "varianti": len(righe),
                     "con_mancanti": sum(1 for r in righe if r["mancanti"]),
                     "esemplari_mancanti": sum(len(r["mancanti"]) for r in righe), "indecisi": indecisi,
                     "voci": [r for r in righe if r["mancanti"]]}, ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        ok = all(os.path.exists(p) and open(p, encoding="utf-8").read() == t for p, t in ((USCITA_MD, md), (USCITA_JSON, js)))
        print("LINGUE-CARTE allineato" if ok else "LINGUE-CARTE non allineato: rigenerare con python tools/lingue-carte.py")
        sys.exit(0 if ok else 1)
    for p, t in ((USCITA_MD, md), (USCITA_JSON, js)):
        open(p, "w", encoding="utf-8", newline="\n").write(t)
    print("scritti LINGUE-CARTE.md e data/lingue-carte.json: %d varianti, %d con lingue mancanti, %d esemplari, %d titoli indecisi" % (
        len(righe), sum(1 for r in righe if r["mancanti"]), sum(len(r["mancanti"]) for r in righe), len(indecisi)))


if __name__ == "__main__":
    main()
