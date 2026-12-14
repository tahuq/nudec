# nudec

nudec exists because bomb ratio on archives kept going wrong in our scripts.

Bomb ratio checks for archives (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)
- [Releases](https://github.com/tahuq/nudec/releases)
- [Wiki](https://github.com/tahuq/nudec/wiki)

## Setup

```sh
pip install git+https://github.com/tahuq/nudec
```

Zero dependencies; requires Python 3.10 or newer.

## Quick start

```sh
python -m nudec sample.zip
```

From code:

```python
from main import run

code = run(["--json", "sample.zip"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## Command-line options

| Option | Effect |
|---|---|
| `--first N` | check only the first N entrys |
| `--stop` | halt after the first failing check |
| `--json` | emit a JSON array of findings |
| `--from-stdin` | take input on standard input |
| `--no-output` | only the exit status matters |

## The problem

Edge cases drive this project. Example one: a small archive can expand to a huge size (decompression bombs). Example two: ZIP file names have no fixed encoding unless the UTF-8 flag is set.

## Checks

- Timestamps in zip have two-second resolution and no time zone.
- Entries with ../ in the name can write outside the target directory (zip slip).
- The central directory at the end of a zip is the authoritative index.

## Common questions

**Why not a full framework?**
This is meant to be dropped into a script without adding a dependency tree.

**Same input, same output?**
Yes, byte for byte.

**Large inputs?**
It reads entrys incrementally, so memory use stays low.


## Reporting issues

Pull requests should add a test that fails before the fix.

## Reference

A small archive can expand to a huge size (decompression bombs). ZIP file names have no fixed encoding unless the UTF-8 flag is set. Timestamps in zip have two-second resolution and no time zone. Entries with ../ in the name can write outside the target directory (zip slip). The central directory at the end of a zip is the authoritative index. Tar stores Unix permissions and owners that zip usually does not.

## Example run

```
[FIXABLE] nudec entry=1 a small archive can expand to a huge size (decompression bom
[WARN] nudec entry=2 ZIP file names have no fixed encoding unless the UTF-8 flag 
[FIXABLE] nudec entry=3 timestamps in zip have two-second resolution and no time zon
[WARN] nudec entry=4 entries with ../ in the name can write outside the target di
[WARN] nudec entry=5 the central directory at the end of a zip is the authoritati
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Stable ordering of results. Unclear input is flagged rather than interpreted. Everything is a command-line option.

## Releases

- 0.1.0 published as a GitHub release.
