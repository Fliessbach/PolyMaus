"""Run with Python 3 and a trusted Praat executable in the PRAAT environment variable."""
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

HERE = Path(__file__).resolve().parent
SCRIPT = HERE.parent / "PolyMaus.praat"
PRAAT = os.environ.get("PRAAT", "praat")
HELP = subprocess.run([PRAAT, "--utf8", "--help"], capture_output=True, timeout=15)
TRUST = ["--FULL-TRUST"] if b"--FULL-TRUST" in HELP.stdout + HELP.stderr else []


def praat(script, *args, error=None):
    cmd = [PRAAT, "--utf8", *TRUST, "--run", str(script), *map(str, args)]
    run = subprocess.run(cmd, encoding="utf-8", capture_output=True, timeout=40)
    if error is not None:
        assert run.returncode and error in run.stderr, run.stdout + run.stderr
    elif run.returncode:
        raise AssertionError(run.stdout + run.stderr)
    return run.stdout


def text(path):
    data = path.read_bytes()
    return data.decode("utf-16" if data.startswith((b"\xfe\xff", b"\xff\xfe")) else "utf-8-sig")


class Workflow(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="PolyMaus test ")
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.out = self.root / "results"
        self.out.mkdir()
        praat(shutil.copy(HERE / "fixture.praat", self.root))
        self.tsv = self.out / "example_d_ctx_anno.tsv"

    def run_script(self, script=SCRIPT, mode="Manual", fields="var, notes", start=0,
                   search="Graphemes", poly=1, before="aeiou", after="haeiou", target="d", accents=1, capitals=1, error=None):
        return praat(script, self.root, self.root, self.out, 1, 2, 3, 4,
                     search, target, before, after, accents, capitals, poly,
                     mode, fields, 1, 0, start, error=error)

    def simulate(self, steps, finish=3, **kwargs):
        # Replace only the UI. Exercise production extraction, editing, validation
        # and disk I/O. Assert the displayed cursor and draft at every step.
        script = SCRIPT.read_text(encoding="utf-8").split("procedure matchDialog\n")[0]
        script = script.replace("stopSession = 0", "stopSession = 0\nstep = 0")
        script += "procedure matchDialog\n    step = step + 1\n"
        for i, (cursor, expected, code, action) in enumerate(steps, 1):
            script += f'''    {"if" if i == 1 else "elsif"} step = {i}
        assert cursor = {cursor}
        assert draft$[cursor,1] = "{expected}"
        draft$[cursor,1] = "{code}"
        draft$[cursor,2] = "nota ñ " + string$(cursor)
        action = {action}
'''
        script += f'''    else
        exitScript: "Unexpected extra step"
    endif
endproc
procedure finishDialog
    finish = {finish}
    if step = {len(steps)}
        finish = 3
    endif
endproc
appendInfoLine: "steps=", step
'''
        driver = self.root / "simulate.praat"
        driver.write_text(script, encoding="utf-8")
        output = self.run_script(driver, **kwargs)
        self.assertIn(f"steps={len(steps)}", output)

    def rows(self):
        self.assertEqual(text(self.tsv), text(self.tsv.with_suffix(".txt")))
        rows = [line.split("\t") for line in text(self.tsv).splitlines()]
        self.assertEqual(rows[0][-2:], ["var", "notes"])
        self.assertTrue(all(len(row) == 40 for row in rows))
        self.assertEqual([row[0] for row in rows[1:]], list(map(str, range(1, len(rows)))))
        return rows[1:]

    def test_edit_resume_and_final_review(self):
        self.simulate([(1,"NA","2",2), (1,"2","2",4), (2,"NA","3",4),
                       (3,"NA","8",2), (2,"3","1",4), (3,"8","8",3)])
        rows = self.rows()
        self.assertEqual([row[-2] for row in rows], ["2","1","8"])
        self.assertEqual([row[17:19] for row in rows[1:]], [["1","1"],["2","3"]])
        self.assertEqual(text(Path(str(self.tsv)+".bak1")).splitlines()[-1].split("\t")[-2], "3")
        self.simulate([(4,"NA","2",4), (4,"2","3",4)], finish=2)
        self.assertEqual([row[-2] for row in self.rows()], ["2","1","8","3"])
        self.simulate([(2,"1","2",3)], start=2)
        self.assertEqual([row[-2] for row in self.rows()], ["2","2","8","3"])
        self.assertEqual(self.rows()[2][-1], "nota ñ 3")
        self.assertIn("Already complete, skipped", self.run_script())
        self.simulate([(4,"3","8",1)], start=4)
        self.assertEqual(self.rows()[-1][-2], "3")
        self.run_script(fields="var, changed", error="Different columns")
        self.run_script(start=5, error="skip unsaved")
        self.assertEqual(len(self.rows()), 4)
        self.tsv.with_suffix(".txt").write_text("different", encoding="utf-8")
        self.run_script(error="contents differ")

    def test_automatic(self):
        self.run_script(mode="Automatic")
        path = self.out / "example_d_ctx_noAnno.tsv"
        rows = [line.split("\t") for line in text(path).splitlines()]
        self.assertEqual(len(rows), 5)
        self.assertTrue(all(len(row) == 38 for row in rows))
        self.assertEqual(rows[2][21], "preceding")
        self.assertEqual(rows[3][21], "no")
        self.assertEqual(rows[2][-1], "H")
        original = path.read_bytes()
        self.run_script(mode="Automatic", error="already exists")
        self.assertEqual(path.read_bytes(), original)
        self.run_script(mode="Automatic", search="Phonemes", poly=0, before="", after="")
        self.assertEqual(text(self.out / "example_d_noAnno.tsv").splitlines()[1].split("\t")[-1], "NA")
        self.run_script(mode="Automatic", target="z")
        self.assertEqual(len(text(self.out / "example_z_ctx_noAnno.tsv").splitlines()), 1)

    def test_context_at_edges(self):
        # Probe both recording edges and both sides of an empty interval.
        grid = self.root/"example.TextGrid"
        data = text(grid).replace("cada","dad").replace("dedo","").replace("nada","dad")
        grid.write_text(data,encoding="utf-8")
        for before,after,suffix,positions in [
                ("a","","_before",["3","3"]), ("","a","_after",["1","1"]),
                ("a","a","_ctx",[]), ("","","",["1","3","1","3"])]:
            with self.subTest(before=before,after=after):
                self.run_script(mode="Automatic",search="Phonemes",before=before,after=after)
                rows = text(self.out/f"example_d{suffix}_noAnno.tsv").splitlines()[1:]
                self.assertEqual([row.split("\t")[18] for row in rows],positions)

    def test_accents(self):
        # quedó has an accented vowel after d. In "está de" the accent precedes it.
        grid = self.root/"example.TextGrid"
        data = text(grid).replace('"cada"','"quedó"').replace('"dedo"','"está"').replace('"nada"','"de"')
        grid.write_text(data, encoding="utf-8")
        def found(suffix="_ctx", **kwargs):
            path = self.out/f"example_d{suffix}_noAnno.tsv"
            for f in (path, path.with_suffix(".txt")):
                f.unlink(missing_ok=True)
            self.run_script(mode="Automatic", **kwargs)
            return [(r[3], r[19], r[20]) for r in
                    (line.split("\t") for line in text(path).splitlines()[1:])]
        # The table keeps the original letters.
        both = [("quedó","e","ó"), ("de","á","e")]
        self.assertEqual(found(), both)
        self.assertEqual(found(accents=0), [])
        self.assertEqual(found(accents=0, before="aeiouá", after="haeiouó"), both)
        self.assertEqual(found(before="áé", after="óé"), both)
        self.assertEqual(found("_before", after=""), [("quedó","e","NA"), ("de","á","NA")])
        self.assertEqual(found("_before", accents=0, after=""), [("quedó","e","NA")])
        # Phoneme labels are never folded, and ñ is a letter of its own.
        self.assertEqual(found(search="Phonemes"), [])
        grid.write_text(data.replace("está","estañ"), encoding="utf-8")
        self.assertEqual(found(before="n", after=""  , suffix="_before"), [])

    def set_codes(self, *codes):
        # Write a complete table as the merge tool does. Return its measurement columns.
        lines = text(self.tsv).splitlines()
        lines = lines[:1] + ["\t".join(line.split("\t")[:38] + [code, "NA"]) for line, code in zip(lines[1:], codes, strict=True)]
        for path in (self.tsv, self.tsv.with_suffix(".txt")):
            path.write_text("\n".join(lines) + "\n", encoding="utf-8")

    def test_next_open(self):
        self.simulate([(i,"NA","1",4) for i in range(1,5)])
        codes = lambda: [row[-2] for row in self.rows()]
        # Start opens the first open row. Next open skips coded rows, Back returns to the row just coded.
        self.set_codes("TODO","2","NA","TODO")
        self.simulate([(1,"TODO","3",5), (4,"TODO","8",2), (1,"3","2",5), (4,"8","9",5)])
        self.assertEqual(codes(), ["2","2","NA","9"])
        self.assertIn("Already complete, skipped", self.run_script())
        # Next still goes to the neighbour. A row left as TODO stays open.
        self.set_codes("1","TODO","2","TODO")
        self.simulate([(2,"TODO","TODO",4), (3,"2","2",5), (4,"TODO","3",5)])
        self.assertEqual(codes(), ["1","TODO","2","3"])
        # A draft that was never saved does not close a row.
        self.simulate([(2,"TODO","8",1)])
        self.assertEqual(codes(), ["1","TODO","2","3"])
        # At the end, Open rows (4) returns to what is left. Back returns to the last row visited.
        self.set_codes("TODO","1","TODO","1")
        self.simulate([(1,"TODO","TODO",5), (3,"TODO","2",5), (1,"TODO","3",5)], finish=4)
        self.assertEqual(codes(), ["3","1","2","1"])
        self.set_codes("1","TODO","1","1")
        self.simulate([(2,"TODO","2",5), (2,"2","3",5)], finish=2)
        self.assertEqual(codes(), ["1","3","1","1"])

    def test_next_open_reaches_unsaved_matches(self):
        # TODO can also be typed as a reminder while a recording is unfinished.
        self.simulate([(1,"NA","TODO",4), (2,"NA","1",3)])
        self.simulate([(1,"TODO","2",5), (3,"NA","1",5), (4,"NA","1",4)])
        self.assertEqual([row[-2] for row in self.rows()], ["2","1","1","1"])

    def test_capitals(self):
        # Three cases: capital target, capital neighbour, and both an accent and a capital.
        grid = self.root/"example.TextGrid"
        base = text(grid)
        def found(words, **kwargs):
            data = base
            for old, new in zip(("cada", "dedo", "nada"), words):
                data = data.replace(f'"{old}"', f'"{new}"')
            grid.write_text(data, encoding="utf-8")
            path = self.out/"example_d_ctx_noAnno.tsv"
            for f in (path, path.with_suffix(".txt")):
                f.unlink(missing_ok=True)
            self.run_script(mode="Automatic", **kwargs)
            return [(r[3], r[17], r[18], r[19], r[20]) for r in
                    (line.split("\t") for line in text(path).splitlines()[1:])]
        words = ("la", "Dedo", "Además")
        # The table keeps the original letters. The capital D counts as the first d in the word.
        self.assertEqual(found(words), [("Dedo","1","1","a","e"), ("Dedo","2","3","e","o"),
                                        ("Además","1","2","A","e")])
        self.assertEqual(found(words, capitals=0), [("Dedo","1","3","e","o")])
        self.assertEqual(found(("de", "Ángel", "no")), [])
        self.assertEqual(found(("la", "Édo", "no")), [("Édo","1","2","É","o")])
        self.assertEqual(found(("la", "Édo", "no"), accents=0), [])
        self.assertEqual(found(("la", "Édo", "no"), accents=0, before="é"), [("Édo","1","2","É","o")])
        self.assertEqual(found(("la", "Édo", "no"), capitals=0), [])
        self.assertEqual(found(("la", "Édo", "no"), capitals=0, before="E"), [("Édo","1","2","É","o")])
        # Phoneme symbols differ by case, so they are always compared exactly.
        self.assertEqual(found(words, search="Phonemes"), found(words, search="Phonemes", capitals=0, accents=0))

    def test_accent_setting_must_match_saved_rows(self):
        grid = self.root/"example.TextGrid"
        grid.write_text(text(grid).replace('"cada"','"quedó"'), encoding="utf-8")
        self.simulate([(1,"NA","3",3)], accents=0)
        before = self.tsv.read_bytes()
        self.run_script(error="Accents and Capitals settings")
        self.assertEqual(self.tsv.read_bytes(), before)

    def test_incompatible_and_partial_files(self):
        self.simulate([(1,"NA","3",3)])
        txt = self.tsv.with_suffix(".txt")
        original = text(self.tsv)
        altered = original.replace("cada", "otra")
        self.assertNotEqual(altered, original)
        for data, reason in [(altered, "Different match"), (original.rstrip(), "Incomplete last line")]:
            for path in [txt, self.tsv]:
                path.write_bytes(data.encode("utf-8"))
            self.run_script(error=reason)
            self.assertEqual(text(self.tsv), data)
        txt.rename(self.out/"backup.txt")
        self.run_script(error="Incomplete output pair")

    def test_multi_file_and_silence(self):
        import wave
        shutil.copy(self.root/"example.TextGrid", self.root/"silence.TextGrid")
        with wave.open(str(self.root/"silence.wav"), "wb") as wav:
            wav.setparams((1, 2, 44100, 0, "NONE", ""))
            wav.writeframes(bytes(44100 * 3 * 2))
        self.run_script(mode="Automatic", poly=0)
        rows = text(self.out/"silence_d_ctx_noAnno.tsv").splitlines()
        self.assertEqual(len(rows), 5)
        self.assertEqual(rows[1].split("\t")[:3], ["1","d","silence"])
        self.assertEqual(rows[1].split("\t")[22:32], ["-1.000"]*5 + ["NA"]*5)

    def test_validation(self):
        self.run_script(fields="var, VAR", error="Duplicate")
        self.run_script(fields="matchIndex", error="reserved")
        self.run_script(fields="a,b,c,d,e,f,g,h,i,j,k", error="10 comma-separated")
        self.run_script(start=3, error="skip unsaved")
        self.assertFalse(self.tsv.exists())


if __name__ == "__main__":
    unittest.main(verbosity=2)
