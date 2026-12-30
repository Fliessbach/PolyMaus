PolyMaus 1.2 RC5
Annotating intervocalic /d/ in Praat
====================================

For a step-by-step guide with screenshots, open INSTRUCTIONS.odt in
LibreOffice Writer. Pages 1 to 5 cover the first annotation session.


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

4. For the /d/ project, keep the defaults and click "Start". The editor
   opens at the first unsaved match. You can skip "Options".

Praat 7 opens a "Praat Trust window" when a script wants to write a file.
The middle button allows one step only, and Praat asks again twice for
every saved match. Do not press "CANCEL" between the two: the TSV and TXT
files would then differ. The last button, or "Run > Run with FULL TRUST",
stops the questions but gives the script full control of the computer.
Use it only for a PolyMaus copy from a source you trust. Praat 6.4.33
does not ask.


Selecting recordings
--------------------

If there is just one recording, its name appears in the window.
With several recordings, choose by WAV filename in "First" and "Last".
PolyMaus includes both files and all recordings listed between them.

All recordings      Keep the default selection.
One recording       Choose the same name in both menus.
Several recordings  Select the first and last names in the range.

"[no MAUS]" means that the main TextGrid is missing. "[no Polytonia]"
means that the matching _polytonia.TextGrid is missing. "Start" reports
the first missing file in the selection before writing any results.
Add missing files and rerun the script or choose a different range.
"Skip Polytonia" is for analyses that do not require tone labels.
Keep "Merge _polytonia.TextGrid" for the /d/ project.


What to search for
------------------

The preset is ready to use. The first window shows the search settings.

Search tier    Graphemes (ORT) searches the spelling of each word.
               Phonemes (KAN) searches the phoneme transcription.
Target         One character. The default is d.
Before         Allowed symbols immediately before the target, e.g. aeiou
After          Allowed symbols immediately after it, e.g. haeiou

Leave either field empty for no restriction on that side. Leave both
empty to find all occurrences of the target. Enter alternatives without
spaces.

Accents        "Included" means that aeiou also finds quedó and "está de".
Capitals       "Included" means that d also finds Dios, and a also finds
               Además.

Both are included by default, so that no token is missed. If you see
examples you do not want, change the setting to "Exact match" and use a
new results folder. The table always keeps the original letters. Both
settings apply to Graphemes only, and ñ is never treated as n. Earlier
PolyMaus versions left these tokens out, so their tables contain fewer
matches.

Before     After      Matches for target d
empty      empty      Every d
aeiou      empty      A vowel immediately before d
empty      aeiou      A vowel immediately after d
aeiou      haeiou     A vowel before d and h or a vowel after it

"empty" means a blank field. With Before = e and After = o, only the
second d in dedo qualifies. Keep aeiou and haeiou for the /d/ project.


Options and annotation fields
-----------------------------

Use "Options" to change folders, TextGrid tier numbers or how you
annotate. In "Manual" mode, the editor opens for each match.
"Automatic" saves the measurements without opening the editor and
ignores the field settings.

"Number of fields" means how many entries you want to make for each
match. Each field adds one column to the results table. For this
project, keep 2. Click "Continue" to see the two column names.

    Field 1    var    Variant code
    Field 2    com    Comment

You can use up to 10 fields. Choose 0 to inspect each match without
entering any codes or comments. With 0 fields or in "Automatic" mode,
"Continue" takes you straight back to the search window.

Use "Back" to change the number of fields and "Apply" to accept the
names. "Cancel" discards changes made in Options. Click "Start" to
begin. Each new run starts with the defaults. To resume, use the same
settings, column names and column order as before.


Annotation
----------

The editor selects the word with a little audio on either side.
Each matching d gets its own row. In dedo, for example, the first d
is at position 1 and the second is at position 3. Check the position
shown in the dialog to see which d to code.

Var                Variant code from the existing coding scheme
Com                Comment. Leave NA if there is no comment.

Next / Enter       Save the entry and advance to the next match.
Back               Return to the previous match in this recording.
                   Your draft reappears when you come back to this match.
Pause              Save the current match and end the entire session.
Stop               End the entire session and discard unsaved changes.

After the last match, "Back" reopens the final entry. "Finish file"
opens the next selected recording or ends the session. To revisit an
earlier recording, select it when running the script again.


Resuming and correcting entries
-------------------------------

Progress is saved separately for each recording. "Start" opens the
first unsaved match in each selected recording. Completed recordings are
skipped after validation. Use the same Praat version throughout a
recording. The script recalculates pitch and compares the saved rows,
so checking long recordings can take time. The Info window shows progress.

Tables that were extended later contain open rows with TODO in "Var".
"Start" opens the first open row. Replace TODO with a code, or with NA
to leave the match uncoded. "Next open" or Enter saves the row and jumps
to the next open one. "Next" goes to the neighbouring match, and "Back"
returns to the row you came from. A recording counts as complete once
no TODO is left. The "Review" list also marks open rows.

To correct an entry, select the recording under "First" and click
"Review". The "Last" setting is ignored. For a single recording,
click "Review" directly. Choose a saved match from the list and
click "Open". Each entry shows the word in square brackets,
the adjacent words and the character position ("Pos.") in the word.
This also works for completed recordings.

Saving replaces the corresponding row. The script creates a backup
before the first correction in each session (.tsv.bak1, .tsv.bak2, etc.).


Output
------

Each recording has its own files in Interview/Ergebnisse. Use the same
settings when resuming. For manual annotation of d the TSV endings are

    _d_ctx_anno.tsv       Before and After filled in (project default)
    _d_before_anno.tsv    Only Before filled in
    _d_after_anno.tsv     Only After filled in
    _d_anno.tsv           Before and After both empty

An unrestricted side is recorded as NA. The matching TXT file contains the
same data. Both files are required to resume annotation. Keep the pair
together and avoid renaming or editing either file outside the script.

If the two files differ, stop annotating and keep both files and all
backups. Check the last fully saved row before resuming.


Project settings
----------------

Search             d in the orthographic word
Preceding letters  a e i o u
Following letters  h a e i o u
Accents            Included (á é í ó ú ü count as vowels)
Capitals           Included (D counts as d, A as a)
Word tiers         1 ORT-MAU, 2 KAN-MAU
Speaker tier       13 (SPD or SPK-MAU)
Utterance tier     15 TRN
Polytonia          Last tier of the additional TextGrid
Extra columns      var, com

The context search includes immediately adjacent words. If the tier
layout differs, check the tier assignments before annotating.

License            Mozilla Public License 2.0, see LICENSE.txt
