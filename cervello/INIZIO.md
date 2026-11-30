# Il cervello del progetto

Questa cartella è il livello del progetto pensato per essere letto e attraversato: poche note dense, collegate fra loro, che dicono che cosa esiste, dove sta e perché. Nasce il 2026-11-30 su richiesta del proprietario, che aprendo il vault Obsidian ha trovato un grafo illeggibile (ADR-153). Le note non tengono lo stato che cambia ogni giorno: lo stato sta nella memoria, e qui c'è il rimando. Tengono la conoscenza che dura, cioè oggetti, concetti, sottoprogetti e il filo che li lega, e servono all'agente per ragionare senza rileggere i documenti lunghi.

## Da dove si comincia

| Domanda | Nota |
|---|---|
| A che punto siamo oggi | [[memoria/index\|indice di stato]], poi [[pending]] per ciò che aspetta qualcuno |
| Qual è l'obiettivo e la strada | [[catena-verso-home]] e [[giri-verso-home]] |
| Che cosa si fa con la console in mano | [[pokedex-home-completo/RUNBOOK-PASSO-2\|RUNBOOK-PASSO-2]] e [[metodo]] |
| Perché si è deciso così | [[decisioni]] |
| Con che cosa si misura | [[strumenti]] |
| Da dove viene un'informazione | [[metodo]] |

## I sottoprogetti

Undici track paralleli, ciascuno con la sua pagina nella propria cartella: [[pokedex-home-completo|il Pokédex completo in HOME]], il fuoco corrente; [[gba-save-extraction-smeraldo|le cartucce di Smeraldo e Rubino]]; [[3ds-related|il 3DS modificato e i dump]]; [[recreate-pokemon-distributions-events|gli eventi di distribuzione]]; [[pokemon-gen12-gen3-bridge-original-hardware|il ponte fra le generazioni]]; [[gba-switch-pokemon-trading|lo scambio fra GBA e Switch]]; [[poke-automation-study|l'automazione su Switch]]; [[poke-ace|l'esecuzione di codice]]; [[generation-from-switch|la generazione dai giochi moderni]]; [[cart-battery-restoration|la pila tampone]]; [[switch-modding|la Switch modificata]].

## Gli oggetti

Le console e il lettore: [[hardware]], che riunisce il 3DS, la Switch e il GBxCart. Le cartucce e i giochi usati come copie: [[cartucce-e-giochi]]. I servizi Nintendo, cioè Bank, HOME e Transporter: [[servizi-nintendo]]. Dove stanno le copie di sicurezza: [[riserve-dei-salvataggi]].

## I concetti

Il percorso verso il deposito e le date che riscrive: [[catena-verso-home]]. Come sono fatti i salvataggi e come si cifra un Pokémon: [[formati-e-cifratura]]. Che cosa rende un esemplare legittimo e la storia degli eventi: [[provenienza-ed-eventi]]. Il catalogo stampabile e le sfide dell'app: [[collezione-e-sfide]]. Il cavo, il wireless e l'esecuzione di codice: [[tecniche-di-trasferimento]]. Il metodo, cioè le fonti, le verifiche e le regole sull'hardware: [[metodo]].

## Come è fatto, e come si scrive

Il vault `_vault/` mostra questa cartella insieme alla memoria, alle schede e ai documenti dei sottoprogetti; si ricrea con `python tools/vault-progetto.py crea` e si allarga con `python tools/cervello.py vault`. Nel vault la memoria `.claude/memory` si chiama `memoria/` e le schede `.claude/context` si chiamano `contesto/`, perché Obsidian non mostra le cartelle che cominciano con un punto; le altre cartelle hanno il nome che hanno nel repository.

Le note si collegano con collegamenti fra doppie quadre, che Obsidian risolve per nome di file: un nome che compare una volta sola nel vault si scrive nudo, come `[[pending]]`, e uno ambiguo con il percorso del vault, come `[[pokedex-home-completo]]` o `[[memoria/index]]`. Un collegamento che non porta a niente è un difetto, e `python tools/cervello.py --check` lo trova insieme alle note generate disallineate.

Ogni nota scritta a mano ha la stessa forma. Un titolo. Un primo paragrafo che dice che cos'è la cosa, in modo che basti da solo. Poi le sezioni che servono, fra «Dove sta», «Come funziona», «Che cosa conta», «Decisioni» e «Collegamenti», dove l'ultima porta le altre note del cervello e i documenti da aprire per il dettaglio. Una nota che riunisce più cose, come [[hardware]], ha una sezione per ciascuna con quella forma, e in fondo una sola «Decisioni» e una sola «Collegamenti». Un numero che cambia nel tempo si scrive con la sua data e la sua provenienza, oppure non si scrive e si rimanda alla memoria. Un ADR si cita per numero, e [[decisioni]] porta al testo.

Lo schema è questo: l'ingresso, quattro note di oggetti, sei di concetti e tre generate. Le note dei sottoprogetti non stanno più qui, perché ciascuna è la nota di cartella del suo sottoprogetto, `<cartella>/<cartella>.md`, indicata sopra; l'unico README del progetto è quello alla radice, la pagina pubblica su GitHub. Tre note sono generate da `tools/cervello.py` e non si scrivono a mano: [[giri-verso-home]], [[decisioni]] e [[strumenti]]. Le altre si aggiornano nel giro in cui cambia ciò che descrivono, come ogni altra scheda.
