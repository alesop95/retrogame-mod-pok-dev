// Quali cromatici di HOME si ottengono ancora dopo la chiusura di Bank (2027-02-26) e quali restano "solo dai giochi
// del 3DS e precedenti", misurato su TUTTO lo spazio specie+forma e non sulle voci che una fonte nomina.
//
// Perche' esiste. Il 2026-11-30 il proprietario ha scoperto da un video che mancava un Rattata di Alola cromatico di
// origine 3DS: i lotti avevano coperto solo i cromatici che qualche fonte aveva nominato (lezione L-018: un'impossibilita'
// si misura su ogni gioco che potrebbe produrla). Qui la misura e' sistematica e rilanciabile.
//
// Universo. Ogni coppia specie+forma presente in almeno una tabella personale tra Gen 1 e Gen 9 (Z-A compresa), tolte le
// forme che HOME non deposita: da sola battaglia (generazioni 7, 8 e 9), fuse, totem, indici di forma inesistenti e Pichu dalle orecchie a punta (forma 1). Per Pikachu le forme 1-6 sono i berretti, che HOME conosce: i cosplay della Gen 6 hanno gli stessi indici ma
// non entrano in HOME e non si distinguono per indice, quindi non si escludono.
//
// Che cosa conta come ottenibile dopo Bank. Un incontro NON dono segreto che, per la libreria, ammette il cromatico in
// uno di: Spada/Scudo (tane, statici, selvatici, uova), Diamante Lucente/Perla Splendente, Leggende Arceus, Scarlatto/
// Violetto (DLC compresi), Let's Go, Leggende Z-A, e Pokemon GO (verso HOME e verso Let's Go). Si genera l'esemplare
// dall'incontro, lo si rende cromatico e lo si giudica con LegalityAnalysis: vale solo se resta legale. Le evoluzioni sono
// comprese (il generatore parte dalla specie cercata e risale la catena), le uova pure (Masuda). Gli incontri che il flag
// ammette ma la prova rifiuta si elencano come "ambigui", perche' potrebbero essere un limite della prova e non del gioco.
// GO: conta solo una finestra ancora aperta (fine non indicata o dal 2026-11-01); una finestra chiusa e' registrata a parte.
//
// Confronto e vie di produzione. Si contano, nella collezione (giudizi dei lotti), i cromatici conformi di ogni voce; per le
// voci solo-3DS senza copia si cerca, in Ultrasole/Ultraluna, Rubino Omega/Zaffiro Alpha, X/Y e poi i giochi piu' vecchi,
// un incontro non-dono, non bloccato, che resti legale da cromatico.
//
// Uso:  dotnet run -c Release -- COLLEZIONE.json [USCITA.json]
//       COLLEZIONE è obbligatoria ed è il giudizio corrente, GIUDIZIO_CORRENTE di tools/in_home.py, che lo stampa con
//       python -c "import sys; sys.path.insert(0, 'tools'); import in_home; print(in_home.GIUDIZIO_CORRENTE)"
//       USCITA ha per predefinito pokedex-home-completo/data/cromatici-solo-3ds.json, risolto risalendo fino alla cartella
//       con CLAUDE.md. Fino al 2026-12-23 anche la collezione aveva un predefinito, il nome del giudizio scritto qui a mano:
//       al punto 18 di un giro si aggiornava in_home.py e questo restava al giro precedente senza nessun errore.
using System.Text.Json;
using System.Text.Json.Nodes;
using PKHeX.Core;

string radice = Directory.GetCurrentDirectory();
while (!File.Exists(Path.Combine(radice, "CLAUDE.md")) && Directory.GetParent(radice) is { } p) radice = p.FullName;
if (args.Length == 0)
{
    Console.Error.WriteLine("uso: dotnet run -c Release -- COLLEZIONE.json [USCITA.json]; COLLEZIONE è GIUDIZIO_CORRENTE di tools/in_home.py");
    Environment.Exit(2);
}
string collezione = args[0];
string uscita = args.Length > 1 ? args[1] : Path.Combine(radice, "pokedex-home-completo", "data", "cromatici-solo-3ds.json");

var it = GameInfo.GetStrings("it");
var en = GameInfo.GetStrings("en");

// Giochi che raggiungono ancora HOME dopo Bank (piu' GO, sotto).
var switchGiochi = new (GameVersion v, string nome, Func<PKM> nuovo, IPersonalTable pt, EntityContext ctx, byte gen)[]
{
    (GameVersion.SL, "Scarlatto", () => new PK9(), PersonalTable.SV, EntityContext.Gen9, 9),
    (GameVersion.VL, "Violetto", () => new PK9(), PersonalTable.SV, EntityContext.Gen9, 9),
    (GameVersion.ZA, "Leggende Pokémon Z-A", () => new PA9(), PersonalTable.ZA, EntityContext.Gen9a, 9),
    (GameVersion.SW, "Spada", () => new PK8(), PersonalTable.SWSH, EntityContext.Gen8, 8),
    (GameVersion.SH, "Scudo", () => new PK8(), PersonalTable.SWSH, EntityContext.Gen8, 8),
    (GameVersion.BD, "Diamante Lucente", () => new PB8(), PersonalTable.BDSP, EntityContext.Gen8b, 8),
    (GameVersion.SP, "Perla Splendente", () => new PB8(), PersonalTable.BDSP, EntityContext.Gen8b, 8),
    (GameVersion.PLA, "Leggende Pokémon Arceus", () => new PA8(), PersonalTable.LA, EntityContext.Gen8a, 8),
    (GameVersion.GP, "Let's Go Pikachu", () => new PB7(), PersonalTable.GG, EntityContext.Gen7b, 7),
    (GameVersion.GE, "Let's Go Eevee", () => new PB7(), PersonalTable.GG, EntityContext.Gen7b, 7),
};
// Giochi di produzione, in ordine di preferenza.
var vecchi = new (GameVersion v, string nome, Func<PKM> nuovo, EntityContext ctx, byte gen)[]
{
    (GameVersion.UM, "Ultraluna", () => new PK7(), EntityContext.Gen7, 7),
    (GameVersion.US, "Ultrasole", () => new PK7(), EntityContext.Gen7, 7),
    (GameVersion.AS, "Zaffiro Alpha", () => new PK6(), EntityContext.Gen6, 6),
    (GameVersion.OR, "Rubino Omega", () => new PK6(), EntityContext.Gen6, 6),
    (GameVersion.X, "X", () => new PK6(), EntityContext.Gen6, 6),
    (GameVersion.Y, "Y", () => new PK6(), EntityContext.Gen6, 6),
    (GameVersion.MN, "Luna", () => new PK7(), EntityContext.Gen7, 7),
    (GameVersion.SN, "Sole", () => new PK7(), EntityContext.Gen7, 7),
    (GameVersion.B2, "Nero 2", () => new PK5(), EntityContext.Gen5, 5),
    (GameVersion.W2, "Bianco 2", () => new PK5(), EntityContext.Gen5, 5),
    (GameVersion.B, "Nero", () => new PK5(), EntityContext.Gen5, 5),
    (GameVersion.W, "Bianco", () => new PK5(), EntityContext.Gen5, 5),
    (GameVersion.HG, "HeartGold", () => new PK4(), EntityContext.Gen4, 4),
    (GameVersion.SS, "SoulSilver", () => new PK4(), EntityContext.Gen4, 4),
    (GameVersion.Pt, "Platino", () => new PK4(), EntityContext.Gen4, 4),
    (GameVersion.D, "Diamante", () => new PK4(), EntityContext.Gen4, 4),
    (GameVersion.P, "Perla", () => new PK4(), EntityContext.Gen4, 4),
    (GameVersion.E, "Smeraldo", () => new PK3(), EntityContext.Gen3, 3),
    (GameVersion.FR, "Rosso Fuoco", () => new PK3(), EntityContext.Gen3, 3),
    (GameVersion.LG, "Verde Foglia", () => new PK3(), EntityContext.Gen3, 3),
    (GameVersion.R, "Rubino", () => new PK3(), EntityContext.Gen3, 3),
    (GameVersion.S, "Zaffiro", () => new PK3(), EntityContext.Gen3, 3),
    (GameVersion.C, "Cristallo", () => new PK2(), EntityContext.Gen2, 2),
    (GameVersion.GD, "Oro", () => new PK2(), EntityContext.Gen2, 2),
    (GameVersion.SI, "Argento", () => new PK2(), EntityContext.Gen2, 2),
};

// Universo: tutte le tabelle personali.
var tutte = new IPersonalTable[] { PersonalTable.ZA, PersonalTable.SV, PersonalTable.SWSH, PersonalTable.BDSP, PersonalTable.LA, PersonalTable.GG,
    PersonalTable.USUM, PersonalTable.SM, PersonalTable.AO, PersonalTable.XY, PersonalTable.B2W2, PersonalTable.BW, PersonalTable.HGSS,
    PersonalTable.Pt, PersonalTable.DP, PersonalTable.E, PersonalTable.FR, PersonalTable.LG, PersonalTable.RS, PersonalTable.C, PersonalTable.GS };
bool NonDepositabile(ushort s, byte f)
{
    if (s == 172 && f == 1) return true;              // Pichu dalle orecchie a punta
    foreach (byte fmt in new byte[] { 7, 8, 9 })
        if (FormInfo.IsBattleOnlyForm(s, f, fmt) || FormInfo.IsFusedForm(s, f, fmt)) return true;
    if (FormInfo.IsTotemForm(s, f, EntityContext.Gen7)) return true;
    return false;
}
var universo = new List<(ushort s, byte f)>();
int esclusi = 0;
for (ushort s = 1; s <= 1025; s++)
{
    int nf = 1;
    foreach (var t in tutte) if (s <= t.MaxSpeciesID) nf = Math.Max(nf, t[s].FormCount);
    for (byte f = 0; f < nf; f++)
    {
        bool presente = false;
        foreach (var t in tutte) if (s <= t.MaxSpeciesID && t.IsPresentInGame(s, f)) { presente = true; break; }
        if (!presente) continue;
        var nomiF = FormConverter.GetFormList(s, en.types, en.forms, GameInfo.GenderSymbolASCII, EntityContext.Gen9);
        if (nomiF.Length > 1 && f >= nomiF.Length) { esclusi++; continue; } // indice di forma che non esiste
        if (NonDepositabile(s, f)) { esclusi++; continue; }
        universo.Add((s, f));
    }
}

// Collezione: cromatici conformi per (numero, forma_n).
var coll = new Dictionary<(int, int), int>();
using (var fs = File.OpenRead(collezione))
{
    var doc = JsonNode.Parse(fs)!;
    foreach (var c in doc["copie"]!.AsArray())
        foreach (var e in c!["esemplari"]!.AsArray())
        {
            if (e!["cromatico"]?.GetValue<bool>() != true || e["conforme"]?.GetValue<bool>() != true) continue;
            var k = (e["numero"]!.GetValue<int>(), e["forma_n"]?.GetValue<int>() ?? 0);
            coll[k] = coll.GetValueOrDefault(k) + 1;
        }
}

// Un incontro e' ammesso se non e' un dono segreto, non e' una distribuzione a tempo (raid di evento di Spada/Scudo e di
// Scarlatto/Violetto, incursioni "potenti") e il flag non blocca il cromatico.
static bool Candidato(IEncounterable e)
{
    if (e is MysteryGift || e.Shiny == Shiny.Never) return false;
    var n = e.GetType().Name;
    return !(n.StartsWith("EncounterDist") || n.StartsWith("EncounterMight") || n == "EncounterStatic8ND");
}

// Rende cromatico un esemplare generato dall'incontro nel modo in cui lo fa l'incontro (criterio Shiny.Always, cosi' le tane
// e i raid applicano il loro algoritmo, per esempio lo xor 1 dell'Antro Dynamax) e lo giudica con la libreria.
static bool Legale(PKM g, out string motivo)
{
    motivo = "";
    if (!g.IsShiny) g.SetIsShiny(true);
    if (!g.IsShiny) { motivo = "non-cromatizzabile"; return false; }
    if (g is PB7 pb) pb.ResetCalculatedValues();
    g.RefreshChecksum();
    var la = new LegalityAnalysis(g);
    if (!la.Valid) motivo = la.Results.FirstOrDefault(r => !r.Valid).Identifier.ToString();
    return la.Valid;
}
static PKM Genera(IEncounterable e, SimpleTrainerInfo tr)
{
    var c = EncounterCriteria.Unrestricted with { Shiny = Shiny.Always };
    return ((IEncounterConvertible)e).ConvertToPKM(tr, c);
}
// Esito: "" se illegale. "provata" se si ottiene un esemplare cromatico dell'incontro con la specie e la forma cercate (si
// ripete la generazione finche' la forma casuale coincide: Unown, Scatterbug e simili), oppure se la specie e la forma
// imposte restano legali. "su-precedente" se e' legale soltanto l'esemplare dell'incontro prima dell'evoluzione: la catena la
// garantisce il generatore, che ha restituito l'incontro proprio per la specie cercata; non vale per la linea di
// Scatterbug, la cui forma deve coincidere, ne' per la stessa specie con forma diversa.
static string ProvaCromatico(IEncounterable e, ushort s, byte f, SimpleTrainerInfo tr, out string motivo)
{
    motivo = "";
    try
    {
        var viste = new HashSet<byte>();
        for (int i = 0; i < 400; i++)
        {
            var g = Genera(e, tr);
            viste.Add(g.Form);
            if (i == 12 && viste.Count == 1) break; // forma fissa: inutile ripetere
            if (g.Form != f) continue;
            if (g.Species == s && Legale(g, out motivo)) return "provata";
            if (g.Species != s)
            {
                if (Legale(g, out motivo)) return "su-precedente";
            }
            break;
        }
        var g1 = Genera(e, tr);
        if (g1.Species != s || g1.Form != f)
        {
            g1.Species = s; g1.Form = f;
            if (g1.CurrentLevel < 100 && e.Species != s) g1.CurrentLevel = 100;
            g1.RefreshAbility(g1.AbilityNumber >> 1);
            g1.SetDefaultNickname();
        }
        if (Legale(g1, out motivo)) return "provata";
        // Forme che si cambiano in gioco da una forma base cromatica (Arceus con le lastre, Furfrou dal toelettatore, Giratina
        // con la Sfera Rovesciata): il cromatico resta. Si accettano solo se l'esemplare dell'incontro, senza forzare la forma,
        // e' legale da cromatico; la forma imposta non e' provata dalla libreria perche' le serve l'oggetto in mano.
        if (e.Species == s && (s is 493 or 676 || (s == 487 && f == 1)))
        {
            var g3 = Genera(e, tr);
            if (g3.Species == s && Legale(g3, out var m3)) return "forma-cambiabile";
            motivo += "/forma-cambiabile";
        }
        if (e.Species != s && s is < 664 or > 666)
        {
            var g2 = Genera(e, tr);
            if (Legale(g2, out var m2)) return "su-precedente";
            motivo += "/" + m2;
        }
        return "";
    }
    catch (Exception ex) { motivo = ex.GetType().Name; return ""; }
}

string Luogo(IEncounterable e, byte gen, GameVersion v) => e is ILocation l ? (l.GetEncounterLocation(gen, v) ?? "") : "";
string Livelli(IEncounterable e) => e.LevelMin == e.LevelMax ? e.LevelMin.ToString() : $"{e.LevelMin}-{e.LevelMax}";
JsonObject Prova(IEncounterable e, string nome, ushort s, byte gen, GameVersion v) => new()
{
    ["gioco"] = nome, ["classe"] = e.GetType().Name, ["uovo"] = e.IsEgg, ["da_specie"] = e.Species == s ? "" : it.specieslist[e.Species],
    ["livello"] = Livelli(e), ["luogo"] = Luogo(e, gen, v), ["flag_cromatico"] = e.Shiny.ToString(), ["nome_lungo"] = e.LongName,
};
// GO: giorno relativo -> data. Una finestra e' aperta se non ha fine o la fine e' dal 2026-11-01.
DateOnly Giorno(ushort d) => DateOnly.FromDayNumber(736150 - 1 + d);
bool GoAperta(IEncounterable e)
{
    ushort fine = e switch { EncounterSlot8GO g => g.DayEnd, EncounterSlot7GO g7 => g7.DayEnd, _ => 0 };
    return fine == 0 || Giorno(fine) >= new DateOnly(2026, 11, 1);
}

var voci = new JsonArray();
int nImp = 0, nOtt = 0, nSolo3ds = 0, nSoloPres = 0, nSoloMiss = 0, nSoloGo = 0, nAmb = 0;
var perGioco = new SortedDictionary<string, int>();
var mancanti = new List<string>();
var ambigui = new List<string>(); var impossibili = new List<string>();

foreach (var (s, f) in universo)
{
    var formeNomi = FormConverter.GetFormList(s, en.types, en.forms, GameInfo.GenderSymbolASCII, EntityContext.Gen9);
    string formaEn = f < formeNomi.Length ? formeNomi[f] : "";
    var prove = new JsonArray(); var dubbi = new JsonArray(); var esclusiEv = new SortedSet<string>();
    var giochiOk = new List<string>();
    // 1) Giochi per Switch.
    foreach (var (v, nome, nuovo, pt, ctx, gen) in switchGiochi)
    {
        if (s > pt.MaxSpeciesID || !pt.IsPresentInGame(s, f)) continue;
        var tr = new SimpleTrainerInfo(v) { OT = "PROVA", Language = (int)LanguageID.English, Generation = gen, Context = ctx };
        var pk = nuovo(); pk.Species = s; pk.Form = f; pk.Language = (int)LanguageID.English; pk.Gender = pt[s, f].RandomGender();
        List<IEncounterable> trovati;
        try { trovati = EncounterMovesetGenerator.GenerateEncounters(pk, tr, ReadOnlyMemory<ushort>.Empty, v).ToList(); }
        catch { continue; }
        foreach (var e in trovati.Where(e => !Candidato(e)))
            esclusiEv.Add($"{nome}: {e.GetType().Name} ({(e is MysteryGift ? "dono" : e.Shiny == Shiny.Never ? "bloccato" : "evento a tempo")})");
        bool ok = false; string ultimoMotivo = ""; IEncounterable? primoAmmesso = null;
        foreach (var e in trovati.Where(Candidato).DistinctBy(e => (e.GetType().Name, e.Species, e.Form, e.LongName)))
        {
            primoAmmesso ??= e;
            var esito = ProvaCromatico(e, s, f, tr, out var m);
            if (esito != "") { var pr = Prova(e, nome, s, gen, v); pr["metodo_prova"] = esito; prove.Add(pr); ok = true; break; }
            ultimoMotivo = m;
        }
        if (ok) giochiOk.Add(nome);
        else if (primoAmmesso is not null)
        {
            var d = Prova(primoAmmesso, nome, s, gen, v); d["motivo_rifiuto"] = ultimoMotivo; dubbi.Add(d);
        }
    }
    // 2) Pokemon GO (verso HOME e verso Let's Go), solo finestre aperte; le chiuse si annotano.
    string goChiuso = "";
    {
        var tr = new SimpleTrainerInfo(GameVersion.GO) { OT = "PROVA", Language = (int)LanguageID.English, Generation = 8, Context = EntityContext.Gen8 };
        var pk = new PK8 { Species = s, Form = f, Language = (int)LanguageID.English };
        List<IEncounterable> trovati = new();
        try { trovati = EncounterMovesetGenerator.GenerateEncounters(pk, tr, ReadOnlyMemory<ushort>.Empty, GameVersion.GO).ToList(); } catch { }
        foreach (var e in trovati.Where(e => e is EncounterSlot8GO or EncounterSlot7GO && e.Shiny != Shiny.Never).DistinctBy(e => e.LongName))
        {
            var esitoGo = ProvaCromatico(e, s, f, tr, out _);
            if (esitoGo == "") continue;
            if (GoAperta(e)) { var pg = Prova(e, "Pokémon GO", s, 8, GameVersion.GO); pg["metodo_prova"] = esitoGo; prove.Add(pg); giochiOk.Add("Pokémon GO"); break; }
            goChiuso = e.LongName;
        }
    }
    bool ott = prove.Count > 0;
    bool soloGo = ott && giochiOk.All(g => g == "Pokémon GO");
    int presenti = coll.GetValueOrDefault((s, (int)f));
    // Una specie che per la libreria cambia forma in gioco qualunque sia l'origine (FormInfo.IsFormChangeable: Deoxys,
    // Silvally, Arceus, Giratina, Furfrou, Rotom e le altre) ha il cromatico di ogni forma se ne ha uno di una forma
    // qualsiasi: la forma si cambia dopo, anche su Switch. Correzione del 2026-11-30, dopo una prima corsa che applicava
    // la regola soltanto ad Arceus, Furfrou e Giratina e dava mancanti diciassette forme di Silvally e tre di Deoxys.
    int presentiStessaForma = presenti;
    bool cambiabile = f != 0 && FormInfo.IsFormChangeable(s, 0, f, EntityContext.Gen7, EntityContext.Gen8);
    if (cambiabile) presenti = coll.Where(kv => kv.Key.Item1 == s).Sum(kv => kv.Value);
    var o2 = new JsonObject
    {
        ["numero"] = s, ["specie"] = it.specieslist[s], ["forma_n"] = f, ["forma_en"] = formaEn,
        ["ottenibile_cromatico_dopo_bank"] = ott, ["solo_go"] = soloGo,
        ["prove"] = prove, ["incontri_ambigui"] = ott ? new JsonArray() : dubbi,
        ["esclusi_per_blocco_o_evento"] = ott ? new JsonArray() : new JsonArray(esclusiEv.Select(x => (JsonNode)x).ToArray()),
        ["go_solo_finestra_chiusa"] = !ott && goChiuso != "" ? goChiuso : "",
        ["cromatici_in_collezione"] = presenti,
        ["cromatici_stessa_forma"] = presentiStessaForma, ["forma_cambiabile_in_gioco"] = cambiabile,
    };
    if (ott) { nOtt++; foreach (var g in giochiOk) perGioco[g] = perGioco.GetValueOrDefault(g) + 1; if (soloGo) nSoloGo++; }
    else
    {
        if (dubbi.Count > 0) { nAmb++; ambigui.Add($"{s} {it.specieslist[s]} f{f} {formaEn}"); }
        // 3) Via di produzione nei giochi 3DS e precedenti (tre al massimo, in ordine di preferenza).
        var vie = new JsonArray();
        foreach (var (v, nome, nuovo, ctx, gen) in vecchi)
        {
            if (vie.Count >= 3) break;
            var tr = new SimpleTrainerInfo(v) { OT = "PROVA", Language = (int)LanguageID.English, Generation = gen, Context = ctx };
            var pk = nuovo(); pk.Species = s; pk.Form = f; pk.Language = (int)LanguageID.English;
            IPersonalTable? ptv = gen switch { 7 => PersonalTable.USUM, 6 => PersonalTable.AO, 5 => PersonalTable.B2W2, 4 => PersonalTable.HGSS, 3 => PersonalTable.E, 2 => PersonalTable.C, _ => null };
            if (ptv is null || s > ptv.MaxSpeciesID || !ptv.IsPresentInGame(s, f)) continue;
            try { pk.Gender = ptv[s, f].RandomGender(); } catch { }
            List<IEncounterable> trovati;
            try { trovati = EncounterMovesetGenerator.GenerateEncounters(pk, tr, ReadOnlyMemory<ushort>.Empty, v).ToList(); }
            catch { continue; }
            foreach (var e in trovati.Where(Candidato).DistinctBy(e => (e.GetType().Name, e.Species, e.Form, e.LongName)))
            {
                var esitoV = ProvaCromatico(e, s, f, tr, out _);
                if (esitoV != "") { var pv = Prova(e, nome, s, gen, v); pv["metodo_prova"] = esitoV; vie.Add(pv); break; }
            }
        }
        o2["via_di_produzione"] = vie;
        if (vie.Count == 0) { nImp++; o2["categoria"] = "nessuna-via-cromatico-solo-eventi-o-bloccato"; impossibili.Add($"{s:D4} {it.specieslist[s]} f{f} {formaEn} (in collezione: {presenti})"); }
        else
        {
            nSolo3ds++; o2["categoria"] = "solo-3ds";
            if (presenti > 0) nSoloPres++;
            else
            {
                nSoloMiss++;
                mancanti.Add($"{s:D4} {it.specieslist[s]} f{f} {formaEn}: " + string.Join(" | ", vie.Select(x => $"{x!["gioco"]} {x["classe"]} {x["luogo"]} Lv{x["livello"]}" + ((string)x["da_specie"]! != "" ? $" (da {x["da_specie"]})" : "") + (x["uovo"]!.GetValue<bool>() ? " [uovo]" : ""))));
            }
        }
    }
    voci.Add(o2);
}

Directory.CreateDirectory(Path.GetDirectoryName(uscita)!);
var radiceJson = new JsonObject
{
    ["fonte"] = "EncounterMovesetGenerator e LegalityAnalysis di PKHeX.Core, tramite tools/pkhex-cromatici-solo-3ds",
    ["libreria"] = typeof(PKM).Assembly.GetName().Version?.ToString(),
    ["collezione"] = Path.GetFileName(collezione),
    ["regola_universo"] = "specie+forma presenti in una tabella personale Gen1-Gen9 (ZA compresa), escluse forme da sola battaglia, fuse, totem, indici di forma inesistenti, Pichu orecchie a punta",
    ["regola_ottenibile"] = "incontro non-dono segreto, non bloccato, che resta legale da cromatico, in SV, ZA, SwSh, BDSP, LA, LGPE o GO (finestra aperta); evoluzioni e uova comprese",
    ["conteggi"] = new JsonObject { ["universo"] = universo.Count, ["forme_escluse"] = esclusi, ["ottenibili_dopo_bank"] = nOtt, ["solo_go"] = nSoloGo,
        ["solo_3ds"] = nSolo3ds, ["solo_3ds_con_copia"] = nSoloPres, ["solo_3ds_senza_copia"] = nSoloMiss, ["senza_via_cromatico"] = nImp, ["non_ottenibili_con_incontri_ambigui"] = nAmb },
    ["voci"] = voci,
};
File.WriteAllText(uscita, radiceJson.ToJsonString(new JsonSerializerOptions { WriteIndented = true, Encoder = System.Text.Encodings.Web.JavaScriptEncoder.UnsafeRelaxedJsonEscaping }));
Console.WriteLine($"universo {universo.Count} (forme escluse {esclusi}); ottenibili dopo Bank {nOtt} (di cui solo GO {nSoloGo}); solo 3DS (con via di produzione) {nSolo3ds}: con copia {nSoloPres}, senza copia {nSoloMiss}; senza alcuna via di cromatico {nImp}; con incontri ambigui {nAmb}");
foreach (var (g, n) in perGioco) Console.WriteLine($"  prima prova in {g}: {n}");
Console.WriteLine("--- MANCANTI ---");
foreach (var m in mancanti) Console.WriteLine(m);
Console.WriteLine("--- SENZA VIA DI CROMATICO (bloccati o solo eventi) ---");
foreach (var m in impossibili) Console.WriteLine(m);
Console.WriteLine("--- AMBIGUI (flag ammette, prova rifiuta) ---");
foreach (var a in ambigui) Console.WriteLine(a);
return 0;
