# Testing PolyMaus 1.2 RC1

## Five-minute test in Praat

Use a fresh folder and a recent Praat. Copy `tests/fixture.praat` into the folder and run it once. It creates a three-second synthetic tone, a four-tier grid and a Polytonia grid with no real speech. The example labels are *cada dedo nada*.

1. Open `PolyMaus.praat` and point all three folder fields at the example folder. Set the tier numbers to **1, 2, 3, 4**, in that order. Keep Graphemes, target d, context and merging enabled, Manual, and fields `var, notes`. Leave Start match at 0.
2. Check that the first selection is inside the recording. Type 2 for the first match and press Enter. Save 3 for the first d in *dedo*.
3. At the second d in *dedo*, type 8 and press **Back**. The first d in that word should show 3. Correct it to 1 and choose **Save and next**. The second d should still show your draft 8. Choose **Save and stop**.
4. Rerun with the same settings. You should land at match 4, *nada*. Save 2. Use **Back** on the completion dialog to correct the last match to 3, then finish the file.
5. Check both example outputs. Each should have exactly four rows after the header, numbered 1, 2, 3, 4. The var column should be **2, 1, 8, 3**. Check that any unrelated Praat objects are still present.

Repeat in a new results folder with one field, then with the maximum of ten. Check that all controls fit your screen. Try stopping with the window close button and reopening. Test playback and zoom with a short, authorised recording before working on original data.

## Automated tests

Install Python 3 and Praat. No third-party Python packages are needed. From the repository root in PowerShell, set the path to your existing Praat executable.

```powershell
$env:PRAAT = 'C:\path\to\Praat.exe'
python -B -m unittest discover -s tests -v
```

The runner invokes Praat 7 with `--FULL-TRUST` so it can write synthetic files in a temporary directory. Review the scripts before running them. The automated test driver substitutes scripted actions for the two dialog procedures. Praat runs the production match extraction, navigation, validation, resumption, backup and export code. Live editor interactions require the manual test above.

## Building and testing the interview preset

Run `python -B tools/package_rc.py` from the repository root to create a fresh ZIP. An optional output path selects a new archive name. The builder refuses to overwrite an existing archive. It presets the form, directories, tier checks and search settings, and translates UI strings. Both builds use the recording loop, matching, annotation dialogs, validation and file I/O in `PolyMaus.praat`.

The multi-file tests extract the ZIP, create three synthetic recordings and verify the numbered list, input checks, single selection, ranges, independent resumption, completed-file skipping, corrections and stopping at a file boundary. One test opens the same saved output in both builds.

For a live batch check, save and stop midway through the second recording. Rerun the same selection and verify that the first recording is skipped and the first unsaved match of the second recording appears. Back at match 1 must stay in that recording. Select the completed file alone and enter a saved match number for review.

## Changes since the GitHub 1.0 script

- Retains the local 1.1 switch to TSV plus a TXT mirror. Removes personal directory defaults and the unused syllable tier input.
- Consolidates setup into one form. Supports up to ten named annotation fields, draft-preserving Back, editing, explicit stopping, checked resume and final review.
- Uses the selected results folder. Checks tier alignment, output integrity and field names, preserves correction backups and avoids clearing unrelated Praat objects.
- Keeps the analysis column order and pitch settings. The literal missing-context sentinel can no longer match a filter set by accident. Search targets must be single characters suitable for filenames.

## Before archiving

- [x] Run batch tests on Windows with Praat 7.0.03. Include repeated targets, crossing a word boundary, silence, multiple files, no matches, incompatible outputs and interrupted sessions.
- [x] Compare the 38 measurement columns with the local 1.1 extraction on the same synthetic input. The automatic TSV matched byte for byte.
- [ ] Complete the live test above on the intended annotator machines. Check display scaling, playback, keyboard focus and the ten-field layout.
- [x] Compare automatic grapheme extraction on one authorised interview with local 1.1. The TSV matched byte for byte. A separate export with scripted annotation values passed the downstream importer. All target keys and speaker labels matched the historical annotation table.
- [x] Compare phoneme search on the same interview against local 1.1. The automatic export matched byte for byte.
- [ ] Inspect word-edge and Polytonia labels against the editor. Numerical agreement with older code cannot validate the source annotations.
- [ ] Establish the minimum supported Praat version and test each platform you intend to claim. Review the release diff, licence and citation metadata. Archive only the reviewed code, documentation and synthetic tests.
