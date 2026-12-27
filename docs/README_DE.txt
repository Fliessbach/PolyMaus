PolyMaus 1.2 RC2
Annotation von intervokalischem /d/ in Praat
=============================================

Voraussetzungen
---------------

Praat (getestet unter Windows mit 6.4.33 und 7.0.03). Für jede Aufnahme
werden eine WAV-Datei und zwei TextGrids benötigt. Keine weitere
Installation nötig.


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

4. Für alle Aufnahmen auf "Starten" klicken. Bei nur einer Aufnahme
   steht der Dateiname direkt im Fenster.


Aufnahmen auswählen
-------------------

Bei mehreren Aufnahmen zeigen "Von" und "Bis" die nummerierten
WAV-Dateinamen aus dem Ordner Interview. Beide Grenzen zählen mit.

Alle Aufnahmen      Die Vorauswahl beibehalten.
Eine Aufnahme       Unter "Von" und "Bis" denselben Namen auswählen.
Mehrere Aufnahmen   Den ersten und den letzten Namen auswählen.

"[unvollständig]" kennzeichnet Aufnahmen mit fehlenden TextGrids.
"Starten" zeigt an, welche Datei fehlt. Einen anderen Bereich wählen
oder die Dateien ergänzen und das Skript neu starten. Vor der Prüfung
des gesamten Bereichs werden keine Ergebnisse geschrieben.


Optionen
--------

Die Vorgaben für intervokalisches /d/ sind bereits eingestellt.
"Optionen" führt durch Suchebene, Suchzeichen, Kontext, Polytonia
und Annotation. Ohne Kontextfilter entfällt die Abfrage der Zeichen
davor und danach. Nur bei manueller Annotation werden Anzahl und
Namen der Zusatzspalten abgefragt.

"Zurück" geht einen Schritt zurück. "Abbrechen" verwirft Änderungen
an den Optionen. Nach dem letzten Schritt erscheint die Dateiauswahl
mit den gewählten Einstellungen. Erst "Starten" beginnt die Arbeit.
Beim nächsten Skriptstart gelten wieder die Projektvorgaben.
Zum Fortsetzen dieselben Einstellungen und Spaltennamen verwenden.


Annotation
----------

Die Auswahl im TextGrid-Editor umfasst das Wort mit etwas Kontext.
Bei mehreren Vorkommen im selben Wort erscheint das Wort mehrfach.
Die Positionsangabe im Dialog kennzeichnet das jeweilige d.

Var                Variantencode nach dem bisherigen Kodierschema
Com                Kommentar, bei fehlendem Kommentar NA

Weiter / Enter     Eingaben speichern und zum nächsten Treffer gehen.
Zurück             Vorherigen Treffer derselben Aufnahme öffnen.
                   Der Entwurf bleibt in dieser Aufnahme erhalten.
Pause              Treffer speichern und die gesamte Sitzung beenden.
Stopp              Gesamte Sitzung beenden. Ungespeicherte Eingaben
                   verfallen.

Nach dem letzten Treffer öffnet "Zurück" den letzten Eintrag erneut.
"Fertig" wechselt zur nächsten gewählten Aufnahme oder beendet die
Sitzung. Ein Wechsel zu einer früheren Aufnahme erfolgt über die
Dateiauswahl beim nächsten Start.


Fortsetzen und Korrigieren
--------------------------

Der Bearbeitungsstand wird für jede Aufnahme getrennt gespeichert.
"Starten" öffnet in jeder gewählten Aufnahme den ersten noch
nicht gespeicherten Treffer. Vollständig gespeicherte Aufnahmen werden
nach der Prüfung übersprungen. Die Prüfung umfasst die Berechnung der
Tonhöhe und den Vergleich der gespeicherten Zeilen. Dafür dieselbe
Praat-Version wie beim ersten Durchgang verwenden. Die Prüfung kann
bei langen Aufnahmen dauern. Der Fortschritt erscheint im Info-Fenster.

Zum Korrigieren die Aufnahme unter "Von" wählen und auf "Korrigieren"
klicken. "Bis" spielt dabei keine Rolle. Bei einer einzigen Aufnahme
genügt ein Klick auf "Korrigieren". Die Liste zeigt alle gespeicherten
Treffer mit dem Zielwort in eckigen Klammern und den Nachbarwörtern.
"Pos." bezeichnet die Zeichenposition im Wort. Den gewünschten Treffer
auswählen und auf "Öffnen" klicken. Das geht auch bei abgeschlossenen
Aufnahmen.

Beim Speichern wird die betreffende Zeile ersetzt. Vor der ersten
Korrektur jeder Sitzung wird eine Sicherung angelegt (.tsv.bak1 usw.).


Ausgabe
-------

Die Ergebnisse liegen je Aufnahme in Interview/Ergebnisse. Zur Auswertung
wird die Datei mit der Endung _d_ctx_anno.tsv verwendet. Die zugehörige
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
