PolyMaus 1.2 RC5
Annotation von intervokalischem /d/ in Praat
=============================================

Die englische Anleitung INSTRUCTIONS.odt zeigt alle Schritte mit
Bildschirmfotos. Die Seiten 1 bis 5 führen durch die erste Annotation.
Die Datei lässt sich mit LibreOffice Writer öffnen.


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

4. Für das /d/-Projekt die Vorgaben beibehalten und auf "Start"
   klicken. Der Editor öffnet den ersten noch nicht gespeicherten
   Treffer. "Options" kann dabei übersprungen werden.

Praat 7 öffnet ein "Praat Trust window", sobald ein Skript eine Datei
schreiben will. Die mittlere Schaltfläche erlaubt nur einen Schritt, und
Praat fragt bei jedem gespeicherten Treffer zweimal nach. Dazwischen nicht
"CANCEL" wählen, sonst weichen TSV- und TXT-Datei voneinander ab. Die
letzte Schaltfläche oder "Run > Run with FULL TRUST" beendet die
Nachfragen, gibt dem Skript aber die volle Kontrolle über den Computer.
Nur für eine PolyMaus-Kopie aus vertrauenswürdiger Quelle verwenden.
Praat 6.4.33 fragt nicht nach.


Aufnahmen auswählen
-------------------

Bei einer einzigen Aufnahme steht der Dateiname direkt im Fenster.
Bei mehreren Aufnahmen unter "First" und "Last" die WAV-Dateien
auswählen. PolyMaus bearbeitet beide Aufnahmen und alle, die in
der Liste dazwischen stehen.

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


Suche
-----

Die Vorgaben für /d/ stehen direkt im Startfenster.

Search tier    "Graphemes (ORT)" durchsucht die geschriebenen Wörter.
               "Phonemes (KAN)" durchsucht die Lautschrift.
Target         Ein Zeichen, voreingestellt ist d.
Before         Zulässige Zeichen unmittelbar davor, z. B. aeiou
After          Zulässige Zeichen unmittelbar danach, z. B. haeiou

Bleibt "Before" leer, ist das Zeichen davor beliebig. Dasselbe gilt
für "After" und das Zeichen danach. Bleiben beide Felder leer, findet
die Suche alle Vorkommen des Suchzeichens.
Alternativen ohne Leerzeichen eingeben.

Accents        Bei "Included" findet aeiou auch quedó und "está de".
Capitals       Bei "Included" findet d auch Dios, und a auch Además.

Beides ist voreingestellt, damit keine Belege fehlen. Falls unerwünschte
Treffer erscheinen, "Exact match" wählen und einen neuen Ergebnisordner
verwenden. In der Tabelle stehen immer die Originalbuchstaben. Beide
Einstellungen gelten nur für "Graphemes", und ñ gilt nie als n. Frühere
PolyMaus-Versionen haben diese Belege ausgelassen, ihre Tabellen enthalten
deshalb weniger Treffer.

Before     After      Treffer für das Suchzeichen d
leer       leer       Jedes d
aeiou      leer       Unmittelbar vor d steht ein Vokal
leer       aeiou      Unmittelbar nach d steht ein Vokal
aeiou      haeiou     Davor ein Vokal, danach h oder ein Vokal

Bei „leer“ das Feld frei lassen. Mit "Before" = e und "After" = o
findet die Suche in dedo nur das zweite d. Für das /d/-Projekt die
Vorgaben aeiou und haeiou beibehalten.


Optionen und Annotationsfelder
------------------------------

Unter "Options" lassen sich Ordner, Ebenennummern im TextGrid und
Annotationsmodus ändern. Im Modus "Manual" öffnet der Editor jeden
Treffer zur Bearbeitung. Im Modus "Automatic" speichert PolyMaus
nur die Messwerte. Der Editor bleibt geschlossen, die Angaben zu
den Annotationsfeldern werden ignoriert.

"Number of fields" fragt, wie viele Angaben zu jedem Treffer erfasst
werden sollen. Für jede Angabe gibt es eine eigene Spalte in der
Ergebnistabelle. Für das /d/-Projekt die 2 beibehalten. Ein Klick
auf "Continue" zeigt die beiden Spaltennamen.

    Field 1    var    Variantencode
    Field 2    com    Kommentar

Es sind bis zu 10 Felder möglich. Mit 0 lässt sich jeder Treffer
im Editor prüfen, ohne einen Code oder Kommentar einzugeben. Bei
0 Feldern und im Modus "Automatic" führt "Continue" direkt zurück
zum Suchfenster.

Mit "Back" lässt sich die Anzahl ändern. "Apply" übernimmt die Namen.
"Cancel" verwirft Änderungen in den Optionen. "Start" beginnt die
Bearbeitung. Beim nächsten Skriptstart gelten wieder die Vorgaben.
Zum Fortsetzen dieselben Einstellungen, Spaltennamen und dieselbe
Spaltenreihenfolge verwenden.


Annotation
----------

Der Editor markiert das Wort mit einem kurzen Ausschnitt davor und
danach. Jedes gefundene d erhält eine eigene Zeile. In dedo steht das
erste d an Position 1, das zweite an Position 3. Die Positionsangabe
im Dialog zeigt, welches d gerade zu kodieren ist.

Var                Variantencode nach dem bisherigen Kodierschema
Com                Kommentar, bei fehlendem Kommentar NA

Next / Enter       Eingaben speichern und zum nächsten Treffer gehen.
Back               Vorherigen Treffer derselben Aufnahme öffnen.
                   Beim Zurückkehren zum aktuellen Treffer erscheinen
                   die bisherigen Eingaben wieder.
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

Nachträglich erweiterte Tabellen enthalten offene Zeilen mit TODO in
"Var". "Start" öffnet die erste offene Zeile. TODO durch einen Code
ersetzen oder durch NA, wenn der Treffer nicht kodiert werden soll.
"Next open" oder Enter speichert die Zeile und springt zur nächsten
offenen. "Next" geht zum benachbarten Treffer, "Back" zurück zur Zeile,
von der man gekommen ist. Eine Aufnahme gilt als fertig, wenn kein TODO
mehr übrig ist. Auch die Liste unter "Review" markiert offene Zeilen.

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

    _d_ctx_anno.tsv       "Before" und "After" ausgefüllt (Vorgabe)
    _d_before_anno.tsv    Nur "Before" ausgefüllt
    _d_after_anno.tsv     Nur "After" ausgefüllt
    _d_anno.tsv           "Before" und "After" leer

Für eine ungeprüfte Seite steht in der Kontextspalte NA. Die zugehörige
TXT-Datei enthält dieselben Daten. Beide Dateien werden zum Fortsetzen
benötigt. Die Dateien nicht getrennt umbenennen oder extern bearbeiten.

Falls die Dateien voneinander abweichen, die Annotation unterbrechen
und beide Dateien samt Sicherungen aufbewahren. Vor dem Fortsetzen
die letzte vollständig gespeicherte Zeile prüfen.


Voreinstellungen
----------------

Suche              d im orthografischen Wort
Zeichen davor      a e i o u
Zeichen danach     h a e i o u
Akzente            eingeschlossen (á é í ó ú ü zählen als Vokale)
Großbuchstaben     eingeschlossen (D zählt als d, A als a)
Wortebenen         1 ORT-MAU, 2 KAN-MAU
Sprecherebene      13 (SPD oder SPK-MAU)
Äußerungsebene     15 TRN
Polytonia          letzte Ebene des zusätzlichen TextGrids
Zusatzspalten      var, com

Die Kontextsuche berücksichtigt auch direkt angrenzende Wörter.
Bei abweichender Ebenenbelegung die Zuordnung vor der Annotation prüfen.

Lizenz             Mozilla Public License 2.0, siehe LICENSE.txt
