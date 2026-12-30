"""Exercise multi-file operation on the extracted RC and on the generic script."""
from pathlib import Path
import re
import shutil
import sys
import tempfile
import unittest
from zipfile import ZipFile

from test_workflow import HERE, SCRIPT, praat, text

sys.path.insert(0, str(HERE.parent))
from tools.package_rc import NAME, build


class MultipleRecordings(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="PolyMaus Prüfung ")
        self.addCleanup(tmp.cleanup)
        base = Path(tmp.name)
        pack = base/"test.zip"
        build(pack)
        with ZipFile(pack) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(set(z.namelist()), {f"{NAME}/{f}" for f in (
                "Interview/", "LICENSE.txt", "README_DE.txt", "README_EN.txt",
                "INSTRUCTIONS.odt", "PolyMaus.praat")})
            self.assertEqual(z.read(f"{NAME}/INSTRUCTIONS.odt"),
                             (HERE.parent / "docs" / "INSTRUCTIONS.odt").read_bytes())
            z.extractall(base)
        self.root = base/NAME
        self.rc = self.root/"PolyMaus.praat"
        self.folder = self.root/"Interview"
        self.out = self.folder/"Ergebnisse"
        self.names = ["alpha", "beta", "gamma"]
        # Keep matching interval boundaries but use the full project tier layout.
        code = (HERE/"fixture.praat").read_text(encoding="utf-8-sig")
        code = code.replace("SPK-MAU TRN", "t3 t4 t5 t6 t7 t8 t9 t10 t11 t12 SPD MAS TRN")
        code = code.replace("text: 3,", "text: 13,").replace("text: 4,", "text: 15,")
        fixture = base/"fixture.praat"
        fixture.write_text(code, encoding="utf-8")
        praat(fixture)
        for name in reversed(self.names):
            for suffix in [".wav", ".TextGrid", "_polytonia.TextGrid"]:
                shutil.copyfile(base/("example"+suffix), self.folder/(name+suffix))

    def run_batch(self, first=1, last=0, start=0, events=None, generic=False, error=None,
                  pages=None, cancel=False, search_edit="", labels=()):
        script = SCRIPT if generic else self.rc
        code = script.read_text(encoding="utf-8-sig")
        # Substitute user responses only. Run the actual range, review and setup logic.
        if not generic:
            menu = f'''if warning$ <> ""
        exitScript: warning$
    endif
    {search_edit}
    fromFile = {first}
    toFile = {last or "nFiles"}
    choiceAction = {1 if cancel else 3 if start else '3 + (mode = 1)'}'''
            if pages:
                code = code.replace("@chooseRecordings", "visit = 0\n    @chooseRecordings", 1)
                menu += f'''
    if visit = 0
        choiceAction = 2
    else
        assert visit = {len(pages)}
    endif'''
                steps = "visit = visit + 1\n    movePage = 3\n"
                for i,(page,answer) in enumerate(pages,1):
                    steps += f'    {"if" if i == 1 else "elsif"} visit = {i}\n'
                    steps += f"        assert page = {page}\n        {answer}\n"
                steps += '    else\n        exitScript: "Unexpected page"\n    endif'
                code = self.substitute(code, "settingsPage", steps)
            code = self.substitute(code, "fileMenu", menu)
            marks = "\n    ".join(f'assert (index(matchLabel$[{i}], "TODO") > 0) = {int(x)}' for i, x in enumerate(labels, 1))
            code = self.substitute(code, "matchMenu", f'''assert saved >= {start}
    {marks}
    assert index(matchLabel$[1], "[ cada ]") > 0
    assert index(matchLabel$[1], "Pos. 3") > 0
    reviewAction = 2
    chosenMatch = {start}''')
        if events is not None:
            code = code.split("procedure matchDialog\n")[0]
            code = code.replace("stopSession = 0", "stopSession = 0\nstep = 0")
            code += "procedure matchDialog\n    step = step + 1\n"
            for i,(name,index,old,new,action) in enumerate(events,1):
                code += f'''    {"if" if i==1 else "elsif"} step = {i}
        assert baseName$ = "{name}"
        assert cursor = {index}
        assert draft$[cursor,1] = "{old}"
        draft$[cursor,1] = "{new}"
        draft$[cursor,2] = baseName$
        action = {action}
'''
            code += '''    else
        exitScript: "Unexpected match"
    endif
endproc
procedure finishDialog
    finish = 3
endproc
appendInfoLine: "visited=",step
'''
        if not generic or events is not None:
            script = self.root/"actions.praat"
            script.write_text(code, encoding="utf-8")
        settings = []
        if generic:
            self.out.mkdir(exist_ok=True)
            settings = [self.folder,self.folder,self.out,1,2,13,15,"Graphemes",
                        "d","aeiou","haeiou",1,1,1,"Manual","var, com",first,last,start]
        output = praat(script,*settings,error=error)
        if events is not None:
            self.assertIn(f"visited={len(events)}",output)
        return output

    def substitute(self, code, name, body):
        edited, n = re.subn(rf"(?ms)^procedure {name}\n.*?^endproc$",
                            lambda _: f"procedure {name}\n    {body}\nendproc", code)
        self.assertEqual(n, 1)
        return edited

    def path(self,name):
        return self.out/(name+"_d_ctx_anno.tsv")

    def codes(self,name):
        p = self.path(name)
        self.assertEqual(text(p),text(p.with_suffix(".txt")))
        rows = [s.split("\t") for s in text(p).splitlines()]
        self.assertEqual(rows[0][-2:],["var","com"])
        for i,row in enumerate(rows[1:],1):
            self.assertEqual((len(row),row[0],row[2],row[-1]),(40,str(i),name,name))
        return [r[-2] for r in rows[1:]]

    def test_open_rows_across_recordings(self):
        for name in self.names[:2]:
            self.run_batch(1 + self.names.index(name), 1 + self.names.index(name),
                           events=[(name,i,"NA","1",4) for i in range(1,5)])
        # Mark rows as the merge tool does: alpha 2 and 4, beta 3.
        for name, rows in (("alpha",(2,4)), ("beta",(3,))):
            for path in self.out.glob(f"{name}_d_ctx_anno.t[sx][vt]"):
                lines = [line.split("\t") for line in text(path).splitlines()]
                for row in rows:
                    lines[row][-2] = "TODO"
                path.write_text("\n".join(map("\t".join, lines)) + "\n", encoding="utf-8")
        self.run_batch(1, start=2, events=[("alpha",2,"TODO","TODO",1)], labels=(0,1,0,1))
        self.run_batch(1, 2, events=[("alpha",2,"TODO","2",5), ("alpha",4,"TODO","3",5), ("beta",3,"TODO","8",5)])
        self.assertIn("Completed recordings skipped: 2", self.run_batch(1, 2))

    def test_inventory_and_selection(self):
        (self.folder/"gamma_polytonia.TextGrid").unlink()
        self.run_batch(cancel=True)
        self.run_batch(error="gamma_polytonia.TextGrid")
        self.run_batch(3,2,error="Last must follow")
        self.run_batch(1,1,1,error="No saved matches")
        self.assertFalse(self.out.exists())
        listing = self.run_batch(first=0,generic=True)
        self.assertIn("1\talpha.wav",listing)
        self.assertIn("3\tgamma.wav",listing)
        self.assertIn("Missing: gamma_polytonia.TextGrid",listing)
        self.run_batch(3,2,generic=True,error="range")
        self.run_batch(1,4,generic=True,error="range")
        self.run_batch(1,2,1,generic=True,error="select one file")
        self.assertFalse(list(self.out.glob("*.tsv")))
        self.run_batch(2,2,events=[("beta",1,"NA","3",3)])
        self.assertEqual(self.codes("beta"),["3"])
        self.assertFalse(self.path("alpha").exists())

    def test_search_fields(self):
        self.run_batch(search_edit='target$ = "dd"',error='one character')
        self.run_batch(search_edit='before$ = "a e"',error='without spaces')
        self.assertFalse(self.out.exists())
        self.run_batch(1,1,search_edit='before$ = "e"\n    after$ = "o"',
                       events=[("alpha",1,"NA","2",4)])
        rows = text(self.path("alpha")).splitlines()
        self.assertEqual(len(rows),2)
        self.assertEqual(rows[1].split("\t")[17:21],["2","3","e","o"])
        self.assertNotIn("Korrigieren",self.rc.read_text(encoding="utf-8"))
        self.assertNotIn('optionMenu: "Context"',self.rc.read_text(encoding="utf-8"))
        self.assertIn('An empty field means no restriction on that side',self.rc.read_text(encoding="utf-8"))
        self.assertEqual(self.rc.read_text(encoding="utf-8").split("# Shared workflow.")[1],
                         SCRIPT.read_text(encoding="utf-8").split("# Shared workflow.")[1])

    def test_independent_contexts(self):
        # "cada dedo nada" has four d's. The first d in dedo follows the a in cada.
        cases = [
            ("a","eo","_ctx",[("dedo","1")]),
            ("a","","_before",[("cada","3"),("dedo","1"),("nada","3")]),
            ("","eo","_after",[("dedo","1"),("dedo","3")]),
            ("","","",[("cada","3"),("dedo","1"),("dedo","3"),("nada","3")]),
        ]
        for before,after,suffix,expected in cases:
            with self.subTest(before=before,after=after):
                settings = f'before$ = "{before}"\n    after$ = "{after}"'
                self.run_batch(1,1,search_edit=settings,
                               events=[("alpha",i,"NA","2",4) for i in range(1,len(expected)+1)])
                path = self.out/f"alpha_d{suffix}_anno.tsv"
                self.assertEqual(text(path),text(path.with_suffix(".txt")))
                rows = [r.split("\t") for r in text(path).splitlines()[1:]]
                self.assertEqual([(r[3],r[18]) for r in rows],expected)
                for row in rows:
                    self.assertEqual(row[19]=="NA",not before)
                    self.assertEqual(row[20]=="NA",not after)
                    crossed = before and row[3]=="dedo" and row[18]=="1"
                    self.assertEqual(row[21],"preceding" if crossed else "no")
                self.assertIn("skipped: alpha.wav",self.run_batch(1,1,search_edit=settings))

    def test_folder_options(self):
        extra = self.root/"additional"
        extra.mkdir()
        for path in self.folder.glob("gamma*"):
            shutil.copyfile(path,extra/path.name)
        self.run_batch(pages=[
            (1,'editWav$ = "does-not-exist"'),
            (1,'assert hint$ <> ""\n        editWav$ = "additional"\n        editGrid$ = "additional"\n        editResults$ = "additional"\n        editMode = 2')])
        self.assertTrue((extra/"gamma_d_ctx_noAnno.tsv").is_file())
        self.assertFalse(self.out.exists())
        self.assertFalse((extra/"alpha_d_ctx_noAnno.tsv").exists())

    def test_guided_settings(self):
        # Automatic export bypasses the names dialog even if a field count is present.
        self.run_batch(2,2,pages=[(1,"editMode = 2")],
                       search_edit='before$ = ""\n    after$ = ""\n    polytoniaBool = 0')
        rows = text(self.out/"beta_d_noAnno.tsv").splitlines()
        self.assertEqual(len(rows[0].split("\t")),38)
        self.assertEqual(rows[1].split("\t")[-1],"NA")
        self.run_batch(2,2,pages=[(1,"editOrt = 37"), (2,"movePage = 1")],
                       events=[("beta",1,"NA","3",3)])
        self.run_batch(2,2,pages=[
            (1,"editCount = 11"), (1,'assert hint$ <> ""\n        editCount = 2'),
            (2,'editName$[2] = "VAR"'), (2,'assert hint$ <> ""\n        movePage = 2'),
            (1,"assert editCount = 2"), (2,'assert editName$[2] = "VAR"\n        editName$[2] = "com"')],
            events=[("beta",2,"NA","1",3)])
        self.assertEqual(self.codes("beta"),["3","1"])

    def test_resume_skip_back_and_review(self):
        self.run_batch(2,2,events=[("beta",1,"NA","1",3)])
        self.run_batch(3,3,events=[("gamma",1,"NA","3",4),("gamma",2,"NA","8",3)])
        # Different resume points, plus a Back at match 1 of the following file.
        self.run_batch(2,3,events=[
            ("beta",2,"NA","2",4),("beta",3,"NA","3",4),("beta",4,"NA","8",4),
            ("gamma",3,"NA","2",2),("gamma",2,"8","8",2),("gamma",1,"3","3",2),
            ("gamma",1,"3","3",4),("gamma",2,"8","1",4),("gamma",3,"2","2",3)])
        self.assertEqual(self.codes("beta"),["1","2","3","8"])
        self.assertEqual(self.codes("gamma"),["3","1","2"])
        self.assertFalse(self.path("alpha").exists())
        before = self.path("beta").stat().st_mtime_ns
        result = self.run_batch(events=[("alpha",i,"NA","1",4) for i in range(1,5)] +
                                [("gamma",4,"NA","8",4)])
        self.assertIn("skipped: beta.wav",result)
        self.assertEqual(self.path("beta").stat().st_mtime_ns,before)
        self.assertEqual(self.codes("gamma"),["3","1","2","8"])
        self.assertIn("skipped: 3",self.run_batch())
        self.run_batch(2,3,3,events=[("beta",3,"3","1",3)])
        self.assertEqual(self.codes("beta"),["1","2","1","8"])
        self.assertTrue(Path(str(self.path("beta"))+".bak1").exists())
        self.assertEqual(self.codes("alpha"),["1"]*4)
        self.assertEqual(self.codes("gamma"),["3","1","2","8"])
        # A complete-looking but incompatible pair must never pass the skip check.
        path = self.path("beta")
        changed = text(path).replace("cada","otra")
        for f in (path,path.with_suffix(".txt")):
            f.write_bytes(changed.encode())
        self.run_batch(2,2,error="Different match at row")

    def test_cross_build_resume_and_stop(self):
        self.run_batch(events=[("alpha",1,"NA","1",3)],generic=True)
        self.assertFalse(self.path("beta").exists())
        self.run_batch(events=[("alpha",2,"NA","8",1)])
        self.assertEqual(self.codes("alpha"),["1"])
        self.run_batch(1,1,events=[("alpha",i,"NA","2",4) for i in range(2,5)])
        self.assertIn("skipped: alpha.wav",self.run_batch(1,1,generic=True))
        self.assertEqual(self.codes("alpha"),["1","2","2","2"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
