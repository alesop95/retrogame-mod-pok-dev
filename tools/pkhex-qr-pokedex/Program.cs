// Codici QR per lo scanner di Ultraluna: registrano nel Pokédex del gioco le voci cromatiche che solo questa via
// porta nel Pokédex di HOME (ADR-164; fonte: pagina «Bank-Exclusive Entities», sezione «Shiny HOME Pokédex Entries»).
// Uso: dotnet run -- CARTELLA_USCITA
// Il contenuto è il formato QR7 di PKHeX.Core (Saves/Substructures/Gen7/QR7.cs), il messaggio è quello di
// QRMessageUtil.GetMessage(PK7). L'immagine la fa PKHeX.Drawing.Misc/QR/QREncode.cs con QRCoder, ECC Q, codifica a byte:
// QRCoder non è installato su questa macchina, quindi qui si scrivono il contenuto (.bin, i byte del messaggio) e l'esemplare (.pk7).
using System.Buffers.Binary;
using PKHeX.Core;

var uscita = args.Length > 0 ? args[0] : "qr-pokedex";
Directory.CreateDirectory(uscita);
var voci = new (string file, ushort specie, byte forma)[]
{
    ("1-victini-cromatico", 494, 0),
    ("2-greninja-di-ash-cromatico", 658, 2),
    ("3-floette-fiore-eterno-cromatico", 670, 5),
    ("4-hoopa-vincolato-cromatico", 720, 0),
    ("5-hoopa-libero-cromatico", 720, 1),
};
var nomiForme = GameInfo.GetStrings("it");
int errori = 0;
foreach (var (file, specie, forma) in voci)
{
    var pk = new PK7 { Species = specie, Form = forma, CurrentLevel = 50, Version = GameVersion.UM, Language = (int)LanguageID.Italian };
    pk.Gender = pk.GetSaneGender();
    pk.Nickname = SpeciesName.GetSpeciesName(specie, (int)LanguageID.Italian);
    pk.OriginalTrainerName = "QR";
    pk.ID32 = 12345678;
    pk.PID = 0x12345678;
    pk.SetShiny();
    pk.RefreshChecksum();
    var messaggio = QRMessageUtil.GetMessage(pk);
    var dati = messaggio.Select(c => (byte)c).ToArray();
    // controlli sul contenuto: firma, lunghezza, specie, forma e cromatico nei dati del Pokédex, somma di controllo
    bool ok = dati.Length == QR7.SIZE
        && BinaryPrimitives.ReadUInt32LittleEndian(dati) == 0x454B4F50
        && BinaryPrimitives.ReadUInt16LittleEndian(dati.AsSpan(0x140 + 0x28)) == specie
        && dati[0x140 + 0x2A] == forma && dati[0x140 + 0x2C] == 1
        && BinaryPrimitives.ReadUInt16LittleEndian(dati.AsSpan(0x1A0)) == Checksums.CRC16Invert(dati.AsSpan(0, 0x1A0))
        && pk.IsShiny && messaggio.All(c => c <= 0xFF);
    var riletto = QRMessageUtil.GetPKM(messaggio, EntityContext.Gen7);
    ok &= riletto is not null && riletto.Species == specie && riletto.Form == forma && riletto.IsShiny;
    File.WriteAllBytes(Path.Combine(uscita, file + ".bin"), dati);
    File.WriteAllBytes(Path.Combine(uscita, file + ".pk7"), pk.Data.ToArray());
    var nomeForma = FormConverter.GetFormList(specie, nomiForme.Types, nomiForme.forms, GameInfo.GenderSymbolASCII, EntityContext.Gen7)[forma];
    Console.WriteLine($"{(ok ? "ok" : "ERRORE")}\t{file}.bin\t{pk.Nickname} forma {forma} ({nomeForma})\tcromatico {pk.IsShiny}\tbyte {dati.Length}");
    if (!ok) errori++;
}
return errori == 0 ? 0 : 1;
