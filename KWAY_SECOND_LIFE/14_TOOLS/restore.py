"""Vérification hors ligne des deux bibliothèques portables. Python 3.13, Windows."""

import argparse
import hashlib
import os
from pathlib import Path
import re
import shutil
import stat
import sys
import tempfile
from typing import NamedTuple
from urllib.request import HTTPRedirectHandler, build_opener
import zipfile

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "15_CACHE"


class Package(NamedTuple):
    dest: Path
    archive: Path
    url: str
    size: int
    sha256: str
    tree_hash: str


PACKAGES = (
    Package(
        ROOT / "14_TOOLS/local/ffmpeg-9.1-essentials_build",
        CACHE / "ffmpeg-release-essentials.zip",
        "https://github.com/GyanD/codexffmpeg/releases/download/9.1/ffmpeg-9.1-essentials_build.zip",
        119467219,
        "b9bbbb3acece000cbeec994f856649354e52c773807841e78908374b24d658fd",
        "5f30acefee5ad0a0f880808b4f590e08647d60270e120184d3b73a68705d4275",
    ),
    Package(
        ROOT / "04_ASSETS/Characters/library/human-base-meshes-bundle-v1.4.1",
        CACHE / "human-base-meshes-bundle-v1.4.1.zip",
        "https://download.blender.org/demo/asset-bundles/human-base-meshes/human-base-meshes-bundle-v1.4.1.zip",
        50643039,
        "811f43accbb31a88266d932f8f5563b2d13586fca0ba2693aad1f5fe582b3515",
        "8eff7a5eec0ab68abebbaf6d453154f5fc1989f9e2cb0f4b1b2b3d5bf0eeac06",
    ),
)


def present(path):
    """Refuser aussi les liens cassés, jonctions et autres redirections locales."""
    part = ROOT
    for name in path.relative_to(ROOT).parts:
        part = part / name
        try:
            info = part.lstat()
        except FileNotFoundError:
            return False
        if stat.S_ISLNK(info.st_mode) or (
            getattr(info, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT
        ):
            raise ValueError(f"Redirection locale refusée dans {part}")
    return True


def check_tree(folder, pkg):
    # Empreintes calculées depuis les ZIP validés. Chaque chemin relatif UTF-8
    # trié est suivi de NUL et du SHA-256 binaire des octets décompressés.
    digest = hashlib.sha256()
    files = []
    if not folder.is_dir():
        raise ValueError(f"Dossier absent ou invalide {folder}")
    pending = [folder]
    while pending:
        for item in pending.pop().iterdir():
            if not present(item):
                raise ValueError(f"Fichier disparu pendant le contrôle {item}")
            if item.is_dir():
                pending.append(item)
            elif item.is_file():
                files.append(item.relative_to(folder).as_posix())
            else:
                raise ValueError(f"Fichier spécial refusé {item}")
    for name in sorted(files):
        digest.update(name.encode("utf-8") + b"\0")
        with (folder / name).open("rb") as stream:
            digest.update(hashlib.file_digest(stream, "sha256").digest())
    if digest.hexdigest() != pkg.tree_hash:
        raise ValueError(f"Fichiers manquants, ajoutés ou modifiés dans {folder}")
    return len(files)


def check_zip(path, pkg):
    if not path.is_file() or path.stat().st_size != pkg.size:
        raise ValueError(f"Taille ZIP incorrecte pour {path.name}")
    with path.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != pkg.sha256:
            raise ValueError(f"SHA-256 incorrect pour {path.name}")


class HTTPSOnly(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not newurl.lower().startswith("https://"):
            raise ValueError("Redirection hors HTTPS refusée")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def download(pkg):
    CACHE.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=CACHE) as tmp:
        path = Path(tmp) / pkg.archive.name
        print(f"Téléchargement de {pkg.url}", flush=True)
        with build_opener(HTTPSOnly()).open(pkg.url, timeout=60) as response, path.open("xb") as out:
            while block := response.read(1024 * 1024):
                if out.tell() + len(block) > pkg.size:
                    raise ValueError("Taille de téléchargement dépassée")
                out.write(block)
        check_zip(path, pkg)
        # Sur Windows rename échoue si un fichier est apparu entre-temps.
        path.rename(pkg.archive)


def install(pkg):
    pkg.dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=pkg.dest.parent) as tmp:
        stage = Path(tmp)
        with zipfile.ZipFile(pkg.archive) as source:
            entries = source.infolist()
            if len(entries) > 100 or sum(e.file_size for e in entries) > 350_000_000:
                raise ValueError("Volume décompressé inattendu")
            for entry in entries:
                parts = entry.orig_filename.removesuffix("/").split("/")
                if parts[0] != pkg.dest.name or stat.S_ISLNK(entry.external_attr >> 16) or any(
                    not re.fullmatch(r"[a-zA-Z0-9_-][a-zA-Z0-9_.-]*", part)
                    or os.path.isreserved(part) for part in parts
                ):
                    raise ValueError(f"Entrée ZIP refusée {entry.orig_filename!r}")
                target = stage.joinpath(*parts)
                if entry.is_dir():
                    target.mkdir(parents=True, exist_ok=True)
                else:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with source.open(entry) as src, target.open("xb") as out:
                        shutil.copyfileobj(src, out)
        folder = stage / pkg.dest.name
        check_tree(folder, pkg)
        if present(pkg.dest):
            raise FileExistsError(pkg.dest)
        folder.rename(pkg.dest)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--install", action="store_true", help=(
        "Restaurer uniquement les dossiers absents, par ZIP local ou HTTPS si nécessaire."
    ))
    args = parser.parse_args()
    if args.install and os.name != "nt":
        parser.error("La restauration nécessite Windows pour garantir le renommage sans écrasement.")
    status = 0
    for pkg in PACKAGES:
        try:
            missing = not present(pkg.dest)
            cached = present(pkg.archive)
            if cached:
                check_zip(pkg.archive, pkg)
            if missing and args.install:
                if not cached:
                    download(pkg)
                    cached = True
                install(pkg)
            count = check_tree(pkg.dest, pkg)
            archive = "ZIP validé" if cached else "ZIP absent, empreinte locale vérifiée"
            print(f"OK  {pkg.dest.name}  |  {count} fichiers  |  SHA-256  |  {archive}")
        except (OSError, ValueError, zipfile.BadZipFile) as error:
            print(f"ÉCHEC  {pkg.dest.name}  |  {error}", file=sys.stderr)
            status = 1
    return status


if __name__ == "__main__":
    sys.exit(main())
