#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera le note meccaniche di `brain/` e allarga il vault Obsidian del progetto.

Perché esiste. Il 2026-11-30 il proprietario ha guardato il grafo del vault di Obsidian e non ci ha
capito niente: il vault collegava soltanto memoria, contesto e `docs/`, i documenti si citano fra
loro con percorsi fra apici inversi, che Obsidian non legge come collegamenti, e il grafo era un
groviglio di nodi senza nome con un anello di orfani. Ha chiesto un vault che sia un cervello su
cui ragionare (ADR-153). La risposta è la cartella `brain/`, poche note dense e
collegate fra loro, scritte a mano per ciò che richiede sintesi; questo strumento scrive quelle
che si ricavano per costruzione da un registro, così che non invecchino. Dal 2026-11-30 la
cartella è locale e non si versiona (ADR-154): è il cervello di questo agente, non il progetto;
in un clone `--check` non trova `brain/` e non ha niente da controllare.

    brain/giri-verso-home.md   dalla ROADMAP: i passi da fare dalla prima sezione «La roadmap al», che prevale,
                               e lo storico dei giri in HOME dalla sezione del 2026-11-07
    brain/decisioni.md         dai titoli degli ADR in .claude/memory/decisions.md
    brain/strumenti.md         dalla prima riga del docstring di ogni tools/*.py
    brain/fonti.md             dai registri delle fonti che gli hook ricontrollano a ogni apertura

E porta il vault oltre ciò che fa `vault-progetto.py` del template, che collega soltanto memoria,
contesto e docs: aggiunge i collegamenti a `brain/` e alle cartelle dei sottoprogetti, con lo
stesso nome che hanno nel repository, così che un collegamento scritto in una nota valga uguale
nel vault; scrive i gruppi di colore del grafo per area e nasconde dal grafo gli archivi.

Uso:
    python tools/brain.py genera [--forza]
    python tools/brain.py --check
    python tools/brain.py --autotest
    python tools/brain.py vault [--cartella _vault<nome del progetto>]
    python tools/brain.py misura

`--check` esce con 1 se una delle quattro note generate non coincide con ciò che i registri dicono, o se
un collegamento fra doppie quadre di una nota del cervello o della pagina di un sottoprogetto
(`<cartella>/<cartella>.md`, la nota di cartella), non porta a nessuna nota del vault. Stampa inoltre, come
avviso che non blocca, le righe delle note scritte a mano che portano uno stato datato («Stato al ...», o una
data seguita da «HOME conta» o «HOME a» con un numero), che le note dichiarano di non tenere.
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import re
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RADICE / "tools"))
import rigenera_sicuro  # noqa: E402
import subprocess  # noqa: E402

# Dal 2026-12-23 (ADR-169) le note stanno dentro il vault di Obsidian, che è il second brain del progetto: prima
# stavano in `brain/` alla radice, collegata nel vault, e il proprietario ha giudicato ridondanti le due cartelle.
VAULT = RADICE / ("_vault" + RADICE.name)
CERVELLO = VAULT / "brain"
TESTA = "> Nota generata da `tools/brain.py`: non si scrive a mano, si rigenera con `python tools/brain.py genera`.\n"

# Le cartelle che il vault mostra oltre a memoria, contesto e docs, con il nome che hanno nel repository.
CARTELLE_VAULT = [
    "pokedex-home-completo", "gba-save-extraction-smeraldo", "recreate-pokemon-distributions-events",
    "pokemon-gen12-gen3-bridge-original-hardware", "3ds-related", "switch-modding", "poke-ace",
    "cart-battery-restoration", "generation-from-switch", "poke-automation-study", "gba-switch-pokemon-trading",
]
# Gruppi di colore del grafo: il primo che corrisponde vince, quindi le note del cervello vengono prima.
COLORI = [
    ("path:brain", 0xE8A33D), ("path:memoria", 0xD9534F), ("path:contesto", 0xC678DD),
    ("path:pokedex-home-completo", 0x61AFEF),
    ("path:gba-save-extraction-smeraldo", 0x98C379), ("path:recreate-pokemon-distributions-events", 0xE5C07B),
    ("path:docs", 0x56B6C2),
]
IGNORATI = ["memoria/archivio/", "contesto/archivio/", "pokedex-home-completo/data/", "gba-save-extraction-smeraldo/tools/",
            "docs/mappa-fonti/", "pokedex-home-completo/pedigree/"]


def leggi(p: Path) -> str:
    return p.read_text(encoding="utf-8-sig").replace("\r\n", "\n")


def ancora_sicura(titolo: str) -> bool:
    return not any(c in titolo for c in "#|^[]")


TITOLO_ROADMAP = re.compile(r"^## La roadmap al .*$", re.M)


def gruppi_in_home() -> frozenset:
    """I gruppi «in HOME» di `STATO_GRUPPO` di `stampa-collezione.py`, la fonte che il punto 18 di ogni giro aggiorna.

    Si legge da lì e non da `in_home.py`, che sotto `HOME_SIMULA_GIRO` aggiunge il gruppo simulato."""
    spec = importlib.util.spec_from_file_location("stampa_collezione", RADICE / "tools" / "stampa-collezione.py")
    sc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(sc)
    return frozenset(g for g, (_, t) in sc.STATO_GRUPPO.items() if t == "in HOME")


def nota_giri() -> str:
    """Due tabelle: lo storico dei giri passati in HOME e i passi ancora da fare.

    Fino al 2026-12-23 la nota leggeva soltanto la sezione «La roadmap al 2026-11-07», chiamata «corrente» quando la
    ROADMAP ne aveva già una più recente che prevaleva: la nota portava il giro 20 «in preparazione» con 2 Pokémon, non
    aveva i giri 21-24, e `--check` la dava allineata perché confrontava con la stessa sezione superata. Ora lo storico
    viene da quella sezione, con i soli giri il cui gruppo è «in HOME», e i passi da fare dalla prima sezione «La
    roadmap al» del file, che è quella che prevale; se la sua tabella cambia forma lo strumento si ferma invece di
    ignorarla. I totali di HOME attesi non si copiano: la loro sola fonte è il gruppo A del registro delle pendenze."""
    testo = leggi(RADICE / "pokedex-home-completo" / "ROADMAP.md")
    titoli = list(TITOLO_ROADMAP.finditer(testo))
    if not titoli:
        raise SystemExit("ROADMAP.md: non trovo nessuna sezione «La roadmap al»")
    prima = re.search(r"^## La roadmap al .*?(?=^## |\Z)", testo[titoli[0].start():], re.S | re.M).group(0)
    passi = []
    for riga in prima.splitlines():
        celle = [c.strip() for c in riga.strip().strip("|").split("|")]
        if len(celle) != 5 or not re.fullmatch(r"\d+[a-z]?", celle[0]):
            continue
        ordine, cosa, chi = celle[0], celle[1], celle[2]
        # la cella si taglia alla prima parentesi, al primo punto e virgola o al primo marcatore di stato in maiuscolo
        # («, PRONTI il ...»): lo stato del passo sta nel registro, non qui
        cosa_breve = re.split(r"[(;]|,\s+[A-ZÀ-Ý]{3,}\b", cosa, maxsplit=1)[0].strip().rstrip(",:").replace("`", "")
        passi.append("| %s | %s | %s |" % (ordine, cosa_breve, chi))
    if not passi:
        raise SystemExit("ROADMAP.md: la tabella dei passi della sezione che prevale (%s) è vuota o ha cambiato forma"
                         % titoli[0].group(0)[3:].strip())
    sezione = re.search(r"^## La roadmap al 2026-11-07.*?(?=^## |\Z)", testo, re.S | re.M)
    if not sezione:
        raise SystemExit("ROADMAP.md: non trovo la sezione storica dei giri «La roadmap al 2026-11-07»")
    in_home = gruppi_in_home()
    righe = []
    for riga in sezione.group(0).splitlines():
        celle = [c.strip() for c in riga.strip().strip("|").split("|")]
        if len(celle) != 8 or not celle[0].isdigit():
            continue
        giro, gruppo, _copia, gioco, esemplari, conformi, stato, dopo = celle
        if gruppo not in in_home:
            continue
        m = re.search(r"in HOME dal \d{4}-\d{2}-\d{2}", stato)
        stato_breve = m.group(0) if m else "in HOME"
        ped = RADICE / "pokedex-home-completo" / "pedigree" / (gruppo + ".md")
        gruppo_c = r"[[pokedex-home-completo/pedigree/%s\|%s]]" % (gruppo, gruppo) if ped.is_file() else gruppo
        dopo_breve = re.split(r"[,;(]", dopo, maxsplit=1)[0].strip()
        righe.append("| %s | %s | %s | %s | %s | %s | %s |" % (giro, gruppo_c, gioco, esemplari, conformi, stato_breve, dopo_breve))
    if not righe:
        raise SystemExit("ROADMAP.md: la tabella storica dei giri è vuota o ha cambiato forma")
    return (
        "# Giri verso HOME\n\n" + TESTA + "\n"
        "Ogni giro è una copia di salvataggio di Rubino Omega o di Ultraluna riempita di esemplari controllati, che il proprietario porta con Bank in [[servizi-nintendo|HOME]]. La fonte è [[pokedex-home-completo/ROADMAP|ROADMAP]], con la procedura di ogni giro in [[pokedex-home-completo/RUNBOOK-PASSO-2|RUNBOOK-PASSO-2]]. Il contesto sta in [[catena-verso-home]] e nel README del fuoco, [[pokedex-home-completo]].\n\n"
        "## I passi ancora da fare\n\n"
        "Dalla prima sezione «La roadmap al» della ROADMAP, che prevale sulle altre (%s). I totali di HOME attesi dopo ogni passo, i posti liberi e lo stato di ciascun passo non si copiano qui, perché cambiano a ogni foto: la loro sola fonte è il gruppo A, voci (1)-(6), del registro [[memoria/pending|pending]].\n\n"
        "| Ordine | Che cosa | Chi |\n|---|---|---|\n" % titoli[0].group(0)[3:].strip()
        + "\n".join(passi) + "\n\n"
        "## I giri già passati in HOME, come storico\n\n"
        "Dalla sezione «La roadmap al 2026-11-07» della ROADMAP, con i soli giri il cui gruppo è «in HOME» in `STATO_GRUPPO` di `tools/stampa-collezione.py`. L'ultima colonna è il totale di HOME di allora, superato dai movimenti successivi. Il gruppo apre il pedigree del giro quando esiste.\n\n"
        "| Giro | Gruppo | Gioco | Esemplari | Conformi | Stato | HOME dopo il giro, allora |\n|---|---|---|---|---|---|---|\n"
        + "\n".join(righe) + "\n"
    )


def nota_decisioni() -> str:
    testo = leggi(RADICE / ".claude" / "memory" / "decisions.md")
    voci = []
    for m in re.finditer(r"^## (ADR-(\d{3}))[: ]\s*(.*)$", testo, re.M):
        intera, sigla, titolo = m.group(0)[3:], m.group(1), m.group(3).strip()
        link = "[[memoria/decisions#%s|%s]]" % (intera, sigla) if ancora_sicura(intera) else "[[memoria/decisions|%s]]" % sigla
        voci.append((int(m.group(2)), "- %s %s" % (link, titolo)))
    voci.sort(reverse=True)
    return (
        "# Decisioni\n\n" + TESTA + "\n"
        "L'indice degli ADR del registro [[memoria/decisions|decisions]], dal più recente. Il registro è append-only e porta il perché di ciascuna; le note del cervello citano gli ADR per numero, e da qui si arriva al testo.\n\n"
        "Le decisioni sono %d.\n\n" % len(voci)
        + "\n".join(v for _, v in voci) + "\n"
    )


def prima_riga_docstring(p: Path) -> str:
    try:
        testo = leggi(p)
    except UnicodeDecodeError:
        return ""
    m = re.search(r'^(?:#.*\n|\s*\n)*(?:"""|\'\'\')\s*(.+)', testo)
    return m.group(1).strip().rstrip('"').strip() if m else ""


def accenti(testo: str) -> str:
    """Gli accenti scritti con l'apostrofo nei docstring ASCII, convertiti con le regole di fix-accents.py."""
    spec = importlib.util.spec_from_file_location("fix_accents", RADICE / "tools" / "fix-accents.py")
    fa = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(fa)
    from collections import Counter
    return fa.converti_prosa(testo, Counter(), Counter(), Counter())


def nota_strumenti() -> str:
    voci = []
    for p in sorted((RADICE / "tools").glob("*.py")):
        if p.name.startswith("_"):
            continue
        voci.append("| `%s` | %s |" % (p.name, accenti(prima_riga_docstring(p)).replace("|", "/") or "senza docstring"))
    altri = sorted(p.name for p in (RADICE / "tools").iterdir() if p.is_file() and p.suffix in (".ps1", ".sh"))
    return (
        "# Strumenti\n\n" + TESTA + "\n"
        "Gli strumenti deterministici del progetto, uno per misura riproducibile. Ogni file dice in testa perché esiste e come si usa; qui c'è la prima riga di ciascuno, per trovarlo. Il racconto di che cosa fanno e di che cosa hanno misurato sta in [[docs/22-strumenti|22-strumenti]], e quelli che `chiudi` lancia a ogni commit sono in `tools/controlli-progetto.txt`.\n\n"
        "| Strumento | Che cosa fa |\n|---|---|\n" + "\n".join(voci) + "\n\n"
        "Gli strumenti in PowerShell e in Bash sono %d: %s. Gli strumenti in C# che leggono i salvataggi con PKHeX stanno nelle sottocartelle `tools/pkhex-*`.\n" % (len(altri), ", ".join("`%s`" % a for a in altri))
        + attrezzi_del_template()
    )


def prima_frase(testo: str) -> str:
    testo = " ".join(testo.split())
    m = re.match(r"(.+?[.!?])(\s|$)", testo)
    return (m.group(1) if m else testo).replace("|", "/")


def pacchetti_del_progetto() -> tuple[list, list]:
    """Adottati e presenti secondo verifica-pacchetti.py del template, che è la fonte di quel conto."""
    strumento = RADICE / ".claude" / "templates" / "tools" / "verifica-pacchetti.py"
    if not strumento.is_file():
        return [], []
    uscita = subprocess.run([sys.executable, str(strumento), "--riepilogo", "--progetto", str(RADICE), "--template", str(RADICE)],
                            capture_output=True, text=True, encoding="utf-8", errors="replace").stdout
    def elenco(prefisso):
        for riga in uscita.splitlines():
            if riga.startswith(prefisso):
                coda = riga[len(prefisso):].strip().rstrip(".")
                return [] if coda.startswith("nessuno") else [x.strip() for x in coda.split(",") if x.strip()]
        return []
    return elenco("Pacchetti adottati:"), elenco("Pacchetti presenti ma mai registrati:")


def descrizione_skill(testo: str) -> str:
    """Il campo description del front matter di una SKILL.md, in linea o a blocco (> o |)."""
    righe = testo.split("\n")
    for i, r in enumerate(righe):
        if r.startswith("description:"):
            valore = r[len("description:"):].strip()
            if valore and valore not in (">", "|", ">-", "|-"):
                return valore.strip("'\"")
            blocco = []
            for seguente in righe[i + 1:]:
                if seguente.startswith((" ", "\t")):
                    blocco.append(seguente.strip())
                else:
                    break
            return " ".join(blocco)
    return ""


def attrezzi_del_template() -> str:
    """I pacchetti del template presenti nel progetto e le skill invocabili, letti dai loro file a ogni rigenerazione."""
    adottati, presenti = pacchetti_del_progetto()
    righe = []
    for nome in sorted(set(adottati) | set(presenti)):
        readme = RADICE / ".claude" / "templates" / nome / "README.md"
        testo = leggi(readme) if readme.is_file() else ""
        m = (re.search(r"readme-summary:\s*(.+?)\s*-->", testo) or re.search(r"^> (.+)$", testo, re.M)
             or re.search(r"^([A-Za-zÀ-ÿ`].{40,})$", testo, re.M))
        stato = "adottato" if nome in adottati else "presente, non ancora deciso dal gate"
        righe.append("| `%s` | %s | %s |" % (nome, stato, prima_frase(m.group(1)) if m else "senza riassunto"))
    skill = []
    for p in sorted((RADICE / ".claude" / "skills").glob("*/SKILL.md")):
        skill.append("| `%s` | %s |" % (p.parent.name, prima_frase(descrizione_skill(leggi(p))) or "senza descrizione"))
    return (
        "\n## Gli attrezzi del template\n\n"
        "Il progetto è istanziato dal template, che porta con le sue passate pacchetti e skill. Questa sezione si rigenera da ciò che c'è adesso in `.claude/templates/` e in `.claude/skills/`, quindi dopo ogni passata del template `python tools/brain.py genera` la tiene vera. Un pacchetto presente non è un pacchetto adottato: si adotta quello che serve a questo progetto, al gate dei pacchetti.\n\n"
        "| Pacchetto | Stato | Che cosa fa |\n|---|---|---|\n" + ("\n".join(righe) or "| nessuno | | |") + "\n\n"
        "| Skill | Che cosa fa |\n|---|---|\n" + "\n".join(skill) + "\n"
    )


def nota_fonti() -> str:
    """Le fonti che gli hook ricontrollano a ogni apertura, dai loro registri, e la regola per tutte le altre."""
    dati = RADICE / "pokedex-home-completo" / "data"
    vive = json.loads(leggi(dati / "fonti-sorvegliate.json"))
    eventi = json.loads(leggi(dati / "controllo-eventi.json"))
    righe_url = sum(1 for r in leggi(RADICE / "SOURCES.md").splitlines() if r.startswith("|") and "http" in r)
    cella = lambda s: str(s).replace("|", "/").replace("\n", " ")
    sorv = ["| %s | %s | %s |" % (cella(x["nome"]), cella(x.get("serve", "")), cella(x.get("censito", "")))
            for x in vive["sorvegliate"]]
    non = ["| %s | %s |" % (cella(x["nome"]), cella(x.get("motivo", ""))) for x in vive["non_sorvegliate"]]
    return (
        "# Fonti\n\n" + TESTA + "\n"
        "Il registro di tutte le fonti lette è `SOURCES.md` alla radice, con %d righe che portano un indirizzo; la mappa che le lega ai documenti è in `docs/mappa-fonti/`. Una fonte che non cambia, come un video, un post o un commit fissato, si legge una volta e il fatto si scrive con la data di lettura. Una fonte che cambia, come una pagina di wiki, un foglio o un repository, si ricontrolla da sola soltanto se un fatto su cui poggia un lotto o una decisione può invecchiare: allora entra in uno dei due registri qui sotto, e gli hook di apertura della sessione dicono se è cambiata. Le altre fonti vive del registro sono lette per un fatto datato e non si sorvegliano; se un fatto nuovo comincia a dipendere da una di loro, la si aggiunge a `pokedex-home-completo/data/fonti-sorvegliate.json` nel giro in cui succede.\n\n"
        "## Gli eventi, con `tools/controlla-eventi-nuovi.py`\n\n"
        "A ogni apertura guarda cinque fonti e confronta con lo stato in `pokedex-home-completo/data/controllo-eventi.json`: il repository `projectpokemon/EventsGallery`, la libreria `kwsch/PKHeX` (clone locale e ultima release), le %d liste di distribuzioni di Bulbapedia raggiunte dall'indice «List of event Pokémon distributions», le notizie di Serebii e i doni di HOME su Serebii. Dopo aver letto le novità si segna con `--segna`. Le decisioni che ne dipendono sono in [[provenienza-ed-eventi]].\n\n"
        "## Le fonti dei lotti di Bank, con `tools/controlla-fonti-vive.py`\n\n"
        "Sono %d, nel registro `pokedex-home-completo/data/fonti-sorvegliate.json`; per ciascuna il controllo confronta la revisione, l'HEAD del repository, l'impronta del foglio o della pagina, e il post. Dopo aver riletto una fonte cambiata si segna con `--segna`.\n\n"
        "| Fonte | Serve a | Censita |\n|---|---|---|\n%s\n\n"
        "## Vive, ma dichiarate non sorvegliate\n\n"
        "Sono %d, nello stesso registro, ciascuna con il motivo e con il modo in cui si controlla a mano.\n\n"
        "| Fonte | Perché non si sorveglia |\n|---|---|\n%s\n"
        % (righe_url, len(eventi.get("bulbapedia", {})), len(vive["sorvegliate"]), "\n".join(sorv), len(non), "\n".join(non))
    )


GENERATE = {"giri-verso-home.md": nota_giri, "decisioni.md": nota_decisioni, "strumenti.md": nota_strumenti,
            "fonti.md": nota_fonti}


def genera(forza: bool) -> int:
    CERVELLO.mkdir(exist_ok=True)
    esito = 0
    for nome, f in GENERATE.items():
        esito |= rigenera_sicuro.scrivi(str(CERVELLO / nome), f(), schema=r"^#{1,6} ", forza=forza)
        print("scritta brain/%s" % nome)
    return esito


def file_del_vault() -> list[str]:
    """I percorsi delle note come li vede il vault, senza estensione: memoria e contesto rinominati."""
    radici = [("memoria", RADICE / ".claude" / "memory"), ("contesto", RADICE / ".claude" / "context"), ("docs", RADICE / "docs")]
    radici += [("brain", CERVELLO)] + [(n, RADICE / n) for n in CARTELLE_VAULT]
    # Le cartelle che cominciano con un punto, come .pytest_cache, Obsidian non le mostra: fino al 2026-12-23 `misura`
    # contava fra i nodi e fra gli orfani il README di una cache di pytest. Il filtro guarda il percorso relativo alla
    # radice di ciascuna area, così .claude/memory e .claude/context restano dentro.
    visti = []
    for nome, cartella in radici:
        if cartella.is_dir():
            for p in cartella.rglob("*.md"):
                r = p.relative_to(cartella)
                if not any(x.startswith(".") for x in r.parts):
                    visti.append(nome + "/" + r.with_suffix("").as_posix())
    return visti


def collegamenti_rotti() -> list[str]:
    note = file_del_vault()
    minuscole = [n.casefold() for n in note]
    rotti = []
    readme = [RADICE / c / (c + ".md") for c in CARTELLE_VAULT if (RADICE / c / (c + ".md")).is_file()]
    for p in sorted(CERVELLO.rglob("*.md")) + readme:
        for m in re.finditer(r"\[\[([^\]|#\\]+)", leggi(p)):
            bersaglio = m.group(1).strip().removesuffix(".md").casefold()
            if not any(n == bersaglio or n.endswith("/" + bersaglio) for n in minuscole):
                rotti.append("%s: [[%s]]" % (p.relative_to(RADICE).as_posix(), m.group(1)))
    return rotti


def controlla() -> int:
    if not CERVELLO.is_dir():
        print("brain: la cartella non c'è (è locale, ADR-154): niente da controllare")
        return 0
    diversi = [n for n, f in GENERATE.items() if not (CERVELLO / n).is_file() or leggi(CERVELLO / n) != f()]
    for n in diversi:
        print("disallineata brain/%s: python tools/brain.py genera" % n)
    if not diversi:
        print("brain: le %d note generate coincidono con i registri" % len(GENERATE))
    rotti = collegamenti_rotti()
    for r in rotti:
        print("collegamento che non porta a niente in %s" % r)
    if not rotti:
        print("brain: tutti i collegamenti delle note portano a una nota del vault")
    for a in stato_nelle_note_a_mano():
        print("avviso, stato corrente in una nota scritta a mano (le note rimandano all'indice per lo stato): %s" % a)
    return 1 if diversi or rotti else 0


# Lo stato corrente scritto dove le note dichiarano di non scriverlo: «Stato al 2026-11-30», oppure una data seguita a
# breve da «HOME conta 8554» o «HOME a 8554». Non guarda l'età della riga: una riga così è fuori posto anche se è di ieri.
STATO_A_MANO = re.compile(r"[Ss]tato al \d{4}-\d{2}-\d{2}|\b[Aa]l \d{4}-\d{2}-\d{2}\b.{0,120}?\bHOME (?:conta|a) \d")


def stato_nelle_note_a_mano() -> list[str]:
    """Le righe delle note di brain/ non generate che portano uno stato datato; avviso che non blocca (2026-12-23).

    Le note scritte a mano tengono la conoscenza che dura e rimandano a memoria/index per lo stato. Fino al 2026-12-23
    `--check` guardava soltanto le note generate, e sei righe ferme al 2026-11-30 («HOME a 8554, il giro 18 è pronto»)
    passavano mentre l'indice era già oltre il giro 22. Il controllo non ferma `chiudi`: la correzione è togliere la
    riga e lasciare il rimando, che è un giudizio sul testo e non una regola meccanica."""
    trovate = []
    for p in sorted(CERVELLO.rglob("*.md")):
        if p.name in GENERATE:
            continue
        for n, riga in enumerate(leggi(p).splitlines(), 1):
            m = STATO_A_MANO.search(riga)
            if m:
                trovate.append("%s:%d «%s»" % (p.relative_to(RADICE).as_posix(), n, m.group(0)[:80]))
    return trovate


def autotest() -> int:
    casi = [
        ("Stato al 2026-11-30: HOME a 8554, il giro 18 è pronto.", True),
        ("Al 2026-11-30 HOME conta 8554 esemplari e il giro 18 è pronto.", True),
        ("Lo stato al 2026-11-30 era questo, e HOME conta 8554 esemplari.", True),
        ("Lo stato corrente non si scrive qui: sta in [[memoria/index]].", False),
        ("ADR-134, deciso il 2026-11-17, vale finché Bank non chiude.", False),
    ]
    falliti = [t for t, atteso in casi if bool(STATO_A_MANO.search(t)) != atteso]
    for t in falliti:
        print("brain: autotest FALLITO su «%s»" % t)
    sezione = "## La roadmap al 2099-01-01\n\n| A | B |\n|---|---|\n| 1 | x |\n"
    titoli = list(TITOLO_ROADMAP.finditer(sezione + "\n## La roadmap al 2026-11-07\n"))
    if titoli[0].group(0) != "## La roadmap al 2099-01-01":
        falliti.append("la prima sezione «La roadmap al» è quella che prevale")
        print("brain: autotest FALLITO: la prima sezione non è quella letta")
    print("brain: autotest %s (%d casi)" % ("verde" if not falliti else "rosso", len(casi) + 1))
    return 1 if falliti else 0


def vault(cartella: str) -> int:
    spec = importlib.util.spec_from_file_location("vault_progetto", RADICE / "tools" / "vault-progetto.py")
    vp = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(vp)
    v = RADICE / cartella
    if not (v / ".obsidian").is_dir():
        raise SystemExit("%s non è un vault: prima python tools/vault-progetto.py crea" % cartella)
    for nome in CARTELLE_VAULT:
        bersaglio, link = RADICE / nome, v / nome
        if not bersaglio.is_dir():
            print("saltato %s: non esiste" % nome)
        elif link.exists() or vp.e_collegamento(link):
            print("già presente %s" % nome)
        else:
            vp.collega(link, bersaglio.resolve())
            print("collegato %s" % nome)
    conf = v / ".obsidian"
    grafo = vp.leggi_json(conf / "graph.json", {}) or {}
    grafo["colorGroups"] = [{"query": q, "color": {"a": 1, "rgb": c}} for q, c in COLORI]
    grafo.update({"showOrphans": False, "textFadeMultiplier": -1.5, "showArrow": True, "hideUnresolved": True})
    vp.scrivi_json(conf / "graph.json", grafo)
    app = vp.leggi_json(conf / "app.json", {}) or {}
    app["userIgnoreFilters"] = sorted(set(app.get("userIgnoreFilters", [])) | set(IGNORATI))
    vp.scrivi_json(conf / "app.json", app)
    ws = conf / "workspace.json"
    print("grafo: %d gruppi di colore, orfani nascosti, nomi visibili; ignorati: %s" % (len(COLORI), ", ".join(IGNORATI)))
    if ws.is_file():
        print("aprire in Obsidian la nota brain/INIZIO.md come pagina iniziale")
    return 0


def misura() -> int:
    """Nodi, archi e orfani del grafo del vault, come li conta Obsidian: note visibili, collegamenti che si risolvono."""
    note = [n for n in file_del_vault() if not any((n + "/").startswith(i) for i in IGNORATI)]
    minuscole = {n.casefold(): n for n in note}
    def risolvi(b):
        b = b.strip().removesuffix(".md").casefold()
        if b in minuscole:
            return minuscole[b]
        trovati = [v for k, v in minuscole.items() if k.endswith("/" + b)]
        return trovati[0] if len(trovati) == 1 else None
    vero = {"memoria": RADICE / ".claude" / "memory", "contesto": RADICE / ".claude" / "context", "brain": CERVELLO}
    archi = set()
    for n in note:
        testa, _, coda = n.partition("/")
        p = (vero.get(testa, RADICE / testa) / coda).with_suffix(".md")
        testo = leggi(p)
        cartella = n.rsplit("/", 1)[0]
        for m in re.finditer(r"\[\[([^\]|#\\]+)", testo):
            r = risolvi(m.group(1))
            if r and r != n:
                archi.add((n, r))
        for m in re.finditer(r"\]\(([^)#\s]+\.md)", testo):
            r = risolvi((cartella + "/" + m.group(1)) if not m.group(1).startswith("/") else m.group(1))
            r = r or risolvi(m.group(1).rsplit("/", 1)[-1])
            if r and r != n:
                archi.add((n, r))
    toccati = {a for a, _ in archi} | {b for _, b in archi}
    orfani = [n for n in note if n not in toccati]
    per_area = {}
    for n in note:
        per_area[n.split("/")[0]] = per_area.get(n.split("/")[0], 0) + 1
    print("nodi %d, archi %d, orfani %d" % (len(note), len(archi), len(orfani)))
    print("per area: " + ", ".join("%s %d" % kv for kv in sorted(per_area.items(), key=lambda kv: -kv[1])))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("comando", nargs="?", choices=["genera", "vault", "misura"])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--autotest", action="store_true")
    ap.add_argument("--forza", action="store_true")
    ap.add_argument("--cartella", default="_vault" + RADICE.name)
    a = ap.parse_args()
    if a.autotest:
        return autotest()
    if a.check:
        return controlla()
    if a.comando == "genera":
        return genera(a.forza)
    if a.comando == "misura":
        return misura()
    if a.comando == "vault":
        return vault(a.cartella)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
