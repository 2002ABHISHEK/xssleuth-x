<p align="center"><img src="banner.svg" alt="XSSLEUTH++ | Reflection Lens" width="100%"></p>

# XSSLEUTH++ | Reflection Lens

> Offline HTML reflection review and contextual documentation

![Python](https://img.shields.io/badge/Python-3.9%2B-2ea44f?logo=python)
![Linux](https://img.shields.io/badge/Linux-Kali%20%7C%20Parrot%20%7C%20Ubuntu-111111?logo=linux)
![License](https://img.shields.io/badge/License-MIT-brightgreen)

## Linux quick start

```bash
git clone https://github.com/2002ABHISHEK/xssleuth-x.git
cd xssleuth-x
bash run.sh
bash run.sh /path/to/saved-page.html --marker REVIEW_MARKER --json-output review.json
```
The provided source has been adapted to an offline, marker-based review utility with the original ASCII banner, help, validation and JSON reporting. It does not crawl websites or send payloads. Exact reflection is not evidence of exploitable XSS.

## Original CLI banner

```text
===========================================================================================================
 __  ______ ____  _            _   _
 \ \/ / ___/ ___|| | ___ _   _| |_| |__
  \  /\___ \___ \| |/ _ \ | | | __| '_ \
  /  \ ___) |__) | |  __/ |_| | |_| | | |
 /_/\_\____/____/|_|\___|\__,_|\__|_| |_|

   XSSleuth++  –  Enhanced XSS Scanner
===========================================================================================================
```

## Frontend preview

Open `index.html` from the cloned directory. The HTML/CSS terminal preview is a static demonstration, not a live browser scanner.

## License and responsible use

MIT — see [LICENSE](LICENSE) for license text. Third-party code is subject to its original terms. Use security tools only in authorized lab environments or within a documented testing scope.
