"""Merge tool. Run with Python 3.10 or newer and Praat in the PRAAT environment variable."""
import contextlib, io, os, sys, tempfile, unittest
from pathlib import Path

import test_workflow as w

sys.path.insert(0, str(w.HERE.parent / "tools"))
import merge_annotations as m


def row(interval, pos, word, begin, var="NA", com="NA", length=0.3):
    return dict(interval_wordphon=str(interval), positioninword=str(pos), word_label=word, labeltosearch=word,
                begin_wordphon=str(begin), end_wordphon=str(round(begin + length, 3)),
                duration_wordphon=str(length * 1000), var=var, com=com)


class Merge(unittest.TestCase):
    old = [row(1, 3, "cada", 0.5, "2", "clear"), row(3, 3, "dedo", 1.5, "", ""), row(3, 1, "dedo", 1.5, "3+")]
    new = [row(1, 3, "cada", 0.5), row(2, 4, "quedó", 1.0), row(3, 1, "dedo", 1.5), row(3, 3, "dedo", 1.5)]
    expected = [["2", "clear"], ["TODO", "NA"], ["3+", "NA"], ["NA", "NA"]]

    def merge(self, old=None, new=None):
        return m.merge(old or self.old, new or self.new, ["var", "com"])

    def test_new_row_in_the_middle(self):
        # A token that was skipped on purpose stays NA. Only new tokens become TODO.
        self.assertEqual(self.merge(), (self.expected, [], []))

    def test_times_multiplied_by_1000(self):
        times = ("begin_wordphon", "end_wordphon", "duration_wordphon")
        old = [dict(r, **{t: str(float(r[t]) * 1000) for t in times}) for r in self.old]
        self.assertEqual(self.merge(old), (self.expected, [], []))

    def test_corrected_grid(self):
        # An inserted interval shifts all later numbers, a corrected boundary shifts one word.
        new = [dict(r, interval_wordphon=str(int(r["interval_wordphon"]) + 1)) for r in self.new]
        new[0] = row(2, 3, "cada", 0.55, length=0.25)
        values, moved, lost = self.merge(new=new)
        self.assertEqual((values, lost), (self.expected, []))
        self.assertEqual(len(moved), 3)

    def test_other_token(self):
        for change in (dict(labeltosearch="otro"), dict(positioninword="1"), dict(begin_wordphon="9.9", end_wordphon="10.2"),
                       dict(begin_wordphon="0.7", end_wordphon="1.0")):
            old = [dict(self.old[0], **change), *self.old[1:]]
            values, moved, lost = self.merge(old)
            self.assertEqual((values[0], moved, lost), (["TODO", "NA"], [], [old[0]]))

    def test_repeated_word(self):
        # The same word said three times in a row must not swap annotations.
        old = [row(i, 1, "de", i * 0.1, str(i), length=0.1) for i in (1, 2, 3)]
        new = [row(i + 5, 1, "de", i * 0.1 + 0.02, length=0.1) for i in (1, 2, 3)]
        self.assertEqual(self.merge(old, new)[0], [["1", "NA"], ["2", "NA"], ["3", "NA"]])

    def test_duplicate_token(self):
        with self.assertRaisesRegex(ValueError, "twice"):
            self.merge(self.old + self.old[:1])


class WithPraat(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="PolyMaus merge ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.input, self.old, self.out, first = (self.root / n for n in ("Interview", "old", "out", "first"))
        self.input.mkdir(), self.old.mkdir(), first.mkdir()
        self.fixture = (w.HERE / "fixture.praat").read_text(encoding="utf-8")
        for a, b in (('"dedo"', '"quedó"'), ('"nada"', '"Dedo"')):
            self.assertIn(a, self.fixture)
            self.fixture = self.fixture.replace(a, b)
        self.make(self.fixture)
        self.search = [1, 2, 3, 4, "Graphemes", "d", "aeiou", "haeiou"]
        # The old table comes from a narrower search: no accents, no capitals.
        w.praat(w.SCRIPT, self.input, self.input, first, *self.search, 0, 0, 1, "Automatic", "", 1, 1, 0)
        self.head, self.rows = m.read_table(first / "example_d_ctx_noAnno.tsv")
        self.assertEqual([r["word_label"] for r in self.rows], ["cada", "Dedo"])

    def make(self, script):
        for f in self.input.iterdir():
            f.unlink()
        (self.input / "fixture.praat").write_text(script, encoding="utf-8")
        w.praat(self.input / "fixture.praat")

    def save_old(self, fields=("var", "Com"), values=(("2", 'dijo "eh"'), ("8", "NA")), name="example_d_ctx_anno.tsv",
                 delimiter="\t", encoding="utf-8"):
        lines = [[*self.head, *fields]] + [[*(r[h.lower()] for h in self.head), *v] for r, v in zip(self.rows, values)]
        path = self.old / name
        path.write_text("\n".join(map(delimiter.join, lines)) + "\n", encoding=encoding)
        return path

    def run_tool(self, *more, status=0):
        shown = io.StringIO()
        with contextlib.redirect_stdout(shown):
            code = m.main(["--input", str(self.input), "--old", str(self.old), "--out", str(self.out),
                           "--praat", w.PRAAT, "--tiers", "1", "2", "3", "4", *more])
        self.assertEqual(code, status, shown.getvalue())
        self.assertFalse([f for f in self.input.iterdir() if f.is_dir()], "temporary folder left behind")
        return shown.getvalue()

    def result(self, name="example_d_ctx_anno"):
        tsv, txt = (self.out / "Ergebnisse" / (name + end) for end in (".tsv", ".txt"))
        self.assertEqual(tsv.read_bytes(), txt.read_bytes())
        return tsv, *m.read_table(tsv)

    def test_wider_search_and_resume(self):
        for r in self.rows:
            for c in ("begin_wordphon", "end_wordphon", "duration_wordphon"):
                r[c] = str(round(float(r[c]) * 1000))
        source = self.save_old(name="example_d_ctx_anno.csv", delimiter=";", encoding="utf-16")
        before = source.read_bytes()
        self.run_tool("--fields", "var, com")
        tsv, header, rows = self.result()
        self.assertEqual(header[-2:], ["var", "com"])
        self.assertEqual([(r["word_label"], r["positioninword"], r["var"], r["com"]) for r in rows],
                         [("cada", "3", "2", 'dijo "eh"'), ("quedó", "4", "TODO", "NA"),
                          ("Dedo", "1", "TODO", "NA"), ("Dedo", "3", "8", "NA")])
        self.assertLess(float(rows[0]["duration_wordphon"]), 10000)
        # PolyMaus accepts the merged pair and stops at the first open row.
        script = w.SCRIPT.read_text(encoding="utf-8").split("procedure matchDialog\n")[0]
        driver = self.root / "driver.praat"
        driver.write_text(script + 'procedure matchDialog\n    exitScript: "opened match ", cursor\nendproc\n'
                          'procedure finishDialog\nendproc\n', encoding="utf-8")
        w.praat(driver, self.input, self.out, self.out / "Ergebnisse", *self.search, 1, 1, 1, "Manual", "var, com",
                1, 1, 0, error="opened match 2")
        # A second run keeps the result. The old table is untouched.
        tsv.write_text("annotated later", encoding="utf-8")
        self.assertIn("result exists", self.run_tool())
        self.assertEqual(tsv.read_text(encoding="utf-8"), "annotated later")
        self.assertEqual(source.read_bytes(), before)

    def test_corrected_grid_and_unfinished_table(self):
        # Words now start at 0.1, 1.1 and 2 s, so every interval number shifts. One row was still open.
        self.save_old(("var", "Com"), (("2", "ok"), ("TODO", "ask")))
        grid = self.fixture.replace("Insert boundary: tier, 1\n", "Insert boundary: tier, 0.1\n    Insert boundary: tier, 1.1\n")
        for i in (3, 2, 1):
            grid = grid.replace(f"Set interval text: tier, {i},", f"Set interval text: tier, {i + 1},")
        self.make(grid)
        self.run_tool()
        _, header, rows = self.result()
        self.assertEqual(header[-2:], ["var", "Com"])
        self.assertEqual([(r["word_label"], r["interval_wordphon"], r["var"], r["com"]) for r in rows],
                         [("cada", "2", "2", "ok"), ("quedó", "3", "TODO", "NA"),
                          ("Dedo", "4", "TODO", "NA"), ("Dedo", "4", "TODO", "ask")])
        moved = (self.out / "moved_rows.tsv").read_text(encoding="utf-8-sig").splitlines()
        self.assertEqual(len(moved), 3)
        self.assertEqual(len((self.out / "open_rows.tsv").read_text(encoding="utf-8-sig").splitlines()), 4)

    def test_other_search_and_fields(self):
        # One field with another name, no right context, no Polytonia, exact letters.
        (self.input / "example_polytonia.TextGrid").unlink()
        self.save_old(("quality",), (("good",), ("bad",)), "example_d_before_anno.tsv")
        self.run_tool("--after", "", "--no-polytonia", "--no-accents", "--no-capitals")
        _, header, rows = self.result("example_d_before_anno")
        self.assertEqual(header[-1], "quality")
        self.assertEqual([(r["word_label"], r["quality"]) for r in rows],
                         [("cada", "good"), ("quedó", "TODO"), ("Dedo", "bad")])
        self.assertFalse((self.out / "example_polytonia.TextGrid").exists())

    def test_nothing_is_dropped_silently(self):
        self.save_old(("var", "com", "check"), (("2", "a", "x"), ("8", "b", "y")))
        self.assertIn("var, com, check", self.run_tool("--fields", "var, com", status=1))
        self.assertFalse(self.out.exists())
        self.rows[0]["labeltosearch"] = "otro"
        self.save_old()
        self.assertIn("1 old rows without a place", self.run_tool(status=1))
        self.assertIn("dijo", (self.out / "old_rows_without_place.tsv").read_text(encoding="utf-8-sig"))

    def test_relative_folders(self):
        # Praat reads relative paths from the folder of the script, so the tool must not pass them on.
        self.save_old()
        here = os.getcwd()
        self.addCleanup(os.chdir, here)
        os.chdir(self.root)
        self.run_tool("--input", "Interview", "--old", "old", "--out", "out")
        self.assertEqual(len(self.result()[2]), 4)

    def test_folders(self):
        with self.assertRaisesRegex(SystemExit, "not one of the input"):
            m.main(["--input", str(self.input), "--old", str(self.old), "--out", str(self.old), "--praat", w.PRAAT])
        self.assertIn("no old table", self.run_tool())


if __name__ == "__main__":
    unittest.main()
