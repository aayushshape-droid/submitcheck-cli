# SubmitCheck CLI

**SubmitCheck** checks whether an assignment folder contains all the files you specify before you submit it.

It is a small, beginner-friendly Python command-line tool. It does not create, move, delete, or upload files.

## Features

- Check a folder before submission.
- Check multiple required filenames in one command.
- Clearly show which items are present and missing.
- Return useful exit codes for success, missing items, and invalid folders.
- Run without third-party Python dependencies.

## Requirements

- Python 3.9 or newer
- macOS, Linux, or Windows

## Run from the project folder

```bash
python3 submitcheck.py ./sample-assignment --require main.py report.pdf README.md
```

## Install as a command

```bash
python3 -m pip install -e .
submitcheck ./sample-assignment --require main.py report.pdf README.md
```

If the `submitcheck` command is not found after installation, close and reopen Terminal, or use:

```bash
python3 -m submitcheck ./sample-assignment --require main.py report.pdf
```

## Example output

```text
SubmitCheck Report
------------------
[OK] main.py
[OK] report.pdf
[MISSING] README.md
------------------
Result: NOT READY (1 missing)
```

## Run tests

```bash
python3 -m unittest discover -s tests -v
```

## Exit codes

| Code | Meaning |
|---|---|
| `0` | All required items were found |
| `1` | One or more required items are missing |
| `2` | Folder does not exist or path is not a folder |

## Safety and scope

SubmitCheck only checks whether the specified paths exist inside the selected folder. It does not change any files. Use relative names such as `report.pdf` or `screenshots/demo.png`.

## Project files

```text
submitcheck-cli/
├── submitcheck.py
├── tests/
│   └── test_submitcheck.py
├── evidence/
├── PROJECT_TEMPLATE.md
├── README.md
├── pyproject.toml
└── .gitignore
```

## Research references

- GNU Findutils manual: https://www.gnu.org/software/findutils/manual/html_mono/find.html
- Python pathlib documentation: https://docs.python.org/3/library/pathlib.html
- Python argparse documentation: https://docs.python.org/3/library/argparse.html
- Python unittest documentation: https://docs.python.org/3/library/unittest.html
- `tree` project: https://github.com/Old-Man-Programmer/tree
