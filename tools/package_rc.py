"""Package the German /d/ preset from the release script. Run from any folder."""
from pathlib import Path
import re
import sys
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
NAME = "PolyMaus_1.2-RC2"
MARKER = "# Shared workflow."
PRESET = """# PolyMaus 1.2 RC2 | MPL-2.0
# Intervokalisches /d/ | README_DE.txt | README_EN.txt
wav_folder$ = "Interview"
grid_folder$ = wav_folder$
results_folder$ = wav_folder$ + "/Ergebnisse"
if not folderExists(wav_folder$)
    createFolder: wav_folder$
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
first_file = -1
last_file = 0
start_match = 0
"""

# Only translate whole string literals. Never replace Praat commands, column
# names, variables, or fragments of expressions.
DE = {
    "Choose one character suitable for use in a filename.": "Bitte ein einzelnes Zeichen wählen, das in Dateinamen zulässig ist.",
    "Specify both context sets or turn off context filtering.": "Bitte beide Kontextmengen angeben.",
    "Check the WAV, grid and results folders. All three must exist.": "Bitte Eingabe- und Ergebnisordner prüfen.",
    "Start match must be zero or a positive index.": "Bitte 0 oder eine positive Treffernummer eingeben.",
    "No WAV files. Put each .wav, .TextGrid and _polytonia.TextGrid in ": "Keine WAV-Datei. Bitte .wav, .TextGrid und _polytonia.TextGrid zusammen ablegen in ",
    "  [incomplete]": "  [unvollständig]",
    "The last file must follow or equal the first.": "„Bis“ darf in der Liste nicht vor „Von“ stehen.",
    "No saved matches. Choose Start to annotate this file.": "Noch keine Treffer gespeichert. Zum Annotieren „Starten“ wählen.",
    "There are no saved matches to review.": "Noch keine Treffer gespeichert.",
    "PolyMaus  |  Select recordings": "PolyMaus  |  Aufnahmen auswählen",
    "Recording: ": "Aufnahme: ",
    "Both files are included. For one recording, select the same name twice.": "Von und Bis zählen mit. Für eine Aufnahme zweimal denselben Namen wählen.",
    "First recording": "Von",
    "Last recording": "Bis",
    "Start resumes at the first unsaved match and skips completed files.": "Starten öffnet den ersten offenen Treffer. Fertige Dateien werden übersprungen.",
    "Review lets you select a saved match by word and context.": "Korrigieren zeigt gespeicherte Treffer mit Wort und Kontext.",
    "Review opens saved matches for the first selected file only.": "Korrigieren zeigt die gespeicherten Treffer der Datei unter „Von“.",
    "Cancel": "Abbrechen",
    "Review...": "Korrigieren …",
    "Start": "Starten",
    "PolyMaus  |  Review": "PolyMaus  |  Treffer korrigieren",
    "The word is in brackets. Pos. indicates the position within the word.": "Das Zielwort steht in Klammern. Pos. ist die Stelle im Wort.",
    "Options...": "Optionen …",
    "   ·   Automatic": "   ·   Automatisch",
    "Tier numbers start at 1.": "Die Ebenennummern beginnen bei 1.",
    "Use unique field names without commas or tabs.": "Feldnamen nur einmal und ohne Komma oder Tabulator verwenden.",
    "PolyMaus  |  Search tier": "PolyMaus  |  Suchebene",
    "Search the written word (ORT) or its phoneme label (KAN).": "Im geschriebenen Wort (ORT) oder in der Lautfolge (KAN) suchen.",
    "Tier": "Ebene",
    "Phonemes (KAN)": "Phoneme (KAN)",
    "Graphemes (ORT)": "Grapheme (ORT)",
    "Tier numbers in the MAUS TextGrid, counted from the top.": "Ebenen im MAUS-TextGrid von oben zählen. Die erste Ebene ist 1.",
    "Speaker": "Sprecher",
    "PolyMaus  |  Target": "PolyMaus  |  Suchzeichen",
    "Enter one phoneme symbol from the KAN label.": "Ein einzelnes Lautzeichen aus der KAN-Ebene eingeben.",
    "Enter one written character. The search is case-sensitive.": "Ein Schriftzeichen eingeben. Groß- und Kleinschreibung beachten.",
    "Restrict the context": "Nach Kontext filtern",
    "All occurrences": "Alle Vorkommen",
    "PolyMaus  |  Context": "PolyMaus  |  Kontext",
    "Which characters may immediately precede or follow the target?": "Welche Zeichen dürfen direkt vor oder nach dem Suchzeichen stehen?",
    "Enter each set without spaces. Include accented letters explicitly.": "Ohne Leerzeichen eingeben. Akzentbuchstaben bei Bedarf ergänzen.",
    "Before": "Davor",
    "After": "Danach",
    "Merging requires a matching _polytonia.TextGrid for each WAV.": "Zum Einbinden wird für jede WAV-Datei ein _polytonia.TextGrid benötigt.",
    "Merge": "Einbinden",
    "Do not merge": "Ohne Polytonia",
    "Manual mode opens each match in the TextGrid editor.": "Manuell öffnet jeden Treffer im TextGrid-Editor.",
    "Automatic mode exports measurements without manual coding.": "Automatisch exportiert die Messwerte ohne manuelle Kodierung.",
    "Manual": "Manuell",
    "Automatic": "Automatisch",
    "PolyMaus  |  Annotation fields": "PolyMaus  |  Annotationsfelder",
    "How many fields per match? Choose 0 to 10.": "Wie viele Felder pro Treffer? Möglich sind 0 bis 10.",
    "For var and com, keep 2.": "Für var und com die 2 beibehalten.",
    "Count": "Anzahl",
    "Choose a number from 0 to 10.": "Bitte eine Zahl von 0 bis 10 wählen.",
    "Enter a name for every field.": "Bitte für jedes Feld einen Namen eingeben.",
    "Enter one column name per field.": "Pro Feld einen Spaltennamen eingeben.",
    "Keep the original names and order when resuming.": "Zum Fortsetzen die bisherigen Namen und die Reihenfolge beibehalten.",
    "Field_": "Feld_",
    "Apply": "Übernehmen",
    "Match": "Treffer",
    "Open": "Öffnen",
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
    "Next saves. Pause saves and ends the session. Back keeps drafts.": "Weiter speichert. Pause speichert und beendet die Sitzung.",
    "Stop": "Stopp", "Back": "Zurück",
    "Next": "Weiter", "Finish file": "Fertig",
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
