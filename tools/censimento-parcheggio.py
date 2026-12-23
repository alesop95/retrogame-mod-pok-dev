#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Censimento delle copie secondarie di HOME che si possono parcheggiare in Scarlatto o Violetto prima dei giri 23 e 24.

Perché esiste
-------------
Il 2026-12-10 il proprietario ha deciso di parcheggiare in Scarlatto o Violetto «i Pokémon meno importanti, che sono solo
copie secondarie». Nessun gioco Pokémon per Switch ha la copia dei salvataggi nel cloud, quindi un esemplare parcheggiato
non ha copia di riserva (`PARCHEGGIO-SWITCH.md`, verifica del 2026-12-10): conviene che sia un esemplare la cui perdita non
tolga niente alla collezione, cioè uno che in HOME ha un gemello uguale in tutto ciò che il progetto misura.

Una copia è secondaria se in HOME resta un gemello con la stessa chiave: uguali in tutto salvo i valori casuali, la
posizione e le date (PID, valori individuali, natura, impronta, box, posto, date d'incontro e d'uovo), cioè con specie, forma,
sesso, cromatico, gioco, sfera, luogo, livello d'incontro, incontro, fiocchi, allenatore, ID, lingua, mosse, abilità, formato,
generazione e oggetto uguali. Due eccezioni la stringono: un esemplare d'evento (una carta, cioè un incontro che non è
selvatico, uovo, statico, scambio di gioco, Console Virtuale, Bosco Intrecciato, Pokéwalker, Radar dei Sogni o dono del gioco)
deve avere uguali anche PID, costante di cifratura, valori individuali, natura e livello, perché le carte gemelle si
riconoscono da quelli; un Dunsparce deve avere uguale la costante di cifratura, che decide il Dudunsparce a tre segmenti.
Resta in HOME l'originale catturato dal proprietario se c'è (Verde Foglia, Diamante, Smeraldo, Rubino), altrimenti il primo
nell'ordine dei giri; gli originali non sono mai candidati.

La chiave non è un'ipotesi: il 2026-12-10 il controllo prima di Bank simulato senza le copie secondarie (`HOME_SIMULA_TOLTI`
di `tools/in_home.py`) ha dato lo stesso esito di prima, con le stesse mosse, gli stessi eventi e lo stesso marchio Game
Boy. Le chiavi più larghe provate lo stesso giorno non reggevano: senza le date e senza la protezione degli eventi
(854 copie) 50 eventi passavano da «in HOME sotto una carta gemella» a «prodotto, non in HOME»; senza mosse (932 copie, e le
707 della prima versione di questo strumento) si perdevano 41 mosse, il Dunsparce della costante multipla di 100 e 42
obblighi delle decisioni.

Il gioco accetta o no un esemplare secondo `PersonalTable.SV.IsPresentInGame` di PKHeX.Core, letto da
`tools/pkhex-parcheggio-switch` con il secondo argomento.

Uso
---
    python tools/censimento-parcheggio.py            stampa il conto e scrive pokedex-home-completo/data/censimento-parcheggio.json
    python tools/censimento-parcheggio.py --check    esce con 1 se il file scritto non è allineato
    python tools/censimento-parcheggio.py --autotest la simulazione dei giri non conta due volte un giro già in HOME

Dopo il punto 18 di un giro, cioè dopo averne segnato il gruppo «in HOME» e portato il giudizio nuovo in `in_home.py`,
il censimento si rilancia e le copie in più devono restare uguali o scendere: se salgono, il giro è contato due volte.
"""
import collections
import json
import os
import subprocess
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
GIUDIZI = os.path.join(RADICE, "_notes", "lavoro", "giudizi-copie")
# HOME come sarà dopo la liberazione e i giri 20, 21 e 22, cioè al momento del primo parcheggio; i gruppi del giudizio
# simulato già segnati «in HOME» li toglie in_home.py (2026-12-23), quindi questa riga non cambia al punto 18 di un giro
os.environ["HOME_SIMULA_GIRO"] = "GIRO20=" + os.path.join(GIUDIZI, "sim-giri20-22-senza-doppioni.json")
os.environ["HOME_SIMULA_LIBERATI"] = "1"
sys.path.insert(0, QUI)
import in_home  # noqa: E402

USCITA = os.path.join(RADICE, "pokedex-home-completo", "data", "censimento-parcheggio.json")
PARCHEGGIO = os.path.join(QUI, "pkhex-parcheggio-switch")
SV = "Scarlatto o Violetto"
# HOME dopo il giro 22 con le copie senza doppioni e le 279 liberate: 8639, 8636 dal 2026-12-20 dopo i 3 Tatsugiri portati in
# Leggende Z-A, 8639 dal 2026-12-22 dopo i 3 doni di Z-A ritirati da HOME (restano 361 posti); il giro 23 ne porta 892 (copia v2 senza 5 doppioni), il 24 con coda e copia giapponese 895
SERVONO = {"prima del giro 23": 531, "prima del giro 24": 895}
# Il nome dei giri simulati si legge dai gruppi che la simulazione aggiunge davvero (`in_home.GRUPPI_SIMULATI`): un giro
# segnato «in HOME» al punto 18 esce dalla simulazione da solo, e con lui da queste etichette (2026-12-23). SERVONO
# invece resta scritto a mano, perché dipende dal totale di HOME della foto, che nessun giudizio contiene.
_GIRI_SIM = in_home.numeri_simulati()
NEI_GIRI = ("nei " if len(_GIRI_SIM) > 1 else "nel ") + in_home.nome_giri_simulati() if _GIRI_SIM else "nei giri simulati"
if len(_GIRI_SIM) > 1:
    PERIMETRO_GIRI = " e i giri " + ", ".join(map(str, _GIRI_SIM[:-1])) + " e " + str(_GIRI_SIM[-1])
elif _GIRI_SIM:
    PERIMETRO_GIRI = " e il giro %d" % _GIRI_SIM[0]
else:
    PERIMETRO_GIRI = ", senza giri da simulare (quelli del giudizio simulato sono già in HOME)"


ORIGINALI = ("VERDEFOGLIA", "DIAMANTE", "SMERALDO", "RUBINO")
DAL_GIOCO = ("Wild Encounter", "Egg", "Static Encounter", "Virtual Console Transfer", "Entree Forest", "In-game Trade",
             "Pokéwalker", "Dream Radar", "Gift Encounter", "Trade Encounter", "Shadow")


def chiave(x):
    k = (x["numero"], x["forma_n"], x["sesso"], x["cromatico"], x["gioco"], x["sfera"], x["luogo"], x["livello_incontro"],
         x["evento"], tuple(sorted(x["fiocchi"])), x["allenatore"], x["id"], x.get("sid"), x["lingua"],
         tuple(x.get("mosse_en", [])), x.get("abilita_en"), x.get("formato_lotto"), x.get("generazione"), x.get("oggetto"))
    if x["numero"] == 206:
        k += (x["ec"],)
    if not x["evento"].startswith(DAL_GIOCO):
        k += (x["pid"], x["ec"], tuple(x["iv"]), x["natura"], x["livello"])
    return k


def gruppi(esemplari):
    """Gli esemplari di HOME divisi per chiave, con l'originale del proprietario in testa quando c'è."""
    g = collections.OrderedDict()
    for gr, x in esemplari:
        g.setdefault(chiave(x), []).append((gr, x))
    return [sorted(m, key=lambda gx: not gx[0].startswith(ORIGINALI)) for m in g.values()]


def accettati(esemplari):
    coppie = sorted({(x["numero"], x["forma_n"]) for _, x in esemplari})
    ingresso = os.path.join(in_home._tempfile.gettempdir() if hasattr(in_home, "_tempfile") else os.environ.get("TEMP", "."),
                            "censimento-parcheggio-ingresso.json")
    uscita = ingresso.replace("ingresso", "uscita")
    json.dump({"home": coppie, "nuovi": []}, open(ingresso, "w", encoding="utf-8"))
    r = subprocess.run(["dotnet", "run", "-c", "Release", "--no-build", "--project", PARCHEGGIO, "--", ingresso, uscita],
                       capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        raise SystemExit("pkhex-parcheggio-switch fallito: " + r.stdout[-400:] + r.stderr[-400:])
    return {(a["specie"], a["forma"]): a["giochi"] for a in json.load(open(uscita, encoding="utf-8"))}


def censimento():
    copie = json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    esemplari = in_home.esemplari_in_home(copie)
    giochi = accettati(esemplari)
    voci = []
    for m in gruppi(esemplari):
        t = m[0]
        for g, x in m[1:]:
            if g.startswith(ORIGINALI):
                continue
            voci.append({"dove": NEI_GIRI if g in in_home.GRUPPI_SIMULATI else "in HOME", "gruppo": g, "box": x["box"], "posto": x["posto"],
                         "impronta": x["impronta"], "specie": x["specie"], "forma": x["forma"], "gioco": x["gioco"], "sfera": x["sfera"],
                         "livello": x["livello"], "data_incontro": x["data_incontro"], "accetta_sv": SV in giochi.get((x["numero"], x["forma_n"]), []),
                         "gemello": {"gruppo": t[0], "box": t[1]["box"], "posto": t[1]["posto"]}})
    voci.sort(key=lambda v: (v["dove"], v["gruppo"], v["box"], v["posto"]))
    conta = collections.Counter(v["dove"] for v in voci)
    return {"perimetro": "HOME simulata dopo la liberazione%s (%d esemplari in HOME); %s secondo "
                         "PersonalTable.SV di PKHeX.Core" % (PERIMETRO_GIRI, len(esemplari), SV),
            "in_home": conta["in HOME"], "nei_giri": conta[NEI_GIRI], "accettate_sv": sum(v["accetta_sv"] for v in voci),
            "servono": SERVONO, "totale": len(voci), "copie": voci}


# Il figlio dell'autotest: importa in_home con la simulazione dell'ambiente e conta i doppi con la chiave di qui.
_FIGLIO = """
import importlib.util, json, os, sys
qui = sys.argv[1]
sys.path.insert(0, qui)
import in_home
s = importlib.util.spec_from_file_location("cp", os.path.join(qui, "censimento-parcheggio.py"))
cp = importlib.util.module_from_spec(s)
s.loader.exec_module(cp)
es = in_home.esemplari_in_home(json.load(open(in_home.GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"])
print(json.dumps({"doppi": sum(len(m) - 1 for m in cp.gruppi(es)), "simulati": sorted(in_home.GRUPPI_SIMULATI),
                  "esemplari": len(es)}))
"""


def autotest():
    """La simulazione dei giri non conta due volte un giro già in HOME, e non nasconde un gemello vero (2026-12-23).

    Primo caso: un gruppo segnato «in HOME» e presente nel giudizio corrente, rimesso nella simulazione, non aggiunge
    nessun doppio. Secondo caso: un esemplare di un giro pronto identico a uno già in HOME resta un doppio, cioè il filtro
    lavora per gruppo e non per impronta. Ogni caso gira in un processo a sé, con la simulazione nell'ambiente e la cartella
    temporanea in una cartella di prova che si toglie alla fine."""
    import tempfile
    base_p = in_home.GIUDIZIO_SENZA_SIMULAZIONE
    if not os.path.isfile(base_p):
        print("censimento-parcheggio: giudizio corrente assente (clone?), autotest saltato")
        return 0
    base = json.load(open(base_p, encoding="utf-8"))["copie"]
    reali = frozenset(g for g, (_, t) in in_home._sc.STATO_GRUPPO.items() if t == "in HOME")
    gia = [c for c in base if c["gruppo"] in reali][-1]
    prova = next((c["gruppo"], x) for c in base if c["gruppo"] in reali and not c["gruppo"].startswith(ORIGINALI)
                 for x in c["esemplari"] if in_home._sc.resta_in_console(x) is None and not in_home._sc.da_scambiare(c["gruppo"], x))
    with tempfile.TemporaryDirectory(prefix="censimento-collaudo-", ignore_cleanup_errors=True) as d:
        def corsa(sim=None, etichetta=None):
            env = {k: v for k, v in os.environ.items() if not k.startswith("HOME_SIMULA_")}
            env.update(TEMP=d, TMP=d, TMPDIR=d)
            if sim is not None:
                p = os.path.join(d, etichetta + ".json")
                with open(p, "w", encoding="utf-8") as f:
                    json.dump({"copie": sim}, f, ensure_ascii=False)
                env["HOME_SIMULA_GIRO"] = etichetta + "=" + p
            r = subprocess.run([sys.executable, "-c", _FIGLIO, QUI], env=env, capture_output=True, text=True, encoding="utf-8")
            if r.returncode:
                raise SystemExit("censimento-parcheggio: autotest, il processo di prova è caduto: " + r.stderr[-600:])
            return json.loads(r.stdout.strip().splitlines()[-1])
        zero = corsa()
        a = corsa([gia], gia["gruppo"])
        b = corsa([{"gruppo": "GIROPROVA", "copia": "prova", "esemplari": [prova[1]]}], "GIROPROVA")
    esiti = [
        ("un gruppo già in HOME (%s) non rientra nella simulazione" % gia["gruppo"], a["simulati"] == []),
        ("e non aggiunge doppi né esemplari", (a["doppi"], a["esemplari"]) == (zero["doppi"], zero["esemplari"])),
        ("un giro pronto entra nella simulazione con il suo gruppo", b["simulati"] == ["GIROPROVA"]),
        ("un gemello vero di un esemplare in HOME resta un doppio", b["doppi"] == zero["doppi"] + 1),
        ("la cartella di prova non resta nella cartella temporanea", not os.path.exists(d)),
    ]
    for nome, ok in esiti:
        print(("  ok   " if ok else "  FALLITO ") + nome)
    falliti = sum(not ok for _, ok in esiti)
    print("censimento-parcheggio: autotest %s (%d casi)" % ("verde" if not falliti else "rosso", len(esiti)))
    return 1 if falliti else 0


def main():
    if "--autotest" in sys.argv:
        return autotest()
    c = censimento()
    testo = json.dumps(c, ensure_ascii=False, indent=1) + "\n"
    if "--check" in sys.argv:
        vecchio = open(USCITA, encoding="utf-8").read() if os.path.exists(USCITA) else ""
        if vecchio != testo:
            print("censimento-parcheggio.json disallineato: python tools/censimento-parcheggio.py")
            return 1
        print("censimento del parcheggio allineato: %d copie secondarie" % c["totale"])
        return 0
    open(USCITA, "w", encoding="utf-8", newline="\n").write(testo)
    print("copie secondarie: %d (in HOME %d, %s %d), accettate da %s %d; posti che servono ai giri 23 e 24: %d" % (
        c["totale"], c["in_home"], NEI_GIRI, c["nei_giri"], SV, c["accettate_sv"], sum(SERVONO.values())))
    return 0


if __name__ == "__main__":
    sys.exit(main())
