// Gli incontri selvatici che lasciano sul Pokémon una traccia unica, dalla terza alla settima generazione, letti dalle
// tabelle degli incontri della libreria del verificatore (clone in _notes/fonti/cloni/pkhex).
//
// Perche' esiste. ADR-050 mette nel perimetro di produzione prima della chiusura di Bank gli incontri che una condizione
// sblocca. `tools/censimento-condizionati.py` li censiva dalla prima alla quinta generazione e dichiarava, a torto, che
// dalla sesta "la questione della scadenza non si pone" (ADR-160). Il 2026-12-02 il proprietario ha chiesto la prova che
// nessuna specie sia unica "per un motivo di gioco" dalla terza alla settima generazione: questo strumento applica a
// tutti i giochi gli stessi tre criteri del censimento, sulle stesse tabelle che il verificatore usa per giudicare.
//
// I tre criteri, per ogni gioco.
//   casella: un'area il cui tipo e' una condizione (spaccaroccia, sciame, colpo di testa, gara di scarabei, albero del
//     miele, zona safari, grotta nascosta, orda, Safari Amici, richiamo d'aiuto, Poke' Spot di XD); voce = specie, forma,
//     tipo, con i luoghi in cui la condizione la porta.
//   area monospecie: un'area (luogo e tipo) con una specie sola, che nel gioco non compare in nessun'altra area.
//   luogo dedicato: un luogo che in tutte le sue aree ospita una specie sola.
// Le voci si fondono per generazione, criterio, specie, forma e tipo o luogo, su tutti i giochi della generazione.
//
// Le tabelle sono campi interni della libreria e si leggono per riflessione; i nomi dei campi sono quelli del clone al
// commit registrato in tools/pkhex-versione.txt. Lo strumento si ferma se un campo atteso manca, invece di contare zero.
//
// Uso:  dotnet run -c Release -- [USCITA.json]
//       predefinito: _notes/lavoro/condizionati-3-7-voci.json (i percorsi si risolvono risalendo fino a CLAUDE.md)
using System.Reflection;
using System.Text.Json;
using System.Text.Json.Nodes;
using PKHeX.Core;

string radice = Directory.GetCurrentDirectory();
while (!File.Exists(Path.Combine(radice, "CLAUDE.md")) && Directory.GetParent(radice) is { } p) radice = p.FullName;
string uscita = args.Length > 0 ? args[0] : Path.Combine(radice, "_notes", "lavoro", "condizionati-3-7-voci.json");

var it = GameInfo.GetStrings("it");
var asm = typeof(PKM).Assembly;
var tabelle = new (string classe, string campo, int gen)[]
{
    ("Encounters3RSE", "SlotsR", 3), ("Encounters3RSE", "SlotsS", 3), ("Encounters3RSE", "SlotsE", 3), ("Encounters3RSE", "SlotsSwarmRSE", 3),
    ("Encounters3FRLG", "SlotsFR", 3), ("Encounters3FRLG", "SlotsLG", 3), ("Encounters3XD", "Slots", 3),
    ("Encounters4DPPt", "SlotsD", 4), ("Encounters4DPPt", "SlotsP", 4), ("Encounters4DPPt", "SlotsPt", 4),
    ("Encounters4HGSS", "SlotsHG", 4), ("Encounters4HGSS", "SlotsSS", 4),
    ("Encounters5BW", "SlotsB", 5), ("Encounters5BW", "SlotsW", 5), ("Encounters5B2W2", "SlotsB2", 5), ("Encounters5B2W2", "SlotsW2", 5),
    ("Encounters6XY", "SlotsX", 6), ("Encounters6XY", "SlotsY", 6), ("Encounters6AO", "SlotsA", 6), ("Encounters6AO", "SlotsO", 6),
    ("Encounters7SM", "SlotsSN", 7), ("Encounters7SM", "SlotsMN", 7), ("Encounters7USUM", "SlotsUS", 7), ("Encounters7USUM", "SlotsUM", 7),
};
// i tipi di area che sono una condizione, per generazione (nomi degli enum SlotType della libreria)
var condizione = new Dictionary<int, Func<string, bool>>
{
    [3] = t => t.Contains("Rock_Smash") || t.Contains("Swarm") || t == "PokeSpot",
    [4] = t => t is "Rock_Smash" or "Headbutt" or "HeadbuttSpecial" or "BugContest" or "HoneyTree" || t.StartsWith("Safari"),
    [5] = t => t is "Swarm" or "HiddenGrotto",
    [6] = t => t is "Rock_Smash" or "Horde" or "FriendSafari",
    [7] = t => t is "SOS",
};

static object Membro(object o, string nome)
{
    var t = o.GetType();
    var f = t.GetField(nome, BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance);
    if (f is not null) return f.GetValue(o)!;
    var pr = t.GetProperty(nome, BindingFlags.Public | BindingFlags.NonPublic | BindingFlags.Instance);
    if (pr is not null) return pr.GetValue(o)!;
    throw new InvalidOperationException($"campo {nome} assente in {t.Name}");
}
static object? MembroOpz(object o, string nome)
{
    try { return Membro(o, nome); } catch (InvalidOperationException) { return null; }
}

// area: gioco, gen, luogo, tipo, specie+forma
var aree = new List<(string gioco, int gen, ushort luogo, string tipo, List<(ushort s, byte f)> specie, GameVersion v)>();
foreach (var (classe, campo, gen) in tabelle)
{
    var tipo = asm.GetType("PKHeX.Core." + classe) ?? throw new InvalidOperationException("classe assente " + classe);
    var fld = tipo.GetField(campo, BindingFlags.Static | BindingFlags.Public | BindingFlags.NonPublic) ?? throw new InvalidOperationException($"campo assente {classe}.{campo}");
    var arr = (Array)fld.GetValue(null)!;
    foreach (var a in arr)
    {
        var v = (GameVersion)Membro(a!, "Version");
        ushort luogo = Convert.ToUInt16(Membro(a!, "Location"));
        string t = classe == "Encounters3XD" ? "PokeSpot" : MembroOpz(a!, "Type")?.ToString() ?? "Standard";
        var sl = (Array)Membro(a!, "Slots");
        var sp = new List<(ushort, byte)>();
        foreach (var s in sl) sp.Add(((ushort)Membro(s!, "Species"), (byte)Membro(s!, "Form")));
        aree.Add((v.ToString(), gen, luogo, t, sp, v));
    }
}

string NomeLuogo(int gen, ushort l, GameVersion v) => it.GetLocationName(false, l, (byte)gen, (byte)gen, v);

var voci = new SortedDictionary<string, (int gen, string criterio, int s, int f, string chiave, SortedSet<string> giochi, SortedSet<string> luoghi)>();
void Aggiungi(int gen, string criterio, int s, int f, string chiave, string gioco, string luogo)
{
    var k = $"{gen}|{criterio}|{s:0000}|{f}|{chiave}";
    if (!voci.TryGetValue(k, out var v)) voci[k] = v = (gen, criterio, s, f, chiave, new SortedSet<string>(), new SortedSet<string>());
    v.giochi.Add(gioco); v.luoghi.Add(luogo);
}
foreach (var g in aree.GroupBy(a => a.gioco))
{
    var lista = g.ToList();
    int gen = lista[0].gen;
    // casella: come nel censimento, solo le specie che nel gioco si incontrano allo stato selvatico esclusivamente in aree
    // condizionate (colonna «Specie solo da condizione» di CENSIMENTO-CONDIZIONATI.md)
    var ordinarie = lista.Where(a => !condizione[gen](a.tipo)).SelectMany(a => a.specie.Select(x => x.s)).ToHashSet();
    foreach (var a in lista.Where(a => condizione[gen](a.tipo)))
        foreach (var (s, f) in a.specie.Distinct().Where(x => !ordinarie.Contains(x.s)))
            Aggiungi(gen, "casella", s, f, a.tipo, g.Key, NomeLuogo(gen, a.luogo, a.v));
    // area monospecie esclusiva
    var aree_per_specie = lista.SelectMany((a, i) => a.specie.Select(x => (x.s, i))).GroupBy(x => x.s).ToDictionary(x => x.Key, x => x.Select(y => y.i).Distinct().Count());
    foreach (var a in lista)
    {
        var dist = a.specie.Select(x => x.s).Distinct().ToList();
        if (dist.Count == 1 && aree_per_specie[dist[0]] == 1)
            Aggiungi(gen, "area monospecie", dist[0], a.specie[0].f, NomeLuogo(gen, a.luogo, a.v), g.Key, NomeLuogo(gen, a.luogo, a.v));
    }
    // luogo dedicato
    foreach (var l in lista.GroupBy(a => a.luogo))
    {
        var dist = l.SelectMany(a => a.specie.Select(x => x.s)).Distinct().ToList();
        if (dist.Count == 1)
            Aggiungi(gen, "luogo dedicato", dist[0], l.First().specie[0].f, NomeLuogo(gen, l.Key, l.First().v), g.Key, NomeLuogo(gen, l.Key, l.First().v));
    }
}

var arr2 = new JsonArray();
foreach (var v in voci.Values)
    arr2.Add(new JsonObject
    {
        ["generazione"] = v.gen, ["criterio"] = v.criterio, ["numero"] = v.s, ["forma_n"] = v.f, ["specie"] = it.specieslist[v.s],
        ["chiave"] = v.chiave, ["giochi"] = new JsonArray(v.giochi.Select(x => (JsonNode)x!).ToArray()),
        ["luoghi"] = new JsonArray(v.luoghi.Select(x => (JsonNode)x!).ToArray()),
    });
var doc = new JsonObject
{
    ["nota"] = "Generato da tools/pkhex-condizionati: incontri selvatici dalla terza alla settima generazione che lasciano una traccia unica (casella condizionata, area monospecie esclusiva, luogo dedicato). Libreria " + asm.GetName().Version,
    ["aree_lette"] = aree.Count,
    ["voci"] = arr2,
};
File.WriteAllText(uscita, doc.ToJsonString(new JsonSerializerOptions { WriteIndented = true, Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping }) + "\n");
foreach (var gr in voci.Values.GroupBy(v => (v.gen, v.criterio)).OrderBy(x => x.Key))
    Console.WriteLine($"generazione {gr.Key.gen}, {gr.Key.criterio}: {gr.Count()} voci");
Console.WriteLine($"aree lette {aree.Count}, voci {voci.Count}");
