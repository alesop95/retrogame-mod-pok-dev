"""Quali gruppi ed esemplari delle copie sono davvero in HOME, per gli strumenti che misurano la copertura.

Perché esiste. Fino al 2026-11-25 `copertura-lotti.py`, `sfide-bank.py` e `fiocchi-e-sfere-prima-di-bank.py` leggevano un
giudizio fisso del 2026-11-04 e contavano in HOME i soli gruppi il cui nome comincia per «HOME»: restavano fuori GIAPPONE2,
RIDATA1, RIDATA2, DIAMANTE1, VERDEFOGLIA1 e ZAFFIRO1, e con ZAFFIRO1 il Training Ribbon. Lo stato di ogni gruppo sta in un
posto solo, `STATO_GRUPPO` di `stampa-collezione.py`, che si aggiorna al punto 18 di ogni giro; qui lo si legge da lì,
insieme alla regola degli esemplari che il gioco non lascia uscire (Pikachu Cosplay, doni di taglia totem).
"""
import importlib.util
import os

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
# il giudizio di tutte le copie dopo l'ultimo giro passato a HOME: si aggiorna al punto 18 di ogni giro
GIUDIZIO_CORRENTE = os.path.join(RADICE, "_notes", "lavoro", "giudizi-copie", "dopo-20261202-giro19.json")

_s = importlib.util.spec_from_file_location("stampa_collezione", os.path.join(QUI, "stampa-collezione.py"))
_sc = importlib.util.module_from_spec(_s)
_s.loader.exec_module(_sc)

GRUPPI_IN_HOME = frozenset(g for g, (_, testo) in _sc.STATO_GRUPPO.items() if testo == "in HOME")

# Simulazione di HOME dopo un giro non ancora passato (2026-12-07, L-025): con HOME_SIMULA_GIRO=GRUPPO=GIUDIZIO.json ogni
# strumento che legge HOME da qui vede anche gli esemplari di quel giudizio, come se il giro fosse già in HOME. Fino al
# 2026-12-07 la simulazione si faceva cambiando a mano queste righe e ripristinandole, che è il passo che si dimentica.
# Con HOME_SIMULA_LIBERATI=1 la simulazione toglie anche i vecchi dell'elenco da liberare (sostituzioni-ridata.json), che
# il proprietario libera prima del giro. Le misure C# che leggono le copie intere non vedono questa sottrazione: i 996
# vecchi hanno un sostituto identico salvo la data, tranne quattro che cambiano gioco perché la data vecchia era
# anteriore all'uscita di Rubino Omega (verificato il 2026-12-07).
_SIMULA = os.environ.get("HOME_SIMULA_GIRO", "")
if _SIMULA:
    import json as _json
    import tempfile as _tempfile
    _gruppo, _, _percorso = _SIMULA.partition("=")
    if not _gruppo or not os.path.isfile(_percorso):
        raise SystemExit("HOME_SIMULA_GIRO vuole GRUPPO=percorso del giudizio: %r" % _SIMULA)
    _base = _json.load(open(GIUDIZIO_CORRENTE, encoding="utf-8"))["copie"]
    _giro = [dict(c, gruppo=_gruppo) for c in _json.load(open(_percorso, encoding="utf-8"))["copie"]]
    if os.environ.get("HOME_SIMULA_LIBERATI") == "1":
        _via = {(x["gruppo_vecchio"], x["box_vecchio"], x["posto_vecchio"], x["impronta_vecchia"]) for x in _json.load(open(
            os.path.join(RADICE, "pokedex-home-completo", "data", "sostituzioni-ridata.json"), encoding="utf-8"))}
        _base = [dict(c, esemplari=[x for x in c["esemplari"] if (c["gruppo"], x["box"], x["posto"], x["impronta"]) not in _via])
                 for c in _base]
    # Con HOME_SIMULA_TOLTI=percorso.json (2026-12-10) la simulazione toglie anche gli esemplari elencati, ciascuno come
    # [gruppo, box, posto, impronta], con il gruppo del giro simulato per quelli del giro: serve a provare che liberare o
    # parcheggiare le copie secondarie di `tools/censimento-parcheggio.py` non sposta il verdetto prima di Bank.
    _tolti_p = os.environ.get("HOME_SIMULA_TOLTI", "")
    if _tolti_p:
        _tolti = {tuple(t) for t in _json.load(open(_tolti_p, encoding="utf-8"))}
        _base, _giro = ([dict(c, esemplari=[x for x in c["esemplari"] if (c["gruppo"], x["box"], x["posto"], x["impronta"]) not in _tolti])
                         for c in l] for l in (_base, _giro))
    # un file solo per simulazione, sovrascritto a ogni lancio: i sottoprocessi degli strumenti lo rifanno identico
    import hashlib as _hashlib
    _chiave = _hashlib.sha256((_SIMULA + os.environ.get("HOME_SIMULA_LIBERATI", "") + os.environ.get("HOME_SIMULA_TOLTI", "")).encode("utf-8")).hexdigest()[:12]
    GIUDIZIO_CORRENTE = os.path.join(_tempfile.gettempdir(), "home-simulata-%s.json" % _chiave)
    with open(GIUDIZIO_CORRENTE, "w", encoding="utf-8") as _f:
        _json.dump({"copie": _base + _giro}, _f, ensure_ascii=False)
    GRUPPI_IN_HOME = GRUPPI_IN_HOME | {_gruppo}


def in_home(gruppo, esemplare):
    """Vero se l'esemplare di quel gruppo è passato a HOME."""
    return gruppo in GRUPPI_IN_HOME and _sc.resta_in_console(esemplare) is None and not _sc.da_scambiare(gruppo, esemplare)


def esemplari_in_home(copie):
    """Gli esemplari in HOME di un elenco di copie di `tools/pkhex-elenco-copie`, con il gruppo accanto."""
    return [(c["gruppo"], x) for c in copie for x in c["esemplari"] if in_home(c["gruppo"], x)]
