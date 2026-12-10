// Toglie dei posti dai box di una copia di un salvataggio, scrivendo una copia nuova, con la libreria del verificatore
// compilata dal clone in _notes/fonti/cloni/pkhex.
//
// Perche' esiste. Il 2026-12-10 il censimento verificato delle copie secondarie (tools/censimento-parcheggio.py) ha
// trovato 27 esemplari dei giri 20 e 22 che in HOME avrebbero un gemello uguale in tutto cio' che il progetto misura. Il
// proprietario: «se ce li devo mettere e cancellare doppioni non ce li metto per niente». Invece di rifare i giri si
// tolgono quei posti dalla copia: restano dei posti vuoti, e gli altri esemplari non si spostano, cosi' i controlli dei
// box del runbook restano validi.
//
// Uso: dotnet run -c Release -- PARTENZA DESTINAZIONE box:posto[,box:posto...]
// Box e posto contano da 1, come in tools/pkhex-elenco-copie. La destinazione non si scrive se esiste gia'. Dopo il
// salvataggio la copia si rilegge: i posti tolti devono essere vuoti e ogni altro posto identico byte per byte alla
// partenza, altrimenti la copia nuova si cancella e lo strumento esce con 1.
using PKHeX.Core;

if (args.Length != 3) { Console.Error.WriteLine("uso: PARTENZA DESTINAZIONE box:posto[,box:posto...]"); return 2; }
var (da, a) = (args[0], args[1]);
if (File.Exists(a)) { Console.Error.WriteLine("la destinazione esiste gia': " + a); return 2; }
var sav = SaveUtil.GetSaveFile(da) ?? throw new Exception("salvataggio non riconosciuto: " + da);
int n = sav.BoxSlotCount;
var togli = args[2].Split(',').Select(s => s.Split(':')).Select(p => (int.Parse(p[0]) - 1) * n + int.Parse(p[1]) - 1).ToHashSet();
var prima = Enumerable.Range(0, sav.SlotCount).Select(i => Dati(sav.GetBoxSlotAtIndex(i))).ToArray();
foreach (var i in togli)
{
    if (sav.GetBoxSlotAtIndex(i).Species == 0) { Console.Error.WriteLine("posto gia' vuoto: indice " + i); return 1; }
    sav.SetBoxSlotAtIndex(sav.BlankPKM, i);
}
Directory.CreateDirectory(Path.GetDirectoryName(Path.GetFullPath(a))!);
File.WriteAllBytes(a, sav.Write().ToArray());
var riletto = SaveUtil.GetSaveFile(a) ?? throw new Exception("copia nuova non rileggibile");
int pieni = 0;
for (int i = 0; i < riletto.SlotCount; i++)
{
    var pk = riletto.GetBoxSlotAtIndex(i);
    bool ok = togli.Contains(i) ? pk.Species == 0 : Dati(pk).AsSpan().SequenceEqual(prima[i]);
    if (!ok) { File.Delete(a); Console.Error.WriteLine("rilettura diversa all'indice " + i + ": copia cancellata"); return 1; }
    if (pk.Species != 0) pieni++;
}
Console.WriteLine($"tolti {togli.Count} posti; esemplari nella copia nuova: {pieni}; rilettura identica negli altri posti");
return 0;

static byte[] Dati(PKM pk) { var d = new byte[pk.SIZE_STORED]; pk.WriteDecryptedDataStored(d); return d; }
