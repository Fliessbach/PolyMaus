"""Package the intervocalic /d/ preset from the release script. Run from any folder."""
from pathlib import Path
import sys
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
NAME = "PolyMaus_1.2-RC5"
MARKER = "# Shared workflow."
PRESET = """# PolyMaus 1.2 RC5 | MPL-2.0
# Intervocalic /d/ | README_DE.txt | README_EN.txt
wav_folder$ = "Interview"
grid_folder$ = wav_folder$
results_folder$ = wav_folder$ + "/Ergebnisse"
if not folderExists(wav_folder$)
    createFolder: wav_folder$
endif
wordtier = 1
phontier = 2
speakertier = 13
chunktier = 15
searchTier = 2
target$ = "d"
before$ = "aeiou"
after$ = "haeiou"
polytoniaBool = 1
includeAccents = 1
includeCapitals = 1
mode = 1
fields$ = "var, com"
checkMausTiers = 1
first_file = -1
last_file = 0
start_match = 0
"""


def project_script():
    source = (ROOT / "PolyMaus.praat").read_text(encoding="utf-8-sig")
    _, body = source.split(MARKER)
    return PRESET + MARKER + body


def build(path):
    files = {"PolyMaus.praat": project_script().encode(),
             "INSTRUCTIONS.odt": (ROOT / "docs" / "INSTRUCTIONS.odt").read_bytes(),
             "LICENSE.txt": (ROOT / "LICENSE").read_bytes()}
    for lang in ("DE", "EN"):
        name = f"README_{lang}.txt"
        data = (ROOT / "docs" / name).read_text(encoding="utf-8-sig")
        files[name] = data.replace("\n", "\r\n").encode("utf-8-sig")
    with ZipFile(path, "x", compression=ZIP_DEFLATED) as z:
        for name, data in files.items():
            z.writestr(f"{NAME}/{name}", data)
        z.writestr(f"{NAME}/Interview/", "")


if __name__ == "__main__":
    build(Path(sys.argv[1]) if len(sys.argv) > 1 else Path(NAME + ".zip"))
