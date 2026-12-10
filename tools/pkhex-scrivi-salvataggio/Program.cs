// Scrive gli esemplari dei lotti nei box di una COPIA di un salvataggio, con la libreria del verificatore compilata
// dal clone in _notes/fonti/cloni/pkhex.
//
// Perche' esiste. ADR-092 ha tolto dalla catena il Parco Amici e il Trasferimento: gli esemplari si convertono con la
// libreria nel formato del salvataggio di destinazione, sesta generazione per Rubino Omega e settima per Ultrasole, e
// si scrivono nei suoi box, da cui il proprietario li porta nella banca e nel deposito. La verifica di ADR-092 ha dato
// 1598 conformi su 1598 nel contesto di Rubino Omega, a condizione di rendere l'esemplare proprio del salvataggio con
// `SaveFile.AdaptToSaveFile` dopo `EntityConverter.ConvertToType`, come il gioco fa quando lo riceve.
//
// Che cosa fa. Legge in ordine i file dei lotti indicati, salta i primi DA, e ne prende al massimo quanti ne stanno.
// Per ciascuno: converte, adatta, giudica; esclude e mette a rapporto chi e' contestato e chi, nato prima della sesta
// generazione, conosce una macchina nascosta, perche' ADR-046 lascia quella decisione al proprietario. Scrive i
// conformi in ordine nei posti del deposito, salva la copia, la ricarica, confronta ogni posto byte per byte con cio'
// che si voleva scrivere e rigiudica ogni esemplare riletto. Il salvataggio di partenza non viene mai modificato, e la
// copia non si scrive se esiste gia'. Con --svuota i box della copia si svuotano prima: gli esemplari che il
// salvataggio di partenza conteneva restano soltanto nel file di partenza.
//
// Con --regione-giappone la copia diventa di console giapponese: regione 0, paese 1 (Giappone) e area 2 (Tokyo) nel
// profilo dell'allenatore, e quell'allenatore diventa il riferimento della conversione. Serve agli esemplari di Game Boy
// in lingua giapponese, che la libreria ammette dalla Console Virtuale solo in una console giapponese
// (`Legality/Verifiers/TransferVerifier.cs`, `VerifyVCGeolocation`). Senza l'opzione la conversione prende regione e
// paese non dal salvataggio ma dall'allenatore di riserva della libreria, americano, e per la lingua giapponese
// `PK7.SetTransferLocale` scrive regione 1 con paese 1, una coppia che il verificatore rifiuta due volte.
//
// Con --regione-dal-salvataggio l'allenatore del salvataggio diventa il riferimento della conversione senza che il suo
// profilo cambi: chi viene convertito, cioe' ogni esemplare di un formato diverso da quello del salvataggio, prende
// regione della console, paese e area dal salvataggio di destinazione, come se il Banco e il Trasferitore li avessero
// portati su quella console. Nasce il 2026-10-05, quando si e' visto che le copie fatte fino ad allora portavano
// regione 1, paese 49 e area 7, cioe' la California dell'allenatore di riserva della libreria. Gli esemplari gia' nel
// formato del salvataggio non si convertono, e conservano la geolocalizzazione con cui il loro lotto li ha prodotti.
// Senza l'opzione il comportamento non cambia, cosi' le copie gia' fatte restano riproducibili.
//
// Con --regione-del-ricevente, che comprende --regione-dal-salvataggio, anche gli esemplari che la libreria non
// riscrive prendono la geolocalizzazione del salvataggio, ma soltanto quando il salvataggio e' chi li ha ricevuti. Nella
// libreria regione della console, paese e area dell'esemplare sono dati d'origine, scritti una volta sola dalla console
// su cui l'esemplare nasce o viene ricevuto e mai riscritti da uno scambio: i doni (`MysteryGifts/WC6.cs` e `WC7.cs`,
// `ConvertToPKM`), gli scambi in gioco (`EncounterTrade6.cs`, `EncounterTrade7.cs`) e gli incontri fissi
// (`EncounterStatic6.cs`, `EncounterStatic7.cs`) li prendono da `tr.GetRegionOrigin`, cioe' dall'allenatore che riceve;
// uno scambio fra giocatori (`PK6.TradeHT`) aggiunge soltanto una voce della storia, `Geo1_Country` e `Geo1_Region`; il
// Banco da sesta a settima (`PK6.ConvertToPK7`) li conserva. Chi riceve e' il detentore attuale quando l'allenatore e'
// fissato dall'incontro (dono con allenatore impostato, `IsOriginalTrainerNameSet`, o incontro `IFixedTrainer`), ed e'
// l'allenatore originale negli altri casi. Si riscrive quindi la geolocalizzazione d'origine con quella del
// salvataggio se il ricevente e' l'allenatore del salvataggio, si rigiudica, e si tiene la riscrittura solo se
// l'esemplare resta legale; altrimenti la geolocalizzazione del lotto resta e la voce va nel rapporto. Un esemplare il
// cui allenatore originale e' un altro, per esempio un incontro fisso preso da un altro allenatore, conserva la sua:
// e' la console di quell'allenatore. Nasce il 2026-10-05 per le copie con il suffisso -fin.
// Un LOTTO puo' essere anche un singolo file di esemplare: l'origine resta "cartella/file".
// La cartella dell'origine e', dal 2026-10-07, il percorso relativo alla cartella lotti che la contiene, con la stessa
// regola delle chiavi di tools/pkhex-giudica: lotto-complemento-rubino/esemplari/... e non piu' esemplari/....
//
// Per `rules/hardware-and-perimeter.md` la copia si porta sulla console solo dopo una copia di riserva del salvataggio
// che la console ha, e dopo la scrittura si rilegge.
//
// Uso:  dotnet run -c Release -- SALVATAGGIO COPIA_DI_USCITA DA [--svuota] [--epoca-cartucce] [--includi-mn] [--solo-mn] [--solo-epoca-cartucce] [--solo-stesso-formato] [--regione-giappone] [--regione-dal-salvataggio] [--regione-del-ricevente] [--data-poke-transfer] LOTTO [LOTTO ...]
using System.Security.Cryptography;
using System.Text.Json;
using System.Text.Json.Nodes;
using PKHeX.Core;

var opzioni = args.Where(a => a.StartsWith("--")).ToHashSet();
var posizionali = args.Where(a => !a.StartsWith("--")).ToArray();
if (posizionali.Length < 4)
{
    Console.Error.WriteLine("uso: dotnet run -c Release -- SALVATAGGIO COPIA_DI_USCITA DA [--svuota] [--epoca-cartucce] [--includi-mn] [--solo-mn] [--solo-epoca-cartucce] [--solo-stesso-formato] [--regione-giappone] [--regione-dal-salvataggio] [--regione-del-ricevente] [--sostituisci] LOTTO [LOTTO ...]");
    return 2;
}
var partenza = posizionali[0];
var copia = posizionali[1];
int da = int.Parse(posizionali[2]);
var lotti = posizionali.Skip(3).ToArray();
if (File.Exists(copia))
{
    Console.Error.WriteLine($"la copia esiste gia', non la sovrascrivo: {copia}");
    return 2;
}
if (!SaveUtil.TryGetSaveFile(partenza, out var sav))
{
    Console.Error.WriteLine($"salvataggio non riconosciuto: {partenza}");
    return 2;
}
bool giappone = opzioni.Contains("--regione-giappone");
bool delRicevente = opzioni.Contains("--regione-del-ricevente");
bool dalSalvataggio = delRicevente || opzioni.Contains("--regione-dal-salvataggio");
if ((giappone || dalSalvataggio) && sav is not IRegionOrigin)
{
    Console.Error.WriteLine("--regione-giappone, --regione-dal-salvataggio e --regione-del-ricevente valgono solo per i salvataggi di sesta e settima generazione");
    return 2;
}
if (giappone)
{
    var geo = (IRegionOrigin)sav;
    geo.ConsoleRegion = 0; // Giappone
    geo.Country = 1; // Giappone
    geo.Region = 2; // Tokyo, `Resources/text/locale3DS/subregions/sr_001.txt`
}
void Contesto(SaveFile s)
{
    ParseSettings.InitFromSaveFileData(s);
    // La conversione dalla Console Virtuale legge regione e paese da `RecentTrainerCache`, non dal salvataggio: lo si
    // imposta qui, e solo con una delle due opzioni, perche' le copie gia' fatte restino riproducibili.
    if (giappone || dalSalvataggio)
        RecentTrainerCache.SetRecentTrainer(s);
    // Gli eventi da cartuccia di prima e seconda generazione la libreria li ammette solo nell'epoca delle cartucce,
    // che e' il caso di un salvataggio di cartuccia portato sulla Console Virtuale (ADR-092).
    if (opzioni.Contains("--epoca-cartucce") || opzioni.Contains("--solo-epoca-cartucce"))
        ParseSettings.AllowEraCartGB = true;
}
Contesto(sav);
var formato = sav.PKMType;

// Le macchine nascoste, misurate sul passaggio che l'esemplare avrebbe dovuto attraversare, con il criterio di
// `pokedex-home-completo/CATENA-DI-TRASFERIMENTO.md` e di `tools/mosse-mn.py`: per la prima e la seconda generazione il
// Trasferitore dalla Console Virtuale, per la terza il Parco Amici e poi il Trasferimento, per la quarta il
// Trasferimento partendo da Diamante, Perla e Platino oppure da HeartGold e SoulSilver, con l'eccezione di Nebbia e
// Mulinello, che sono macchine nascoste in una sola delle due famiglie. La quinta generazione non ha un blocco
// documentato. ADR-046 lascia la scelta al proprietario, e ADR-092 la riapre per questa via che quei passaggi non li
// attraversa: fino alla decisione le voci si escludono, e con --includi-mn si scrivono.
ushort[] mn1 = [15, 19, 57, 70, 148], mn2 = [15, 19, 57, 70, 148, 250, 127];
ushort[] mn3 = [15, 19, 57, 70, 148, 249, 127, 291];
ushort[] mnDPPt = [15, 19, 57, 70, 432, 249, 127, 431], mnHGSS = [15, 19, 57, 70, 250, 249, 127, 431];
string? Bloccato(PKM pk)
{
    bool Ha(ushort[] l) => pk.Moves.Any(m => l.Contains(m));
    return pk.Generation switch
    {
        1 when Ha(mn1) => "Trasferitore dalla Console Virtuale",
        2 when Ha(mn2) => "Trasferitore dalla Console Virtuale",
        3 when Ha(mn3) => "Parco Amici",
        3 when Ha(mnDPPt) && Ha(mnHGSS) => "Trasferimento",
        4 when Ha(mnDPPt) && Ha(mnHGSS) => "Trasferimento",
        _ => null,
    };
}
var estensioni = new[] { ".pk1", ".pk2", ".pk3", ".pk4", ".pk5", ".pk6", ".pk7", ".ck3", ".xk3" };
var file = lotti.SelectMany(l => File.Exists(l)
        ? [(Lotto: ChiaveDelLotto(Path.GetDirectoryName(Path.GetFullPath(l))!), File: l)]
        : Directory.EnumerateFiles(l).Where(f => estensioni.Contains(Path.GetExtension(f).ToLowerInvariant()))
            .Order(StringComparer.Ordinal).Select(f => (Lotto: ChiaveDelLotto(Path.GetFullPath(l)), File: f)))
    .ToList();

if (opzioni.Contains("--svuota"))
    for (int i = 0; i < sav.SlotCount; i++)
        sav.SetBoxSlotAtIndex(sav.BlankPKM, i);
var liberi = Enumerable.Range(0, sav.SlotCount).Where(i => sav.GetBoxSlotAtIndex(i).Species == 0).ToList();

var scritti = new List<(int Posto, PKM Pk, byte[] Dati, string Origine)>();
var esclusi = new JsonArray();
var conservate = new JsonArray();
int indice = 0, considerati = da, alRicevente = 0, dataPokeTransfer = 0;
// La preparazione di un esemplare per il salvataggio: lettura, filtri, conversione, adattamento, giudizio, schiusa
// dell'uovo contestato e geolocalizzazione del ricevente. Restituisce null quando l'esemplare non va scritto, e in quel
// caso, se e' un'esclusione e non un filtro, la mette a rapporto. Estratta dal ciclo il 2026-10-07 perche' la usa anche
// --sostituisci, cosi' che le due modalita' preparino gli esemplari con la stessa regola invece che con due copie.
PKM? Prepara(string percorso, string origine)
{
    if (!FileUtil.TryGetPKM(File.ReadAllBytes(percorso), out var pk, Path.GetExtension(percorso)))
    {
        esclusi.Add(new JsonObject { ["file"] = origine, ["motivo"] = "illeggibile" });
        return null;
    }
    // Guardia permanente di ADR-134, terza modifica, del 2026-11-18: gli incontri della Grotta Mutevole di Smeraldo
    // (luogo 210, MAPSEC_ALTERING_CAVE) stanno sulle cartucce e non vanno mai verso HOME, perché l'evento che li
    // avrebbe resi possibili non è mai stato distribuito. Questo strumento è la strada di ogni copia per HOME
    // (ADR-092), quindi la guardia sta qui, prima di qualunque conversione, e non dipende dal giudizio della libreria.
    if (pk.Format == 3 && pk.Version == GameVersion.E && pk.MetLocation == 210)
    {
        esclusi.Add(new JsonObject { ["file"] = origine, ["motivo"] = "Grotta Mutevole, mai in HOME, ADR-134" });
        return null;
    }
    // --solo-stesso-formato scrive soltanto gli esemplari gia' nel formato del salvataggio: un lotto che mescola doni di
    // sesta e settima generazione va in due giochi, e senza questo filtro i doni di sesta sarebbero finiti, convertiti,
    // anche nella copia di settima, doppioni di quelli di Rubino Omega.
    if (opzioni.Contains("--solo-stesso-formato") && pk.GetType() != formato)
        return null;
    // --solo-mn scrive soltanto le voci con macchina nascosta, per il caricamento a parte deciso il 2026-09-30.
    if (opzioni.Contains("--solo-mn") && Bloccato(pk) is null)
        return null;
    if (!opzioni.Contains("--includi-mn") && !opzioni.Contains("--solo-mn") && Bloccato(pk) is { } passaggio)
    {
        esclusi.Add(new JsonObject { ["file"] = origine, ["motivo"] = "macchina nascosta, ADR-046", ["passaggio"] = passaggio });
        return null;
    }
    // Dal 2026-11-07 (ADR-119): un uovo di terza generazione non passa il Parco Amici, e la conversione della libreria lo fa
    // schiudere con l'allenatore della sua cache, che per difetto si chiama PKHeX. Cosi' era nato lo Skitty della PokePark
    // di oras-giro-5-carte-mn2 con l'allenatore PKHeX. Lo schiude ora l'allenatore del progetto, che e' chi lo riceve.
    bool uovoVecchio = pk.IsEgg && pk.Format < 4;
    if (uovoVecchio)
        RecentTrainerCache.SetRecentTrainer(new SimpleTrainerInfo(GameVersion.E) { OT = "Alessio", TID16 = 42317, SID16 = 58164, Language = (int)LanguageID.Italian,
            // dal 2026-12-09 con le opzioni della regione anche la console di chi lo riceve, come per gli altri convertiti
            ConsoleRegion = giappone || dalSalvataggio ? ((IRegionOrigin)sav).ConsoleRegion : (byte)1, Region = giappone || dalSalvataggio ? ((IRegionOrigin)sav).Region : (byte)7, Country = giappone || dalSalvataggio ? ((IRegionOrigin)sav).Country : (byte)49 });
    var convertito = pk.GetType() == formato ? pk.Clone() : EntityConverter.ConvertToType(pk, formato, out var esitoConversione);
    // Dal 2026-12-09: dopo l'uovo la cache torna com'era prima, cioè all'allenatore del salvataggio quando una delle due
    // opzioni della regione lo aveva messo lì (`Contesto`). Prima tornava all'allenatore di riserva, americano, e ogni
    // esemplare convertito dopo il primo uovo di terza generazione del lotto prendeva quella regione ed era contestato
    // («Country is not in 3DS region»): nel giro 23 il Plusle di Rosso Fuoco faceva escludere i 680 che lo seguivano.
    if (uovoVecchio)
        RecentTrainerCache.SetRecentTrainer(giappone || dalSalvataggio ? sav : new SimpleTrainerInfo());
    if (convertito is null)
    {
        esclusi.Add(new JsonObject { ["file"] = origine, ["motivo"] = "conversione rifiutata" });
        return null;
    }
    // Il Trasportatore non porta gli strumenti tenuti (la conversione PK5 -> PK6 della libreria non li copia): un Giratina
    // in forma Origine perde la Grigiosfera e torna in forma Alterata, come il Giratina di Sinjoh di HeartGold e SoulSilver.
    if (convertito.Species == (ushort)Species.Giratina && convertito.Form == 1 && convertito.HeldItem != 112 && convertito.Format >= 6)
    {
        convertito.Form = 0;
        convertito.RefreshAbility(convertito.AbilityNumber >> 1); // Pressione al posto di Levitazione, nello stesso slot
    }
    // La libreria giudica l'esemplare e non il gioco che lo riceve: il 2026-09-30 Poipole e Zeraora, specie di
    // Ultrasole e Ultraluna, scritti in una copia di Luna, sono apparsi in gioco come un uovo di livello 43 e uno
    // Zeraora con l'immagine di Bulbasaur. Una specie o una forma che il gioco di destinazione non conosce si esclude.
    if (!sav.Personal.IsPresentInGame(convertito.Species, convertito.Form))
    {
        esclusi.Add(new JsonObject { ["file"] = origine, ["motivo"] = "specie o forma assente nel gioco di destinazione" });
        return null;
    }
    sav.AdaptToSaveFile(convertito, false);
    // Dal 2026-11-04: un esemplare di Game Boy arriva nella settima generazione da Poke Transporter, che gli scrive la
    // regione della console su cui gira, cioe' quella del salvataggio che lo riceve. La conversione della libreria gli
    // lascia invece la regione di riserva, le Americhe, e il verificatore rifiuta una lingua europea in quella regione
    // (VerifyVCGeolocation). Con --regione-dal-salvataggio, o con --regione-del-ricevente che la comprende, la regione si
    // prende dal salvataggio prima del giudizio, come fa Transporter.
    // Dal 2026-11-09 (ADR-120) vale anche per un esemplare di Game Boy che il lotto porta gia' nel formato della settima
    // generazione, perche' e' stato evoluto in una forma di Alola o in una specie nata dopo: il generatore lo converte con
    // l'allenatore di riserva della libreria, e gli resterebbe la California invece della console di chi lo trasferisce.
    if (dalSalvataggio && (pk.Format <= 2 || pk.Version is >= GameVersion.RD and <= GameVersion.C)
        && convertito is IRegionOrigin geoVc && sav is IRegionOrigin geoSavVc)
    {
        geoSavVc.CopyRegionOrigin(geoVc);
        convertito.RefreshChecksum();
    }
    // --solo-epoca-cartucce scrive soltanto gli esemplari di Game Boy che sono legali nell'epoca delle cartucce e non
    // in quella della Console Virtuale, cioe' gli eventi da cartuccia: PKHeX, aprendo un salvataggio di settima
    // generazione, li giudica nella seconda e li segna come non legali. Sono il secondo caricamento a parte.
    if (opzioni.Contains("--solo-epoca-cartucce"))
    {
        ParseSettings.AllowEraCartGB = false;
        bool legaleInVc = new LegalityAnalysis(convertito).Valid;
        ParseSettings.AllowEraCartGB = true;
        if (legaleInVc)
            return null;
    }
    var la = new LegalityAnalysis(convertito);
    // Un uovo contestato si fa schiudere nel salvataggio che lo riceve, come farebbe il gioco, con la stessa regola di
    // `tools/pkhex-dono`: il 2026-09-30 sessanta doni in uovo di sesta generazione erano contestati in Rubino Omega
    // per il detentore, perche' un uovo non schiuso non ha ancora l'allenatore del salvataggio.
    if (!la.Valid && convertito.IsEgg)
    {
        convertito.ForceHatchPKM(sav);
        sav.AdaptToSaveFile(convertito, false);
        la = new LegalityAnalysis(convertito);
    }
    // --regione-del-ricevente: la geolocalizzazione d'origine e' della console che ha ricevuto l'esemplare. Si riscrive
    // solo su un esemplare gia' conforme, cosi' l'opzione non cambia quali esemplari entrano, e si tiene solo se resta
    // conforme. Il criterio del ricevente e' quello dell'intestazione.
    if (delRicevente && la.Valid && convertito is IRegionOrigin geoPk && sav is IRegionOrigin geoSav
        && geoPk.GetRegionOrigin() != geoSav.GetRegionOrigin())
    {
        var incontro = la.EncounterOriginal;
        bool allenatoreFissato = incontro is WC6 { IsOriginalTrainerNameSet: true } or WC7 { IsOriginalTrainerNameSet: true }
            or IFixedTrainer { IsFixedTrainer: true };
        bool ricevuto = allenatoreFissato
            ? convertito.CurrentHandler == 1 && convertito.HandlingTrainerName == sav.OT && convertito.HandlingTrainerGender == sav.Gender
            : convertito.OriginalTrainerName == sav.OT && convertito.TID16 == sav.TID16 && convertito.SID16 == sav.SID16
              && convertito.OriginalTrainerGender == sav.Gender;
        if (ricevuto)
        {
            var primaGeo = geoPk.GetRegionOrigin();
            geoSav.CopyRegionOrigin(geoPk);
            convertito.RefreshChecksum();
            var laRicevente = new LegalityAnalysis(convertito);
            if (laRicevente.Valid)
            {
                la = laRicevente;
                alRicevente++;
            }
            else
            {
                geoPk.SetRegionOrigin(primaGeo);
                convertito.RefreshChecksum();
                conservate.Add(new JsonObject { ["file"] = origine, ["motivo"] = "contestato con la geolocalizzazione del salvataggio", ["rapporto"] = laRicevente.Report() });
            }
        }
        else
            conservate.Add(new JsonObject { ["file"] = origine, ["motivo"] = "ricevuto da un altro allenatore", ["incontro"] = incontro.GetType().Name });
    }
    // --data-poke-transfer, dal 2026-11-17 per ADR-128. Un esemplare di terza o quarta generazione arriva in sesta passando
    // per Poke Transfer, che gli scrive come data d'incontro il giorno del trasferimento; la libreria invece conserva la
    // data della quarta generazione (`PK4.ConvertToPK5` chiama `EncounterDate.GetDateNDS()` senza assegnarla) e per la
    // terza mette il giorno della conversione (`PK3.ConvertToPK4`). Il giorno si sceglie fra il 2011-03-04, uscita
    // europea di Bianco e Nero, e il 2013-12-31, con un numero tratto dall'impronta SHA-256 del file del lotto, quindi
    // diverso da esemplare a esemplare e uguale a ogni corsa. Per la quarta generazione il giorno non precede la data
    // d'incontro o dell'uovo che l'esemplare aveva, perche' il trasferimento viene dopo la cattura; se quella data e'
    // successiva al 2013-12-31 la finestra diventa l'anno che la segue. Per la terza la data della quarta e' quella che
    // la libreria ha inventato al Parco Amici, e non vale come limite. La data si tiene solo se l'esemplare resta conforme.
    if (la.Valid && opzioni.Contains("--data-poke-transfer") && pk.Format is 3 or 4)
    {
        var impronta = Convert.ToHexString(SHA256.HashData(File.ReadAllBytes(percorso))).ToLowerInvariant();
        var inizio = new DateOnly(2011, 3, 4);
        var fine = new DateOnly(2013, 12, 31);
        if (pk.Format == 4)
            foreach (var d in new[] { pk.MetDate, pk.EggMetDate })
                if (d is { } giornoVecchio && giornoVecchio > inizio)
                    inizio = giornoVecchio;
        if (inizio > fine)
            fine = inizio.AddDays(365);
        var oggi = DateOnly.FromDateTime(DateTime.Today);
        if (fine > oggi)
            fine = oggi;
        var ampiezza = fine.DayNumber - inizio.DayNumber + 1;
        var giorno = inizio.AddDays((int)(Convert.ToUInt32(impronta[..8], 16) % (uint)ampiezza));
        var primaData = convertito.MetDate;
        convertito.MetDate = giorno;
        convertito.RefreshChecksum();
        var laData = new LegalityAnalysis(convertito);
        if (laData.Valid)
        {
            la = laData;
            dataPokeTransfer++;
        }
        else
        {
            convertito.MetDate = primaData;
            convertito.RefreshChecksum();
            conservate.Add(new JsonObject { ["file"] = origine, ["motivo"] = "contestato con la data di Poke Transfer", ["data"] = giorno.ToString("yyyy-MM-dd"), ["rapporto"] = laData.Report() });
        }
    }
    if (!la.Valid)
    {
        esclusi.Add(new JsonObject { ["file"] = origine, ["motivo"] = "contestato", ["rapporto"] = la.Report() });
        return null;
    }
    return convertito;
}

// --sostituisci, dal 2026-10-07 per ADR-099. Il SALVATAGGIO di partenza e' una copia gia' scritta, con il suo rapporto, e
// i LOTTI sono le cartelle i cui file sono cambiati dopo la scrittura. Per ogni voce del rapporto che viene da uno di quei
// lotti lo strumento riprepara il file di oggi con `Prepara`, cioe' con la stessa regola della scrittura ordinaria, lo
// scrive nello stesso box e nello stesso posto, lo rilegge e lo confronta con l'esemplare che c'era: se e' lo stesso a
// meno del sentimento del ricordo del detentore, che la libreria assegna a caso nella conversione dalla quinta alla
// sesta generazione (`PK5.cs` riga 479), rimette i byte di prima, altrimenti tiene il nuovo. Tutto il resto della copia
// resta com'era, posizioni comprese, e questo e' il motivo dell'opzione: le copie per HOME sono nate a catena, da piu'
// passate che partivano ciascuna dalla precedente, e rifarle da capo cambierebbe la disposizione gia' pianificata. Una
// voce il cui file non c'e' piu', la cui specie non coincide o che non si prepara piu' ferma lo strumento senza scrivere.
// L'origine delle voci di quei lotti passa alla forma di `ChiaveDelLotto`.
bool sostituisci = opzioni.Contains("--sostituisci");
var origineNuova = new Dictionary<(int, int), string>();
int invariati = 0;
if (sostituisci)
{
    var rapportoDiPartenza = partenza + ".rapporto.json";
    if (!File.Exists(rapportoDiPartenza) || opzioni.Contains("--svuota") || da != 0)
    {
        Console.Error.WriteLine("--sostituisci vuole una partenza con il suo rapporto, DA uguale a 0 e nessun --svuota");
        return 2;
    }
    var cartelle = lotti.Select(Path.GetFullPath).Select(c => (Cartella: c, Lunga: ChiaveDelLotto(c),
        Breve: Path.GetFileName(c.TrimEnd(Path.DirectorySeparatorChar, Path.AltDirectorySeparatorChar)))).ToList();
    foreach (var v in JsonNode.Parse(File.ReadAllText(rapportoDiPartenza))!["voci"]!.AsArray())
    {
        var vecchia = (string)v!["origine"]!;
        var c = cartelle.FirstOrDefault(c => vecchia.StartsWith(c.Lunga + "/") || vecchia.StartsWith(c.Breve + "/"));
        if (c.Cartella is null)
            continue;
        var nome = vecchia.StartsWith(c.Lunga + "/") ? vecchia[(c.Lunga.Length + 1)..] : vecchia[(c.Breve.Length + 1)..];
        var percorso = Path.Combine(c.Cartella, nome);
        int box = (int)v["box"]!, p = (int)v["posto"]!;
        int posto = (box - 1) * sav.BoxSlotCount + (p - 1);
        var attuale = sav.GetBoxSlotAtIndex(posto);
        var origine = c.Lunga + "/" + nome;
        if (!File.Exists(percorso) || attuale.Species != (int)v["specie"]!)
        {
            Console.Error.WriteLine($"box {box} posto {p}: {vecchia} non c'e' piu' o la specie non coincide; nessun file scritto");
            return 1;
        }
        // Con --solo-stesso-formato la sostituzione tocca solo i file gia' nel formato del salvataggio: rifare la conversione
        // di un esemplare di Game Boy gli darebbe PID, costante e valori individuali nuovi, cioe' un altro esemplare (ADR-120).
        if (opzioni.Contains("--solo-stesso-formato") && !Path.GetExtension(percorso).Equals("." + formato.Name, StringComparison.OrdinalIgnoreCase))
            continue;
        var convertito = Prepara(percorso, origine);
        if (convertito is null)
        {
            Console.Error.WriteLine($"box {box} posto {p}: {origine} non si prepara piu' ({esclusi.LastOrDefault()?.ToJsonString()}); nessun file scritto");
            return 1;
        }
        origineNuova[(box, p)] = origine;
        var prima = new byte[attuale.SIZE_STORED];
        attuale.WriteDecryptedDataStored(prima);
        // La prova si scrive in un clone del salvataggio, con le impostazioni della scrittura ordinaria, perche' quella
        // scrittura aggiorna anche l'esemplare e il Pokedex: il 2026-10-07 una prima versione provava nel salvataggio vero
        // e rimetteva l'esemplare di prima, e i box tornavano identici mentre il Pokedex restava cambiato.
        var prova = sav.Clone();
        prova.SetBoxSlotAtIndex(convertito.Clone(), posto);
        var provato = prova.GetBoxSlotAtIndex(posto);
        var datiProva = new byte[provato.SIZE_STORED];
        provato.WriteDecryptedDataStored(datiProva);
        if (datiProva.AsSpan().SequenceEqual(prima) || CampiDiConversione(attuale, provato) is not null)
        {
            invariati++;
            continue;
        }
        sav.SetBoxSlotAtIndex(convertito, posto);
        var letto = sav.GetBoxSlotAtIndex(posto);
        var dati = new byte[letto.SIZE_STORED];
        letto.WriteDecryptedDataStored(dati);
        scritti.Add((posto, letto, dati, origine));
    }
}

// --box-per-gioco (giro 20, ADR-163): ogni lotto e' un gioco d'origine e comincia in un box nuovo, che prende il nome del
// gioco, cosi' che sulla console e in Bank ogni pedigree abbia un posto riconoscibile. Un gioco con meno di dieci esemplari
// che sta nel resto del box corrente lo condivide, e quel box prende le sigle dei giochi che contiene. La cartella del
// lotto si chiama NN-SIGLA-Nome: NN ordina, la sigla va nei box condivisi, il nome nei box di un gioco solo.
bool boxPerGioco = opzioni.Contains("--box-per-gioco");
int cursore = 0;
string? lottoCorrente = null;
var giochiNelBox = new SortedDictionary<int, List<(string Sigla, string Nome)>>();
var perLotto = file.GroupBy(f => f.Lotto).ToDictionary(g => g.Key, g => g.Count());
foreach (var (lotto, percorso) in file.Where(_ => !sostituisci))
{
    if (indice++ < da) continue;
    if (boxPerGioco && lotto != lottoCorrente)
    {
        lottoCorrente = lotto;
        if (cursore < liberi.Count)
        {
            int restanti = sav.BoxSlotCount - liberi[cursore] % sav.BoxSlotCount;
            bool inizioBox = restanti == sav.BoxSlotCount;
            if (!inizioBox && (perLotto[lotto] >= 10 || perLotto[lotto] > restanti))
                while (cursore < liberi.Count && liberi[cursore] % sav.BoxSlotCount != 0) cursore++;
        }
    }
    if (cursore >= liberi.Count) { indice--; break; }
    considerati = indice;
    var origine = lotto + "/" + Path.GetFileName(percorso);
    var convertito = Prepara(percorso, origine);
    if (convertito is null)
        continue;
    var posto = liberi[cursore++];
    if (boxPerGioco)
    {
        var parti = Path.GetFileName(lotto).Split('-', 3);
        var voce = parti.Length == 3 ? (parti[1], parti[2]) : (lotto, lotto);
        var nelBox = giochiNelBox.TryGetValue(posto / sav.BoxSlotCount, out var l0) ? l0 : giochiNelBox[posto / sav.BoxSlotCount] = new();
        if (!nelBox.Contains(voce)) nelBox.Add(voce);
    }
    sav.SetBoxSlotAtIndex(convertito, posto);
    var letto = sav.GetBoxSlotAtIndex(posto);
    var dati = new byte[letto.SIZE_STORED];
    letto.WriteDecryptedDataStored(dati);
    scritti.Add((posto, letto, dati, origine));
}

var nomiBox = new JsonObject();
if (boxPerGioco && sav is IBoxDetailName dettagli)
    foreach (var (box, giochi) in giochiNelBox)
    {
        var nome = giochi.Count == 1 ? giochi[0].Nome : string.Join(" ", giochi.Select(x => x.Sigla));
        dettagli.SetBoxName(box, nome);
        nomiBox[(box + 1).ToString()] = nome;
    }

Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(copia))!);
File.WriteAllBytes(copia, sav.Write().ToArray());

// La rilettura: la copia si ricarica da disco e ogni posto si confronta con cio' che si voleva scrivere.
SaveUtil.TryGetSaveFile(copia, out var riletto);
Contesto(riletto!);
var voci = new JsonArray();
// Una copia che parte da un'altra copia ne eredita le voci del rapporto, se non si svuota: senza questo, il 2026-09-30
// il rapporto della seconda passata perdeva l'origine degli esemplari della prima, e il catalogo li stampava senza codice.
var rapportoPartenza = partenza + ".rapporto.json";
if (!opzioni.Contains("--svuota") && File.Exists(rapportoPartenza))
    foreach (var v in JsonNode.Parse(File.ReadAllText(rapportoPartenza))!["voci"]!.AsArray())
        voci.Add(v!.DeepClone());
int differenti = 0, contestatiRiletti = 0;
foreach (var (posto, _, dati, origine) in scritti)
{
    var r = riletto!.GetBoxSlotAtIndex(posto);
    var byteLetti = new byte[r.SIZE_STORED];
    r.WriteDecryptedDataStored(byteLetti);
    bool uguali = byteLetti.AsSpan().SequenceEqual(dati);
    bool valido = new LegalityAnalysis(r).Valid;
    if (!uguali) differenti++;
    if (!valido) contestatiRiletti++;
    var voce = new JsonObject
    {
        ["box"] = posto / sav.BoxSlotCount + 1, ["posto"] = posto % sav.BoxSlotCount + 1, ["origine"] = origine,
        ["specie"] = r.Species, ["forma"] = r.Form,
        ["sha256"] = Convert.ToHexStringLower(SHA256.HashData(byteLetti)), ["riletto_uguale"] = uguali, ["conforme"] = valido,
    };
    // Con --sostituisci la voce ereditata dalla partenza si rimpiazza invece di aggiungerne una seconda.
    var stessa = sostituisci ? voci.FirstOrDefault(x => (int)x!["box"]! == (int)voce["box"]! && (int)x["posto"]! == (int)voce["posto"]!) : null;
    if (stessa is not null)
        voci[voci.IndexOf(stessa)] = voce;
    else
        voci.Add(voce);
}
// Con --sostituisci anche le voci rimaste invariate prendono l'origine nella forma di ChiaveDelLotto.
foreach (var x in voci)
    if (origineNuova.TryGetValue(((int)x!["box"]!, (int)x["posto"]!), out var o))
        x["origine"] = o;
int prossimo = considerati;
var rapporto = new JsonObject
{
    ["fonte"] = "PKHeX.Core tramite tools/pkhex-scrivi-salvataggio (ADR-092)",
    ["nomi_dei_box"] = nomiBox,
    ["partenza"] = Path.GetFileName(partenza), ["versione"] = sav.Version.ToString(), ["formato"] = formato.Name,
    ["svuotato"] = opzioni.Contains("--svuota"), ["data_poke_transfer"] = opzioni.Contains("--data-poke-transfer") ? dataPokeTransfer : null, ["incluse_mn"] = opzioni.Contains("--includi-mn"), ["epoca_cartucce"] = opzioni.Contains("--epoca-cartucce"),
    ["regione_giappone"] = giappone, ["regione_dal_salvataggio"] = dalSalvataggio, ["regione_del_ricevente"] = delRicevente,
    ["geolocalizzazione_al_ricevente"] = alRicevente, ["geolocalizzazione_conservata"] = conservate,
    ["lotti"] = new JsonArray(lotti.Select(l => (JsonNode)Path.GetFileName(l.TrimEnd('/', '\\'))).ToArray()),
    ["da"] = da, ["file_totali"] = file.Count, ["prossimo_da"] = prossimo < file.Count ? prossimo : null,
    ["scritti"] = scritti.Count, ["riletti_diversi"] = differenti, ["riletti_contestati"] = contestatiRiletti,
    ["esclusi"] = esclusi, ["sostituzione"] = sostituisci, ["sostituiti"] = sostituisci ? scritti.Count : null,
    ["invariati"] = sostituisci ? invariati : null, ["voci"] = voci,
};
File.WriteAllText(copia + ".rapporto.json", rapporto.ToJsonString(new JsonSerializerOptions { WriteIndented = true }));
Console.WriteLine($"{formato.Name} in {sav.Version}: scritti {scritti.Count} su {liberi.Count} posti liberi, esclusi {esclusi.Count}, riletti diversi {differenti}, riletti contestati {contestatiRiletti}");
if (delRicevente)
    Console.WriteLine($"geolocalizzazione del salvataggio data a {alRicevente} esemplari che la libreria non riscrive, conservata in {conservate.Count}");
Console.WriteLine(prossimo < file.Count ? $"restano file: il prossimo giro parte da {prossimo}" : "tutti i file dei lotti sono stati considerati");
return differenti == 0 && contestatiRiletti == 0 ? 0 : 1;

// La cartella di un lotto nell'origine: il percorso relativo alla cartella lotti che la contiene, con barre in avanti,
// oppure il solo nome della cartella se nessun antenato si chiama lotti. E' la regola di tools/pkhex-giudica.
static string ChiaveDelLotto(string radice)
{
    var cartella = radice.TrimEnd(Path.DirectorySeparatorChar, Path.AltDirectorySeparatorChar);
    for (var antenato = Path.GetDirectoryName(cartella); antenato != null; antenato = Path.GetDirectoryName(antenato))
        if (Path.GetFileName(antenato).Equals("lotti", StringComparison.OrdinalIgnoreCase))
            return Path.GetRelativePath(antenato, cartella).Replace(Path.DirectorySeparatorChar, '/');
    return Path.GetFileName(cartella);
}

// Se B coincide con A dopo avergli dato i campi che la conversione assegna da se', restituisce quali campi e' servito
// copiare; altrimenti null. I campi sono due, misurati il 2026-10-07: il sentimento del ricordo del detentore, che
// `PK5.ConvertToPK6` sceglie a caso (`PK5.cs` riga 479), e la data d'incontro, che `PK3.ConvertToPK4` pone uguale al
// giorno della conversione come il Parco Amici (`PK3.cs` riga 255). La stessa regola sta in `tools/pkhex-confronta-copie`,
// funzione `CampiDiConversione`, e non si cambia qui senza cambiarla la'.
static string? CampiDiConversione(PKM a, PKM b)
{
    static byte[] Dati(PKM pk) { var d = new byte[pk.SIZE_STORED]; pk.WriteDecryptedDataStored(d); return d; }
    var copia = b.Clone();
    var campi = new List<string>();
    if (a is IMemoryHT ma && copia is IMemoryHT mc && ma.HandlingTrainerMemoryFeeling != mc.HandlingTrainerMemoryFeeling)
    {
        mc.HandlingTrainerMemoryFeeling = ma.HandlingTrainerMemoryFeeling;
        campi.Add("il sentimento del ricordo");
    }
    if (a.MetDate != copia.MetDate)
    {
        copia.MetDate = a.MetDate;
        campi.Add("la data d'incontro");
    }
    copia.RefreshChecksum();
    return campi.Count > 0 && Dati(a).AsSpan().SequenceEqual(Dati(copia)) ? string.Join(" e ", campi) : null;
}
