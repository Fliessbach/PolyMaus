PolyMaus 1.2 RC3
Annotating intervocalic /d/ in Praat
====================================

Requirements
------------

Praat (tested on Windows with 6.4.33 and 7.0.03). Each recording requires
one WAV file and two matching TextGrids. No other software is needed.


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

4. Click "Start" to process all recordings. If there is only one
   recording, its name appears directly in the window.


Selecting recordings
--------------------

For multiple recordings, "First" and "Last" list numbered
WAV filenames from Interview. Both endpoints are included.

All recordings      Keep the default selection.
One recording       Choose the same name in both menus.
Several recordings  Select the first and last names in the range.

"[no MAUS]" means that the main TextGrid is missing. "[no Polytonia]"
means that the matching _polytonia.TextGrid is missing. "Start" reports
the first missing file in the selection before writing any results.
Add missing files and rerun the script or choose a different range.
"Skip Polytonia" is for analyses that do not require tone labels.
Keep "Merge _polytonia.TextGrid" for the /d/ project.


Search and options
------------------

The preset is ready to use. The first window shows the search settings.

Search tier    Graphemes (ORT) for spelling or Phonemes (KAN) for sounds.
Target         One character, case-sensitive. The default is d.
Before         Allowed symbols immediately before the target, e.g. aeiou
After          Allowed symbols immediately after it, e.g. haeiou

Leave either field empty for no restriction on that side. Leave both
empty to find all occurrences of the target. Enter alternatives without
spaces and include accented letters explicitly.

Before     After      Matches for target d
empty      empty      Every d
aeiou      empty      A vowel immediately before d
empty      aeiou      A vowel immediately after d
aeiou      haeiou     A vowel before d and h or a vowel after it

"empty" means a blank field. With Before = e and After = o, only the
second d in dedo qualifies. Keep aeiou and haeiou for the /d/ project.

"Options" sets the three folders, tier numbers, annotation mode and
number of fields per match. In Manual mode, "Continue" shows all field
names together. Use "Back" to revise the settings or "Apply" to keep
them. Zero fields and Automatic mode skip the names. "Cancel" discards
changes within Options. "Start" begins processing. Each run starts with
the defaults. Keep the same settings and field order when resuming.


Annotation
----------

The selection in the TextGrid editor includes the word and some context.
If a word contains several matches, it appears once for each match.
The position shown in the dialog identifies the current d.

Var                Variant code from the existing coding scheme
Com                Comment. Leave NA if there is no comment.

Next / Enter       Save the entry and advance to the next match.
Back               Return to the previous match in this recording.
                   The draft stays available within this recording.
Pause              Save the current match and end the entire session.
Stop               End the entire session and discard unsaved changes.

After the last match, "Back" reopens the final entry. "Finish file" advances
to the next selected recording or ends the session. To revisit an earlier
recording, select it when running the script again.


Resuming and correcting entries
-------------------------------

Progress is saved separately for each recording. "Start" opens the
first unsaved match in each selected recording. Completed recordings are
skipped after validation. Use the same Praat version throughout a
recording. The script recalculates pitch and compares the saved rows,
so checking long recordings can take time. The Info window shows progress.

To correct an entry, select the recording under "First" and click
"Review". The "Last" setting is ignored. For a single recording,
click "Review" directly. Choose a saved match from the list and
click "Open" to open it. Each entry shows the word in square brackets,
the adjacent words and the character position ("Pos.") in the word.
This also works for completed recordings.

Saving replaces the corresponding row. The script creates a backup
before the first correction in each session (.tsv.bak1, .tsv.bak2, etc.).


Output
------

Each recording has its own files in Interview/Ergebnisse. Use the same
settings when resuming. For manual annotation of d the TSV endings are

    _d_ctx_anno.tsv       Both fields filled (project default)
    _d_before_anno.tsv    Before only
    _d_after_anno.tsv     After only
    _d_anno.tsv           Both fields empty

An unrestricted side is recorded as NA. The matching TXT file contains the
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
