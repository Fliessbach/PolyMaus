PolyMaus 1.2 RC3
Annotation von intervokalischem /d/ in Praat
=============================================

Voraussetzungen
---------------

Praat (getestet unter Windows mit 6.4.33 und 7.0.03). Für jede Aufnahme
werden eine WAV-Datei und zwei TextGrids benötigt. Keine weitere
Installation nötig. Die Oberfläche ist auf Englisch.


Start
-----

1. Das ZIP-Archiv vollständig in einen beschreibbaren Ordner entpacken.

2. Die Dateien einer oder mehrerer Aufnahmen direkt in den Unterordner
   Interview kopieren. Für jede Aufnahme denselben Basisnamen für alle
   drei Dateien verwenden, zum Beispiel

       Interview/xx_yy_01_iv.wav
       Interview/xx_yy_01_iv.TextGrid
       Interview/xx_yy_01_iv_polytonia.TextGrid

   Das erste TextGrid ist die ursprüngliche MAUS-Datei. Für jede weitere
   Aufnahme einen eigenen Basisnamen verwenden. Keine Unterordner anlegen.

3. In Praat über "Praat > Open Praat script..." die Datei
   PolyMaus.praat öffnen. Im Skriptfenster "Run > Run" wählen.

4. Für alle Aufnahmen auf "Start" klicken. Bei nur einer Aufnahme
   steht der Dateiname direkt im Fenster.


Aufnahmen auswählen
-------------------

Bei mehreren Aufnahmen zeigen "First" und "Last" die nummerierten
WAV-Dateinamen aus dem Ordner Interview. Beide Grenzen zählen mit.

Alle Aufnahmen      Die Vorauswahl beibehalten.
Eine Aufnahme       Unter "First" und "Last" denselben Namen auswählen.
Mehrere Aufnahmen   Den ersten und den letzten Namen auswählen.

"[no MAUS]" zeigt ein fehlendes MAUS-TextGrid an. "[no Polytonia]"
bedeutet, dass die zugehörige Datei mit der Endung _polytonia.TextGrid
fehlt. "Start" nennt vor dem Schreiben die erste fehlende Datei im
gewählten Bereich. Dateien ergänzen und das Skript neu starten oder
einen anderen Bereich wählen. Für die /d/-Analyse die Einstellung
"Merge _polytonia.TextGrid" beibehalten. "Skip Polytonia" ist für
Analysen ohne Tonlabels vorgesehen.


Suche und Optionen
------------------

Die Vorgaben für /d/ stehen direkt im Startfenster.

Search tier    Graphemes (ORT) für die Schreibung, Phonemes (KAN)
               für die Lautfolge.
Target         Ein Zeichen, voreingestellt ist das kleine d.
Before         Zulässige Zeichen unmittelbar davor, z. B. aeiou
After          Zulässige Zeichen unmittelbar danach, z. B. haeiou

Ein leeres Feld lässt die jeweilige Seite uneingeschränkt. Bleiben
beide Felder leer, findet die Suche alle Vorkommen des Suchzeichens.
Alternativen ohne Leerzeichen eingeben. Groß- und Kleinschreibung
beachten und Akzentbuchstaben bei Bedarf ergänzen.

Before     After      Treffer für das Suchzeichen d
leer       leer       Jedes d
aeiou      leer       Unmittelbar vor d steht ein Vokal
leer       aeiou      Unmittelbar nach d steht ein Vokal
aeiou      haeiou     Davor ein Vokal, danach h oder ein Vokal

Bei „leer“ das Feld frei lassen. Mit "Before" = e und "After" = o
findet die Suche in dedo nur das zweite d. Für das /d/-Projekt die
Vorgaben aeiou und haeiou beibehalten.

"Options" öffnet die drei Ordnerangaben, die Ebenennummern, den
Annotationsmodus und die Zahl der Felder pro Treffer. Im Modus
"Manual" zeigt "Continue" alle Feldnamen zusammen. Mit "Back" geht
es zurück, mit "Apply" werden die Änderungen übernommen. Bei null
Feldern und im Modus "Automatic" entfällt dieser Schritt. "Cancel"
verwirft Änderungen in den Optionen. "Start" beginnt die Bearbeitung.
Beim nächsten Skriptstart gelten wieder die Projektvorgaben.
Zum Fortsetzen dieselben Einstellungen und Spaltennamen verwenden.


Annotation
----------

Die Auswahl im TextGrid-Editor umfasst das Wort mit etwas Kontext.
Bei mehreren Vorkommen im selben Wort erscheint das Wort mehrfach.
Die Positionsangabe im Dialog kennzeichnet das jeweilige d.

Var                Variantencode nach dem bisherigen Kodierschema
Com                Kommentar, bei fehlendem Kommentar NA

Next / Enter       Eingaben speichern und zum nächsten Treffer gehen.
Back               Vorherigen Treffer derselben Aufnahme öffnen.
                   Der Entwurf bleibt in dieser Aufnahme erhalten.
Pause              Treffer speichern und die gesamte Sitzung beenden.
Stop               Gesamte Sitzung beenden. Ungespeicherte Eingaben
                   verfallen.

Nach dem letzten Treffer öffnet "Back" den letzten Eintrag erneut.
"Finish file" wechselt zur nächsten gewählten Aufnahme oder beendet die
Sitzung. Ein Wechsel zu einer früheren Aufnahme erfolgt über die
Dateiauswahl beim nächsten Start.


Fortsetzen und Korrigieren
--------------------------

Der Bearbeitungsstand wird für jede Aufnahme getrennt gespeichert.
"Start" öffnet in jeder gewählten Aufnahme den ersten noch
nicht gespeicherten Treffer. Vollständig gespeicherte Aufnahmen werden
nach der Prüfung übersprungen. Die Prüfung umfasst die Berechnung der
Tonhöhe und den Vergleich der gespeicherten Zeilen. Dafür dieselbe
Praat-Version wie beim ersten Durchgang verwenden. Die Prüfung kann
bei langen Aufnahmen dauern. Der Fortschritt erscheint im Info-Fenster.

Zum Korrigieren die Aufnahme unter "First" wählen und auf "Review"
klicken. "Last" spielt dabei keine Rolle. Bei einer einzigen Aufnahme
genügt ein Klick auf "Review". Die Liste zeigt alle gespeicherten
Treffer mit dem Zielwort in eckigen Klammern und den Nachbarwörtern.
"Pos." bezeichnet die Zeichenposition im Wort. Den gewünschten Treffer
auswählen und auf "Open" klicken. Das geht auch bei abgeschlossenen
Aufnahmen.

Beim Speichern wird die betreffende Zeile ersetzt. Vor der ersten
Korrektur jeder Sitzung wird eine Sicherung angelegt (.tsv.bak1 usw.).


Ausgabe
-------

Die Ergebnisse liegen je Aufnahme in Interview/Ergebnisse. Bei manueller
Annotation von d haben die TSV-Dateien folgende Endungen.

    _d_ctx_anno.tsv       Beide Felder ausgefüllt (Projektvorgabe)
    _d_before_anno.tsv    Nur "Before" ausgefüllt
    _d_after_anno.tsv     Nur "After" ausgefüllt
    _d_anno.tsv           Beide Felder leer

Für eine ungeprüfte Seite steht in der Kontextspalte NA. Die zugehörige
TXT-Datei enthält dieselben Daten. Beide Dateien werden zum Fortsetzen
benötigt. Die Dateien nicht getrennt umbenennen oder extern bearbeiten.

Falls die Dateien voneinander abweichen, die Annotation unterbrechen
und beide Dateien samt Sicherungen aufbewahren. Vor dem Fortsetzen
die letzte vollständig gespeicherte Zeile prüfen.


Voreinstellungen
----------------

Suche              Kleinbuchstabe d im orthografischen Wort
Zeichen davor      a e i o u
Zeichen danach     h a e i o u
Wortebenen         1 ORT-MAU, 2 KAN-MAU
Sprecherebene      13 (SPD oder SPK-MAU)
Äußerungsebene     15 TRN
Polytonia          letzte Ebene des zusätzlichen TextGrids
Zusatzspalten      var, com

Die Kontextsuche berücksichtigt auch direkt angrenzende Wörter.
Bei abweichender Ebenenbelegung die Zuordnung vor der Annotation prüfen.

Lizenz             Mozilla Public License 2.0, siehe LICENSE.txt
