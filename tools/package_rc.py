"""Package the German /d/ preset from the release script. Run from any folder."""
from pathlib import Path
import re
import sys
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
NAME = "PolyMaus_1.2-RC1"
MARKER = "# Shared workflow."
PRESET = """# PolyMaus 1.2 RC1 | MPL-2.0
# Intervokalisches /d/ | README_DE.txt | README_EN.txt
form PolyMaus 1.2 RC1
    comment Erste Datei 0 zeigt nur die nummerierte Liste im Info-Fenster.
    integer Erste_Datei 1
    comment Letzte Datei 0 reicht bis zum Ende der Liste.
    integer Letzte_Datei 0
    comment Starttreffer 0 setzt jede Datei fort und überspringt fertige Dateien.
    comment Für Korrekturen eine einzelne Datei und eine Treffernummer wählen.
    integer Starttreffer 0
endform

wav_folder$ = "Interview"
grid_folder$ = wav_folder$
results_folder$ = wav_folder$ + "/Ergebnisse"
if not folderExists(wav_folder$)
    createFolder: wav_folder$
endif
if erste_Datei <> 0 and not folderExists(results_folder$)
    createFolder: results_folder$
endif
wordtier = 1
phontier = 2
speakertier = 13
chunktier = 15
searchTier = 2
target$ = "d"
filterContext = 1
before$ = "aeiou"
after$ = "haeiou"
precedingTargetSet$ = before$
followingTargetSet$ = after$
polytoniaBool = 1
mode = 1
fields$ = "var, com"
checkMausTiers = 1
first_file = erste_Datei
last_file = letzte_Datei
start_match = starttreffer
"""

# Only translate whole string literals. Never replace Praat commands, column
# names, variables, or fragments of expressions.
DE = {
    "Choose one character suitable for use in a filename.": "Bitte ein einzelnes Zeichen wählen, das in Dateinamen zulässig ist.",
    "Specify both context sets or turn off context filtering.": "Bitte beide Kontextmengen angeben.",
    "Check the WAV, grid and results folders. All three must exist.": "Bitte Eingabe- und Ergebnisordner prüfen.",
    "Start match must be zero or a positive index.": "Bitte 0 oder eine positive Treffernummer eingeben.",
    "No .wav files found in ": "Keine WAV-Datei gefunden in ",
    "WAV files in ": "WAV-Dateien in ",
    "Select a file range within 1 to ": "Bitte einen Bereich wählen von 1 bis ",
    "To review a match, select one file in manual mode. For a range use start match 0.": "Für Korrekturen nur eine Datei wählen. Für mehrere Dateien Starttreffer 0 verwenden.",
    "Enter up to 10 comma-separated field names.": "Bitte höchstens zehn Feldnamen angeben.",
    "Invalid annotation field ": "Ungültiges Feld ",
    "Duplicate or reserved field name: ": "Doppelter oder reservierter Feldname: ",
    "    Missing: ": "    Fehlt: ",
    "Incomplete output pair. Check both files before continuing: ": "TSV oder TXT fehlt. Dateipaar prüfen: ",
    "Automatic output already exists. Choose a new results folder: ": "Ausgabedatei bereits vorhanden: ",
    "File ": "Datei ",
    "Check tier numbers for ": "Bitte die Ebenen prüfen für ",
    " tiers).": " Ebenen).",
    "Check tier assignment: ": "Ebenenzuordnung prüfen. Gefunden: ",
    "Different ORT and KAN interval counts in ": "Unterschiedliche Anzahl von Intervallen auf ORT und KAN in ",
    "ORT and KAN boundaries differ at interval ": "ORT und KAN weichen voneinander ab bei Intervall ",
    "Existing merged grid left intact. Using a fresh merge in memory.": "Das vorhandene kombinierte TextGrid bleibt erhalten. Die Ebenen wurden neu eingelesen.",
    "Already complete, skipped: ": "Vollständig, übersprungen: ",
    "Completed recordings skipped: ": "Vollständig bearbeitete Dateien übersprungen: ",
    " saved in ": " gespeichert in ",
    " of ": " von ",
    "A grid label contains a tab or line break.": "Ein TextGrid-Eintrag enthält einen Tabulator oder Zeilenumbruch.",
    " at position ": " an Position ",
    "   |   occurrence ": "   |   Vorkommen ",
    "   |   interval ": "   |   Intervall ",
    "The TSV and TXT contents differ.": "TSV und TXT stimmen nicht überein.",
    "Empty output.": "Die Ergebnisdatei ist leer.",
    "Different columns. Check the annotation field names and order.": "Die Spalten stimmen nicht überein.",
    "More saved rows than matches.": "Es gibt mehr gespeicherte Zeilen als Treffer.",
    "Different match at row ": "Abweichung bei Treffer ",
    ". Check the source files and settings.": ". Bitte Eingabedateien und Einstellungen prüfen.",
    "Missing field at match ": "Fehlendes Feld bei Treffer ",
    "Extra column at match ": "Zusätzliche Spalte bei Treffer ",
    "Start match would skip unsaved rows. Use 0 to resume.": "Ungültiger Starttreffer. Zum Fortsetzen bitte 0 eingeben.",
    "Incomplete last line. Check both files for a truncated save.": "Die letzte Zeile ist unvollständig. Bitte beide Dateien prüfen.",
    " No rows changed. Check ": " Beide Dateien aufbewahren und den letzten Eintrag prüfen. Datei: ",
    "Resuming. ": "Fortsetzung. ",
    " saved. Back keeps drafts until you exit.": " Treffer gespeichert.",
    "Remove tabs and line breaks before continuing.": "Bitte Tabulatoren und Zeilenumbrüche entfernen.",
    "First match in this file. Your draft is still here.": "Erster Treffer dieser Datei. Eingaben bleiben erhalten.",
    "An output file was moved during annotation.": "Eine Ergebnisdatei fehlt seit Beginn der Sitzung.",
    "Output was changed outside this session.": "Eine Ergebnisdatei wurde außerhalb dieser Sitzung verändert.",
    "Non-contiguous save.": "Lücke in den Treffern.",
    "Saved match. Save replaces this row. Back keeps your draft.": "Schon gespeichert. Weiter ersetzt die bisherige Zeile.",
    "New match. Back keeps your draft. Stop discards unsaved edits.": "Neuer Treffer. Stopp verwirft alle ungespeicherten Eingaben.",
    "Save and next saves this row. Back keeps drafts until you exit.": "Weiter speichert. Zurück merkt sich Eingaben bis zum Beenden.",
    "Stop": "Stopp", "Back": "Zurück", "Save and stop": "Speichern + Ende",
    "Save and next": "Weiter", "Finish file": "Fertig",
    "All ": "Alle ",
    " matches saved. Back reopens the last match.": " Treffer gespeichert. Zurück öffnet den letzten Treffer.",
    "Finish file continues to the next selected recording.": "Fertig setzt die Bearbeitung mit der nächsten ausgewählten Datei fort.",
    "Finish file ends the session.": "Fertig beendet die Sitzung.",
}


def project_script():
    source = (ROOT / "PolyMaus.praat").read_text(encoding="utf-8-sig")
    _, body = source.split(MARKER)
    used = set()

    def translate(match):
        key = match[1]
        if key not in DE:
            return match[0]
        used.add(key)
        return '"' + DE[key] + '"'

    body = re.sub(r'"([^"\n]*)"', translate, body)
    if DE.keys() - used:
        raise ValueError(f"Stale translations: {DE.keys() - used}")
    return PRESET + MARKER + body


def build(path):
    files = {"PolyMaus.praat": project_script().encode(),
             "LICENSE.txt": (ROOT / "LICENSE").read_bytes()}
    for lang in ("DE", "EN"):
        name = f"README_{lang}.txt"
        data = (ROOT / "docs" / name).read_text(encoding="utf-8-sig")
        files[name] = data.replace("\n", "\r\n").encode("utf-8-sig")
    with ZipFile(path, "x", compression=ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(f"{NAME}/{name}", data)
        z.writestr(f"{NAME}/Interview/", "")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(NAME + ".zip"))
