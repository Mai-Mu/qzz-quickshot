"""Package an existing Quickshot Windows release without changing the app version."""

import argparse
from pathlib import Path
import subprocess
import tempfile
from zipfile import ZipFile

from build_windows import APP_NAME, PROJECT_ROOT, SOURCE_VERSION, archive_names, source_version, verify_package


def build_installer(compiler: str) -> Path:
    version = source_version((PROJECT_ROOT / SOURCE_VERSION).read_bytes())
    dist = PROJECT_ROOT / "dist"
    windows_zip, source_zip = (dist / name for name in archive_names(version))
    destination = dist / f"{windows_zip.stem}-setup.exe"
    if destination.exists():
        raise FileExistsError(f"Installer already exists: {destination}")
    if not windows_zip.is_file() or not source_zip.is_file():
        raise FileNotFoundError(f"Build the Windows and source ZIPs for {version} first.")

    build = PROJECT_ROOT / "build"
    build.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="installer-", dir=build) as temp:
        staging = Path(temp)
        # Package only release files, even if the portable directory has been used.
        with ZipFile(windows_zip) as archive:
            archive.extractall(staging)
        bundle = staging / APP_NAME
        verify_package(bundle, windows_zip, source_zip, version)
        subprocess.run(
            [
                compiler, "/Q", f"/DAppVersion={version}", f"/DBundleDir={bundle}",
                f"/O{staging}", f"/F{destination.stem}", Path(__file__).with_name("quickshot.iss"),
            ],
            check=True,
        )
        (staging / destination.name).rename(destination)
    return destination


if __name__ == "__main__":
    local_compiler = PROJECT_ROOT / "build/downloads/inno-setup-7/ISCC.exe"
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--iscc", default=str(local_compiler) if local_compiler.is_file() else "ISCC.exe",
                        help="Path to the Inno Setup 7 command-line compiler.")
    try:
        print(f"Installer ready at {build_installer(parser.parse_args().iscc)}")
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        raise SystemExit(f"Installer build failed: {error}")
