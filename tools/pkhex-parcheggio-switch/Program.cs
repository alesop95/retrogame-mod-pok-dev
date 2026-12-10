// Parcheggio nei giochi per Switch (ADR-164). Ingresso: un JSON {"home": [[specie, forma], ...], "nuovi": [[specie, forma], ...]}.
// Uscita: per ciascun gioco quanti esemplari di HOME e quanti nuovi accetta, e quanti posti hanno i suoi box.
// Il criterio è PersonalTable.<gioco>.IsPresentInGame(specie, forma) di PKHeX.Core; i box sono BoxLayout9 (32), BoxLayout8b (40),
// BoxLayout8a (32), 30 posti ciascuno (SaveFile.BoxSlotCount). Spada e Scudo restano fuori: per un esemplare nato in un
// gioco fino al 3DS HOME tiene i dati d'origine (mosse, sfera, luogo d'incontro) nel lato PK8, cioè quello che Spada e
// Scudo riscrivono (PKH.OriginalGameData, «Gen7 and below» => DataPK8).
using System.Text.Json;
using PKHeX.Core;

var dati = JsonDocument.Parse(File.ReadAllText(args[0])).RootElement;
List<(ushort s, byte f)> Leggi(string k) => dati.GetProperty(k).EnumerateArray().Select(a => ((ushort)a[0].GetInt32(), (byte)a[1].GetInt32())).ToList();
var home = Leggi("home");
var nuovi = Leggi("nuovi");
var giochi = new (string nome, Func<ushort, byte, bool> accetta, int box)[]
{
    ("Scarlatto o Violetto", (s, f) => PersonalTable.SV.IsPresentInGame(s, f), 32),
    ("Diamante Lucente o Perla Splendente", (s, f) => PersonalTable.BDSP.IsPresentInGame(s, f), 40),
    ("Leggende Pokémon: Arceus", (s, f) => PersonalTable.LA.IsPresentInGame(s, f), 32),
    ("Leggende Pokémon Z-A", (s, f) => PersonalTable.ZA.IsPresentInGame(s, f), 32),
};
Console.WriteLine($"esemplari: HOME {home.Count}, nuovi {nuovi.Count}");
foreach (var (nome, accetta, box) in giochi)
    Console.WriteLine($"{nome}\tposti per salvataggio {box * 30}\taccetta HOME {home.Count(x => accetta(x.s, x.f))}\taccetta nuovi {nuovi.Count(x => accetta(x.s, x.f))}");
bool Qualche(ushort s, byte f) => giochi.Any(g => g.accetta(s, f));
Console.WriteLine($"in almeno un gioco: HOME {home.Count(x => Qualche(x.s, x.f))}, nuovi {nuovi.Count(x => Qualche(x.s, x.f))}");
bool SvBd(ushort s, byte f) => giochi[0].accetta(s, f) || giochi[1].accetta(s, f);
Console.WriteLine($"in Scarlatto, Violetto, Diamante Lucente o Perla Splendente: HOME {home.Count(x => SvBd(x.s, x.f))}, nuovi {nuovi.Count(x => SvBd(x.s, x.f))}");
// Con un secondo argomento scrive, per ogni coppia (specie, forma) di "home" e "nuovi", i giochi che la accettano: lo usa
// `tools/censimento-parcheggio.py` per scegliere esemplare per esemplare dove si può parcheggiare (2026-12-10).
if (args.Length > 1)
{
    var tutte = home.Concat(nuovi).Distinct().Select(x => new { specie = x.s, forma = x.f, giochi = giochi.Where(g => g.accetta(x.s, x.f)).Select(g => g.nome).ToArray() });
    File.WriteAllText(args[1], JsonSerializer.Serialize(tutte));
}
