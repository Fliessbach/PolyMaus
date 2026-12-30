# PolyMaus

PolyMaus finds a character in aligned words, measures pitch and context, and optionally lets an annotator code each occurrence in Praat. A word with two qualifying occurrences produces two separate matches. The script runs locally. No Python installation is needed for annotation.

**Version 1.2 RC5** includes accented and capital letters in the search by default, with a switch for each. Rows marked `TODO` in an extended table are treated as open: the script starts there, and **Next open** jumps from one to the next. It also brings the search tier, target, context and Polytonia controls into the recording picker. Both builds use the same English interface. The interview preset opens the picker directly. Use a copy of your material for evaluation. See [testing and release notes](TESTING.md) for what has been verified. The interview preset has plain-text instructions in [German](docs/README_DE.txt) and [English](docs/README_EN.txt).

For the interview package, see the [illustrated guide for beginners](docs/INSTRUCTIONS.odt). It opens in LibreOffice Writer. The steps below describe the general script.

## Run a recording

1. Open `PolyMaus.praat` with **Praat → Open Praat script**. Choose **Run → Run** in the script window. Batch tests used Praat 6.4.33 and 7.0.03 on Windows.
2. Enter the WAV, TextGrid and results folders. All three must exist. Use absolute paths. A trailing slash is optional. Give each annotation project its own results folder.
3. Check the tier numbers against your grid. Select **Graphemes** for spelling or **Phonemes** for the phonological label with spaces removed. Enter one target character.
4. Choose **Manual** and enter comma-separated field names, for example `var, notes`. The order becomes the column order. For the intervocalic /d/ analysis keep the field named `var`. **Automatic** extracts measurements without opening the editor or appending custom fields.
5. Leave **First file** at −1 and click **OK**. In the picker, choose recordings by name. Both endpoints are included. Pick the same name twice for a single recording. With just one WAV, the picker shows its name directly. **Start** resumes each recording at its first open match and skips verified complete files. **Review** lists saved matches from the first selected recording, including completed recordings.

The picker shows **Search tier**, **Target**, **Before**, **After**, **Accents**, **Capitals** and **Polytonia**. Leave either context field empty for no restriction on that side. Leave both empty to find every occurrence. For example, with target `d`, **Before** = `e` and **After** = `o`, only the second d in *dedo* qualifies. The labels **[no MAUS]** and **[no Polytonia]** indicate which files are absent. Choose **Skip Polytonia** only if the analysis does not require the tone labels.

Use **Options** to change folders, tier numbers and annotation settings. In **Manual** mode, **Number of fields** determines how many columns you fill in for each match. Each field adds one column. For a variant code and a comment, enter **2** and choose **Continue** to name them. The interview preset uses `var` and `com`. Use **Back** to change the number or **Apply** to accept the names. You can define up to ten fields. Choose **0** to inspect each match without adding columns. **Automatic** saves measurements without opening the editor and ignores this setting.

**Cancel** discards changes made in Options. Returning from Options preserves the selected filenames unless the WAV list or folder changed. Use the same settings when resuming.

The picker marks incomplete sets. The script checks all selected recordings for missing grids before writing results. A missing grid outside the selection does not block the run.

For scripted runs, remove the old `Filter_context` argument. Pass the two strings **Before** and **After** immediately after **Target**, including an empty string for each unrestricted side. The switches **Include accents** and **Include capitals** (1 or 0) follow **After**, in that order. For the former unfiltered mode, pass two empty strings.

**First file** 0 lists files in the Info window. Positive values select recordings by number in WAV filename order, starting at 1. **Last file** 0 includes the rest of the list. **Start match** 0 resumes. For example, `2, 4, 0` processes files 2 through 4 and `2, 2, 12` opens match 12 of file 2 in manual mode. The interactive picker ignores the last two numeric inputs.

Praat computes all matches for one recording before opening its first editor. In a long recording there can be a short wait. Check the Info window for progress.

### Input files

| Example | Purpose |
|---|---|
| `sample.wav` | Recording |
| `sample.TextGrid` | Corresponding MAUS output with aligned ORT-MAU and KAN-MAU intervals |
| `sample_polytonia.TextGrid` | Required only when merging. The last tier supplies the Polytonia labels |

The original pipeline defaults are ORT-MAU 1, KAN-MAU 2, speaker 13 and TRN 15. Check the speaker tier especially carefully. A grid can contain both SPK-MAU and SPD in different positions. Use the speaker tier specified by your annotation protocol. Speaker and chunk labels are read at the word midpoint. Orthographic and phonological intervals must align. Check that the selected tiers are interval tiers. Disable merging if there is no Polytonia file.

**Before** and **After** are sets of individual characters. The defaults are `aeiou` and `haeiou`. With **Accents** included, `aeiou` also finds *quedó* and *está de*. With **Capitals** included, `d` also finds *Dios* and `a` also finds *Además*. Both are included by default, because an unwanted match is easy to spot and a missing one is not. **Exact match** compares the letters as typed. The table keeps the original letters either way. Both settings apply to graphemes only, because phoneme symbols can differ by case. The letter ñ is never treated as n. Tables made before these settings existed left such tokens out, so they can only be resumed with both set to **Exact match**. A filled field requires a matching neighbour and can look across an immediate word boundary. An empty adjacent interval or recording edge blocks a match only on a restricted side. An unrestricted side is recorded as `NA` and does not set the boundary flag.

| Before | After | Matches | Manual output for d |
|---|---|---|---|
| Empty | Empty | All occurrences | `sample_d_anno.tsv` |
| `aeiou` | Empty | d preceded by one of the listed vowels | `sample_d_before_anno.tsv` |
| Empty | `aeiou` | d followed by one of the listed vowels | `sample_d_after_anno.tsv` |
| `aeiou` | `haeiou` | Both conditions met | `sample_d_ctx_anno.tsv` |

## Annotating and correcting

The editor highlights the word with up to 100 ms of surrounding audio on either side. Use Praat's playback controls to listen. The dialog shows the surrounding words, position, occurrence within the word and progress through the recording. Keep the editor open while answering. Use the script for coding rather than editing the source grid during a run.

| Button | Effect |
|---|---|
| **Next** or Enter | Saves this row and advances. An edited row replaces the previous entry at the same match index. |
| **Back** | Returns to the preceding qualifying match, including another occurrence in the same word. Keeps the current draft in memory. At the first match you stay there. |
| **Pause** | Saves this row and ends the session. |
| **Stop** or close the annotation dialog | Ends the session without saving pending drafts. Earlier saves remain on disk. |
| **Finish file** | Accepts the completed recording and continues. Back from this final dialog reopens the last match. |

**Example.** You are coding match 12 and notice a mistake in match 11. Press Back, correct 11 and press Next. Your draft for 12 reappears. Save 12 before stopping. Back stays within one recording. To revisit an earlier recording, run that file again.

## Results and recovery

For the intervocalic /d/ project, keep both default sets and use `sample_d_ctx_anno.tsv`. A `.txt` mirror is saved alongside it. Both files are tab-separated. Supply **one TSV** to downstream tools. Keep the pair together for resumption. The automatic suffix is `_noAnno`. Use a separate results folder when changing the symbols within a set. Merged grids are written to the results folder only if absent. Each run uses a fresh merge in memory.

- Every confirmed match is saved. The first correction in each session creates a numbered pre-edit copy such as `.tsv.bak1`. A backup represents the file before that correction and can lack later rows.
- To resume, use the same Praat version, inputs, settings, field names and field order. The script verifies the header and the 38 extracted values of every existing row before skipping a completed file. This includes recalculating pitch, which can take time. Manual start indices cannot skip unsaved rows.
- If the pair differs, a file is missing, or a row is incomplete, keep both copies. Inspect the last complete rows and any numbered backups. Restore matching copies of the verified table to both names in a separate folder. Retain the originals until you have checked the result. Two writes cannot be atomic as a pair.
- Use one annotator per output pair. Close spreadsheets before resuming. Never edit the TSV externally during a running session. To start over, change the output folder. Automatic mode refuses an existing output pair.
- Earlier CSV files are left untouched. Reuse an older pair only on a copy, with matching columns and extraction settings. Existing Praat encoding preferences apply. Use Unicode for IPA and accented text.

## Extend existing tables

A table can only be resumed while its rows equal the current matches. That is no longer the case after a change to the search settings or the grids, or with another Praat version if pitch values differ slightly. `tools/merge_annotations.py` then extracts all matches again and copies the existing annotations to the same tokens. It is a companion for the person who maintains the tables. Annotators do not need it. It requires Python 3.10 or newer and Praat, and no other packages.

```powershell
python tools/merge_annotations.py --praat "C:\path\to\Praat.exe" --input wav_folder --grids grid_folder --old old_tables --out new_folder
```

- The search settings default to those of the form in `PolyMaus.praat`. Change them with `--target`, `--before`, `--after`, `--search`, `--tiers`, `--no-accents`, `--no-capitals` and `--no-polytonia`. Use the same settings and the same Praat version when you continue in PolyMaus. `--help` lists all options.
- A token is the same if the searched label and the position in it are the same and the two words share more than half of the longer one in time. Interval numbers may differ, so a corrected grid keeps its annotations. A word whose label was corrected does not.
- New tokens get `TODO` in the first annotation column and `NA` in the others. **Next open** visits them. `NA` in an old row stays `NA`.
- The annotation columns are taken from the old table. `--fields "var, com"` sets their spelling. The tool stops if a column would be dropped.
- The output folder receives the grids and, in `Ergebnisse`, the TSV and its TXT mirror. This is the layout of the interview preset. `merge_report.tsv` counts the rows, `open_rows.tsv` lists the open ones, `moved_rows.tsv` lists annotations whose word has another interval number or start time, and `old_rows_without_place.tsv` keeps annotations that fit no current token. Check the last two by hand.
- Old tables are only read. Existing results are never overwritten.

### Measurement conventions

`matchIndex` counts accepted matches within the recording. `targetIndexInWord` counts all occurrences in that word before filtering. `positionInWord` counts characters, starting at one. Begin, end and F0 extremum times use seconds. Word duration uses milliseconds and pitch uses Hz. The pitch calculation retains the original Hann stop band from 900 to 20,000 Hz and raw autocorrelation settings. Missing edge windows produce −1.000 and undefined pitch produces NA. The legacy Polytonia span uses Praat's interval lookup at both word endpoints.

## Citation

The [original PolyMaus v1 archive](https://doi.org/10.5281/zenodo.17776638) is by Jan Fliessbach (2025). For work using this development branch, record the Git commit and Praat version alongside the original citation. The DOI identifies the earlier release.

## Licence

Mozilla Public License 2.0. See [LICENSE](LICENSE).
