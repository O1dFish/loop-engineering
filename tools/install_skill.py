"""Install the five Loop Engineering Codex files under an explicit skills root."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import runpy
import stat
import tempfile

NAME = "loop-engineering-codex"


def checked(raw):
    """Use ordinary local paths only. Reject symlinks and Windows junctions."""
    path = Path(raw).expanduser()
    if ".." in path.parts:
        raise ValueError("use a direct path without parent traversal")
    path = path.absolute()
    for part in (*reversed(path.parents), path):
        try:
            entry = part.lstat()
        except FileNotFoundError:
            break
        if (stat.S_ISLNK(entry.st_mode)
                or getattr(entry, "st_file_attributes", 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT):
            raise ValueError("a path crosses a link or reparse point")
    return path.resolve(strict=False)


def read_file(path):
    path = checked(path)
    if not path.is_file():
        raise ValueError(f"expected a regular file: {path.name}")
    return path.read_bytes()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def previous(path, names, unique_fields):
    data = json.loads(read_file(path).decode("utf-8-sig"), object_pairs_hook=unique_fields)
    key = "sha256"
    if isinstance(data, dict):
        version = data.get("versions")
        if not isinstance(version, dict) or version.get("after") != "0.1.3":
            raise ValueError("expected a trusted 0.1.3 record or a five-file list")
        data, key = data.get("runtime_hashes"), "after_sha256"
    if not isinstance(data, list) or len(data) != len(names):
        raise ValueError("incomplete previous manifest")
    hashes = {}
    for row in data:
        if not isinstance(row, dict) or not isinstance(row.get("file"), str):
            raise ValueError("invalid previous record")
        name = row["file"].replace("\\", "/")
        value = row.get(key)
        if name in hashes or name not in names or not isinstance(value, str) or not re.fullmatch("[0-9a-fA-F]{64}", value):
            raise ValueError("invalid, duplicate or unknown previous file")
        hashes[name] = value.lower()
    return hashes


def overlaps(a, b):
    return a == b or a in b.parents or b in a.parents


def write_new(path, blob):
    checked(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as handle:
        handle.write(blob)


def install(args):
    source = checked(Path(__file__).absolute().parents[1] / "skills" / NAME)
    target = checked(checked(args.root) / NAME)
    if overlaps(source, target):
        raise ValueError("source and destination must be separate")
    roots = [source.parent, source.parents[1] / ".agents" / "skills",
             Path.home() / ".codex" / "skills", Path.home() / ".agents" / "skills"]
    if os.environ.get("CODEX_HOME"):
        roots.append(Path(os.environ["CODEX_HOME"]) / "skills")
    for root in [*roots, *args.also_check]:
        other = checked(Path(root) / NAME)
        if other not in (source, target) and other.exists():
            raise ValueError("another copy exists in a checked skills root")

    validation = checked(source / "validation")
    rules = runpy.run_path(str(checked(validation / "check_task_fit_policy.py")))
    checked(validation / rules["MANIFEST"])
    names = rules["ACTIVE_FILES"]
    expected = rules["load_manifest"]()
    blobs = {name: read_file(source / name) for name in names}
    if any(digest(blob) != expected[name] for name, blob in blobs.items()):
        raise ValueError("source does not match this edition's manifest")
    notice = read_file(source.parents[1] / "LICENSE")
    installed = re.findall(rb"^```text\n(MIT License\n.*?)^```$", blobs["README.md"], re.M | re.S)
    if (installed != [notice] or b"Permission is hereby granted," not in notice
            or b"THE SOFTWARE IS PROVIDED" not in notice):
        raise ValueError("installed notice does not match the root license")
    if not all(rules["checks"]({k: v.decode("utf-8") for k, v in blobs.items()}).values()):
        raise ValueError("source policy check failed")

    exists = target.exists()
    if exists and not target.is_dir():
        raise ValueError("target is not a directory")
    old = {name: read_file(target / name) for name in names} if exists else {}
    changed = [name for name in names if old.get(name) != blobs[name]]
    if args.check:
        if changed:
            raise ValueError("installed files missing or different")
        print("MATCH: five runtime files")
        return
    if not changed:
        print("UNCHANGED: five runtime files")
        return
    if exists:
        if not args.previous or not args.backup:
            raise ValueError("an update needs --previous and a fresh --backup")
        baseline = previous(args.previous, names, rules["unique_fields"])
        if any(digest(old[name]) != baseline[name] for name in changed):
            raise ValueError("local changes differ from both trusted versions")
        backup = checked(args.backup)
        if backup.exists() or overlaps(backup, source) or overlaps(backup, target):
            raise ValueError("choose a new backup directory outside both copies")
        backup.mkdir(parents=True, exist_ok=False)
        for name, blob in old.items():
            write_new(backup / name, blob)
        if any(read_file(backup / name) != blob for name, blob in old.items()):
            raise ValueError("backup did not verify")
    else:
        if args.previous or args.backup:
            raise ValueError("no existing installation to update")
        target.mkdir(parents=True, exist_ok=False)

    for name in changed:
        out = checked(target / name)
        if not exists:
            write_new(out, blobs[name])
            continue
        # Replace individual files, not the tree. Keep unrelated files and the backup.
        with tempfile.NamedTemporaryFile(dir=out.parent, delete=False) as temp:
            temp.write(blobs[name])
            staged = Path(temp.name)
        try:
            if read_file(out) != old[name]:
                raise ValueError("target changed since preflight")
            os.replace(staged, out)
        finally:
            staged.unlink(missing_ok=True)
    if any(read_file(target / name) != blobs[name] for name in names):
        raise ValueError("installed bytes did not verify")
    print("UPDATED" if exists else "INSTALLED", "and verified five runtime files")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, help="parent directory for the skill")
    parser.add_argument("--previous", help="independently trusted prior hash manifest")
    parser.add_argument("--backup", help="unused backup directory for updates")
    parser.add_argument("--also-check", action="append", default=[], help="additional root to check for duplicates")
    parser.add_argument("--check", action="store_true", help="compare only, never install")
    try:
        install(parser.parse_args())
    except (OSError, ValueError, RuntimeError, RecursionError) as exc:
        parser.exit(1, f"STOP: {exc}\n")
