PolyMaus 1.2 RC2
Annotating intervocalic /d/ in Praat
====================================

Requirements
------------

Praat (tested on Windows with 6.4.33 and 7.0.03). Each recording requires
one WAV file and two matching TextGrids. No other software is needed.
The interface is in German. The instructions use the labels on screen.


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

4. Click "Starten" to process all recordings. If there is only one
   recording, its name appears directly in the window.


Selecting recordings
--------------------

For multiple recordings, "Von" (first) and "Bis" (last) list numbered
WAV filenames from Interview. Both endpoints are included.

All recordings      Keep the default selection.
One recording       Choose the same name in both menus.
Several recordings  Select the first and last names in the range.

"[unvollständig]" marks recordings with missing TextGrids. Click "Starten"
to see which file is missing. Choose another range or add the missing
files and rerun the script. The script checks the entire selection for
missing files before writing results.


Options
-------

The preset is ready for intervocalic /d/. "Optionen" guides you through
the search tier, target, context, Polytonia and annotation. The context
step appears only if filtering is on. Only manual annotation asks for
the number and names of extra columns.

"Zurück" goes back one step. "Abbrechen" discards changes to the options.
After the last step, check the settings in the selection window and
click "Starten" to begin. Each new run starts with the project defaults.
Use the same settings and column names when resuming.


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
Pause              Save the current match and end the entire session.
Stopp              End the entire session and discard unsaved changes.

After the last match, "Zurück" reopens the final entry. "Fertig" advances
to the next selected recording or ends the session. To revisit an earlier
recording, select it when running the script again.


Resuming and correcting entries
-------------------------------

Progress is saved separately for each recording. "Starten" opens the
first unsaved match in each selected recording. Completed recordings are
skipped after validation. Use the same Praat version throughout a
recording. The script recalculates pitch and compares the saved rows,
so checking long recordings can take time. The Info window shows progress.

To correct an entry, select the recording under "Von" and click
"Korrigieren". The "Bis" setting is ignored. For a single recording,
click "Korrigieren" directly. Choose a saved match from the list and
click "Öffnen" to open it. Each entry shows the word in square brackets,
the adjacent words and the character position ("Pos.") in the word.
This also works for completed recordings.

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
