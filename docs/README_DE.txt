PolyMaus 1.2 RC1
Annotation von intervokalischem /d/ in Praat
=============================================

Voraussetzungen
---------------

Praat (getestet mit Version 7.0.03). Für jede Aufnahme werden eine
WAV-Datei und zwei TextGrids benötigt. Keine weitere Installation nötig.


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

4. Für alle Aufnahmen die Vorgaben 1 / 0 / 0 mit OK bestätigen.
   Die Bearbeitung beginnt bei der ersten offenen Fundstelle.


Dateiauswahl
------------

Die drei Eingabefelder haben folgende Reihenfolge.

Erste Datei    Nummer der ersten WAV-Datei. 0 zeigt nur die Dateiliste.
Letzte Datei   Letzte WAV-Datei im Bereich. 0 bedeutet bis zum Listenende.
Starttreffer   0 zum Fortsetzen. Für eine Korrektur die Treffernummer
               einer einzelnen Datei eingeben.

Erste Datei    Letzte Datei    Starttreffer    Funktion
     0               0               0         Liste im Info-Fenster
     1               0               0         Alle Dateien
     2               2               0         Nur Datei 2
     2               4               0         Dateien 2 bis 4
     2               2              12         Treffer 12 in Datei 2

Nach der Listenanzeige das Skript für die Auswahl erneut starten.
Die Nummerierung beginnt bei 1 und richtet sich nach den WAV-Dateinamen.
Nach Änderungen im Ordner die Liste erneut prüfen. Fehlende TextGrids
sind mit „Fehlt“ gekennzeichnet. Bei einer unvollständigen Aufnahme im
gewählten Bereich stoppt das Skript vor dem Schreiben von Ergebnissen.
Die Dateien ergänzen oder einen anderen Bereich wählen.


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
Speichern + Ende   Treffer speichern und die gesamte Sitzung beenden.
Stopp              Gesamte Sitzung beenden. Ungespeicherte Eingaben
                   verfallen.

Nach dem letzten Treffer öffnet "Zurück" den letzten Eintrag erneut.
"Fertig" wechselt zur nächsten gewählten Aufnahme oder beendet die
Sitzung. Ein Wechsel zu einer früheren Aufnahme erfolgt über die
Dateiauswahl beim nächsten Start.


Fortsetzen und Korrigieren
--------------------------

Der Bearbeitungsstand wird für jede Aufnahme getrennt gespeichert.
Starttreffer 0 öffnet in jeder gewählten Aufnahme den ersten noch
nicht gespeicherten Treffer. Vollständig gespeicherte Aufnahmen werden
nach der Prüfung übersprungen. Die Prüfung umfasst die Berechnung der
Tonhöhe und den Vergleich der gespeicherten Zeilen. Das kann bei langen
Aufnahmen dauern. Der Fortschritt erscheint im Info-Fenster.

Für eine Korrektur dieselbe Dateinummer als erste und letzte Datei
angeben und die Nummer des gespeicherten Treffers eingeben. Das gilt
auch für abgeschlossene Aufnahmen. Treffer lassen sich nicht auslassen.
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
