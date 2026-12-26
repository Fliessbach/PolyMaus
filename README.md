# PolyMaus

PolyMaus finds a character in aligned words, measures pitch and context, and optionally lets an annotator code each occurrence in Praat. A word with two qualifying occurrences produces two separate matches. The script runs locally. No Python installation is needed for annotation.

**Version 1.2 RC1** adds Back, editing of saved rows and independent resumption across recordings. Use a copy of your material for evaluation. See [testing and release notes](TESTING.md) for what has been verified. The interview preset has plain-text instructions in [German](docs/README_DE.txt) and [English](docs/README_EN.txt).

## Run a recording

1. Open `PolyMaus.praat` with **Praat → Open Praat script**. Choose **Run → Run** in the script window. Use a recent Praat version. Batch tests used Praat 7.0.03.
2. Enter the WAV, TextGrid and results folders. All three must exist. Use absolute paths. A trailing slash is optional. Give each annotation project its own results folder.
3. Check the tier numbers against your grid. Select **Graphemes** for spelling or **Phonemes** for the phonological label with spaces removed. Enter one target character. The search is case-sensitive.
4. Choose **Manual** and enter comma-separated field names, for example `var, notes`. The order becomes the column order. For the intervocalic /d/ analysis keep the field named `var`. **Automatic** extracts measurements without opening the editor or appending custom fields.
5. To see the numbered WAV list and any missing grids, set **First file** to 0. Run again to process a selection. The defaults 1, 0, 0 process all recordings in filename order. File numbers start at 1 and refer to the current list. **Last file** is inclusive and 0 means through the end. For example, 2, 4, 0 selects recordings 2 through 4. Set both file numbers to the same value to select a single recording.

The script checks that the selected WAV files have matching grids before it writes results. In manual mode, **Start match** 0 resumes each file independently and skips verified complete files. A positive match number requires a single recording. For example, 2, 2, 12 opens match 12 of recording 2 even if that file was complete. A missing grid outside the selected range does not block the run.

Praat computes all matches for one recording before opening its first editor. In a long recording there can be a short wait. Check the Info window for progress.

### Input files

| Example | Purpose |
|---|---|
| `sample.wav` | Recording |
| `sample.TextGrid` | Corresponding MAUS output with aligned ORT-MAU and KAN-MAU intervals |
| `sample_polytonia.TextGrid` | Required only when merging. The last tier supplies the Polytonia labels |

The original pipeline defaults are ORT-MAU 1, KAN-MAU 2, speaker 13 and TRN 15. Check the speaker tier especially carefully. A grid can contain both SPK-MAU and SPD in different positions. Use the speaker tier specified by your annotation protocol. Speaker and chunk labels are read at the word midpoint. Orthographic and phonological intervals must align. Check that the selected tiers are interval tiers. Disable merging if there is no Polytonia file.

With context filtering on, **Before** and **After** are sets of individual characters. The defaults are `aeiou` and `haeiou`. Add accented characters explicitly if your protocol requires them. The filter can look across an immediate word boundary. Empty neighbouring intervals block that match. Turning filtering off retains the historical NA values for context and the default boundary flag. The script does not infer a new phonological context.

## Annotating and correcting

The editor highlights the word with up to 100 ms of surrounding audio on either side. Use Praat's playback controls to listen. The dialog shows the surrounding words, position, occurrence within the word and progress through the recording. Keep the editor open while answering. Use the script for coding rather than editing the source grid during a run.

| Button | Effect |
|---|---|
| **Save and next** or Enter | Saves this row and advances. An edited row replaces the previous entry at the same match index. |
| **Back** | Returns to the preceding qualifying match, including another occurrence in the same word. Keeps the current draft in memory. At the first match you stay there. |
| **Save and stop** | Saves this row and ends the session. |
| **Stop** or close the annotation dialog | Ends the session without saving pending drafts. Earlier saves remain on disk. |
| **Finish file** | Accepts the completed recording and continues. Back from this final dialog reopens the last match. |

**Example.** You are coding match 12 and notice a mistake in match 11. Press Back, correct 11 and press Save and next. Your draft for 12 reappears. Save 12 before stopping. Back stays within one recording. To revisit an earlier recording, run that file again.

## Results and recovery

For a filtered, manually annotated search for `d`, use `sample_d_ctx_anno.tsv`. A `.txt` mirror is saved alongside it. Both files are tab-separated. Supply **one TSV** to downstream tools. Keep the pair together for resumption. The automatic suffix is `_noAnno`. Unfiltered filenames omit `_ctx`. Merged grids are written to the results folder only if absent. Each run uses a fresh merge in memory.

- Every confirmed match is saved. The first correction in each session creates a numbered pre-edit copy such as `.tsv.bak1`. A backup represents the file before that correction and can lack later rows.
- To resume, use the same inputs, settings, field names and field order. The script verifies the header and the 38 extracted values of every existing row before skipping a completed file. This includes recalculating pitch, which can take time. Manual start indices cannot skip unsaved rows.
- If the pair differs, a file is missing, or a row is incomplete, keep both copies. Inspect the last complete rows and any numbered backups. Restore matching copies of the verified table to both names in a separate folder. Retain the originals until you have checked the result. Two writes cannot be atomic as a pair.
- Use one annotator per output pair. Close spreadsheets before resuming. Never edit the TSV externally during a running session. To start over, change the output folder. Automatic mode refuses an existing output pair.
- Earlier CSV files are left untouched. Reuse an older pair only on a copy, with matching columns and extraction settings. Existing Praat encoding preferences apply. Use Unicode for IPA and accented text.

### Measurement conventions

`matchIndex` counts accepted matches within the recording. `targetIndexInWord` counts all occurrences in that word before filtering. `positionInWord` counts characters, starting at one. Begin, end and F0 extremum times use seconds. Word duration uses milliseconds and pitch uses Hz. The pitch calculation retains the original Hann stop band from 900 to 20,000 Hz and raw autocorrelation settings. Missing edge windows produce −1.000 and undefined pitch produces NA. The legacy Polytonia span uses Praat's interval lookup at both word endpoints.

## Citation

The [original PolyMaus v1 archive](https://doi.org/10.5281/zenodo.17776638) is by Jan Fliessbach (2025). For work using this development branch, record the Git commit and Praat version alongside the original citation. The DOI identifies the earlier release.

## Licence

Mozilla Public License 2.0. See [LICENSE](LICENSE).
