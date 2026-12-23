# Diagrammi del progetto

Sette diagrammi scritti il 2026-12-23, ciascuno costruito leggendo i file che cita nella propria testata e non a memoria. Ogni diagramma è un file Markdown con una prosa breve e il sorgente Mermaid in un blocco recintato, e accanto lo SVG reso con lo strumento del template. Sono viste: quando un numero o uno stato cambia, la fonte resta il registro o la scheda citati, e il diagramma va riletto contro di essi.

| File | Che cosa mostra | Letto da |
|---|---|---|
| [01-catena-verso-home](01-catena-verso-home.md) | dalle cartucce e dal 3DS a Bank e HOME, con gli strumenti che producono i giri e la catena di console superata | `CATENA-DI-TRASFERIMENTO.md`, `ROADMAP.md`, `RUNBOOK-PASSO-2.md` |
| [02-ciclo-di-un-giro](02-ciclo-di-un-giro.md) | il lavoro di sviluppo di un giro e i 19 passi del giorno del giro, a turni fra proprietario e agente | `RUNBOOK-PASSO-2.md`, sezione del giro 20 |
| [03-controlli-di-chiusura](03-controlli-di-chiusura.md) | le fasi di `chiudi`, i controlli del template e i 50 del progetto per famiglia | `tools/chiudi-sessione.ps1`, `tools/controlli-progetto.txt` |
| [04-mappa-dei-track](04-mappa-dei-track.md) | gli undici track e che cosa sblocca che cosa | `.claude/context/roadmap.md`, `.claude/context/current-work.md` |
| [05-calendario](05-calendario.md) | l'ordine dei passi fino alla chiusura di Bank, le date esterne e ciò che viene dopo | `ROADMAP.md`, `.claude/memory/pending.md` |
| [06-giorno-della-switch](06-giorno-della-switch.md) | i passi del giorno in cui arriva la Switch modificata e il ciclo d'iniezione | `switch-modding/switch-modding.md`, studio 02 |
| [07-flusso-della-memoria](07-flusso-della-memoria.md) | registri, schede, file di ripresa, `brain/` e i file del Desktop generati dal registro | `CLAUDE.md`, `rules/chat-non-e-memoria.md`, `tools/lista-priorita.py`, `tools/brain.py` |

## Come si rigenera uno SVG

Lo strumento è `.claude/templates/tools/render-diagrams.mjs`, che rende tutti i file `.mmd` di una cartella con mermaid-cli scaricato da npx e con `chrome-headless-shell` di Playwright, mai con il Chrome o l'Edge di sistema (`rules/browser-senza-finestra.md`). Il sorgente vive soltanto nel blocco `mermaid` del file Markdown, quindi lo si copia in un file `.mmd` dentro una cartella temporanea fuori dal repository, si lancia lo strumento su quella cartella e si copia lo SVG prodotto qui accanto al Markdown, con lo stesso nome. Il comando, da PowerShell o da Bash nella radice del progetto:

```
node .claude/templates/tools/render-diagrams.mjs "<cartella temporanea con i .mmd>"
```

Lo SVG prodotto dallo strumento non entra così com'è: va ritoccato in due punti prima di copiarlo qui, perché `tools/Test-Anonymization.py` legge come numero di carta di pagamento, con la cifra di controllo di Luhn, sia le coordinate a molte cifre decimali sia le lunghe sequenze `2 2 2 ...` con cui mermaid disegna le frecce tratteggiate, e ferma `chiudi`. Il 2026-12-23 quei riscontri erano 28, tutti negli SVG di questa cartella. Il ritocco arrotonda ogni numero con tre o più decimali a due decimali e sostituisce ogni valore di `stroke-dasharray` lungo più di venti caratteri con `2 2`; il disegno non cambia in modo visibile, e dopo il ritocco il controllo non trova niente in questa cartella.

I colori vengono dal design system del progetto, `pokedex-home-completo/design-system/tokens.json` (carta crema, inchiostro caldo, rosso dei titoli e blu d'accento), e stanno nella riga `init` in testa a ogni sorgente: il bordo rosso marca il lavoro dell'agente o il fuoco, il bordo blu il lavoro del proprietario, il tratteggio ciò che è superato, assente o fuori da git.
