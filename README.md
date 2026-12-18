<div align="center">

<img src="banner.svg" alt="XSSLEUTH++ — Reflection Lens" width="100%">

# XSSLEUTH++ — Reflection Lens

**Offline marker analysis · Human-led security review**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Linux](https://img.shields.io/badge/Platform-Linux-101510?style=for-the-badge&logo=linux&logoColor=9AFF2D)](https://www.kernel.org/)
[![License](https://img.shields.io/badge/License-MIT-00B85A?style=for-the-badge)](LICENSE)
[![Interface](https://img.shields.io/badge/Interface-CLI-0D2015?style=for-the-badge&logo=gnometerminal&logoColor=9AFF2D)](#terminal-interface)

**Maintained by [Abhishek Jyant](https://github.com/2002ABHISHEK)**

[Overview](#overview) · [Capabilities](#capabilities) · [Architecture](#architecture) · [Quick start](#quick-start) · [Command reference](#command-reference) · [Examples](#worked-example) · [License](#license)

</div>

---

## Overview

XSSleuth++ Reflection Lens is an **offline HTML review utility** for examining where a plain text observation marker appears in an exported document. It preserves the supplied project identity and original ASCII banner while separating simple textual reflection from a verified security vulnerability.

The design supports careful evidence interpretation and manual review; it does not send requests, inject executable test content, crawl websites or automatically validate exploitable XSS.

| Project attribute | Detail |
|---|---|
| Language | Python |
| Active entry point | `XSSleuth.py` |
| Input | Locally saved UTF-8 HTML file |
| Marker | Plain text, 3–80 letters, digits, underscores or hyphens |
| Output | Console JSON; optional saved JSON |
| Network activity | None |

## Capabilities

| Capability | Current implementation |
|---|---|
| Plain marker detection | Checks whether the exact marker occurs in saved content. |
| Occurrence counting | Counts exact, case-sensitive matches. |
| Input validation | Rejects markers outside the documented plain-text format. |
| JSON reporting | Emits a structured observation and optional file export. |
| Command discovery | Banner and help display without requiring a target. |
| Research documentation | Includes a schema example and development notes. |

## Architecture

```mermaid
flowchart LR
  A[Locally saved response] --> B[Read UTF-8 HTML]
  C[Plain marker] --> D[Validate marker]
  B --> E[Exact occurrence count]
  D --> E
  E --> F[JSON observation]
  F --> G[Manual output-encoding review]
```

The detector performs literal text matching. It does not parse JavaScript execution context or determine whether a browser would execute a reflected value.

## Quick start

**Requirements:** Python 3.9 or newer, Git and Bash on Linux. Kali Linux, Parrot OS and Debian/Ubuntu use the following package names. Authenticate with GitHub if the repository is private.

```bash
sudo apt update
sudo apt install -y git python3 python3-venv
git clone https://github.com/2002ABHISHEK/xssleuth-x.git
cd xssleuth-x
bash run.sh --help
```

Use `bash run.sh` from the cloned repository; the launcher resolves its own working directory. It does not modify system settings or invoke sudo.

## Command reference

| Argument | Purpose |
|---|---|
| `html_file` | Previously saved local HTML file. |
| `--marker` | Plain marker string; default `REVIEW_MARKER`. |
| `--json-output` | Optional JSON output file. |
| `--help` | Display CLI options. |

```bash
bash run.sh sample.html --marker REVIEW_MARKER --json-output reflection.json
python3 -m json.tool reflection.json
```

## Worked example

The supplied [sample HTML](sample.html) contains one occurrence of `REVIEW_MARKER`.

```json
{
  "marker": "REVIEW_MARKER",
  "occurrences": 1,
  "reflected": true,
  "assessment": "Not proof of XSS; review output encoding manually."
}
```

### Report interpretation

| Field | Meaning |
|---|---|
| `marker` | Exact plain text reviewed in the document. |
| `occurrences` | Count of literal case-sensitive matches. |
| `reflected` | Whether the marker is present at least once. |
| `assessment` | Qualification that human review is still required. |

A positive observation is evidence of presence, **not a confirmed vulnerability**. A zero count is likewise not proof that a web application is safe.

## Terminal interface

```text
===========================================================================================================
 __  ______ ____  _            _   _
 \ \/ / ___/ ___|| | ___ _   _| |_| |__
  \  /\___ \___ \| |/ _ \ | | | __| '_ \
  /  \ ___) |__) | |  __/ |_| | |_| | | |
 /_/\_\____/____/|_|\___|\__,_|\__|_| |_|

    XSSleuth++ — Enhanced XSS Scanner
===========================================================================================================
```

> The original scanner branding is retained as historical CLI art. The current packaged edition is an offline reflection-review tool.

## Repository structure

| File | Purpose |
|---|---|
| `XSSleuth.py` | Offline file and marker analyzer. |
| `run.sh` | Linux launcher. |
| `sample.html` | Synthetic input. |
| `report-schema.json` | Illustrative JSON output. |
| `ROADMAP.md` | Development notes. |
| `index.html` | Static documentation interface. |

## Interpretation and limitations

- Exact match is case-sensitive and may miss transformed or encoded text.
- Occurrence counting cannot identify HTML context, browser behavior or exploitability.
- Review output encoding and relevant application context manually using documented, authorized evidence.
- No external targets, payload execution, cookie capture or network requests are supported by this edition.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Repository is not found | Confirm the URL and authenticated access to this private repository. |
| `python3: command not found` | Install Python 3 with your Linux distribution's package manager. |
| File not found | Check the filename, extension and working directory. Quote paths containing spaces. |
| Output is unexpected | Retry with the provided synthetic sample or a known local input. |



## Development roadmap

- Add local unit tests for boundary conditions and Unicode documents.
- Add validation for report structure and optional contextual annotations for human review.
- Improve accessibility and documentation for classroom exercises.

## Contribution guide

1. Fork or create a development branch if you have repository access.
2. Describe your change and the intended behavior.
3. Add small, deterministic local test fixtures and avoid real user data.
4. Test the relevant workflow and update the documentation before opening a pull request.

## Responsible use

Operate only with data and systems you are authorized to access. Keep sensitive information out of issue reports, screenshots, sample files and shared reports. The documented local utilities do not perform external network assessments.

## License

This repository contains the **MIT License** in [`LICENSE`](LICENSE). MIT applies to code and contributions for which the licensor holds rights; third-party materials retain their original notices and terms. See the attribution notes where applicable.

<div align="center">

**Built for reproducible learning, careful evidence handling and responsible research.**

[GitHub profile](https://github.com/2002ABHISHEK) · [CYBER//ARSENAL](https://github.com/2002ABHISHEK/cyber-arsenal)

</div>
