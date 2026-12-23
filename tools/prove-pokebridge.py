"""Lancia la suite del pacchetto pokebridge, così che chiudi la esegua a ogni chiusura.

Nato dal controllo profondo del 2026-12-23: più di venti strumenti di tools/ e di
gba-save-extraction-smeraldo/tools/ importano pokebridge, e alcuni stanno fra i controlli di
tools/controlli-progetto.txt, ma la suite del pacchetto la lanciava solo chi si ricordava di
rileggerla. Una modifica che rompeva le prove passava chiudi in verde.

Lancia pokemon-gen12-gen3-bridge-original-hardware/tests/run_tests.py con lo stesso interprete,
inoltra il codice d'uscita senza cambiarlo e stampa le prove fallite, se ce ne sono, e la riga
«Ran N tests» con l'esito. run_tests.py aggiunge da sé la radice del pacchetto a sys.path, quindi
la cartella corrente non conta.

    python tools/prove-pokebridge.py
"""
import os
import subprocess
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
SUITE = os.path.join(RADICE, "pokemon-gen12-gen3-bridge-original-hardware", "tests", "run_tests.py").replace(os.sep, "/")


def main():
    if not os.path.exists(SUITE):
        print("prove-pokebridge: la suite %s non esiste" % os.path.relpath(SUITE, RADICE).replace(os.sep, "/"))
        return 1
    r = subprocess.run([sys.executable, "-B", SUITE], capture_output=True, text=True, encoding="utf-8", errors="replace")
    righe = (r.stdout + r.stderr).splitlines()
    # unittest con verbosity=2 scrive una riga per prova; si tengono le non riuscite e il riepilogo finale
    for x in righe:
        if x.endswith(("... FAIL", "... ERROR")) or x.startswith(("FAIL:", "ERROR:")):
            print("prove-pokebridge:", x)
    ran = [x for x in righe if x.startswith("Ran ")]
    esito = [x for x in righe if x.startswith(("OK", "FAILED"))]
    print("prove-pokebridge: %s, %s" % (ran[-1] if ran else "nessun riepilogo", esito[-1] if esito else "esito assente"))
    if r.returncode and not ran:
        print("\n".join(righe[-30:]))
    return r.returncode


if __name__ == "__main__":
    sys.exit(main())
