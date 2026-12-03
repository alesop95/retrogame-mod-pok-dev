// Incontri fissi, doni, uova e scambi in gioco di Diamante, Perla, Platino e della quinta, sesta e settima generazione,
// elencati per gioco esatto dalle tabelle della libreria del verificatore (clone in _notes/fonti/cloni/pkhex).
//
// Perche' esiste. La misura degli statici di `tools/controllo-prima-di-bank.py` considera gemelli i giochi della stessa
// famiglia e si fida dell'incontro che la libreria sceglie per l'esemplare; il 2026-12-02 le decompilazioni di terza e
// quarta generazione hanno mostrato che cosi' sfuggono esemplari veri (ADR-161). Per i giochi senza decompilazione
// completa, cioe' Diamante, Perla, la quinta, la sesta e la settima generazione, la fonte resta la libreria: questo
// strumento ne estrae ogni voce con il gioco, il livello, il luogo e, per gli scambi, l'ID dell'allenatore, e
// `tools/statici-per-gioco.py` le confronta con HOME.
//
// Le tabelle sono campi interni della libreria e si leggono per riflessione: lo strumento si ferma se una classe attesa
// manca, invece di contare zero.
//
// Uso:  dotnet run -c Release -- [USCITA.json]   predefinito: _notes/lavoro/statici-per-gioco-voci.json
using System.Reflection;
using System.Text.Json;
using System.Text.Json.Nodes;
using PKHeX.Core;

// --pikachu-compagno: le carte dono di settima generazione del Pikachu con il berretto Compagno e se ammettono il
// cromatico (pagina «Bank-Exclusive Entities»: per un difetto del codice QR di Ultrasole e Ultraluna sarebbe possibile)
if (args.Length > 0 && args[0] == "--pikachu-compagno")
{
    foreach (var g in EncounterEvent.MGDB_G7.Where(g => g.Species == 25 && g.Form == 7))
        Console.WriteLine($"WC7 {g.CardID} «{g.CardTitle}» cromatico: {g.Shiny} PIDType {g.PIDType} lingua {g.Language}");
    return;
}
// --cromatici-da-doni USCITA.json: per ogni specie e forma, le carte dono dalla terza alla settima generazione che
// ammettono il cromatico (Shiny diverso da Never). La misura dei cromatici escludeva le carte dono (ADR-161).
if (args.Length > 1 && args[0] == "--cromatici-da-doni")
{
    var arr = new JsonArray();
    var tutti = new List<IEncounterable>();
    tutti.AddRange(EncounterEvent.MGDB_G4.Where(g => g.IsEntity)); tutti.AddRange(EncounterEvent.MGDB_G5.Where(g => g.IsEntity));
    tutti.AddRange(EncounterEvent.MGDB_G6.Where(g => g.IsEntity)); tutti.AddRange(EncounterEvent.MGDB_G7.Where(g => g.IsEntity));
    // i doni di terza generazione sono un campo interno della libreria
    var wc3 = typeof(PKM).Assembly.GetType("PKHeX.Core.EncountersWC3")!;
    foreach (var nome in new[] { "Encounter_WC3", "PCNY", "PCJP" })
        if (wc3.GetField(nome, System.Reflection.BindingFlags.Static | System.Reflection.BindingFlags.NonPublic | System.Reflection.BindingFlags.Public)?.GetValue(null) is Array a3)
            foreach (var g in a3) tutti.Add((IEncounterable)g!);
    foreach (var g in tutti.Where(g => g.Shiny != Shiny.Never))
        arr.Add(new JsonObject { ["numero"] = g.Species, ["forma_n"] = g.Form, ["generazione"] = g.Generation,
            ["carta"] = g is MysteryGift mg ? mg.CardTitle : g.LongName, ["cromatico"] = g.Shiny.ToString() });
    File.WriteAllText(args[1], new JsonObject { ["doni"] = arr }.ToJsonString(new JsonSerializerOptions { Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping }));
    Console.WriteLine($"carte dono che ammettono il cromatico: {arr.Count}");
    return;
}
string radice = Directory.GetCurrentDirectory();
while (!File.Exists(Path.Combine(radice, "CLAUDE.md")) && Directory.GetParent(radice) is { } p) radice = p.FullName;
string uscita = args.Length > 0 ? args[0] : Path.Combine(radice, "_notes", "lavoro", "statici-per-gioco-voci.json");

var asm = typeof(PKM).Assembly;
var it = GameInfo.GetStrings("it");
string[] classi = ["Encounters4DPPt", "Encounters5BW", "Encounters5B2W2", "Encounters5DR", "Encounters6XY", "Encounters6AO", "Encounters7SM", "Encounters7USUM"];
static object? Val(object o, params string[] nomi)
{
    foreach (var n in nomi)
    {
        var t = o.GetType();
        var f = t.GetField(n, BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance);
        if (f is not null) return f.GetValue(o);
        var pr = t.GetProperty(n, BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance);
        if (pr is not null) return pr.GetValue(o);
    }
    return null;
}
var voci = new JsonArray();
var conti = new SortedDictionary<string, int>();
foreach (var c in classi)
{
    var tipo = asm.GetType("PKHeX.Core." + c) ?? throw new InvalidOperationException("classe assente " + c);
    foreach (var fld in tipo.GetFields(BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic))
    {
        if (!fld.FieldType.IsArray) continue;
        var el = fld.FieldType.GetElementType()!;
        if (!(el.Name.StartsWith("EncounterStatic") || el.Name.StartsWith("EncounterTrade") || el.Name.StartsWith("EncounterGift"))) continue;
        if (fld.GetValue(null) is not Array arr) continue;
        foreach (var e in arr)
        {
            if (e is null) continue;
            var enc = (IEncounterTemplate)e;
            var v = Val(e, "Version") is GameVersion gv ? gv : enc.Version;
            ushort luogo = Val(e, "Location") is { } l ? Convert.ToUInt16(l) : (ushort)0;
            ushort luogoUovo = Val(e, "EggLocation") is { } el2 ? Convert.ToUInt16(el2) : (ushort)0;
            var tid = Val(e, "TID16", "ID32");
            byte gen = enc.Generation;
            voci.Add(new JsonObject
            {
                ["tabella"] = c + "." + fld.Name, ["classe"] = el.Name, ["numero"] = enc.Species, ["specie"] = it.specieslist[enc.Species],
                ["forma_n"] = enc.Form, ["versione"] = v.ToString(), ["generazione"] = gen, ["livello"] = enc.LevelMin,
                ["luogo"] = luogo == 0 ? "" : it.GetLocationName(false, luogo, gen, gen, v),
                ["uovo"] = enc.IsEgg || luogoUovo != 0, ["id"] = tid?.ToString() ?? "",
                ["cromatico"] = (Val(e, "Shiny") ?? "").ToString(),
            });
            conti[c + "." + fld.Name] = conti.GetValueOrDefault(c + "." + fld.Name) + 1;
        }
    }
}
File.WriteAllText(uscita, new JsonObject { ["nota"] = "Generato da tools/pkhex-statici-per-gioco, libreria " + asm.GetName().Version, ["voci"] = voci }
    .ToJsonString(new JsonSerializerOptions { WriteIndented = true, Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping }) + "\n");
foreach (var kv in conti) Console.WriteLine($"{kv.Key}: {kv.Value}");
Console.WriteLine($"voci {voci.Count}");
