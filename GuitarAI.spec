# PyInstaller build spec; executed on Windows by GitHub Actions.
from PyInstaller.utils.hooks import collect_all
from pathlib import Path

root = Path.cwd()
datas, binaries, hiddenimports = [], [], []
for package in ["streamlit", "librosa", "soundfile", "numpy", "numba", "llvmlite", "scipy", "sklearn", "altair", "pyarrow"]:
    try:
        d, b, h = collect_all(package)
        datas += d
        binaries += b
        hiddenimports += h
    except Exception:
        pass

hiddenimports += ["guitar_ai", "guitar_ai.audio", "guitar_ai.tab"]

ffmpeg = root / "vendor" / "ffmpeg.exe"
if ffmpeg.exists():
    binaries.append((str(ffmpeg), "."))
datas += [(str(root / "guitar_ai_app.py"), ".")]
datas += [(str(root / "guitar_ai"), "guitar_ai")]

a = Analysis([str(root / "launcher.py")], pathex=[str(root)], binaries=binaries, datas=datas, hiddenimports=hiddenimports, hookspath=[], hooksconfig={}, runtime_hooks=[], excludes=["tkinter"], noarchive=False)
pyz = PYZ(a.pure)
exe = EXE(pyz, a.scripts, [], exclude_binaries=True, name="GuitarAI", debug=False, bootloader_ignore_signals=False, strip=False, upx=False, console=False)
coll = COLLECT(exe, a.binaries, a.datas, strip=False, upx=False, name="GuitarAI")
