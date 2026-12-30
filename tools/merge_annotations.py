"""Carry existing PolyMaus annotations over into a fresh extraction.

PolyMaus resumes a table only if its rows equal the current matches. After a change to the
search settings, the grids or the Praat version, use this tool. For every WAV in the input
folder it extracts all matches again, copies the old annotations to the same tokens and marks
new tokens TODO. Input folders are only read, and existing results are never overwritten.
Needs Python 3.10 or newer. See "Extend existing tables" in README.md.
"""
import argparse, collections, csv, io, os, shutil, statistics, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OPEN = "TODO"
NEEDED = ["fileName", "word_label", "begin_wordphon", "end_wordphon", "duration_wordphon",
          "interval_wordphon", "speakerOfWord", "labelToSearch", "positionInWord"]


def decode(raw):
    return raw.decode("utf-16" if raw[:2] in (b"\xff\xfe", b"\xfe\xff") else "utf-8-sig")


def read_table(path):
    """Return the header and the rows as dictionaries. Column names are compared in lower case."""
    text = decode(path.read_bytes())
    first = text.split("\n", 1)[0]
    reader = csv.reader(io.StringIO(text), delimiter=max("\t;", key=first.count), quoting=csv.QUOTE_NONE)
    header = [h.strip() for h in next(reader, [])]
    names = [h.lower() for h in header]
    missing = [n for n in NEEDED if n.lower() not in names]
    if missing:
        raise ValueError(f"{path.name} has no column {', '.join(missing)}")
    if len(set(names)) != len(names):
        raise ValueError(f"{path.name} has two columns with the same name")
    rows = []
    for n, row in enumerate(reader, 2):
        if row and len(row) != len(header):
            raise ValueError(f"{path.name}, line {n}: {len(row)} columns, expected {len(header)}")
        if row:
            rows.append(dict(zip(names, map(str.strip, row))))
    return header, rows


def merge(old, new, fields):
    """Return the annotation of each new row, the (old, new) pairs that moved, and old rows without a place.

    A token is the same if the searched label and the position in it are the same and the two
    words share more than half of the longer one. Words in a tier do not overlap, so at most
    one old word can qualify. Interval numbers are not used, they shift when a grid is corrected.
    """
    # Some spreadsheets drop the decimal point, which multiplies all times by 1000.
    scale = 1000 if old and statistics.median(float(r["duration_wordphon"]) for r in old) > 10000 else 1

    def token(row, scale=1):
        return ((row["labeltosearch"], row["positioninword"]),
                float(row["begin_wordphon"]) / scale, float(row["end_wordphon"]) / scale)

    waiting = collections.defaultdict(list)
    for row in old:
        name, begin, end = token(row, scale)
        if any(begin == b and end == e for b, e, _ in waiting[name]):
            raise ValueError("the old table lists the same token twice")
        waiting[name].append((begin, end, row))
    values, moved, placed = [], [], set()
    for row in new:
        name, begin, end = token(row)
        same = [(b, r) for b, e, r in waiting[name]
                if id(r) not in placed and min(end, e) - max(begin, b) > max(end - begin, e - b) / 2]
        if len(same) > 1:
            raise ValueError(f"several old rows fit the word {row['word_label']} at {begin} s")
        if same:
            before, match = same[0]
            placed.add(id(match))
            values.append([match[f.lower()] or "NA" for f in fields])
            if match["interval_wordphon"] != row["interval_wordphon"] or abs(before - begin) >= 0.01:
                moved.append((match, row))
        else:
            values.append([OPEN] + ["NA"] * (len(fields) - 1))
    return values, moved, [r for r in old if id(r) not in placed]


def run_praat(praat, script, args=()):
    # Praat 7 writes files from a script only with this option. Older versions do not know it.
    info = subprocess.run([praat, "--utf8", "--help"], capture_output=True)
    trust = ["--FULL-TRUST"] if b"--FULL-TRUST" in info.stdout + info.stderr else []
    done = subprocess.run([praat, "--utf8", *trust, "--run", str(script), *map(str, args)],
                          capture_output=True, encoding="utf-8", errors="replace")
    if done.returncode:
        raise RuntimeError("Praat: " + (done.stderr or done.stdout).strip())
    return done.stdout


def praat_version(praat):
    with tempfile.TemporaryDirectory() as tmp:
        script = Path(tmp) / "version.praat"
        script.write_text("writeInfoLine: praatVersion$\n", encoding="utf-8")
        return run_praat(praat, script).strip()


def first_file(choices, what):
    for path in choices:
        if path.is_file():
            return path
    raise FileNotFoundError(what + " not found")


def extract(stem, wav, args, work):
    """Run PolyMaus in Automatic mode on a copy. Return the folder with the grids and the table."""
    data, out = work / "data", work / "out"
    data.mkdir(), out.mkdir()
    try:
        os.link(wav, data / f"{stem}.wav")
    except OSError:
        shutil.copy2(wav, data / f"{stem}.wav")
    folders = [wav.parent, *args.grids]
    grids = {".TextGrid": [f / (stem + end) for f in folders for end in (".TextGrid", "_merged.TextGrid")]}
    if args.polytonia:
        grids["_polytonia.TextGrid"] = [f / f"{stem}_polytonia.TextGrid" for f in folders]
    for end, choices in grids.items():
        shutil.copy2(first_file(choices, stem + end), data / (stem + end))
    run_praat(args.praat, args.polymaus, [
        data, data, out, *args.tiers, args.search, args.target, args.before, args.after, int(args.accents),
        int(args.capitals), int(args.polytonia), "Automatic", "", 1, 1, 0])
    return [data / (stem + end) for end in grids], first_file(out.glob("*_noAnno.tsv"), "extracted table")


def process(stem, wav, args, version, work):
    side = {(1, 1): "_ctx", (1, 0): "_before", (0, 1): "_after", (0, 0): ""}[bool(args.before), bool(args.after)]
    name = f"{stem}_{args.target}{side}_anno"
    tables = [t for t in (args.old / (name + end) for end in (".tsv", ".csv")) if t.is_file()]
    results = args.out / "Ergebnisse"
    targets = [results / (name + end) for end in (".tsv", ".txt")]
    if not tables:
        return dict(recording=stem, status=f"SKIPPED: no old table {name}, annotate it normally")
    if len(tables) > 1:
        return dict(recording=stem, status="STOPPED: both a TSV and a CSV in the old folder")
    if any(t.exists() for t in targets):
        return dict(recording=stem, status="SKIPPED: result exists and is kept")
    head, old = read_table(tables[0])
    grids, fresh = extract(stem, wav, args, work)
    header, new = read_table(fresh)

    measured = {h.lower() for h in header}
    extra = [h for h in head if h.lower() not in measured]
    fields = args.fields or extra
    if {f.lower() for f in fields} != {h.lower() for h in extra} or not fields:
        raise ValueError(f"the old table has the annotation columns {', '.join(extra) or '(none)'}, "
                         f"expected {', '.join(fields) or 'at least one'}")
    values, moved, lost = merge(old, new, fields)
    lines = decode(fresh.read_bytes()).splitlines()
    text = "\n".join("\t".join([line, *more]) for line, more in zip(lines, [fields, *values], strict=True)) + "\n"

    # Check the finished text before anything is saved. No annotation may be lost or changed on the way.
    trial = work / "check.tsv"
    trial.write_text(text, encoding="utf-8", newline="")
    _, check = read_table(trial)
    get = lambda r: tuple(r[f.lower()] or "NA" for f in fields)
    fresh_rows = len(new) - (len(old) - len(lost))
    blank = (OPEN,) + ("NA",) * (len(fields) - 1)
    if collections.Counter(map(get, check)) + collections.Counter(map(get, lost)) != \
            collections.Counter(map(get, old)) + collections.Counter({blank: fresh_rows}):
        raise RuntimeError("the annotations do not add up, nothing was saved")
    results.mkdir(parents=True, exist_ok=True)
    for grid in grids:
        shutil.copy2(grid, args.out / grid.name)
    for target in targets:
        with target.open("x", encoding="utf-8", newline="") as f:
            f.write(text)

    code = fields[0].lower()
    spoken = collections.Counter(r["speakerofword"] for r in old)
    coded = collections.Counter(r["speakerofword"] for r in old if r[code] not in ("", "NA", OPEN))
    todo = [dict(recording=stem, match=r["matchindex"], previous=r["previouswordortho"], word=r["word_label"],
                 following=r["subsequentwordortho"], position=r["positioninword"], time_s=r["begin_wordphon"],
                 speaker=r["speakerofword"],
                 speaker_coded_before=f"{coded[r['speakerofword']]} of {spoken[r['speakerofword']]}")
            for r in check if OPEN in get(r)]
    was = lambda r: dict(recording=stem, old_match=r.get("matchindex", ""), word=r["word_label"],
                         position=r["positioninword"], old_time=r["begin_wordphon"], annotation=" | ".join(get(r)))
    return dict(recording=stem, status="CHECK: old rows without a place" if lost else "OK",
                old_rows=len(old), carried_over=len(old) - len(lost), moved=len(moved), new_rows=fresh_rows,
                open_rows=len(todo), without_place=len(lost), total=len(check), praat=version,
                old_codes=", ".join(f"{k}: {n}" for k, n in sorted(collections.Counter(
                    r[code] or "NA" for r in old).items())),
                _todo=todo, _lost=[was(r) for r in lost],
                _moved=[dict(was(o), match=n["matchindex"], time_s=n["begin_wordphon"]) for o, n in moved])


def write_list(path, rows, columns):
    """Append, so that recordings from several runs end up in one list."""
    if not rows:
        return
    fresh = not path.exists()
    with path.open("a", encoding="utf-8-sig" if fresh else "utf-8", newline="") as f:
        out = csv.DictWriter(f, columns, delimiter="\t", extrasaction="ignore", restval="")
        if fresh:
            out.writeheader()
        out.writerows(rows)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--input", type=Path, required=True, help="folder with the WAV files")
    p.add_argument("--old", type=Path, required=True, help="folder with the annotated tables (TSV or CSV)")
    p.add_argument("--out", type=Path, required=True, help="folder for the results, outside the other folders")
    p.add_argument("--grids", type=Path, nargs="*", default=[], help="more folders with TextGrids, searched after --input")
    p.add_argument("--fields", help='annotation columns, e.g. "var, com". Default: as in each old table')
    p.add_argument("--praat", default=os.environ.get("PRAAT"),
                   help="Praat program, the same version the annotator uses. Default: PRAAT environment variable")
    p.add_argument("--polymaus", type=Path, default=ROOT / "PolyMaus.praat")
    s = p.add_argument_group("search settings", "Use the same settings when you continue in PolyMaus.")
    s.add_argument("--search", choices=["Graphemes", "Phonemes"], default="Graphemes")
    s.add_argument("--target", default="d")
    s.add_argument("--before", default="aeiou", help='"" for no restriction')
    s.add_argument("--after", default="haeiou", help='"" for no restriction')
    s.add_argument("--tiers", type=int, nargs=4, default=[1, 2, 13, 15], metavar=("ORT", "KAN", "SPEAKER", "CHUNK"))
    for name in ("accents", "capitals", "polytonia"):
        s.add_argument("--" + name, action=argparse.BooleanOptionalAction, default=True)
    args = p.parse_args(argv)
    # Praat reads relative paths from the folder of the script, so pass on full paths only.
    args.input, args.old, args.out, args.polymaus = (f.resolve() for f in (args.input, args.old, args.out, args.polymaus))
    args.grids = [f.resolve() for f in args.grids]
    if args.fields is not None:
        args.fields = [f.strip() for f in args.fields.split(",") if f.strip()]
    if not args.praat or not Path(args.praat).is_file():
        sys.exit("Praat not found. Give its path with --praat or in the PRAAT environment variable.")
    for folder in (args.input, args.old, *args.grids):
        if not folder.is_dir():
            sys.exit(f"Folder not found: {folder}")
        if folder in (args.out, args.out / "Ergebnisse"):
            sys.exit("Choose an output folder that is not one of the input folders.")
    wavs = sorted(f for f in args.input.iterdir() if f.suffix.lower() == ".wav")
    if not wavs:
        sys.exit(f"No WAV files yet. Put them into\n  {args.input}\nand start again.")
    version = praat_version(args.praat)
    print(f"Praat {version}. {len(wavs)} recording(s). This can take a few minutes.\n", flush=True)

    def one(wav):
        try:
            with tempfile.TemporaryDirectory(dir=args.input) as tmp:
                return process(wav.stem, wav, args, version, Path(tmp))
        except Exception as error:
            return dict(recording=wav.stem, status=f"STOPPED: {error}")

    report = []
    with ThreadPoolExecutor(3) as pool:
        for r in pool.map(one, wavs):
            report.append(r)
            numbers = "" if "total" not in r else (
                f"  {r['carried_over']} rows carried over ({r['moved']} moved), {r['new_rows']} new rows, "
                f"{r['without_place']} old rows without a place")
            print(f"{r['recording']}: {r['status']}{numbers}", flush=True)
    done = [r for r in report if "total" in r]
    if done:
        old = ["recording", "old_match", "word", "position", "old_time", "annotation"]
        write_list(args.out / "merge_report.tsv", done, ["recording", "status", "old_rows", "carried_over", "moved",
                   "new_rows", "open_rows", "without_place", "total", "old_codes", "praat"])
        write_list(args.out / "open_rows.tsv", [t for r in done for t in r["_todo"]],
                   ["recording", "match", "previous", "word", "following", "position", "time_s", "speaker",
                    "speaker_coded_before"])
        write_list(args.out / "moved_rows.tsv", [t for r in done for t in r["_moved"]], [*old, "match", "time_s"])
        write_list(args.out / "old_rows_without_place.tsv", [t for r in done for t in r["_lost"]], old)
        print(f"\nResults are in\n  {args.out}")
    return 1 if any(not r["status"].startswith(("OK", "SKIPPED")) for r in report) else 0


if __name__ == "__main__":
    sys.exit(main())
