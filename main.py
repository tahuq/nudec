"""Bomb ratio checks for archives (python, single file, no dependencies)"""
import io
import sys
import zipfile

MAX_RATIO = 100.0


def ratio_findings(entries):
    """entries: iterable of (name, compressed_size, uncompressed_size)."""
    findings = []
    for name, packed, full in entries:
        if full == 0:
            continue
        if packed == 0:
            findings.append(f"{name}: {full} bytes stored in 0 compressed bytes")
        elif full / packed > MAX_RATIO:
            findings.append(f"{name}: ratio {full / packed:.0f}:1 exceeds {MAX_RATIO:.0f}:1 ({packed} -> {full} bytes)")
    return findings


def run(args: list[str]) -> int:
    path = None
    for arg in args:
        if arg.startswith("--"):
            print(f"nudec: unknown option {arg}", file=sys.stderr)
            return 2
        path = arg
    if path is None:
        print("usage: nudec [--first N] ARCHIVE.zip", file=sys.stderr)
        return 2
    try:
        with zipfile.ZipFile(path) as archive:
            infos = archive.infolist()
    except (OSError, zipfile.BadZipFile) as exc:
        print(f"nudec: cannot read {path}: {exc}", file=sys.stderr)
        return 2
    findings = ratio_findings((i.filename, i.compress_size, i.file_size) for i in infos)
    for line in sorted(findings):
        print(line)
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
