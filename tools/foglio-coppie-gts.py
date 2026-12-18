"""Scrive il foglio di lavoro «Coppie nel GTS»: le sfide di coppia della scheda «Trades» dell'app di
HOME, con la metà che il proprietario dà nel GTS e quella che cerca.

Perché esiste. Il 2026-12-18 la voce 9b del registro diceva «il foglio con la tabella e i Pokémon
di riserva lo preparo io», e il foglio non c'era: la promessa stava in una voce del proprietario e
nessuna lista la mostrava come lavoro dell'agente. Le 11 coppie della voce 9 stavano in un foglio
scritto a mano (`_notes/stampa/coppie-gts/coppie-gts.md`) con sesso e livello copiati a mano. Ora la
sola fonte è `pokedex-home-completo/data/coppie-gts.json`, che dice quale specie si dà per quale
sfida; sesso e livello si leggono dalla copia GIRO18 del giudizio corrente, dove stanno le 91 copie
fatte apposta per gli scambi (ADR-146), e lo strumento si ferma se la metà da dare non c'è o se è un
esemplare della collezione. Il PDF va in `_notes/stampa/fogli-di-lavoro/Coppie nel GTS.pdf`, che
`tools/lista-priorita.py` aggancia alle voci con `[foglio: Coppie nel GTS]`.

    python tools/foglio-coppie-gts.py            scrive HTML e PDF del foglio
    python tools/foglio-coppie-gts.py --check    controlla i dati contro la copia GIRO18
    python tools/foglio-coppie-gts.py --autotest prova le regole su dati finti
"""
import datetime
import html
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

QUI = Path(__file__).resolve().parent
RADICE = QUI.parent
DATI = RADICE / "pokedex-home-completo" / "data" / "coppie-gts.json"
TOKENS = RADICE / "pokedex-home-completo" / "design-system" / "tokens.json"
FOGLI = RADICE / "_notes" / "stampa" / "fogli-di-lavoro"
NOME = "Coppie nel GTS"
SESSO = {"M": "maschio", "F": "femmina", "": "senza sesso"}
GIOCO = {"US": "Ultrasole", "UM": "Ultraluna"}
PARTI = ("3ds", "ricevuta", "switch", "solo-switch")


def _modulo(nome, file):
    s = importlib.util.spec_from_file_location(nome, QUI / file)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m


def norma(s):
    return (s or "").replace("’", "'").strip()


def giro18(giudizio=None):
    """Gli esemplari della copia GIRO18 con lo stato «da scambiare» accanto."""
    ih = _modulo("in_home", "in_home.py")
    d = json.loads(Path(giudizio or ih.GIUDIZIO_CORRENTE).read_text(encoding="utf-8"))
    sc = ih._sc
    return [(x, sc.da_scambiare(c["gruppo"], x)) for c in d["copie"] if c["gruppo"] == "GIRO18" for x in c["esemplari"]]


def risolvi(coppie, esemplari):
    """Per ogni coppia con una metà del 3DS trova l'esemplare da dare; restituisce (righe, problemi)."""
    righe, probl, usati = [], [], set()
    sfide = [c["sfida"] for c in coppie]
    for s in sorted(set(sfide)):
        if sfide.count(s) > 1:
            probl.append(f"sfida ripetuta: {s}")
    for c in coppie:
        if c.get("parte") not in PARTI:
            probl.append(f"{c['sfida']}: parte sconosciuta {c.get('parte')!r}")
            continue
        r = dict(c, esemplare=None)
        if c["parte"] in ("3ds", "switch"):
            trov = [(x, ok) for x, ok in esemplari
                    if norma(x["specie"]) == norma(c["dai"]) and x.get("forma_n", 0) == c["forma_dai"]
                    and (x["box"], x["posto"]) not in usati]
            if not trov:
                probl.append(f"{c['sfida']}: nessun {c['dai']} (forma {c['forma_dai']}) nella copia GIRO18")
            elif not trov[0][1]:
                probl.append(f"{c['sfida']}: il {c['dai']} della copia GIRO18 è della collezione, non si dà via")
            else:
                r["esemplare"] = trov[0][0]
                usati.add((trov[0][0]["box"], trov[0][0]["posto"]))
        righe.append(r)
    return righe, probl


def descrivi(r):
    x = r["esemplare"]
    if x is None:
        return r["dai"] or ""
    return f"{norma(r['dai'])} {SESSO.get(x.get('sesso') or '', 'senza sesso')}, livello {x['livello']}"


def pagina(righe, quando):
    c = json.loads(TOKENS.read_text(encoding="utf-8"))["colori"]
    e = html.escape

    def tab(parte, intest):
        rr = [r for r in righe if r["parte"] in parte]
        corpo = "".join(
            f'<tr><td class="b">{"&#9745;" if r["fatta"] else "&#9744;"}</td><td>{e(r["cerchi"])}</td>'
            f'<td>{e(descrivi(r))}{" <span class=d>(fatta il " + e(r["fatta"]) + ")</span>" if r["fatta"] else ""}</td>'
            f'<td class="s">{e(r["sfida"])}</td></tr>' for r in rr)
        return f'<table><tr><th></th><th>Cerchi</th><th>{intest}</th><th>Sfida nell\'app</th></tr>{corpo}</table>'

    aperte = sum(1 for r in righe if not r["fatta"])
    usati = [r["esemplare"] for r in righe if r["esemplare"] and not r["fatta"]]
    ids = ", ".join(sorted({str(x.get("id")) for x in usati}))
    giochi = ", ".join(sorted({GIOCO.get(x.get("gioco"), x.get("gioco")) for x in usati}))
    return f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>{NOME}</title>
<style>
@page {{ size: A4; margin: 12mm; }}
* {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ background:#{c['carta']}; color:#{c['inchiostro']}; font-family:"Zen Old Mincho", Georgia, serif; font-size:9.5pt; line-height:1.3; margin:0; }}
h1, h2 {{ font-family:"M PLUS Rounded 1c", "Segoe UI", sans-serif; color:#{c['rosso']}; margin:12px 0 5px; break-after:avoid; }}
h1 {{ font-size:20pt; margin-top:0; }} h2 {{ font-size:13pt; color:#{c['blu']}; border-bottom:2px solid #{c['filetto']}; padding-bottom:2px; }}
.meta, .d {{ color:#{c['seppia']}; font-size:9pt; }}
ol {{ margin:4px 0 8px 18px; padding:0; }} li {{ margin:2px 0; }}
table {{ border-collapse:collapse; width:100%; margin:4px 0 10px; }}
th {{ font-family:"M PLUS Rounded 1c", sans-serif; text-align:left; font-size:9pt; color:#{c['seppia']}; border-bottom:1.5px solid #{c['inchiostro']}; padding:3px 4px; }}
td {{ border-bottom:1px dotted #{c['filetto']}; padding:2px 4px; vertical-align:top; }}
tr {{ break-inside:avoid; }}
td.b {{ width:16px; font-size:13pt; }} td.s {{ font-size:8.5pt; color:#{c['seppia']}; }}
.avviso {{ border:1.5px solid #{c['rosso']}; padding:5px 9px; margin:8px 0; }}
</style></head><body>
<h1>{NOME}</h1>
<div class="meta">Scritto il {e(quando)} dai dati del progetto. {aperte} sfide aperte. Ogni coppia si chiude con un solo scambio: dai una metà e ricevi l'altra.</div>
<div class="avviso">Dai solo i Pokémon di questo foglio: sono copie fatte apposta per gli scambi, con allenatore ID {e(ids)} e gioco d'origine {e(giochi)}. Se in HOME ce ne sono due uguali, apri la scheda e guarda l'ID. Non dare mai un Pokémon della collezione.</div>
<h2>Passi, uguali per ogni coppia</h2>
<ol>
<li>HOME sul telefono, GTS, «Search for Pokémon». Non occupa i tre posti del GTS.</li>
<li>In «Pokémon wanted» scrivi il nome della colonna «Cerchi»; sesso e forma se la tabella li indica, tutto il resto «Any». «Search with these conditions».</li>
<li>Cerca una scheda che chiede il Pokémon della colonna «Dai», con sesso vuoto o uguale al tuo e livello vuoto o compatibile. Tocca la scheda, «OK», scegli il tuo.</li>
<li>Scheda «Trades» delle sfide: guarda che la sfida risulti completata e spunta la casella qui.</li>
<li>Nessuna scheda: cerca al contrario, oppure «Deposit Pokémon» chiedendo quello della colonna «Cerchi», e passa alla coppia dopo.</li>
</ol>
<h2>1. Le coppie con tutte e due le metà dal 3DS</h2>
{tab(("3ds", "ricevuta"), "Dai il tuo")}
<h2>2. Le coppie con una metà da un gioco per Switch che non hai</h2>
<div class="meta">Si fanno dopo la sezione 1. Prova prima Arcanine: se nessuno offre l'Arcanine di Hisui nel GTS, dimmelo prima di continuare, perché vuol dire che queste forme nel GTS non si trovano.</div>
{tab(("switch",), "Dai il tuo")}
<h2>3. Le coppie dei soli giochi per Switch</h2>
<div class="meta">Nessuna metà è in HOME: servono due scambi per coppia. Prima ricevi una delle due specie dando un Pokémon che non è della collezione (un doppione di GO), poi dai quella per ricevere l'altra. Non è provato che il GTS lasci cercare Koraidon, Miraidon e i Pokémon Paradosso: se non li trova, saltali.</div>
{tab(("solo-switch",), "Dai")}
</body></html>
"""


def scrivi(righe):
    lp = _modulo("lista_priorita", "lista-priorita.py")
    exe = lp.headless()
    if not exe:
        print("foglio-coppie-gts: chrome-headless-shell assente, installalo con npx playwright install chromium-headless-shell")
        return 1
    FOGLI.mkdir(parents=True, exist_ok=True)
    quando = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    with tempfile.TemporaryDirectory() as t:
        t = Path(t)
        sorg = t / "foglio.html"
        sorg.write_text(pagina(righe, quando), encoding="utf-8")
        uscita = FOGLI / f"{NOME}.pdf"
        lp.stampa(exe, sorg, uscita, t)
    print(f"foglio-coppie-gts: scritto {uscita}")
    return 0


def autotest():
    finti = [({"specie": "Arcanine", "forma_n": 0, "box": 2, "posto": 11, "sesso": "F", "livello": 60}, True),
             ({"specie": "Farfetch’d", "forma_n": 0, "box": 2, "posto": 18, "sesso": "M", "livello": 1}, True),
             ({"specie": "Electivire", "forma_n": 0, "box": 4, "posto": 2, "sesso": "M", "livello": 15}, False)]
    base = {"parte": "switch", "forma_dai": 0, "fatta": None, "cerchi": "x"}
    r, p = risolvi([dict(base, sfida="A!", dai="Arcanine"), dict(base, sfida="B!", dai="Farfetch'd")], finti)
    assert not p and descrivi(r[0]) == "Arcanine femmina, livello 60", (p, descrivi(r[0]))
    assert descrivi(r[1]) == "Farfetch'd maschio, livello 1", "l'apostrofo curvo della copia non si riconosce"
    _, p = risolvi([dict(base, sfida="C!", dai="Electivire")], finti)
    assert p and "collezione" in p[0], "un esemplare della collezione passa come metà da dare"
    _, p = risolvi([dict(base, sfida="D!", dai="Mew")], finti)
    assert p and "nessun" in p[0], "una metà assente non si segnala"
    _, p = risolvi([dict(base, sfida="E!", dai="Arcanine"), dict(base, sfida="E!", dai="Arcanine")], finti)
    assert any("ripetuta" in x for x in p), "una sfida ripetuta non si segnala"
    _, p = risolvi([dict(base, sfida="F!", dai="Arcanine"), dict(base, sfida="G!", dai="Arcanine")], finti)
    assert any("nessun" in x for x in p), "lo stesso esemplare si dà due volte"
    _, p = risolvi([dict(base, sfida="H!", parte="boh", dai=None)], finti)
    assert p, "una parte sconosciuta passa"
    print("foglio-coppie-gts: autotest ok, 7 prove")
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--autotest" in sys.argv:
        return autotest()
    coppie = json.loads(DATI.read_text(encoding="utf-8"))["coppie"]
    righe, probl = risolvi(coppie, giro18())
    if probl:
        for x in probl:
            print("foglio-coppie-gts:", x)
        return 1
    if "--check" in sys.argv:
        aperte = sum(1 for r in righe if not r["fatta"])
        print(f"foglio-coppie-gts: {len(righe)} sfide, {aperte} aperte, ogni metà da dare è una copia per gli scambi")
        return 0
    return scrivi(righe)


if __name__ == "__main__":
    sys.exit(main())
