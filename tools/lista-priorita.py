"""Stampa la lista delle pendenze in ordine di priorità, letta dal registro e non dalla memoria,
e scrive sul Desktop del proprietario la pagina delle sue azioni manuali e il PDF «Da fare».

Nato dall'audit delle correzioni del 2026-12-10: la lista data al proprietario la sera era
scritta a memoria e chiedeva cose già fatte (la lista degli Alfa XL, il gate dei pacchetti),
contro la regola che la vuole letta dal registro (ADR-163). Lo strumento legge la sezione
«Ordine di priorità» di `.claude/memory/pending.md`, gruppi da «A.» in poi, e per ogni voce
numerata «(N)» stampa la prima frase, marcando quelle che il registro dice fatte.

Dal 2026-12-11, su richiesta del proprietario, il registro è la sola fonte di ciò che il
proprietario legge: il foglio scritto a mano `DA-FARE.tex` è ritirato, perché una seconda lista
scritta a mano resta indietro. Ogni voce aperta dichiara chi agisce, con un'etichetta all'inizio:
«Tu:», «Tu, ora:», «Tu, decisione:», «Tu, con l'agente:», «Tu, con altre persone:» oppure «Io:».
Il testo della voce è in parole chiare; i riferimenti tecnici stanno fra «[agente: ...]», che la
pagina non mostra; «[foglio: nome]» aggancia il foglio di lavoro
`_notes/stampa/fogli-di-lavoro/nome.pdf`. Le righe «Scadenza:» e «Regole:» del registro vanno in
testa alla pagina.

`--desktop` scrive nella cartella Desktop dell'utente (o in quella di AZIONI_MANUALI_DIR) la
pagina `Azioni manuali - sempre aggiornato.html` e `Da fare.pdf`, che è la stessa pagina
stampata con `chrome-headless-shell` di Playwright (mai il Chrome di sistema) seguita dai fogli
di lavoro delle sole voci aperte; la pagina dice a che pagine del PDF sta ogni foglio. `chiudi`
lo esegue a ogni chiusura (tools/controlli-progetto.txt), quindi entrambi seguono il registro.

    python tools/lista-priorita.py            la lista, una riga per voce
    python tools/lista-priorita.py --check    numeri in sequenza e unici, etichetta di chi agisce
    python tools/lista-priorita.py --desktop  scrive la pagina e il PDF sul Desktop
    python tools/lista-priorita.py --autotest prova le regole su un registro finto
"""
import datetime
import glob
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
REG = RADICE / ".claude" / "memory" / "pending.md"
GIA_FATTI = RADICE / "pokedex-home-completo" / "data" / "gia-fatti.json"
TOKENS = RADICE / "pokedex-home-completo" / "design-system" / "tokens.json"
FOGLI = RADICE / "_notes" / "stampa" / "fogli-di-lavoro"
# I fogli che un generatore scrive altrove si leggono da lì e non da una copia, che resta indietro quando i dati
# cambiano (2026-12-18): `chiudi` rigenera i primi due prima del PDF (tools/controlli-progetto.txt); gli altri due
# non vengono da dati e sono i loro sorgenti. Un foglio fuori da questa tabella sta in FOGLI con il suo nome.
STAMPA = RADICE / "_notes" / "stampa"
SORGENTI = {
    "Da liberare in HOME": STAMPA / "da-liberare" / "DA-LIBERARE-IN-HOME.pdf",  # tools/elenco-da-liberare.py --stampa
    "Copie doppie da liberare": STAMPA / "parcheggio" / "DOPPIONI.pdf",  # tools/elenco-parcheggio.py
    "Codici QR": STAMPA / "codici-qr" / "CODICI-QR.pdf",
    "Meltan e Melmetal": STAMPA / "guida-melmetal-go-2026-11-09" / "Guida-Melmetal-GO.pdf",
}
GRUPPO = re.compile(r"^([A-J])\. (.*)$")
TESTA = re.compile(r"^(Scadenza|Regole): (.*)$")
VOCE = re.compile(r"\((\d+[a-z]?)\)\s+(?=\S)")
FATTA = re.compile(r"\b(FATT[OA]|CHIUS[OA]|COMPLETATA)\b")
ATTORE = re.compile(r"^(Tu, ora|Tu, decisione|Tu, con l'agente|Tu, con altre persone|Tu|Io):\s*")
PARENTESI = re.compile(r"\[(agente|foglio):[^\]]*\]")
FOGLIO = re.compile(r"\[foglio:\s*([^\]]+?)\s*\]")
# una promessa dell'agente dentro una voce del proprietario («il foglio lo preparo io»): il 2026-12-18 quella della
# voce 9b non compariva in nessuna lista e il foglio non esisteva; ora la pagina la mostra fra «Le faccio io»
# Dal 2026-12-23 anche il participio seguito da «da me» («scelto da me», «giro 23 rifatto da me», voce 6) e il futuro
# in prima persona di un elenco chiuso di verbi; il participio non dipende dalla vocale prima della t, altrimenti
# «scelto», «rifatto» e «scritto» non si vedono. «non la faccio io» è un rifiuto, non una promessa.
PROMESSA = re.compile(
    r"(?<!\bnon\s)\b(?:l[oaie]|te\s+l[oaie]|ve\s+l[oaie]|glie\s*l[oaie])\s+(?:preparo|faccio|scrivo|do|produco|rifaccio|mando|stampo)\s+io\b"
    r"|\b\w+[st][oaie]\s+da\s+me\b"
    r"|\b(?:preparer|rifar|far|scriver|produrr|mander|stamper|aggiorner|rigenerer|ricalcoler|controller|verificher|dar)ò\b",
    re.I,
)
# una promessa che dipende da una decisione ancora aperta del proprietario non è un lavoro già dovuto
CONDIZIONE = re.compile(r"\bse\s+sì\b", re.I)
NOME = "Azioni manuali - sempre aggiornato"
PDF = "Da fare.pdf"


def voci(testo=None):
    """(gruppo, titolo, numero, prima frase, fatta, attore, testo in chiaro, fogli)."""
    if testo is None:
        testo = REG.read_text(encoding="utf-8")
    out = []
    for riga in testo.splitlines():
        m = GRUPPO.match(riga)
        if not m:
            continue
        g, t = m.groups()
        # un «(N)» dentro le parentesi quadre non è una voce
        nascosti = []
        t = PARENTESI.sub(lambda x: nascosti.append(x.group(0)) or f"\x00{len(nascosti) - 1}\x00", t)
        pezzi = VOCE.split(t)
        titolo = re.sub(r"\s*\(?,?\s*ADR-\d+.*$", "", pezzi[0].split(".")[0].strip())
        for i in range(1, len(pezzi), 2):
            corpo = re.sub(r"\x00(\d+)\x00", lambda x: nascosti[int(x.group(1))], pezzi[i + 1]).strip()
            fogli = FOGLIO.findall(corpo)
            chiaro = re.sub(r"\s{2,}", " ", PARENTESI.sub("", corpo)).strip()
            prima = re.split(r"(?<=[.;])\s", chiaro, maxsplit=1)[0]
            fatta = bool(FATTA.search(prima))
            a = ATTORE.match(chiaro)
            attore = a.group(1) if a else None
            resto = chiaro[a.end():] if a else chiaro
            out.append((g, titolo, pezzi[i], prima[:220], fatta, attore, resto, fogli))
    return out


def testa(testo=None):
    if testo is None:
        testo = REG.read_text(encoding="utf-8")
    return dict(m.groups() for m in map(TESTA.match, testo.splitlines()) if m)


def problemi(vv):
    err = []
    nums = [int(re.match(r"\d+", v[2]).group()) for v in vv]
    if not vv:
        err.append("nessuna voce trovata")
    err += [f"numero {b} dopo {a}" for a, b in zip(nums, nums[1:]) if b < a]
    err += [f"({v[2]}) senza etichetta di chi agisce" for v in vv if not v[4] and not v[5]]
    visti = [v[2] for v in vv]
    err += [f"({n}) ripetuto" for n in sorted({n for n in visti if visti.count(n) > 1})]
    return err


def promesse(vv):
    """Le frasi delle voci aperte non dell'agente in cui l'agente promette qualcosa: (numero, frase, condizionata).
    Condizionata è la promessa di una voce «Tu, decisione» o di una frase introdotta da «Se sì»."""
    out = []
    for v in vv:
        if v[4] or v[5] == "Io":
            continue
        pezzi = re.split(r"(?<=[.;:])\s", v[6])
        for i, f in enumerate(pezzi):
            if PROMESSA.search(f):
                prima = pezzi[i - 1] if i else ""
                cond = v[5] == "Tu, decisione" or bool(CONDIZIONE.search(f)) or bool(re.search(r"\bse\s+sì:\s*$", prima, re.I))
                out.append((v[2], pulito(f.strip().rstrip(";")), cond))
    return out


def pdf_foglio(nome, cartella=FOGLI):
    return SORGENTI.get(nome) if cartella == FOGLI and nome in SORGENTI else cartella / f"{nome}.pdf"


def fogli_mancanti(vv, cartella=FOGLI):
    if not cartella.is_dir():
        return []
    return sorted({f for v in vv if not v[4] for f in v[7] if not pdf_foglio(f, cartella).is_file()})


def pulito(s):
    return s.replace("`", "")


def frase(s):
    p = re.split(r"(?<=[.;])\s", s, maxsplit=1)
    t = p[0].rstrip(";")
    t = t[:1].upper() + t[1:]
    return pulito(t), pulito(p[1]) if len(p) > 1 else ""


def commit():
    try:
        return subprocess.run(["git", "-C", str(RADICE), "log", "-1", "--format=%h"],
                              capture_output=True, text=True).stdout.strip() or "?"
    except OSError:
        return "?"


def sezioni(vv):
    aperte = [v for v in vv if not v[4]]
    mie = [v for v in aperte if v[5] != "Io"]
    return {
        "subito": next((v for v in mie if v[5] in ("Tu, ora", "Tu")), None),
        "fare": [v for v in mie if v[5] != "Tu, decisione"],
        "decidere": [v for v in mie if v[5] == "Tu, decisione"],
        "agente": [v for v in aperte if v[5] == "Io"],
        "fatte": [v for v in vv if v[4]],
    }


def fogli_aperti(vv):
    visti = []
    for v in sezioni(vv)["fare"] + sezioni(vv)["decidere"]:
        visti += [f for f in v[7] if f not in visti]
    return visti


def gia_fatti(con_parole=False):
    try:
        vv = json.loads(GIA_FATTI.read_text(encoding="utf-8"))["voci"]
    except (OSError, ValueError, KeyError):
        return []
    return [(d["voce"], d["fatto_il"], d.get("parole", [])) if con_parole else (d["voce"], d["fatto_il"]) for d in vv]


def fatte_nuove(fatte, gf):
    """Le voci fatte del registro che `gia-fatti.json` non elenca già: il 2026-12-18 la sezione «Già fatte» mostrava
    due volte Yveltal, la lista degli Alfa e il gate dei pacchetti, una dal file e una dal registro."""
    parole = [p.lower() for _, _, pp in gf for p in pp]
    return [v for v in fatte if not any(p in v[6].lower() for p in parole)]


def pagina(vv, quando, rif, intest=None, pagine=None):
    c = json.loads(TOKENS.read_text(encoding="utf-8"))["colori"]
    s = sezioni(vv)
    e = html.escape
    intest = intest or {}
    pagine = pagine or {}

    def foglio(f):
        dove = f", pagine {pagine[f][0]}-{pagine[f][1]} del PDF «{PDF[:-4]}»" if f in pagine else ", in fondo al PDF «Da fare»"
        return f'<div class="foglio">Foglio: «{e(f)}»{e(dove)}</div>'

    def voce(v):
        g, tit, n, _, _, att, corpo, ff = v
        t, dett = frase(corpo)
        badge = "" if att in ("Tu", "Tu, ora", "Tu, decisione") else f'<span class="chi">{e(att.lower())}</span>'
        d = f'<div class="dett">{e(dett)}</div>' if dett else ""
        return (f'<li><span class="box"></span><span class="n">{e(n)}</span><div><div class="t">{e(t)} {badge}</div>'
                f'{d}{"".join(foglio(f) for f in ff)}</div></li>')

    fare, gruppo = [], None
    for v in s["fare"]:
        if v[0] != gruppo:
            if gruppo:
                fare.append("</ul>")
            fare.append(f'<h3>{e(v[0])}. {e(v[1])}</h3><ul>')
            gruppo = v[0]
        fare.append(voce(v))
    fare.append("</ul>")
    subito = ""
    if s["subito"]:
        subito = f'<div class="ora"><div class="et">Adesso</div><div class="t">({e(s["subito"][2])}) {e(frase(s["subito"][6])[0])}</div></div>'
    avvisi = "".join(f'<div class="avviso"><b>{e(k)}.</b> {e(pulito(t))}</div>' for k, t in intest.items())
    agente = "".join(f"<li>({e(v[2])}) {e(frase(v[6])[0])}</li>" for v in s["agente"])
    agente += "".join(f"<li>({e(n)}, dentro la tua voce) {e(f)}</li>" for n, f, c in promesse(vv) if not c)
    agente += "".join(f"<li>({e(n)}, solo se decidi di sì) {e(f)}</li>" for n, f, c in promesse(vv) if c)
    agente = agente or "<li>niente</li>"
    gf = gia_fatti(con_parole=True)
    fatte = "".join(f"<li>{e(pulito(a))} <span class='data'>{e(b)}</span></li>" for a, b, _ in gf)
    fatte += "".join(f"<li>({e(v[2])}) {e(frase(v[6])[0])}</li>" for v in fatte_nuove(s["fatte"], gf))
    return f"""<!DOCTYPE html>
<html lang="it"><head><meta charset="utf-8"><title>{NOME}</title>
<style>
@page {{ size: A4; margin: 12mm; }}
* {{ -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
body {{ background:#{c['carta']}; color:#{c['inchiostro']}; font-family:"Zen Old Mincho", Georgia, serif; font-size:11pt; line-height:1.4; max-width:820px; margin:24px auto; padding:0 18px; }}
@media print {{ body {{ margin:0; max-width:none; padding:0; font-size:10pt; }} }}
h1, h2, h3 {{ font-family:"M PLUS Rounded 1c", "Segoe UI", sans-serif; color:#{c['rosso']}; margin:16px 0 6px; break-after:avoid; }}
h1 {{ font-size:22pt; margin-top:0; }} h2 {{ font-size:15pt; border-bottom:2px solid #{c['filetto']}; padding-bottom:3px; }} h3 {{ font-size:12pt; color:#{c['blu']}; }}
.meta {{ color:#{c['seppia']}; font-size:9.5pt; }}
.avviso {{ border:1.5px solid #{c['rosso']}; padding:6px 10px; margin:8px 0; font-size:10pt; }}
.ora {{ background:#{c['carta_scura']}; border-left:6px solid #{c['rosso']}; padding:10px 14px; margin:14px 0; }}
.ora .et {{ font-family:"M PLUS Rounded 1c", sans-serif; color:#{c['rosso']}; font-weight:800; text-transform:uppercase; font-size:9pt; }}
.ora .t {{ font-size:13pt; }}
ul {{ list-style:none; padding:0; margin:0; }}
li {{ display:flex; gap:8px; padding:5px 0; border-bottom:1px dotted #{c['filetto']}; break-inside:avoid; }}
.box {{ flex:none; width:12px; height:12px; border:1.5px solid #{c['inchiostro']}; margin-top:4px; }}
.n {{ flex:none; width:30px; font-family:"M PLUS Rounded 1c", sans-serif; color:#{c['seppia']}; }}
.dett {{ color:#{c['seppia']}; font-size:9pt; margin-top:2px; }}
.foglio {{ font-family:"M PLUS Rounded 1c", sans-serif; font-size:9pt; color:#{c['blu']}; margin-top:3px; }}
.chi {{ font-family:"M PLUS Rounded 1c", sans-serif; font-size:8.5pt; background:#{c['blu']}; color:#{c['carta']}; padding:0 6px; border-radius:8px; }}
.semplice li {{ display:list-item; list-style:disc; margin-left:18px; }}
.data {{ color:#{c['seppia']}; font-size:9pt; }}
</style></head><body>
<h1>Azioni manuali</h1>
<div class="meta">Aggiornato il {e(quando)} dal registro del progetto (commit {e(rif)}). Questa pagina e il PDF «Da fare» si riscrivono da soli a ogni chiusura: se la chat dice altro, vale questo.</div>
{avvisi}
{subito}
<h2>Da fare, in quest'ordine</h2>
{''.join(fare)}
<h2>Decisioni che aspettano te</h2>
<ul>{''.join(voce(v) for v in s['decidere'])}</ul>
<h2>Le faccio io</h2>
<ul class="semplice">{agente}</ul>
<h2>Già fatte: nessuno te le deve chiedere di nuovo</h2>
<ul class="semplice">{fatte}</ul>
</body></html>
"""


def cartella():
    d = os.environ.get("AZIONI_MANUALI_DIR")
    return Path(d) if d else Path.home() / "Desktop"


def headless():
    """Il chrome-headless-shell di Playwright, versione più alta; mai il Chrome di sistema."""
    base = os.environ.get("LOCALAPPDATA", "")
    trovati = glob.glob(os.path.join(base, "ms-playwright", "chromium_headless_shell-*",
                                     "chrome-headless-shell-win64", "chrome-headless-shell.exe"))
    trovati.sort(key=lambda p: int(re.search(r"shell-(\d+)", p).group(1)))
    return trovati[-1] if trovati else None


def stampa(exe, sorgente, uscita, tmp):
    Path(uscita).unlink(missing_ok=True)
    subprocess.run([exe, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--user-data-dir={tmp / 'profilo'}", f"--print-to-pdf={uscita}",
                    Path(sorgente).resolve().as_uri()],
                   capture_output=True, timeout=120, check=False)
    if not Path(uscita).is_file():
        raise RuntimeError("chrome-headless-shell non ha prodotto il PDF")


def scrivi_desktop(vv):
    dest = cartella()
    if not dest.is_dir():
        print(f"lista-priorita: cartella {dest} assente, pagina e PDF non scritti")
        return 0
    quando = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    rif = commit()
    intest = testa()
    s = sezioni(vv)
    html_dest = dest / f"{NOME}.html"
    exe = headless()
    fogli = fogli_aperti(vv) if FOGLI.is_dir() else []
    if not exe:
        html_dest.write_text(pagina(vv, quando, rif, intest), encoding="utf-8")
        print("lista-priorita: chrome-headless-shell assente (npx playwright install chromium-headless-shell), PDF non scritto")
        return 0
    from pypdf import PdfReader, PdfWriter
    tmp = Path(tempfile.mkdtemp(prefix="lista-priorita-"))
    try:
        pagine, n = {}, None
        for _ in range(3):  # i numeri di pagina dei fogli dipendono dalla lunghezza della lista
            h = tmp / "pagina.html"
            h.write_text(pagina(vv, quando, rif, intest, pagine), encoding="utf-8")
            stampa(exe, h, tmp / "lista.pdf", tmp)
            m = len(PdfReader(tmp / "lista.pdf").pages)
            if m == n:
                break
            n, pagine, inizio = m, {}, m + 1
            for f in fogli:
                k = len(PdfReader(pdf_foglio(f)).pages)
                pagine[f] = (inizio, inizio + k - 1)
                inizio += k
        w = PdfWriter()
        for p in PdfReader(tmp / "lista.pdf").pages:
            w.add_page(p)
        for f in fogli:
            for p in PdfReader(pdf_foglio(f)).pages:
                w.add_page(p)
        w.write(tmp / "finale.pdf")
        shutil.copyfile(tmp / "finale.pdf", dest / PDF)
        html_dest.write_text(pagina(vv, quando, rif, intest, pagine), encoding="utf-8")
        totale = len(w.pages)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"lista-priorita: scritti in {dest} la pagina e «{PDF}» ({n} pagine di lista, {len(fogli)} fogli, "
          f"{totale} pagine), {len(s['fare'])} da fare, {len(s['decidere'])} decisioni")
    return 0


def autotest():
    finto = ("Scadenza: domani.\nA. Prova. (1) Tu, ora: liberare. Dettaglio. [foglio: Lista] [agente: copia (9) vecchia] "
             "(2) Tu, decisione: scegliere. (3) Io: preparare.\n"
             "B. Altro. (4) FATTA: già fatta. [foglio: Vecchio] (5) senza etichetta.\n")
    vv = voci(finto)
    s = sezioni(vv)
    assert [v[2] for v in vv] == ["1", "2", "3", "4", "5"], "un (N) fra parentesi quadre è diventato una voce"
    assert [v[2] for v in s["fare"]] == ["1", "5"], s["fare"]
    assert [v[2] for v in s["decidere"]] == ["2"]
    assert [v[2] for v in s["agente"]] == ["3"]
    assert [v[2] for v in s["fatte"]] == ["4"]
    assert "copia" not in vv[0][6] and vv[0][7] == ["Lista"], vv[0]
    assert fogli_aperti(vv) == ["Lista"], "il foglio di una voce fatta resta nel PDF"
    assert problemi(vv) == ["(5) senza etichetta di chi agisce"], problemi(vv)
    assert problemi(voci(finto.replace("(5) senza", "(5) Tu: con"))) == []
    assert problemi(voci("A. X. (2) Tu: a. (1) Tu: b.\n")) == ["numero 1 dopo 2"]
    assert problemi(voci("A. X. (1) Tu: a. (1) Tu: b.\n")) == ["(1) ripetuto"]
    assert testa(finto) == {"Scadenza": "domani."}
    t = pagina(voci(finto.replace("(5) senza", "(5) Tu: con")), "oggi", "abc", testa(finto), {"Lista": (3, 4)})
    assert 'Adesso</div><div class="t">(1) Liberare.' in t and "già fatta" in t and "pagine 3-4" in t, t
    assert "domani." in t and "agente:" not in t
    pr = voci("A. X. (1) Tu, con l'agente: provare. Il foglio lo preparo io, con le riserve. (2) Io: lo faccio io. "
              "(3) FATTA: te lo do io.\n")
    assert promesse(pr) == [("1", "Il foglio lo preparo io, con le riserve.", False)], promesse(pr)
    assert "(1, dentro la tua voce) Il foglio lo preparo io" in pagina(pr, "oggi", "abc"), "la promessa non si vede"
    assert promesse(voci("A. X. (1) Tu: dai il tuo Pokémon io lo ricevo.\n")) == [], "falso positivo su «io»"
    # forme «da me» e futuro, audit del 2026-12-23 (voce 6 del registro)
    dm = voci("A. X. (1) Tu: prova con un Pokémon scelto da me. Poi il giro 23 rifatto da me. (2) Tu: il foglio "
              "lo preparerò domani. (3) Tu: mandami la foto. (4) Tu: me lo hai detto. (5) Tu: la saldatura non la faccio io.\n")
    assert [(n, c) for n, _, c in promesse(dm)] == [("1", False), ("1", False), ("2", False)], promesse(dm)
    dc = voci("A. X. (1) Tu, decisione: vuoi provare? Se sì: prova con un Pokémon scelto da me. "
              "(2) Tu: decidi. Se sì: lo faccio io.\n")
    assert [(n, c) for n, _, c in promesse(dc)] == [("1", True), ("2", True)], promesse(dc)
    assert "(1, solo se decidi di sì) Prova con un Pokémon scelto da me" in pagina(dc, "oggi", "abc").replace("prova", "Prova"), \
        "la promessa condizionata non si vede come tale"
    assert pdf_foglio("Codici QR") == SORGENTI["Codici QR"], "un foglio generato si legge da una copia"
    assert pdf_foglio("Codici QR", Path("x")) == Path("x") / "Codici QR.pdf"
    assert pdf_foglio("Coppie nel GTS") == FOGLI / "Coppie nel GTS.pdf"
    fv = voci("A. X. (1) FATTA: Yveltal ricevuto. (2) FATTA: altra cosa.\n")
    assert [v[2] for v in fatte_nuove(fv, [("Yveltal cromatico", "2026-12-10", ["Yveltal"])])] == ["2"], "doppione fra le fatte"
    print("lista-priorita: autotest superato, 21 prove")


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    if "--autotest" in sys.argv:
        autotest()
        return
    vv = voci()
    err = problemi(vv)
    if "--check" in sys.argv:
        if err:
            print("lista-priorita:", "; ".join(err))
            sys.exit(1)
        print(f"lista-priorita: {len(vv)} voci in {len({v[0] for v in vv})} gruppi, in sequenza, ognuna con chi agisce")
        return
    if "--desktop" in sys.argv:
        err += [f"foglio «{f}» assente in {FOGLI.relative_to(RADICE).as_posix()}" for f in fogli_mancanti(vv)]
        if err:
            print("lista-priorita: pagina e PDF non riscritti:", "; ".join(err))
            sys.exit(1)
        sys.exit(scrivi_desktop(vv))
    sys.stdout.reconfigure(encoding="utf-8")
    gruppo = None
    for g, titolo, n, prima, fatta, *_ in vv:
        if g != gruppo:
            print(f"\n{g}. {titolo}")
            gruppo = g
        print(f"  ({n}){' [FATTA]' if fatta else ''} {prima}")


if __name__ == "__main__":
    main()
