"""Build from an allowlist so trial data and local configuration cannot enter the wheel."""
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parent
RUNTIME = ("server.py","exact.py","reason.py","audit.py","diagnose.py","verify.py","review.py","tools.json")

def build():
    out=ROOT/"dist"
    out.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)
        package=root/"math_doctor"
        package.mkdir()
        for f in RUNTIME:
            shutil.copyfile(ROOT/f,package/f)
        (package/"__init__.py").write_text("",encoding="utf8")
        (root/"pyproject.toml").write_text("""
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "math-doctor-mcp"
version = "0.1.0a2"
description = "Local counterexamples, hypothesis checks and restricted Lean verification for mathematical agents"
requires-python = ">=3.11"
dependencies = ["sympy==1.13.3"]
classifiers = ["Private :: Do Not Upload"]

[project.scripts]
math-doctor = "math_doctor.server:main"

[tool.setuptools]
packages = ["math_doctor"]

[tool.setuptools.package-data]
math_doctor = ["tools.json"]
""",encoding="utf8")
        subprocess.run([sys.executable,"-m","build","--wheel","--no-isolation"],cwd=root,check=True)
        wheel,=(root/"dist").glob("*.whl")
        expected={"math_doctor/"+f for f in (*RUNTIME,"__init__.py")}
        with zipfile.ZipFile(wheel) as z:
            files={n for n in z.namelist() if ".dist-info/" not in n}
            if files!=expected:
                raise ValueError(files^expected)
        shutil.copyfile(wheel,out/wheel.name)
        print(wheel.name)

if __name__=="__main__":
    build()
