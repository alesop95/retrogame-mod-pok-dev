# Il metodo: fonti, verifica e regole dell'hardware

Questa nota riunisce la disciplina con cui il progetto afferma un fatto e le regole con cui tocca l'hardware: sono i due vincoli che valgono per ogni sottoprogetto. Le parti sono [[#Fonti e verifica]], [[#Le regole dell'hardware]].

## Fonti e verifica

Il progetto poggia su fonti di valore molto diverso, e la disciplina che le governa ha tre parti: un registro unico che dice che cosa si è letto e quanto ci si può fidare, strumenti che sorvegliano le fonti vive perché cambiano senza avvisare, e due regole sul modo di affermare un fatto. Il registro è `SOURCES.md`, condiviso da tutti i sottoprogetti: nato dal lavoro sul ponte fra generazioni, serve anche a Smeraldo, al 3DS e alla Switch, e tenerlo in un posto solo evita che ogni track riscopra le stesse cose.

### Come funziona

La tabella delle fonti è la fonte unica e un file generato non si corregge mai a mano (ADR-055): `tools/build-source-map.py` ne ricava le schede di `docs/mappa-fonti/`, la vista navigabile in Obsidian con abstract, relazioni e rinvii, che non è un secondo registro. I controlli di allineamento dei generatori stanno in `tools/controlli-progetto.txt` e `chiudi` li esegue.

Due strumenti sorvegliano le fonti vive a ogni apertura di sessione. `tools/controlla-eventi-nuovi.py` guarda le cinque fonti degli eventi, una per ciascuno dei tre stati: annunciato, registrato, conservato. `tools/controlla-fonti-vive.py` guarda le fonti da cui dipendono i lotti di Bank, con una misura scelta per tipo perché non cambi da sola fra due letture identiche: il numero di revisione per Bulbapedia, l'ultimo commit del ramo principale per un repository, l'impronta dei valori delle celle per un foglio di Google, l'impronta del testo e il numero di commenti per un post di Reddit come li conserva Arctic Shift. L'elenco sta in `pokedex-home-completo/data/fonti-sorvegliate.json`.

### Che cosa conta qui

Una fonte che non si riesce a leggere resta una fonte non letta, e la voce di registro lo dichiara con il motivo; prima di etichettarla si tentano le vie di recupero in ordine di costo crescente, dal `curl` locale agli archivi pubblici (`.claude/skills/fonti-non-recuperabili/RIFERIMENTO.md`). Reddit e Discord sono i casi tipici; le fonti su Discord restano escluse (ADR-094).

Dentro il repository gli artefatti non hanno pari autorità. Una registrazione di misura, come un inventario generato, un dump o l'uscita di uno strumento, batte un racconto, come una scheda o un piano, e un racconto non corroborato da alcuna registrazione è candidato all'obsolescenza (`.claude/rules/recupero-dei-fatti.md`). Se la domanda contiene un token distintivo, un numero, un modello, un identificatore, si cerca quel token su tutto il corpus tracciato, dati strutturati compresi, prima di ragionare su dove possa stare. Quando si dà un numero si dice da dove viene e se è misura o racconto, con il perimetro della misura accanto. Un caso: nelle enciclopedie quattro affermazioni su dati di gioco erano sbagliate e sono emerse solo clonando i disassemblati (2026-08-25).

## Le regole dell'hardware

Le operazioni su cartucce e console del progetto sono irreversibili su hardware che non si può ricomprare uguale, e per questo esiste una regola normativa che le governa tutte: `.claude/rules/hardware-and-perimeter.md`. Questa nota ne è la sintesi da praticante; il testo della regola prevale. Quattro dei track sono runbook su hardware fisico e la regola si legge prima di qualsiasi operazione su di esso.

### Come funziona

Backup prima di ogni scrittura: nessuna scrittura su cartuccia o console avviene senza che esista già una copia del salvataggio originale, in doppia copia su due percorsi distinti e verificata leggibile. Vale per il lettore [[hardware#Il lettore GBxCart RW e FlashGBX|gbxcart]] con FlashGBX, per ogni ponte fra generazioni e per i salvataggi sulla scheda SD della console. Rilettura sui byte: dopo aver scritto si rilegge e si confronta con ciò che si voleva scrivere, sui byte e non sull'aspetto della schermata; una scrittura dichiarata riuscita dal software ma non riletta non è verificata.

Solo hardware posseduto: dump e modding si applicano a esemplari di proprietà. Salvataggi di terzi: quelli scaricati da internet non si importano sulla console, perché sono la causa principale dei ban se poi usati online o depositati su Bank; un'eccezione richiede una decisione esplicita registrata come ADR. Chiavi console-unica: `movable.sed`, `boot9.bin`, `boot11.bin`, `otp.bin`, i dump della NAND, i seed e le `prod.keys` della Switch non sono ruotabili, restano fuori da git, non si incollano in chat né si caricano altrove; vale la stessa riservatezza per gli identificatori derivati dalla console, come l'ID della scheda SD. Dump e backup di salvataggio non entrano mai in git, qualunque sia la dimensione.

### Che cosa conta qui

Nei runbook la regola si traduce in passi espliciti: una riserva datata prima di ogni giro, due letture confrontate sui byte dopo ogni estrazione, e la sequenza di inserimento della cartuccia fissata nello studio sulla batteria. Il caso concreto è `pokedex-home-completo/RUNBOOK-ESTRAZIONI.md`, che dichiara le estrazioni di sola lettura e fissa la doppia copia su due dischi. La partita vera del proprietario non si tocca e torna sulla console solo alla fine.

Un limite operativo che la regola portava è stato tolto: il 2026-11-17 il proprietario ha deciso (ADR-132) che l'agente assiste anche su Bank e Transporter, con le stesse regole di sola lettura, riserve e rilettura.

## Decisioni

Fonti e verifica: ADR-055 per la tabella unica, ADR-094 per Discord e la pulizia del registro, ADR-106 e ADR-113 per le fonti sorvegliate. Testo in [[decisioni]].

Le regole dell'hardware: ADR-084 per la pulizia dei salvataggi di terzi, con il motivo di ogni scarto. ADR-124 come eccezione esplicita: una copia costruita su un salvataggio di terzi iniettata in Ultraluna, con autorizzazione del proprietario dello stesso giorno. ADR-132 per Bank e Transporter. Il testo sta in [[decisioni]].

## Collegamenti

Nel cervello: [[strumenti]], [[provenienza-ed-eventi]], [[collezione-e-sfide]], [[riserve-dei-salvataggi]], [[hardware]], [[cartucce-e-giochi]], [[servizi-nintendo]].

Documenti e sottoprogetti: [[docs/mappa-fonti/index-fonti]], [[24-fonti-di-community]], [[potenziamento-dalle-fonti]], [[pokedex-home-completo]], [[recreate-pokemon-distributions-events]], [[pokedex-home-completo/RUNBOOK-PASSO-2]], [[01-fondamenta-salvataggio]], [[3ds-related]], [[switch-modding]], [[cart-battery-restoration]].

Percorsi citati: `SOURCES.md`, `pokedex-home-completo/RUNBOOK-ESTRAZIONI.md`.
