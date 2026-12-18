"""Si ferma se un file di testo tracciato contiene un carattere di controllo.

Perché esiste. `rules/chat-non-e-memoria.md` dice che una barra rovesciata seguita da b, n, r o da cifre, scritta da
uno script, arriva sul disco come carattere di controllo senza che niente lo segnali, e che il presidio è
`tools/check-eol.py`. In questo progetto quello strumento non gira: sta solo in `.claude/templates/tools/`, e copiato in
`tools/` fermerebbe `chiudi` su `.claude/memory/archivio/index-fino-al-2026-11-20.md`, che ha fini riga miste già nella
storia ed è una copia identica byte per byte che non si normalizza. Il 2026-12-18 una modifica da riga di comando a
`tools/lista-priorita.py` ha scritto due caratteri U+0008 al posto di `\\b` in un'espressione regolare, visti solo
rileggendo i byte: questo controllo fa la metà del presidio che riguarda quel guasto, su tutti i file tracciati, archivio
compreso, perché in nessun file di testo del progetto un carattere di controllo è legittimo.

Conta come carattere di controllo ogni C0 tranne tabulazione, a capo e ritorno carrello, più DEL e i C1 (U+0080-U+009F),
come `check-eol.py`. I file che non si decodificano in UTF-8 si saltano e si contano.

    python tools/caratteri-di-controllo.py            controlla i file tracciati e quelli nuovi non ignorati
    python tools/caratteri-di-controllo.py --autotest prova le regole
"""
import subprocess
import sys
from pathlib import Path

RADICE = Path(__file__).resolve().parent.parent
ESTENSIONI = {".md", ".py", ".sh", ".ps1", ".json", ".txt", ".toml", ".yml", ".yaml", ".cfg", ".cs", ".tex", ".html",
              ".mjs", ".js", ".csv", ".bib", ".csproj"}
CONTROLLO = (set(range(0, 32)) - {9, 10, 13}) | {127} | set(range(0x80, 0xA0))


def trovati(testo):
    """(riga, codice) di ogni carattere di controllo."""
    out = []
    for n, riga in enumerate(testo.split("\n"), 1):
        out += [(n, ord(ch)) for ch in riga if ord(ch) in CONTROLLO]
    return out


def tracciati():
    r = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=RADICE, capture_output=True, check=True)
    return [RADICE / p for p in r.stdout.decode("utf-8").split("\0") if p and Path(p).suffix.lower() in ESTENSIONI]


def autotest():
    assert trovati("a\tb\r\nc\n") == []
    assert trovati("re.compile(r\"\x08x\")\n") == [(1, 8)], "U+0008 non trovato"
    assert trovati("ok\nx\x85y\n") == [(2, 0x85)], "un C1 non trovato"
    assert trovati("\x7f") == [(1, 127)]
    print("caratteri-di-controllo: autotest ok, 4 prove")
    return 0


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if "--autotest" in sys.argv:
        return autotest()
    file, saltati, difetti = tracciati(), 0, []
    for f in file:
        try:
            testo = f.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError):
            saltati += 1
            continue
        difetti += [(f.relative_to(RADICE).as_posix(), n, c) for n, c in trovati(testo)]
    for p, n, c in difetti[:50]:
        print(f"caratteri-di-controllo: {p}:{n}: U+{c:04X}, probabile escape di uno script (\\b, \\n, \\r o una cifra)")
    if difetti:
        print(f"caratteri-di-controllo: {len(difetti)} caratteri in {len({d[0] for d in difetti})} file")
        return 1
    print(f"caratteri-di-controllo: {len(file) - saltati} file tracciati senza caratteri di controllo ({saltati} non UTF-8 saltati)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
