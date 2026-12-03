# SubmitCheck CLI

> `submitcheck` — checks whether an assignment folder contains all the files required for submission.

**Team:** [Add both team members' names if this is a team project]  
**Repository:** [Add your GitHub repository URL after publishing]  
**Date:** 03-12-2026

---

## 1. The problem

### What we keep doing by hand

Before submitting a programming assignment, students may manually open a folder or run commands to check whether the source code, report, README, and screenshots are present. The exact sequence below is an example; replace it with commands you personally use.

```bash
ls
find . -name "main.py"
find . -name "report.pdf"
```

### Evidence that this is real

**IMPORTANT: collect your own evidence. Do not submit invented command-history counts.**

Run these commands in the folder where you keep assignments and save the real output:

```bash
pwd
ls
history | grep -E "ls|find" | tail -20
```

Paste your actual output here:

```text
[PASTE YOUR REAL TERMINAL OUTPUT HERE]
```

How often does this happen, and how much time does checking take?  
[Write two honest sentences based on your own experience.]

### Who else has this problem

[Ask one classmate whether they manually check assignment files before submission. Record their actual answer. If you have not asked anyone, say so.]

---

## 2. Prior art — what already exists

Existing tools can inspect folders and locate files. SubmitCheck does not claim that file searching is new. Its intended gap is a simple, repeatable submission checklist: provide one assignment folder and a list of required names, then receive a clear READY / NOT READY result and an exit code.

### Tools to research and actually try

| Tool | Where found | What it does | Limitation for this specific workflow |
|---|---|---|---|
| `ls` | macOS/Linux terminal | Lists folder contents | The user must visually compare the list with the required submission checklist |
| `find` | GNU Findutils / system manual | Searches directory trees for matching paths | The user must write separate search expressions and interpret the results |
| `tree` | https://github.com/Old-Man-Programmer/tree | Displays a directory as a tree | Shows structure, but does not directly compare it against a user-provided required-items list |

**Do not mark these as tested until you have run them on your Mac.**

### Evidence of trying them

Run these commands in a safe sample assignment folder and paste the real outputs:

```bash
ls ./sample-assignment
find ./sample-assignment -name "report.pdf"
tree ./sample-assignment
```

If `tree` is not installed on your Mac, install it using the package manager available on your machine, then run it. Record the installation command and output.

**What did the tools get right, and what was missing?**  
[After testing, explain what each tool showed and why a combined required-items checklist is more convenient for your workflow.]

### Where we searched

- [ ] `man -k file` — manual pages on our machine
- [ ] GitHub search for assignment folder checkers
- [ ] Homebrew: `brew search tree` (macOS, if Homebrew is installed)
- [ ] Python documentation: `pathlib`, `argparse`, `unittest`
- [ ] Asked a classmate: [record actual response]

### The gap, in one sentence

"Existing tools can list and search files, but they do not provide this project's simple one-command required-items checklist with a READY / NOT READY result and process exit code."

This is a workflow convenience gap, not a claim that no other software can perform similar checks.

---

## 3. What we are building

### In scope

- Accept an assignment folder path.
- Accept multiple required file or folder names using `--require`.
- Display each item as `[OK]` or `[MISSING]`.
- Display `READY TO SUBMIT` or `NOT READY`.
- Return an exit code that can be used in scripts.

### Out of scope

- Uploading assignments to college portals.
- Creating, moving, deleting, or editing user files.
- Reading the contents of PDFs or source code; this version checks existence only.

### How we will know it worked

"This tool is successful if it checks a list of required submission items with one command, correctly identifies every missing item in our test cases, and is useful for our own assignment folders."

---

## 4. Tech stack

| Choice | What we picked | Why, and what we rejected |
|---|---|---|
| Language | Python 3 | Beginner-friendly and already used in coursework; no need for Bash-only implementation |
| Argument parsing | `argparse` | Built into Python and supports help and required options; no third-party parser needed |
| Other dependencies | `pathlib` | Standard library path handling; no external filesystem package needed |
| Testing | `unittest` | Included with Python; avoids installing a test framework |
| Packaging / install method | `pip install -e .` using `pyproject.toml` | Creates a local `submitcheck` command without publishing a package |

### Why this language

We chose Python because it is part of our coursework and is easier for us to read, explain, and maintain. The standard library provides the required command-line parsing, path checking, and testing features, so the project can run without installing extra Python dependencies.

### What we are deliberately not using

We considered a Bash script, but chose Python so the argument handling, filesystem checks, and unit tests can be kept together in a beginner-friendly program.

---

## 5. Architecture

```mermaid
flowchart TD
    A[User runs submitcheck] --> B[Parse folder and --require names]
    B --> C{Folder exists and is a directory?}
    C -->|No| D[Print error and exit 2]
    C -->|Yes| E[Check each required path]
    E --> F[Print OK or MISSING]
    F --> G{Any item missing?}
    G -->|Yes| H[Print NOT READY and exit 1]
    G -->|No| I[Print READY TO SUBMIT and exit 0]
```

### Components

| Part | Responsibility | File |
|---|---|---|
| CLI parser | Reads folder and required names | `submitcheck.py` |
| File checker | Checks whether each requested path exists | `submitcheck.py` |
| Report output | Prints status and final result | `submitcheck.py` |
| Automated tests | Checks present, missing, and invalid-folder cases | `tests/test_submitcheck.py` |

### Data flow

The user supplies a folder path and a list of required relative paths. SubmitCheck uses Python's `pathlib` to check whether each item exists, then prints a report and returns an exit code. It does not modify the filesystem.

### What happens when things go wrong

| If this happens | The tool does this |
|---|---|
| Folder does not exist | Prints an error and exits with code `2` |
| Given path is a file, not a folder | Prints an error and exits with code `2` |
| One or more required items are missing | Lists missing items and exits with code `1` |

---

## 6. Usage

### Synopsis

```text
submitcheck <folder> --require <name1> [name2 ...]
```

### Commands and flags

| Flag | Long form | What it does | Default |
|---|---|---|---|
| `-h` | `--help` | Show usage and exit | |
| | `--require` | List required names to check | Required |

### Examples

**Basic use**

```bash
python3 submitcheck.py ./sample-assignment --require main.py report.pdf README.md
```

**Example output from a sample folder**

```text
SubmitCheck Report
------------------
[OK] main.py
[OK] report.pdf
[OK] README.md
------------------
Result: READY TO SUBMIT
```

**When an item is missing**

```bash
python3 submitcheck.py ./sample-assignment --require main.py missing.pdf
```

```text
SubmitCheck Report
------------------
[OK] main.py
[MISSING] missing.pdf
------------------
Result: NOT READY (1 missing)
```

**When the folder does not exist**

```bash
python3 submitcheck.py ./does-not-exist --require report.pdf
```

```text
Error: folder does not exist: does-not-exist
```

Replace example outputs with your own captured terminal output for the final submission.

### Exit codes

| Code | Meaning |
|---|---|
| `0` | All required items found |
| `1` | One or more required items missing |
| `2` | Invalid folder path |

### Installation

```bash
git clone https://github.com/YOUR-USERNAME/submitcheck-cli.git
cd submitcheck-cli
python3 -m pip install -e .
submitcheck ./sample-assignment --require main.py report.pdf
```

For development without installing the command:

```bash
python3 submitcheck.py ./sample-assignment --require main.py report.pdf
```

### Testing

```bash
python3 -m unittest discover -s tests -v
```

---

## 7. References

- [Python pathlib documentation](https://docs.python.org/3/library/pathlib.html) — path and existence checks.
- [Python argparse documentation](https://docs.python.org/3/library/argparse.html) — command-line arguments.
- [Python unittest documentation](https://docs.python.org/3/library/unittest.html) — automated tests.
- [GNU Findutils manual](https://www.gnu.org/software/findutils/manual/html_mono/find.html) — prior-art research for `find`.
- [tree GitHub repository](https://github.com/Old-Man-Programmer/tree) — prior-art research for directory-tree display.

