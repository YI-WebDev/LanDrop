from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import PyInstaller.__main__
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "packaging"
DIST_DIR = ROOT / "dist"
WORK_DIR = Path(tempfile.gettempdir()) / "landrop-build"
INNO_SETUP_DIRS = [
    Path(os.environ.get("LOCALAPPDATA", "")) / "Programs" / "Inno Setup 6",
    Path(os.environ.get("ProgramFiles(x86)", "")) / "Inno Setup 6",
    Path(os.environ.get("ProgramFiles", "")) / "Inno Setup 6",
]


def build_app() -> None:
    static_files = [
        "--add-data",
        f"{ROOT / 'landrop' / 'static'}{os.pathsep}landrop/static",
    ]
    uvicorn_submodules = ["--collect-submodules", "uvicorn"]
    zeroconf_submodules = ["--collect-submodules", "zeroconf"]
    icon = ["--icon", str(HERE / "icon.png")]
    args = [
        str(HERE / "landrop_app.py"),
        "--name",
        "LanDrop",
        "--noconfirm",
        "--clean",
        "--paths",
        str(ROOT),
        *static_files,
        *uvicorn_submodules,
        *zeroconf_submodules,
        *icon,
        "--distpath",
        str(DIST_DIR),
        "--workpath",
        str(WORK_DIR),
        "--specpath",
        str(WORK_DIR),
    ]
    no_console_window = ["--windowed"]
    args += no_console_window
    if sys.platform == "darwin":
        args += ["--osx-bundle-identifier", "local.landrop.app"]
    else:
        args += ["--onefile"]
    PyInstaller.__main__.run(args)


def find_inno_setup_compiler() -> Path | None:
    on_path = shutil.which("ISCC")
    if on_path:
        return Path(on_path)
    for directory in INNO_SETUP_DIRS:
        candidate = directory / "ISCC.exe"
        if candidate.is_file():
            return candidate
    return None


def app_version() -> str:
    sys.path.insert(0, str(ROOT))
    from landrop import __version__

    return __version__


def build_windows_installer() -> None:
    compiler = find_inno_setup_compiler()
    if compiler is None:
        print(
            "Inno Setup 6 が見つからないため、インストーラーは作りませんでした。"
            " https://jrsoftware.org/isinfo.php から入れて、もう一度実行してください。",
            file=sys.stderr,
        )
        return
    setup_icon = WORK_DIR / "LanDrop.ico"
    Image.open(HERE / "icon.png").save(setup_icon, sizes=[(16, 16), (32, 32), (48, 48), (256, 256)])
    subprocess.run(
        [
            str(compiler),
            "/Q",
            f"/DAppVersion={app_version()}",
            f"/DSourceExe={DIST_DIR / 'LanDrop.exe'}",
            f"/DSetupIcon={setup_icon}",
            f"/DOutputDir={DIST_DIR}",
            str(HERE / "installer.iss"),
        ],
        check=True,
    )


def main() -> None:
    build_app()
    if sys.platform == "win32":
        build_windows_installer()


if __name__ == "__main__":
    main()
