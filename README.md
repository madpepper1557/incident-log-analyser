# Incident Log Analyser

A Python command-line tool that counts valid log etnries, counts INFO and ERROR entires, and groups by service. It displays a summary and saves the results to a JSON report.

## Features
- Counting valid entries and INFO/ERROR entries
- Grouping ERROR entries by service
- Skipping incomplete entries and unsupported severity levels
- Saving the summary to report.json

## Log Format

Each entry should contain a date, time, severity, service name and message:

```text
2026-12-03 10:00:01 ERROR database Connection timed out
```

Supported severity levels are DEBUG, INFO, WARNING, ERROR and CRITICAL.
Only INFO and ERROR have separate counters.

## Usage

Open a terminal in the project folder and run:

```powershell
python main.py
```

When prompted, enter the path to your log file. To use the included sample:

```text
Enter the log filename: sample.log
```

The program displays a summary in the terminal and saves the same results
to `report.json` in the current working directory. Any existing
`report.json` is overwritten.

If the log file cannot be found, the program displays an error message.

## Setup

Requires Python 3. The analyser uses only Python's standard library.
Running the tests also requires pytest.

Open a terminal in the project folder and create a virtual environment:

```powershell
python -m venv .venv
```

Activate it:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install pytest:

```powershell
python -m pip install pytest
```

## Testing

With the virtual environment activated, run this command from the project folder:

```powershell
python -m pytest
```

The four tests cover:

- Counts for valid log entries and repeated errors from the same service.
- Empty files.
- Skipping blank and incomplete lines.
- Skipping entries with unsupported severity levels.

## Limitations

- Supports only the plain-text log format described above, not JSON logs.
- Checks field count and severity, but does not validate dates or times.
- Severity levels must be uppercase and match a supported level exactly.
- Only INFO and ERROR have separate counters. Other supported levels contribute to the total.
- Groups only ERROR entries by service; CRITICAL entries are not included in those counts.
- Each run analyses one file and overwrites `report.json`.
- Summarises log entries but does not determine incident root causes.