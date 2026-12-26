PolyMaus 1.2 RC1
Annotating intervocalic /d/ in Praat
====================================

Requirements
------------

Praat (tested with version 7.0.03). Each recording requires one WAV file
and two matching TextGrids. No other software is needed. The interface is
in German. The instructions below use the labels shown in the dialogs.


Getting started
---------------

1. Extract the entire ZIP archive to a folder with write access.

2. Copy the files for one or more recordings directly into the Interview
   subfolder. All three files for a recording share a base name, as in
   this example.

       Interview/xx_yy_01_iv.wav
       Interview/xx_yy_01_iv.TextGrid
       Interview/xx_yy_01_iv_polytonia.TextGrid

   The first TextGrid is the original MAUS file. Use a distinct base
   name for each recording. Keep all sets in the same folder.

3. In Praat, choose "Praat > Open Praat script..." and open
   PolyMaus.praat. In the script window, choose "Run > Run".

4. To process all recordings, accept the defaults 1 / 0 / 0 and click OK.
   Annotation starts at the first unsaved match.


Selecting recordings
--------------------

The three fields appear in the following order.

Erste Datei    First WAV file number. Set to 0 to list the files only.
Letzte Datei   Last WAV file number, inclusive. Use 0 for the end.
Starttreffer   Use 0 to resume. To correct a saved match, select one
               recording and enter the match number.

Erste Datei    Letzte Datei    Starttreffer    Action
     0               0               0         List files in the Info window
     1               0               0         Process all files
     2               2               0         Process only file 2
     2               4               0         Process files 2 through 4
     2               2              12         Review match 12 in file 2

After viewing the list, rerun the script to make a selection. Files are
numbered from 1 in WAV filename order. Check the list again if the folder
contents change. "Fehlt" marks missing TextGrids. If any selected recording
is missing a grid, processing stops before writing results. Add the missing
files or select a different range.


Annotation
----------

The selection in the TextGrid editor includes the word and some context.
If a word contains several matches, it appears once for each match.
The position shown in the dialog identifies the current d.

Var                Variant code from the existing coding scheme
Com                Comment. Leave NA if there is no comment.

Weiter / Enter     Save the entry and advance to the next match.
Zurück             Return to the previous match in this recording.
                   The draft stays available within this recording.
Speichern + Ende   Save the current match and end the entire session.
Stopp              End the entire session and discard unsaved changes.

After the last match, "Zurück" reopens the final entry. "Fertig" advances
to the next selected recording or ends the session. To revisit an earlier
recording, select it when running the script again.


Resuming and correcting entries
-------------------------------

Progress is saved separately for each recording. Starttreffer 0 opens the
first unsaved match in each selected recording. Completed recordings are
skipped after validation. The script recalculates pitch and compares the
saved rows, so checking long recordings can take time. The Info window
shows progress.

To correct an entry, set both file numbers to the same recording and
enter the match number in Starttreffer. This also opens a completed
recording. Unsaved matches cannot be skipped.
Saving replaces the corresponding row. The script creates a backup
before the first correction in each session (.tsv.bak1, .tsv.bak2, etc.).


Output
------

Each recording has its own files in Interview/Ergebnisse. For analysis,
use the file ending in _d_ctx_anno.tsv. The matching TXT file contains the
same data. Both files are required to resume annotation. Keep the pair
together and avoid renaming or editing either file outside the script.

If the two files differ, stop annotating and keep both files and all
backups. Check the last fully saved row before resuming.


Project settings
----------------

Search             Lowercase d in the orthographic word
Preceding letters  a e i o u
Following letters  h a e i o u
Word tiers         1 ORT-MAU, 2 KAN-MAU
Speaker tier       13 (SPD or SPK-MAU)
Utterance tier     15 TRN
Polytonia          Last tier of the additional TextGrid
Extra columns      var, com

The context search includes immediately adjacent words. If the tier
layout differs, check the tier assignments before annotating.

License            Mozilla Public License 2.0, see LICENSE.txt
