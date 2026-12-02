# Watermeter

<p align="center"><img src="assets/banner.svg" alt="Watermeter animated banner" width="100%"></p>

**A local SQLite water-usage tracker that validates cumulative meter readings and calculates consumption between dates.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-16A34A) ![License](https://img.shields.io/badge/License-MIT-8B5CF6)

## Why it exists

A sequence of meter readings is more useful when the difference between them is clear. Watermeter stores dated cumulative readings and reports usage without uploading household data.

## Features

- Store date-stamped cumulative meter readings and optional notes.
- Reject duplicate dates and readings that move backwards.
- Calculate consumption between consecutive readings.
- Export a simple CSV report for spreadsheets.

## Requirements and run

Python 3.10 or newer. No package installation or API key is required.

```bash
python3 main.py add 125.4 --date 2026-12-01\npython3 main.py add 128.1 --date 2026-12-02\npython3 main.py report
```

## Example

```text\n2026-12-01 -> 2026-12-02: 2.70 m³\n```

## Project layout

- `main.py` — application and command-line interface
- `tests/test_main.py` — unit tests
- `assets/banner.svg` — animated README artwork
- `.github/workflows/tests.yml` — automated test workflow

## Tests

```bash
python3 -m unittest discover -s tests -v
```

## Notes

The tool records meter units exactly as entered. Check your meter's unit before entering values; it does not estimate leaks or provide plumbing advice.

## Contributing

Please include a small, non-sensitive test fixture for parser or calculation changes.

## License

MIT. See [LICENSE](LICENSE).
