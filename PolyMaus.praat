# PolyMaus 1.2 RC5 | Jan Fliessbach | MPL-2.0
# Open this script in Praat, then choose Run. See README.md for examples.
# Enter existing folders. Both slash styles work on Windows.
form PolyMaus
    sentence Wav_folder .
    sentence Grid_folder .
    sentence Results_folder .
    natural ORT_tier 1
    natural KAN_tier 2
    natural Speaker_tier 13
    natural Chunk_tier 15
    choice Search 2
        button Phonemes
        button Graphemes
    word Target d
    comment Leave either field empty for no restriction on that side.
    comment Leave both empty to find all occurrences of the target.
    sentence Before aeiou
    sentence After haeiou
    comment Include accents: a also finds á. Include capitals: d also finds D. Graphemes only.
    boolean Include_accents 1
    boolean Include_capitals 1
    boolean Merge_polytonia 1
    choice Mode 1
        button Manual
        button Automatic
    comment In Manual mode, separate column names with commas. Leave blank for none.
    sentence Fields var, notes
    comment Keep First file at -1 to choose recordings by name. Use 0 to list them.
    integer First_file -1
    integer Last_file_(0_for_all) 0
    integer Start_match_(0_to_resume) 0
endform

# Retain the original extraction conventions and the original column order.
wordtier = oRT_tier
phontier = kAN_tier
speakertier = speaker_tier
chunktier = chunk_tier
searchTier = search
polytoniaBool = merge_polytonia
includeAccents = include_accents
includeCapitals = include_capitals
checkMausTiers = 0
# Shared workflow. The project build changes only the setup above.
procedure checkSearch
    searchError$ = ""
    if length(target$) <> 1 or index("/\:*?""<>|", target$) or index_regex(target$, "\s")
        searchError$ = "Enter one character in Target. It must be valid in a filename."
    elsif index_regex(before$ + after$, "\s")
        searchError$ = "Enter letters or symbols without spaces in Before and After."
    endif
endproc

if first_file <> -1
    @checkSearch
    if searchError$ <> ""
        exitScript: searchError$
    endif
endif
if not folderExists(wav_folder$) or not folderExists(grid_folder$) or (first_file > 0 and not folderExists(results_folder$))
    exitScript: "Check the WAV, grid and results folders. All three must exist."
endif
if start_match < 0
    exitScript: "Start match must be zero or a positive index."
endif
wavList$# = fileNames$# (wav_folder$ + "/*.wav")
if size(wavList$#) = 0 and first_file <> -1
    exitScript: "No WAV files found. Check the recording folder: ", wav_folder$
endif
review = 0
if first_file = -1
    @chooseRecordings
    if choiceAction = 1
        goto done
    endif
    if not folderExists(results_folder$)
        if checkMausTiers
            createFolder: results_folder$
        else
            exitScript: "Check the WAV, grid and results folders. All three must exist."
        endif
    endif
endif
if first_file = 0
    writeInfoLine: "WAV files in ", wav_folder$
    for iFile to size(wavList$#)
        @recordingPaths
        appendInfoLine: iFile, tab$, fileName$, missing$
    endfor
    goto done
endif
if last_file = 0
    last_file = size(wavList$#)
endif
if first_file < 1 or first_file > last_file or last_file > size(wavList$#)
    exitScript: "Select a file range within 1 to ", size(wavList$#), "."
endif
if start_match > 0 and (first_file <> last_file or mode <> 1)
    exitScript: "To review a match, select one file in manual mode. For a range use start match 0."
endif

header$ = "matchIndex" + tab$ + "target" + tab$ + "fileName" + tab$ + "word_label" + tab$ + "phon_label"
header$ = header$ + tab$ + "begin_wordphon" + tab$ + "end_wordphon" + tab$ + "duration_wordphon" + tab$ + "interval_wordphon" + tab$ + "speakerOfWord"
header$ = header$ + tab$ + "chunkAroundWord" + tab$ + "previousWordOrtho" + tab$ + "previousWordphon" + tab$ + "labelToSearch" + tab$ + "subsequentWordOrtho"
header$ = header$ + tab$ + "subsequentWordphon" + tab$ + "labelLength" + tab$ + "targetIndexInWord" + tab$ + "positionInWord" + tab$ + "precedingTarget"
header$ = header$ + tab$ + "followingTarget" + tab$ + "matchAcrossWordBoundary" + tab$ + "f0Min_prev" + tab$ + "f0TimeMin_prev" + tab$ + "f0Max_prev"
header$ = header$ + tab$ + "f0TimeMax_prev" + tab$ + "f0Mean_prev" + tab$ + "f0Min_current" + tab$ + "f0TimeMin_current" + tab$ + "f0Max_current"
header$ = header$ + tab$ + "f0TimeMax_current" + tab$ + "f0Mean_current" + tab$ + "f0Min_next" + tab$ + "f0TimeMin_next" + tab$ + "f0Max_next"
header$ = header$ + tab$ + "f0TimeMax_next" + tab$ + "f0Mean_next" + tab$ + "polytoniaLabel"
nFields = 0
if mode = 1 and fields$ <> ""
    labels$# = splitBy$# (fields$, ",")
    nFields = size(labels$#)
    if nFields > 10 or nFields <> 1 + length(fields$) - length(replace$(fields$, ",", "", 0))
        exitScript: "Enter up to 10 comma-separated field names."
    endif
    for field to nFields
        name$ = replace_regex$(labels$#[field], "^ +| +$", "", 0)
        if name$ = "" or index(name$, tab$) or index(name$, newline$)
            exitScript: "Invalid annotation field ", field, "."
        endif
        # Praat 6.4.33 supports Unicode lowercasing via regex replacement.
        if index(tab$ + replace_regex$(header$, ".", "\L&", 0) + tab$, tab$ + replace_regex$(name$, ".", "\L&", 0) + tab$)
            exitScript: "Duplicate or reserved field name: ", name$
        endif
        labels$#[field] = name$
        header$ = header$ + tab$ + name$
    endfor
endif

procedure recordingPaths
    fileName$ = wavList$#[iFile]
    baseName$ = left$(fileName$, length(fileName$) - 4)
    gridStem$ = grid_folder$ + "/" + baseName$
    missing$ = ""
    if not fileReadable(gridStem$ + ".TextGrid")
        missing$ = "    Missing: " + baseName$ + ".TextGrid"
    endif
    if polytoniaBool and not fileReadable(gridStem$ + "_polytonia.TextGrid")
        missing$ = missing$ + "    Missing: " + baseName$ + "_polytonia.TextGrid"
    endif
    resultStem$ = results_folder$ + "/" + baseName$ + "_" + target$
    # Keep one-sided searches separate from existing annotation pairs.
    if before$ <> "" and after$ <> ""
        resultStem$ = resultStem$ + "_ctx"
    elsif before$ <> ""
        resultStem$ = resultStem$ + "_before"
    elsif after$ <> ""
        resultStem$ = resultStem$ + "_after"
    endif
    if mode = 1
        resultStem$ = resultStem$ + "_anno"
    else
        resultStem$ = resultStem$ + "_noAnno"
    endif
    path$ = resultStem$ + ".tsv"
    mirror$ = resultStem$ + ".txt"
endproc

# The list and the range use identical file numbers, including incomplete sets.
# Check all selected inputs before opening any output for writing.
for iFile from first_file to last_file
    @recordingPaths
    if missing$ <> ""
        exitScript: fileName$, missing$
    endif
    if fileReadable(path$) <> fileReadable(mirror$)
        exitScript: "Incomplete output pair. Restore the matching TSV and TXT files for ", resultStem$
    endif
    if fileReadable(path$) and mode = 2
        exitScript: "Automatic output already exists. Choose a new results folder: ", path$
    endif
endfor

# Build one ordered match list per recording. A word can contribute several rows.
stopSession = 0
skippedFiles = 0
for iFile from first_file to last_file
    @recordingPaths
    if fileReadable(path$) <> fileReadable(mirror$)
        exitScript: "Incomplete output pair. Restore the matching TSV and TXT files for ", resultStem$
    endif
    if fileReadable(path$) and mode = 2
        exitScript: "Automatic output already exists. Choose a new results folder: ", path$
    endif
    appendInfoLine: "File ", iFile, "/", last_file, "   ", fileName$
    soundId = Read from file: wav_folder$ + "/" + fileName$
    duration = Get total duration
    filteredId = Filter (stop Hann band): 900, 20000, 100
    pitchId = To Pitch (raw autocorrelation): 0, 50, 800, 15, "yes", 0.03, 0.6, 0.01, 0.35, 0.14
    removeObject: filteredId
    gridId = Read from file: gridStem$ + ".TextGrid"
    tierCount = Get number of tiers
    if max(wordtier, phontier, speakertier, chunktier) > tierCount
        removeObject: soundId, pitchId, gridId
        exitScript: "Check tier numbers for ", fileName$, " (", tierCount, " tiers)."
    endif
    if checkMausTiers
        ortName$ = Get tier name: wordtier
        kanName$ = Get tier name: phontier
        speakerName$ = Get tier name: speakertier
        chunkName$ = Get tier name: chunktier
        if ortName$ <> "ORT-MAU" or kanName$ <> "KAN-MAU" or chunkName$ <> "TRN" or (speakerName$ <> "SPD" and speakerName$ <> "SPK-MAU")
            removeObject: soundId, pitchId, gridId
            exitScript: "Check tier assignment: ", ortName$, ", ", kanName$, ", ", speakerName$, ", ", chunkName$
        endif
    endif
    number_of_wordsphon = Get number of intervals: phontier
    ortCount = Get number of intervals: wordtier
    if ortCount <> number_of_wordsphon
        removeObject: soundId, pitchId, gridId
        exitScript: "Different ORT and KAN interval counts in ", fileName$
    endif
    for interval to ortCount
        ortStart = Get starting point: wordtier, interval
        kanStart = Get starting point: phontier, interval
        if abs(ortStart - kanStart) > 0.000001
            removeObject: soundId, pitchId, gridId
            exitScript: "ORT and KAN boundaries differ at interval ", interval, " in ", fileName$
        endif
    endfor
    if polytoniaBool
        polyId = Read from file: gridStem$ + "_polytonia.TextGrid"
        selectObject: gridId, polyId
        mergedId = Merge
        removeObject: gridId, polyId
        gridId = mergedId
        selectObject: gridId
        numberOfTiersMerged = Get number of tiers
        mergedPath$ = results_folder$ + "/" + baseName$ + "_merged.TextGrid"
        if not fileReadable(mergedPath$)
            Save as text file: mergedPath$
        else
            appendInfoLine: "Kept the saved merged TextGrid. This run uses the current input grids."
        endif
    endif
    @collectMatches
    hadResults = fileReadable(path$)
    if hadResults <> fileReadable(mirror$) or (hadResults and mode = 2)
        @reject: "Output was changed outside this session."
    endif
    @loadResults
    if review
        @chooseMatch
        if reviewAction = 1
            removeObject: gridId, pitchId, soundId
            goto done
        endif
        start_match = chosenMatch
    endif
    if mode = 2
        for cursor to total
            @saveMatch
        endfor
    elsif hadResults and saved = total and openRows = 0 and start_match = 0
        # Only skip a fully validated pair. An explicit index always opens review.
        skippedFiles = skippedFiles + 1
        appendInfoLine: "Already complete, skipped: ", fileName$
    elsif total > 0
        @annotate
    endif
    removeObject: gridId, pitchId, soundId
    appendInfoLine: saved, " of ", total, " saved in ", path$
    if openRows > 0
        appendInfoLine: "Open rows (TODO) left: ", openRows
    endif
    if stopSession
        goto done
    endif
endfor
if mode = 1
    appendInfoLine: "Completed recordings skipped: ", skippedFiles
endif
label done

# Make spelling variants comparable. The length never changes, so positions stay valid.
# Accents: vowels only, ñ and ç stay distinct. Phoneme symbols are never changed.
procedure fold: .text$
    .plain$ = .text$
    if includeCapitals and searchTier = 2
        .plain$ = replace_regex$(.plain$, ".", "\L&", 0)
    endif
    if includeAccents and searchTier = 2
        .from$ = "áàâäãéèêëíìîïóòôöõúùûüÁÀÂÄÃÉÈÊËÍÌÎÏÓÒÔÖÕÚÙÛÜ"
        .to$ = "aaaaaeeeeiiiiooooouuuuAAAAAEEEEIIIIOOOOOUUUU"
        for .i to length(.from$)
            .plain$ = replace$(.plain$, mid$(.from$, .i, 1), mid$(.to$, .i, 1), 0)
        endfor
    endif
endproc

procedure collectMatches
    matchIndex = 0
    @fold: before$
    beforeSet$ = fold.plain$
    @fold: after$
    afterSet$ = fold.plain$
    # Accents never apply to the target itself: d has none, and á should stay searchable.
    targetSet$ = target$
    if includeCapitals and searchTier = 2
        targetSet$ = replace_regex$(target$, ".", "\L&", 0)
    endif
    for iWord to number_of_wordsphon

        selectObject: gridId
        word_label$ = Get label of interval... 'wordtier' 'iWord'
        phon_label$ = Get label of interval... 'phontier' 'iWord'

        if searchTier = 1
            labelToSearch$ = replace$(phon_label$, " ", "", 0)

        else
            labelToSearch$ = word_label$
        endif
        labelLength = length(labelToSearch$)
        comparedLabel$ = labelToSearch$
        if includeCapitals and searchTier = 2
            comparedLabel$ = replace_regex$(labelToSearch$, ".", "\L&", 0)
        endif

        # If the current word contains the target character, proceed
        if index(comparedLabel$, targetSet$) <> 0
            # Get timing, speaker, context, and chunk information for the interval
            begin_wordphon = Get starting point... 'phontier' 'iWord'
            end_wordphon = Get end point... 'phontier' 'iWord'
            duration_wordphon = (end_wordphon - begin_wordphon) * 1000
            midpoint_wordphon = begin_wordphon + (end_wordphon - begin_wordphon) / 2
            interval_wordphon = Get interval at time... 'phontier' 'midpoint_wordphon'
            speakerAroundWordInterval = Get interval at time... 'speakertier' 'midpoint_wordphon'
            speaker_label$ = Get label of interval... 'speakertier' 'speakerAroundWordInterval'
            chunkAroundWordInterval = Get interval at time... 'chunktier' 'midpoint_wordphon'
            chunkAroundWord$ = Get label of interval... 'chunktier' 'chunkAroundWordInterval'
            if 'iWord'>1
                previousWordOrtho$ = Get label of interval... 'wordtier' 'iWord'-1
                previousWordphon$ = Get label of interval... 'phontier' 'iWord'-1
                previousWordphonNospaces$ = replace$(previousWordphon$, " ", "", 0)
            else
                previousWordOrtho$ = "NA"
                previousWordphon$ = "NA"
                previousWordphonNospaces$ = "NA"
            endif

            if 'iWord'< number_of_wordsphon
                subsequentWordOrtho$ = Get label of interval... 'wordtier' 'iWord'+1
                subsequentWordphon$ = Get label of interval... 'phontier' 'iWord'+1
                subsequentWordphonNospaces$ = replace$(subsequentWordphon$, " ", "", 0)
            else
                subsequentWordOrtho$ = "NA"
                subsequentWordphon$ = "NA"
                subsequentWordphonNospaces$ = "NA"
            endif

            #  Polytonia extraction

            #  Polytonia label extraction over word span
            if polytoniaBool = 1
                polytoniaIndexBegin = Get interval at time... 'numberOfTiersMerged' begin_wordphon
                polytoniaIndexEnd = Get interval at time... 'numberOfTiersMerged' end_wordphon
                polytoniaLabel$ = ""
                for i from polytoniaIndexBegin to polytoniaIndexEnd
                    thisLabel$ = Get label of interval... 'numberOfTiersMerged' i
                    if length(thisLabel$) > 0
                        if length(polytoniaLabel$) = 0
                            polytoniaLabel$ = thisLabel$
                        else
                            polytoniaLabel$ = polytoniaLabel$ + "/" + thisLabel$
                        endif
                    endif
                endfor
                if length(polytoniaLabel$) = 0
                    polytoniaLabel$ = "NA"
                endif
            else
                polytoniaLabel$ = "NA"
            endif

            #  F0 Extraction
            # Get time boundaries from the wordtier
            if 'iWord' > 1
                begin_prev = Get starting point... 'wordtier' 'iWord' - 1
                end_prev = Get end point... 'wordtier' 'iWord' - 1
            else
                begin_prev = -1
                end_prev = -1
            endif
            begin_current = begin_wordphon
            end_current = end_wordphon
            if 'iWord' < number_of_wordsphon
                begin_next = Get starting point... 'wordtier' 'iWord' + 1
                end_next = Get end point... 'wordtier' 'iWord' + 1
            else
                begin_next = -1
                end_next = -1
            endif

            selectObject: pitchId
            pitchColumns$ = ""
            @pitchWindow: begin_prev, end_prev
            @pitchWindow: begin_current, end_current
            @pitchWindow: begin_next, end_next

            # Count every occurrence in the word, even if filtered out.
            selectObject: gridId
            targetIndexInWord = 0
            for iIndexTarget from 1 to labelLength
                if mid$(comparedLabel$, iIndexTarget, 1) = targetSet$
                    targetIndexInWord = targetIndexInWord + 1
                    # Default context values
                    precedingTarget$ = "NA"
                    followingTarget$ = "NA"
                    matchAcrossWordBoundary$ = "no"
                    # Check only requested sides. A blank side also permits a missing neighbour.
                    if before$ <> ""
                        if iIndexTarget > 1
                            precedingTarget$ = mid$(labelToSearch$, iIndexTarget - 1, 1)
                        else
                            if searchTier = 1
                                if previousWordphonNospaces$ <> "NA" and length(previousWordphonNospaces$) > 0
                                    precedingTarget$ = right$(previousWordphonNospaces$, 1)
                                    matchAcrossWordBoundary$ = "preceding"
                                endif
                            else
                                if previousWordOrtho$ <> "NA" and length(previousWordOrtho$) > 0
                                    precedingTarget$ = right$(previousWordOrtho$, 1)
                                    matchAcrossWordBoundary$ = "preceding"
                                endif
                            endif
                        endif
                        # Compare the folded letter but keep the original one in the table.
                        @fold: precedingTarget$
                        if precedingTarget$ = "NA" or index(beforeSet$, fold.plain$) = 0
                            goto ready
                        endif
                    endif
                    if after$ <> ""
                        if iIndexTarget < labelLength
                            followingTarget$ = mid$(labelToSearch$, iIndexTarget + 1, 1)
                        else
                            if searchTier = 1
                                if subsequentWordphonNospaces$ <> "NA" and length(subsequentWordphonNospaces$) > 0
                                    followingTarget$ = left$(subsequentWordphonNospaces$, 1)
                                    matchAcrossWordBoundary$ = "following"
                                endif
                            else
                                if subsequentWordOrtho$ <> "NA" and length(subsequentWordOrtho$) > 0
                                    followingTarget$ = left$(subsequentWordOrtho$, 1)
                                    matchAcrossWordBoundary$ = "following"
                                endif
                            endif
                        endif
                        @fold: followingTarget$
                        if followingTarget$ = "NA" or index(afterSet$, fold.plain$) = 0
                            goto ready
                        endif
                    endif

                    # Assign an index only after context filtering.
                    matchIndex = matchIndex + 1
                    data$[matchIndex] = string$(matchIndex) + tab$ + target$ + tab$ + baseName$ + tab$ + word_label$ + tab$ + phon_label$
                    data$[matchIndex] = data$[matchIndex] + tab$ + fixed$(begin_wordphon, 3) + tab$ + fixed$(end_wordphon, 3) + tab$ + fixed$(duration_wordphon, 3) + tab$ + string$(interval_wordphon) + tab$ + speaker_label$
                    data$[matchIndex] = data$[matchIndex] + tab$ + chunkAroundWord$ + tab$ + previousWordOrtho$ + tab$ + previousWordphonNospaces$ + tab$ + labelToSearch$ + tab$ + subsequentWordOrtho$
                    data$[matchIndex] = data$[matchIndex] + tab$ + subsequentWordphonNospaces$ + tab$ + string$(labelLength) + tab$ + string$(targetIndexInWord) + tab$ + string$(iIndexTarget) + tab$ + precedingTarget$
                    data$[matchIndex] = data$[matchIndex] + tab$ + followingTarget$ + tab$ + matchAcrossWordBoundary$ + pitchColumns$ + tab$ + polytoniaLabel$
                    if length(data$[matchIndex]) - length(replace$(data$[matchIndex], tab$, "", 0)) <> 37 or index(data$[matchIndex], newline$)
                        @reject: "A grid label contains a tab or line break."
                    endif
                    onset[matchIndex] = begin_wordphon
                    matchPosition[matchIndex] = iIndexTarget
                    offset[matchIndex] = end_wordphon
                    context$[matchIndex] = previousWordOrtho$ + "    [ " + word_label$ + " ]    " + subsequentWordOrtho$
                    location$[matchIndex] = labelToSearch$ + "   |   " + target$ + " at position " + string$(iIndexTarget) + "   |   occurrence " + string$(targetIndexInWord) + "   |   interval " + string$(interval_wordphon)
                    label ready
                endif
            endfor
        endif
    endfor
    total = matchIndex
endproc

# Append the same five quantities for each of the three word windows.
# Preserve v1.1's -1.000 at a recording edge and NA for an unvoiced window.
procedure pitchWindow: .begin, .end
    if .begin >= 0 and .end > .begin
        .minimum = Get minimum: .begin, .end, "Hertz", "Parabolic"
        .minTime = Get time of minimum: .begin, .end, "Hertz", "Parabolic"
        .maximum = Get maximum: .begin, .end, "Hertz", "Parabolic"
        .maxTime = Get time of maximum: .begin, .end, "Hertz", "Parabolic"
        .mean = Get mean: .begin, .end, "Hertz"
        .values# = { .minimum, .minTime, .maximum, .maxTime, .mean }
    else
        .values# = { -1, -1, -1, -1, -1 }
    endif
    for .i to 5
        if .values#[.i] = undefined
            pitchColumns$ = pitchColumns$ + tab$ + "NA"
        else
            pitchColumns$ = pitchColumns$ + tab$ + fixed$(.values#[.i], 3)
        endif
    endfor
endproc

# A saved file must be a contiguous prefix of this recording's current matches.
# Compare the entire extracted row, including timing and context, before resuming.
procedure loadResults
    saved = 0
    openRows = 0
    backedUp = 0
    for m to total
        isOpen[m] = 0
        cameFrom[m] = 0
        for field to nFields
            draft$[m,field] = "NA"
        endfor
    endfor
    if fileReadable(path$)
        if readFile$(path$) <> readFile$(mirror$)
            @reject: "The TSV and TXT contents differ. Keep both files and check the last saved row."
        endif
        lines$# = readLinesFromFile$# (path$)
        if size(lines$#) < 1
            @reject: "Empty output."
        endif
        if lines$#[1] <> header$
            @reject: "Different columns. Use the same annotation field names in the same order as before."
        endif
        saved = size(lines$#) - 1
        if saved > total
            @reject: "More saved rows than matches."
        endif
        for m to saved
            row$[m] = lines$#[m+1]
            rest$ = row$[m]
            prefix$ = data$[m]
            if left$(rest$, length(prefix$)) <> prefix$
                @reject: "Different match at row " + string$(m) + ". Check the Accents and Capitals settings, the source files and the Praat version."
            endif
            rest$ = mid$(rest$, length(prefix$) + 1, length(rest$))
            for field to nFields
                if left$(rest$, 1) <> tab$
                    @reject: "Missing field at match " + string$(m)
                endif
                rest$ = mid$(rest$, 2, length(rest$))
                sep = index(rest$ + tab$, tab$)
                draft$[m,field] = left$(rest$, sep - 1)
                rest$ = mid$(rest$, sep, length(rest$))
            endfor
            if rest$ <> ""
                @reject: "Extra column at match " + string$(m)
            endif
            @markOpen: m
        endfor
    endif
    if review and saved = 0
        @reject: "There are no saved matches to review."
    endif
    if mode = 1 and start_match > min(total, saved + 1)
        @reject: "Start match would skip unsaved rows. Use 0 to resume."
    endif
    if not fileReadable(path$)
        writeFileLine: path$, header$
        writeFileLine: mirror$, header$
    endif
    if mode = 1
        checkpoint$ = readFile$(path$)
        if right$(checkpoint$, 1) <> newline$
            @reject: "Incomplete last line. Check the last saved row in both the TSV and the TXT."
        endif
    endif
endproc

procedure reject: .reason$
    removeObject: gridId, pitchId, soundId
    exitScript: .reason$, " No rows changed. Check ", path$
endproc

# A saved row with TODO in any field is still open. Only saved values count, not drafts.
procedure markOpen: .m
    .open = 0
    for .field to nFields
        if draft$[.m,.field] = "TODO"
            .open = 1
        endif
    endfor
    openRows = openRows + .open - isOpen[.m]
    isOpen[.m] = .open
endproc

# Find the first open row from here on, then the first unsaved match, then the end (total + 1).
procedure findOpen: .from
    .match = saved + 1
    for .m from .from to saved
        if isOpen[.m] and .match = saved + 1
            .match = .m
        endif
    endfor
endproc

procedure annotate
    @findOpen: 1
    cursor = min(total, findOpen.match)
    beforeEnd = total
    if start_match > 0
        cursor = start_match
    endif
    notice$ = ""
    if saved > 0
        notice$ = "Matches already saved in this recording: " + string$(saved) + "."
    endif
    while not stopSession
        if cursor > total
            @finishDialog
            if finish = 1
                stopSession = 1
            elsif finish = 2
                cursor = beforeEnd
            elsif finish = 4
                @findOpen: 1
                cursor = findOpen.match
            else
                goto fileDone
            endif
        else
            @matchDialog
            notice$ = ""
            if action = 1
                stopSession = 1
            else
                valid = 1
                for field to nFields
                    if index(draft$[cursor,field], tab$) or index(draft$[cursor,field], newline$)
                        valid = 0
                    endif
                endfor
                if not valid
                    notice$ = "Remove tabs and line breaks before continuing."
                elsif action = 2
                    if cameFrom[cursor] > 0
                        # After a jump, return to the row that was coded just before.
                        cursor = cameFrom[cursor]
                    elsif cursor > 1
                        cursor = cursor - 1
                    else
                        notice$ = "This is the first match in this recording. Your entries are still here."
                    endif
                else
                    @saveMatch
                    if action = 3
                        stopSession = 1
                    else
                        previous = cursor
                        cursor = cursor + 1
                        if action = 5
                            @findOpen: cursor
                            cursor = findOpen.match
                        endif
                        if cursor > total
                            beforeEnd = previous
                        elsif action = 5
                            cameFrom[cursor] = previous
                        else
                            cameFrom[cursor] = 0
                        endif
                    endif
                endif
            endif
        endif
    endwhile
    label fileDone
endproc

procedure saveMatch
    if mode = 1
        if not fileReadable(path$) or not fileReadable(mirror$)
            @reject: "An output file was moved during annotation."
        endif
        if readFile$(path$) <> checkpoint$ or readFile$(mirror$) <> checkpoint$
            @reject: "Output was changed outside this session."
        endif
    endif
    updated$ = data$[cursor]
    for field to nFields
        updated$ = updated$ + tab$ + draft$[cursor,field]
    endfor
    if cursor = saved + 1
        appendFileLine: path$, updated$
        appendFileLine: mirror$, updated$
        row$[cursor] = updated$
        saved = cursor
    elsif cursor <= saved
        if updated$ <> row$[cursor]
            # Keep one pre-edit snapshot per session. Never overwrite an earlier backup.
            if not backedUp
                backup = 1
                while fileReadable(path$ + ".bak" + string$(backup))
                    backup = backup + 1
                endwhile
                writeFile: path$ + ".bak" + string$(backup), readFile$(path$)
                backedUp = 1
            endif
            row$[cursor] = updated$
            text$ = header$ + newline$
            for m to saved
                text$ = text$ + row$[m] + newline$
            endfor
            writeFile: path$, text$
            writeFile: mirror$, text$
        endif
    else
        @reject: "Non-contiguous save."
    endif
    @markOpen: cursor
    if mode = 1
        checkpoint$ = readFile$(path$)
    endif
endproc

# Both menus use the same file list as extraction. Never parse a file name
# from a displayed label. Choose a saved match only after validating its row.
procedure chooseRecordings
    nFiles = size(wavList$#)
    fromFile = 1
    toFile = nFiles
    warning$ = ""
    repeat
        noPoly = 0
        for iFile to nFiles
            @recordingPaths
            menuLabel$[iFile] = string$(iFile) + "   " + fileName$
            if not fileReadable(gridStem$ + ".TextGrid")
                menuLabel$[iFile] = menuLabel$[iFile] + "  [no MAUS]"
            endif
            if not fileReadable(gridStem$ + "_polytonia.TextGrid")
                noPoly = noPoly + 1
                menuLabel$[iFile] = menuLabel$[iFile] + "  [no Polytonia]"
            endif
        endfor
        @fileMenu
        if choiceAction = 1
            goto selectionDone
        endif
        warning$ = ""
        if choiceAction = 2
            @settings
            goto redisplay
        endif
        review = mode = 1 and choiceAction = 3
        first_file = fromFile
        last_file = toFile
        start_match = 0
        if review
            last_file = first_file
        endif
        @checkSearch
        if searchError$ <> ""
            warning$ = searchError$
        elsif nFiles = 0
            warning$ = "Set the WAV folder in Options or add recordings and run again."
        elsif first_file > last_file
            warning$ = "Last must follow First in the list or be the same recording."
        else
            for iFile from first_file to last_file
                @recordingPaths
                if warning$ = ""
                    if missing$ <> ""
                        warning$ = missing$
                    elsif review and not fileReadable(path$)
                        warning$ = "No saved matches. Choose Start to annotate this file."
                    endif
                endif
            endfor
        endif
        label redisplay
    until warning$ = "" and choiceAction <> 2
    label selectionDone
endproc

procedure fileMenu
    beginPause: "PolyMaus  |  Search and recordings"
        optionMenu: "Search tier", searchTier
            option: "Phonemes (KAN)"
            option: "Graphemes (ORT)"
        sentence: "Target (one character)", target$
        comment: "Before and After: no spaces. An empty field means no restriction on that side."
        sentence: "Before", before$
        sentence: "After", after$
        optionMenu: "Accents", 2 - includeAccents
            option: "Included (a also finds á)"
            option: "Exact match (a finds only a)"
        optionMenu: "Capitals", 2 - includeCapitals
            option: "Included (d also finds D)"
            option: "Exact match (d finds only d)"
        optionMenu: "Polytonia", 2 - polytoniaBool
            option: "Merge _polytonia.TextGrid"
            option: "Skip Polytonia"
        if nFiles = 0
            comment: "No WAV files in " + wav_folder$ + ". Choose the WAV folder in Options."
        else
            if noPoly > 0 and warning$ = ""
                comment: "Add missing Polytonia files. Skip Polytonia omits all tone labels."
            endif
            if nFiles = 1
                comment: "Recording: " + menuLabel$[1]
            else
                comment: "Select a range. For one recording, set First and Last to the same file."
                optionMenu: "First", fromFile
                for idx to nFiles
                    option: menuLabel$[idx]
                endfor
                optionMenu: "Last", toFile
                for idx to nFiles
                    option: menuLabel$[idx]
                endfor
            endif
        endif
        if warning$ = ""
            comment: "Use Options to change folders, tiers or annotation settings."
        else
            comment: warning$
        endif
        if mode = 1
            if length(fields$) > 18
                fieldCount = 1 + length(fields$) - length(replace$(fields$, ",", "", 0))
                comment: "Manual (" + string$(fieldCount) + " fields). Start opens the first unsaved match."
            elsif fields$ <> ""
                comment: "Manual (" + fields$ + "). Start opens the first unsaved match."
            else
                comment: "Manual (no fields). Start opens the first unsaved match."
            endif
            if nFiles > 1
                comment: "To correct a saved match, choose its file under First and click Review."
            else
                comment: "To correct a saved match, click Review."
            endif
        else
            comment: "Automatic mode. Start saves the measurements without opening the editor."
        endif
    if mode = 1
        choiceAction = endPause ("Cancel", "Options...", "Review...", "Start", 4, 1)
    else
        choiceAction = endPause ("Cancel", "Options...", "Start", 3, 1)
    endif
    if choiceAction <> 1
        searchTier = search_tier
        polytoniaBool = 2 - polytonia
        includeAccents = 2 - accents
        includeCapitals = 2 - capitals
        if nFiles > 1
            fromFile = first
            toFile = last
        endif
    endif
endproc

procedure chooseMatch
    for k to saved
        matchLabel$[k] = string$(k) + "   " + replace_regex$(context$[k], " +", " ", 0) + "   ·   Pos. " + string$(matchPosition[k])
        if isOpen[k]
            matchLabel$[k] = matchLabel$[k] + "   ·   TODO"
        endif
    endfor
    @matchMenu
endproc

procedure matchMenu
    beginPause: "PolyMaus  |  Review"
        comment: fileName$
        comment: "Choose a saved match. The word is in brackets."
        comment: "Pos. tells you where the target occurs in the word, counting from 1."
        optionMenu: "Match", saved
        for idx to saved
            option: matchLabel$[idx]
        endfor
    reviewAction = endPause ("Cancel", "Open", 2, 1)
    if reviewAction <> 1
        chosenMatch = match
    endif
endproc

# Keep all option edits local until the last step succeeds.
procedure settings
    editOrt = wordtier
    editKan = phontier
    editSpk = speakertier
    editTrn = chunktier
    editWav$ = wav_folder$
    editGrid$ = grid_folder$
    editResults$ = results_folder$
    editMode = mode
    editCount = 0
    for j to 10
        editName$[j] = "annotation" + string$(j)
    endfor
    if fields$ <> ""
        names$# = splitBy$# (fields$, ",")
        editCount = min(10, size(names$#))
        for j to editCount
            editName$[j] = replace_regex$(names$#[j], "^ +| +$", "", 0)
        endfor
    endif
    page = 1
    hint$ = ""
    repeat
        @settingsPage
        if movePage = 1
            goto settingsDone
        endif
        hint$ = ""
        if movePage = 2
            page = 1
        else
            if page = 1
                if min(editOrt,editKan,editSpk,editTrn) < 1
                    hint$ = "Tier numbers start at 1."
                elsif not folderExists(editWav$) or not folderExists(editGrid$)
                    hint$ = "Choose existing WAV and TextGrid folders."
                elsif not folderExists(editResults$) and not (checkMausTiers and editResults$ = "Interview/Ergebnisse")
                    hint$ = "Choose an existing results folder."
                elsif editMode = 1 and (editCount < 0 or editCount > 10)
                    hint$ = "Enter a number from 0 to 10 in Number of fields."
                else
                    newList$# = fileNames$# (editWav$ + "/*.wav")
                    if size(newList$#) = 0
                        hint$ = "No WAV files found. Check the WAV folder."
                    endif
                endif
            elsif page = 2
                editFields$ = ""
                seenNames$ = tab$
                for j to editCount
                    entry$ = replace_regex$(editName$[j], "^ +| +$", "", 0)
                    if entry$ = ""
                        hint$ = "Enter a column name for Field " + string$(j) + "."
                    else
                        folded$ = replace_regex$(entry$, ".", "\L&", 0)
                        if index(entry$, ",") or index(entry$, tab$) or index(seenNames$,tab$ + folded$ + tab$)
                            hint$ = "Give each field a different name. Leave out commas and tabs."
                        endif
                        seenNames$ = seenNames$ + folded$ + tab$
                        if editFields$ <> ""
                            editFields$ = editFields$ + ", "
                        endif
                        editFields$ = editFields$ + entry$
                    endif
                endfor
            endif
            if hint$ = ""
                page = page + 1
                if page = 2 and (editMode = 2 or editCount = 0)
                    editFields$ = ""
                    page = 3
                endif
            endif
        endif
    until page > 2
    if page > 2
        # Preserve the selected endpoints unless the inventory actually changed.
        changed = editWav$ <> wav_folder$ or size(newList$#) <> nFiles
        if not changed
            for j to nFiles
                if newList$#[j] <> wavList$#[j]
                    changed = 1
                endif
            endfor
        endif
        if changed
            wavList$# = newList$#
            nFiles = size(wavList$#)
            fromFile = 1
            toFile = nFiles
        endif
        wav_folder$ = editWav$
        grid_folder$ = editGrid$
        results_folder$ = editResults$
        wordtier = editOrt
        phontier = editKan
        speakertier = editSpk
        chunktier = editTrn
        mode = editMode
        if mode = 1
            fields$ = editFields$
        endif
    endif
    label settingsDone
endproc

procedure settingsPage
    if page = 1
        beginPause: "PolyMaus  |  Options"
            if hint$ <> ""
                comment: hint$
            else
                comment: "You can use full paths or paths relative to the script folder."
            endif
            sentence: "WAV folder", editWav$
            sentence: "TextGrid folder", editGrid$
            sentence: "Save results in", editResults$
            comment: "Count tiers from the top of the MAUS TextGrid, starting at 1."
            integer: "Words (ORT-MAU)", editOrt
            integer: "Phonemes (KAN-MAU)", editKan
            integer: "Speaker (SPK-MAU or SPD)", editSpk
            integer: "Turns (TRN)", editTrn
            comment: "Manual lets you add notes and codes. Automatic saves measurements only."
            optionMenu: "Annotation", editMode
                option: "Manual"
                option: "Automatic"
            comment: "How many custom annotation fields do you need?"
            comment: "Each field adds one column to the results table."
            comment: "For example, enter 2 for a variant code and a comment."
            integer: "Number of fields (0 to 10)", editCount
        movePage = endPause ("Cancel", "Continue", 2, 1)
        if movePage = 2
            movePage = 3
            editWav$ = wAV_folder$
            editGrid$ = textGrid_folder$
            editResults$ = save_results_in$
            editOrt = words
            editKan = phonemes
            editSpk = speaker
            editTrn = turns
            editMode = annotation
            editCount = number_of_fields
        endif
    else
        beginPause: "PolyMaus  |  Annotation fields"
            comment: "Name each field. These names appear at the top of the results table."
            comment: "If you are resuming, keep the same names in the same order."
            for j to editCount
                sentence: "Field " + string$(j), editName$[j]
            endfor
        if hint$ <> ""
            comment: hint$
        endif
        movePage = endPause ("Cancel", "Back", "Apply", 3, 1)
        if movePage <> 1
            for j to editCount
                editName$[j] = field_'j'$
            endfor
        endif
    endif
endproc

# Keep the interactive commands separate so batch tests can drive the same state machine.
procedure matchDialog
    selectObject: soundId, gridId
    View & Edit
    editor: gridId
        Select: max(0, onset[cursor] - 0.1), min(duration, offset[cursor] + 0.1)
        Zoom to selection
        Zoom out
        beginPause: "PolyMaus  |  " + baseName$ + "  |  " + string$(cursor) + " of " + string$(total)
            if first_file <> last_file
                comment: "File " + string$(iFile) + " / " + string$(last_file) + "    " + fileName$
            endif
            comment: context$[cursor]
            comment: location$[cursor]
            comment: "Click the editor title bar to keep the word selected. Ctrl+N / Ctrl+O zoom."
            if openRows > 0
                if cursor > saved
                    comment: "New match. Open rows (TODO) in this recording: " + string$(openRows) + "."
                elsif isOpen[cursor]
                    comment: "Open row. Replace TODO with a code, or with NA to leave it uncoded. Rows left: " + string$(openRows) + "."
                else
                    comment: "Already saved. Open rows (TODO) in this recording: " + string$(openRows) + "."
                endif
                comment: "Next open or Enter saves this row and jumps to the next open one."
            elsif cursor <= saved
                comment: "Already saved. Next or Pause updates this row."
            else
                comment: "New match. Next saves your entry and moves to the next match."
            endif
            if notice$ <> ""
                comment: notice$
            endif
            if nFields = 0
                comment: "No fields to fill in. Choose Next to confirm this match."
            elsif fields$ = "var, com"
                sentence: "Var (variant code)", draft$[cursor,1]
                sentence: "Com (comment)", draft$[cursor,2]
            else
                for field to nFields
                    sentence: "Value " + string$(field) + " (" + labels$#[field] + ")", draft$[cursor,field]
                endfor
            endif
            comment: "Back keeps your draft. Pause saves this match and ends the session."
            comment: "Stop ends the session and discards all unsaved changes."
        if openRows > 0
            action = endPause ("Stop", "Back", "Pause", "Next", "Next open", 5, 1)
        else
            action = endPause ("Stop", "Back", "Pause", "Next", 4, 1)
        endif
        Close
    endeditor
    if action <> 1
        if fields$ = "var, com"
            draft$[cursor,1] = var$
            draft$[cursor,2] = com$
        else
            for field to nFields
                draft$[cursor,field] = value_'field'$
            endfor
        endif
    endif
endproc

procedure finishDialog
    beginPause: "PolyMaus  |  " + baseName$
        comment: "Matches saved: " + string$(saved) + " of " + string$(total) + ". Back reopens the last match."
        if iFile < last_file
            comment: "Choose Finish file to continue to the next recording, or Stop to exit."
        else
            comment: "This is the last recording. Choose Finish file to end the session."
        endif
    if openRows > 0
        comment: "Open rows (TODO) left: " + string$(openRows) + ". You can also finish and code them later."
        finish = endPause ("Stop", "Back", "Finish file", "Open rows", 4, 1)
    else
        finish = endPause ("Stop", "Back", "Finish file", 3, 1)
    endif
endproc
