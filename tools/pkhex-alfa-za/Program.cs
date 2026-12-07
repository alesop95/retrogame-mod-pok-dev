// Gli incontri Alfa di Leggende Z-A e del suo DLC, letti dalle tabelle della libreria del verificatore (clone in
// _notes/fonti/cloni/pkhex, versione in tools/pkhex-versione.txt).
//
// Perche' esiste. Il 2026-12-02 il proprietario ha chiesto la lista completa degli Alfa di Leggende Z-A e del DLC con la
// taglia XL, da confrontare con quelli che ha gia' preso giocando (voce 22 delle pendenze, fase Switch). In Z-A un Alfa
// nasce sempre con la taglia massima: la libreria lo costruisce con scala 255 (EncounterSlot9a, GenerateParam9a con
// SizeType9.VALUE e Scale 255, e lo stesso valore negli incontri fissi e nei doni Alfa). La lista degli Alfa XL e' quindi
// la lista degli incontri Alfa, e la si legge dalle stesse tabelle con cui il verificatore giudica.
//
// Che cosa legge. Le aree selvatiche del gioco base (Encounters9a.Slots) e dell'Iperspazio di Lumiose del DLC
// (Encounters9a.Hyperspace, luogo 273), tenendo le caselle con IsAlpha; gli incontri fissi (Encounters9a.Static) e i
// doni (Encounters9a.Gifts) con IsAlpha. Le tabelle sono campi interni e si leggono per riflessione: lo strumento si
// ferma se un campo atteso manca, invece di contare zero.
//
// Uso:  dotnet run -c Release -- [USCITA.json]
//       predefinito: pokedex-home-completo/data/alfa-za.json (i percorsi si risolvono risalendo fino a CLAUDE.md)
using System.Reflection;
using System.Text.Json;
using System.Text.Json.Nodes;
using PKHeX.Core;

string radice = Directory.GetCurrentDirectory();
while (!File.Exists(Path.Combine(radice, "CLAUDE.md")) && Directory.GetParent(radice) is { } p) radice = p.FullName;
string uscita = args.Length > 0 ? args[0] : Path.Combine(radice, "pokedex-home-completo", "data", "alfa-za.json");

var it = GameInfo.GetStrings("it");
var asm = typeof(PKM).Assembly;
var classe = asm.GetType("PKHeX.Core.Encounters9a") ?? throw new InvalidOperationException("classe Encounters9a assente");
Array Campo(string nome) => (Array)(classe.GetField(nome, BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic)
    ?? throw new InvalidOperationException("campo assente Encounters9a." + nome)).GetValue(null)!;

string Forma(ushort s, byte f)
{
    if (f == 0) return "";
    var forme = FormConverter.GetFormList(s, it.types, it.forms, GameInfo.GenderSymbolASCII, EntityContext.Gen9a);
    return f < forme.Length ? forme[f] : f.ToString();
}
string Luogo(ushort l) => it.GetLocationName(false, l, 9, 9, GameVersion.ZA);

var voci = new List<JsonObject>();
void Aggiungi(string fonte, ushort s, byte f, int lvMin, int lvMax, ushort luogo, string tipo, string cromatico)
{
    voci.Add(new JsonObject
    {
        ["numero"] = (int)s, ["specie"] = it.specieslist[s], ["forma_n"] = (int)f, ["forma"] = Forma(s, f),
        ["livello_min"] = lvMin, ["livello_max"] = lvMax, ["luogo_n"] = (int)luogo, ["luogo"] = Luogo(luogo),
        ["fonte"] = fonte, ["tipo"] = tipo, ["cromatico"] = cromatico,
    });
}
foreach (var (campo, fonte) in new[] { ("Slots", "gioco base"), ("Hyperspace", "DLC Mega Dimensione, Iperspazio di Lumiose") })
    foreach (EncounterArea9a area in Campo(campo))
        foreach (var sl in area.Slots.Where(x => x.IsAlpha))
            Aggiungi(fonte, sl.Species, sl.Form, sl.LevelMin, sl.LevelMax, area.Location, "selvatico", sl.Shiny.ToString());
foreach (EncounterStatic9a st in Campo("Static"))
    if (st.IsAlpha)
        Aggiungi(st.Location == EncounterArea9a.LocationHyperspace ? "DLC Mega Dimensione, Iperspazio di Lumiose" : "gioco base", st.Species, st.Form, st.Level, st.Level, st.Location, "fisso o missione", st.Shiny.ToString());
foreach (EncounterGift9a g in Campo("Gifts"))
    if (g.IsAlpha)
        Aggiungi("gioco base", g.Species, g.Form, g.Level, g.Level, g.Location, "dono (fossile)", g.Shiny.ToString());

// una specie e forma per riga per l'elenco da spuntare, con tutti i luoghi in cui l'Alfa compare
var perSpecie = voci.GroupBy(v => ((int)v["numero"]!, (int)v["forma_n"]!)).OrderBy(g => g.Key)
    .Select(g => new JsonObject
    {
        ["numero"] = g.Key.Item1, ["specie"] = (string)g.First()["specie"]!, ["forma_n"] = g.Key.Item2, ["forma"] = (string)g.First()["forma"]!,
        ["solo_dlc"] = g.All(v => ((string)v["fonte"]!).StartsWith("DLC")),
        ["luoghi"] = new JsonArray(g.Select(v => (JsonNode)$"{v["luogo"]} ({v["tipo"]}, livello {v["livello_min"]}{((int)v["livello_min"]! != (int)v["livello_max"]! ? "-" + v["livello_max"] : "")}{(((string)v["fonte"]!).StartsWith("DLC") ? ", DLC" : "")})").Distinct().ToArray()),
    }).ToList();

var doc = new JsonObject
{
    ["nota"] = "Generato da tools/pkhex-alfa-za: gli incontri Alfa di Leggende Z-A e del DLC dalle tabelle della libreria " + (typeof(PKM).Assembly.GetName().Version?.ToString() ?? "")
        + ". Ogni Alfa ha la taglia massima (scala 255, XL), quindi la lista degli Alfa XL e' questa.",
    ["incontri"] = voci.Count,
    ["specie_e_forme"] = perSpecie.Count,
    ["solo_dlc"] = perSpecie.Count(x => (bool)x["solo_dlc"]!),
    ["elenco"] = new JsonArray(perSpecie.ToArray()),
    ["voci"] = new JsonArray(voci.ToArray()),
};
File.WriteAllText(uscita, doc.ToJsonString(new JsonSerializerOptions { WriteIndented = true, Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping }).ReplaceLineEndings("\r\n") + "\r\n"); // CRLF esplicito come il file tracciato: la riga finale in LF lo rendeva misto (check-eol, 2026-12-07)
Console.WriteLine($"incontri Alfa {voci.Count}, specie e forme {perSpecie.Count}, solo nel DLC {perSpecie.Count(x => (bool)x["solo_dlc"]!)}");
foreach (var gr in voci.GroupBy(v => ((string)v["fonte"]!, (string)v["tipo"]!)))
    Console.WriteLine($"  {gr.Key.Item1}, {gr.Key.Item2}: {gr.Count()}");
