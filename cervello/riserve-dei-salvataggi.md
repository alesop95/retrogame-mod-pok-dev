# Le riserve dei salvataggi

Le riserve sono le copie con cui il progetto non perde mai un salvataggio: nessuna scrittura su cartuccia o console avviene senza una copia dell'originale in due esemplari su percorsi distinti, verificata leggibile, e nessuna scrittura si dichiara riuscita senza la rilettura confrontata byte per byte (regola di [[metodo#Le regole dell'hardware|regole-dell-hardware]]). Nessun dump né backup entra in git, qualunque sia la dimensione (ADR-005): vivono sul disco locale, su un disco esterno e sulla SD.

## Dove sta

La prima copia sta sotto `_notes/salvataggi/`, con quattro sottocartelle. `cartucce` ha una cartella per gioco (smeraldo, rubino, verde-foglia, zaffiro, diamante), ciascuna divisa in sottocartelle numerate per giro con la data nel nome. `console` porta le copie della SD e di Checkpoint (una cartella `sd-checkpoint-<data>` e un file di impronte `sd-<data>.sha256` per ogni passaggio, più la cache di Checkpoint). `prove` contiene le copie dei giri verso HOME in `per-home`, le riserve intermedie e le prove di scrittura. `terzi` tiene i salvataggi scaricati, di cui l'uso è regolato da ADR-024. La seconda copia delle cartucce sta sul disco esterno di riserva, in una cartella chiamata «backup salvataggi pokèmon» con una sottocartella per estrazione; la SD del 3DS ha anche una copia propria su un secondo disco. La mappa dei file e delle impronte è `_notes/salvataggi/cartucce/LEGGIMI.md`.

## Come si usa

Prima di ogni scrittura si copiano i file in due posti e si confronta la loro impronta SHA-256. Per le cartucce il flusso è due letture identiche, copia sul secondo disco, scrittura, rilettura, confronto. Per un giro verso HOME si fa con Checkpoint una copia di riserva dello stato attuale con un nome tipo `<data>-prima<N>`, poi la rilettura `<data>-rilett<N>`, e l'agente le copia nelle due cartelle di riserva. Nei file di un giro il nome senza suffisso è l'estrazione, `CORRETTO` o `DA SCRIVERE` il file preparato, `READBACK` la rilettura. La partita vera del proprietario su Rubino Omega non si tocca fino al ripristino finale.

## Che cosa conta

Il disco di riserva non è sempre collegato: la scrittura di Verde Foglia, Smeraldo e Rubino del 2026-11-30 è subordinata alla sua presenza (ADR-151). Un file superato si rinomina e non si cancella; il file di Smeraldo del 2026-11-27 con il solo Salvadanaio è stato rinominato SUPERATO (ADR-150). Il riordino del 2026-09-23 ha fissato un ponte fra percorsi vecchi e nuovi nella tabella di `LEGGIMI.md`, perché registri e ADR non si riscrivono. Una lettura sporca non si usa: per i contatti dubbi si preferisce rifare la lettura, mai l'opzione che ignora l'intestazione. I materiali di chiave console-unica non stanno fra le riserve in git e non si copiano altrove; le copie dei salvataggi non si aprono per illustrarli in una nota.

## Decisioni

ADR-005, ADR-024, ADR-129, ADR-134, ADR-150, ADR-151.

## Collegamenti

Nel cervello: [[metodo]], [[hardware]], [[cartucce-e-giochi]], [[formati-e-cifratura]], [[decisioni]].

Documenti e sottoprogetti: [[pokedex-home-completo/RUNBOOK-ESTRAZIONI]], [[pokedex-home-completo/RUNBOOK-PASSO-2]].
