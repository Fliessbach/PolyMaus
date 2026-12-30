# Testing PolyMaus 1.2 RC5

## Walkthrough of the original interface

The [archived v1 script](https://zenodo.org/records/17776638) and the GitHub 1.0 script use the same English prompts. Only the initial folder defaults differ. With filtering, manual coding and two fields the original used ten setup windows, plus a warning when results were present.

| Original step | What the user chose or saw | RC5 interview preset |
|---|---|---|
| 1. Select directories | WAV, TextGrid and output paths, ORT, KAN, MAS, speaker and TRN indices | **Options** includes the three folders and four tiers used in extraction. The old MAS index was never read. |
| 2. Search Tier | Phoneme or grapheme tier | **Search tier** on the first screen |
| 3. Target Input | One symbol, context restriction on or off | **Target** and its two optional context fields on the same screen |
| 4. Context Filter Settings | Allowed preceding and following symbols | Blank **Before** or **After** leaves that side unrestricted. Clear both to find all occurrences. |
| 5. Polytonia merge | Include the additional grid or skip it | **Polytonia** next to the file selection |
| 6. Annotations | Manual or automatic, explanation of repeated occurrences | **Options → Annotation**. Position and occurrence appear in the editor. |
| 7. Custom Annotation Fields | Field count and a single start index for every file | **Options → Number of fields** sets the number of columns to fill in. **Start** resumes each file independently. **Review** selects a saved match in one file. |
| 8–9. Define annotation field | A separate name dialog for each field | One **Annotation fields** dialog for all names, skipped for zero fields and automatic mode |
| Existing results warning | A folder-wide warning for existing results | Check the selected file pairs and saved rows before resuming. Refuse existing automatic output. |
| 10. Select file range | Indices from the Objects window | **First** and **Last** list WAV filenames. A single WAV is shown directly. |
| Each match | Position, occurrence, progress, field labels, zoom and selection advice | Same information plus surrounding words, drafts, **Back**, **Pause** and **Next** |

## Five-minute test in Praat

Use a fresh folder and a recent Praat. Copy `tests/fixture.praat` into the folder and run it once. It creates a three-second synthetic tone, a four-tier grid and a Polytonia grid with no real speech. The example labels are *cada dedo nada*.

1. Open `PolyMaus.praat` and point all three folder fields at the example folder. Set the tier numbers to **1, 2, 3, 4**, in that order. Keep Graphemes, target d, Before `aeiou`, After `haeiou`, merging enabled, Manual, and fields `var, notes`. Leave First file at −1. Confirm the form. Open **Options**, check the tier settings, go back from the field names step and check that your settings persist. Complete setup and choose **Start**.
2. Check that the first selection is inside the recording. Type 2 for the first match and press Enter. Save 3 for the first d in *dedo*.
3. At the second d in *dedo*, type 8 and press **Back**. The first d in that word should show 3. Correct it to 1 and choose **Next**. The second d should still show your draft 8. Choose **Pause**.
4. Rerun with the same settings. You should land at match 4, *nada*. Save 2. Use **Back** on the completion dialog to correct the last match to 3, then finish the file.
5. Check both example outputs. Each should have exactly four rows after the header, numbered 1, 2, 3, 4. The var column should be **2, 1, 8, 3**. Check that any unrelated Praat objects are still present.

Repeat in a new results folder with one field, then with the maximum of ten. Check that all controls fit your screen. Try stopping with the window close button and reopening. Test playback and zoom with a short, authorised recording before working on original data.

## Automated tests

Install Python 3 and Praat. No third-party Python packages are needed. From the repository root in PowerShell, set the path to your existing Praat executable.

```powershell
$env:PRAAT = 'C:\path\to\Praat.exe'
python -B -m unittest discover -s tests -v
```

The runner passes `--FULL-TRUST` when the installed Praat advertises that flag. Review the scripts before running them. The automated test driver substitutes scripted actions for the relevant dialog procedures. Praat runs the production match extraction, navigation, validation, resumption, backup and export code. Live editor interactions require the manual test above.

The RC3 preset was checked with synthetic recordings on Windows. Praat 6.4.33 opened the single recording, accepted both field names and advanced to the second match. Praat 7.0.03 named a missing Polytonia grid and accepted an explicit choice to skip it. With **Before** blank and **After** set to `o`, only the second d in *dedo* was shown. A separate ten-field test used the same dialogs with ten field names preset.

The tests in `test_merge.py` cover `tools/merge_annotations.py`: wider searches, shifted intervals, moved boundaries, repeated words, other column names, one-sided search, unfinished tables and annotations without a place. One test opens the merged pair in PolyMaus. On three authorised interviews, 648 of 648 rows were carried over and 28 new ones added.

## Building and testing the interview preset

Run `python -B tools/package_rc.py` from the repository root to create a fresh ZIP. An optional output path selects a new archive name. The builder refuses to overwrite an existing archive. It replaces the initial form with project defaults for directories, tier checks and search settings. All UI strings are shared. Both builds use the recording loop, matching, annotation dialogs, validation and file I/O in `PolyMaus.praat`.

The multi-file tests extract the ZIP, create three synthetic recordings and verify the numbered list, input checks, single selection, ranges, independent resumption, completed-file skipping, corrections and stopping at a file boundary. One test opens the same saved output in both builds.

For a live batch check, save and stop midway through the second recording. Rerun the same selection and verify that the first recording is skipped and the first unsaved match of the second recording appears. Back at match 1 must stay in that recording. Select a completed recording in the first menu and choose **Review**. Check both matches in *dedo* have distinct positions. Confirm the word and position in the editor. Check Cancel and missing inputs before starting another run.

For open rows, put `TODO` in `var` for two rows of a complete table, in both the TSV and the TXT. **Start** must open the first of them, **Next open** the second, and **Back** must return to the first. The closing window offers **Open rows** as long as a `TODO` is left.

## Changes since the GitHub 1.0 script

- Retains the local 1.1 switch to TSV plus a TXT mirror. Removes personal directory defaults and the unused syllable tier input.
- Offers guided setup from the recording picker. The generic script retains the numeric range inputs. The former filter switch has been removed. Tests cover each combination of blank and filled fields, including empty intervals and recording edges.
- Supports up to ten named annotation fields, draft-preserving Back, editing, explicit stopping, checked resume and final review.
- Uses the selected results folder. Checks tier alignment, output integrity and field names, preserves correction backups and avoids clearing unrelated Praat objects.
- Keeps the analysis column order and pitch settings. The literal missing-context sentinel can no longer match a filter set by accident. Search targets must be single characters suitable for filenames.

## Accented and capital letters

Earlier versions compared letters literally. `aeiou` missed *quedó* and *está de*, and `d` missed *Dios*. **Accents** and **Capitals** now include both by default. The automated tests cover each setting on and off, both sides, letters that are both accented and capital, phoneme search, ñ, and the refusal to resume a table made with other settings. On three authorised interviews, both set to **Exact match** gave the 144, 269 and 235 matches of the historical tables. Both included gave 154, 277 and 245, as predicted by an independent count from the grids.

## Before archiving

- [x] Run batch tests on Windows with Praat 7.0.03. Include repeated targets, crossing a word boundary, silence, multiple files, no matches, incompatible outputs and interrupted sessions.
- [x] Compare the 38 measurement columns with the local 1.1 extraction on the same synthetic input. The automatic TSV matched byte for byte.
- [ ] Complete the live test above on the intended annotator machines. Check display scaling, playback, keyboard focus and the ten-field layout.
- [x] Compare automatic grapheme extraction on one authorised interview with local 1.1. The TSV matched byte for byte. A separate export with scripted annotation values passed the downstream importer. All target keys and speaker labels matched the historical annotation table.
- [x] Compare phoneme search on the same interview against local 1.1. The automatic export matched byte for byte.
- [ ] Inspect word-edge and Polytonia labels against the editor. Numerical agreement with older code cannot validate the source annotations.
- [ ] Establish the minimum supported Praat version and test each platform you intend to claim. Review the release diff, licence and citation metadata. Archive only the reviewed code, documentation and synthetic tests.
