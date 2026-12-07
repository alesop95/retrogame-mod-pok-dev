"""Scrive `pokedex-home-completo/ALFA-ZA.md`, l'elenco da spuntare degli Alfa di Leggende Z-A e del DLC (voce 22 delle pendenze).

Legge `pokedex-home-completo/data/alfa-za.json`, che scrive `tools/pkhex-alfa-za` dalle tabelle della libreria del
verificatore. Ogni Alfa di Z-A ha la taglia XL, quindi l'elenco è quello degli Alfa XL che il proprietario confronta con
quelli già presi giocando. Il documento è generato e non si modifica a mano.

Uso:  python tools/alfa-za-documento.py [--check]
"""
import json
import os
import sys

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATI = os.path.join(RADICE, "pokedex-home-completo", "data", "alfa-za.json")
USCITA = os.path.join(RADICE, "pokedex-home-completo", "ALFA-ZA.md")


def testo():
    d = json.load(open(DATI, encoding="utf-8"))
    righe = [
        "# Gli Alfa di Leggende Z-A e del DLC, da spuntare",
        "",
        "> Documento generato da `tools/alfa-za-documento.py` da `pokedex-home-completo/data/alfa-za.json`, che scrive `tools/pkhex-alfa-za` dalle tabelle della libreria del verificatore. Non si modifica a mano.",
        "",
        "In Leggende Z-A ogni Pokémon Alfa nasce con la taglia massima: la libreria lo costruisce con scala 255, cioè XL. L'elenco degli Alfa XL è quindi quello degli incontri Alfa del gioco. Sono %d incontri, %d specie e forme; %d si trovano soltanto nell'Iperspazio di Lumiose del DLC Mega Dimensione. Si spunta la casella di ogni specie di cui si ha già l'Alfa." % (d["incontri"], d["specie_e_forme"], d["solo_dlc"]),
        "",
        "| Preso | N. | Specie | Dove si trova |",
        "|---|---|---|---|",
    ]
    for x in d["elenco"]:
        nome = x["specie"] + (" (%s)" % x["forma"] if x["forma"] else "")
        if x["solo_dlc"]:
            nome += ", solo DLC"
        righe.append("| ☐ | %d | %s | %s |" % (x["numero"], nome, "; ".join(x["luoghi"])))
    return "\n".join(righe) + "\n"


def main():
    t = testo()
    if "--check" in sys.argv:
        attuale = open(USCITA, encoding="utf-8").read() if os.path.exists(USCITA) else ""
        if attuale != t:
            sys.exit("ALFA-ZA.md non allineato: rigenerare con python tools/alfa-za-documento.py")
        print("ALFA-ZA.md allineato")
        return
    open(USCITA, "w", encoding="utf-8", newline="\n").write(t)
    print("scritto", os.path.relpath(USCITA, RADICE))


if __name__ == "__main__":
    main()
