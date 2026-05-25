# Smart Spreadsheet Cleaner

An AI-powered Python tool that automatically cleans and validates CSV data,
then uses the Claude API to generate a plain-English data quality report
for non-technical stakeholders.

## What it does

- Removes empty rows and duplicate entries
- Strips extra whitespace from all text columns
- Standardises column names to lowercase with underscores
- Handles special characters in text fields
- Validates email formats and numeric columns
- Generates a professional AI report using Claude

## Project structure

smart-spreadsheet-cleaner/
├── main.py           # Entry point — orchestrates the full pipeline
├── cleaner.py        # Data cleaning functions
├── validator.py      # Data validation and issue detection
├── ai_report.py      # Claude API integration for report generation
├── file_handler.py   # Saving cleaned CSV and report to outputs/
├── test.py           # Unit tests
├── sample_data.csv   # Example CSV to test with
├── test_files/       # Additional test CSVs for edge cases
└── outputs/          # Cleaned CSVs and AI reports saved here

## Installation

1. Clone this repository
2. Create a virtual environment: `python3 -m venv .venv`
3. Activate it: `source .venv/bin/activate`
4. Install dependencies: `pip3 install pandas anthropic python-dotenv`
5. Add your Claude API key to a `.env` file:

ANTHROPIC_API_KEY=your-key-here

## How to run

Basic usage:

```bash
python3 main.py --file your_data.csv
```

Skip the AI report (faster, no API call):

```bash
python3 main.py --file your_data.csv --no-report
```

Custom output folder:

```bash
python3 main.py --file your_data.csv --output my_folder
```

Run the test suite:

```bash
python3 test.py
```

## Example output

Smart Spreadsheet Cleaner
File: sample_data.csv
Output folder: outputs
File loaded successfully!
Rows: 6
Columns: ['name', 'email', 'amount']
--- Starting data clean ---
Empty rows removed: 1
Whitespace stripped from all text columns
Column names standardised: ['name', 'email', 'amount']
Duplicate rows removed: 1
Special character cells cleaned: 0
--- Data clean complete ---
--- Starting validation ---
2 issue(s) found:
⚠️  Column 'email', row 3: Invalid email 'not-an-email'
⚠️  Column 'amount', row 5: Expected a number but found 'N/A'
--- Validation complete ---
Generating AI report...
=== AI DATA QUALITY REPORT ===
...
All done! Files saved to: outputs/

## Why I built this

Built as a portfolio project to demonstrate end-to-end AI-assisted development —
combining Python data processing with the Claude API to automate a task that
would otherwise require manual analyst time. The tool is designed to be useful
to non-technical users: clean input, plain-English output, no configuration needed.

## Tech stack

- Python 3
- pandas — data loading and cleaning
- Anthropic Claude API (claude-sonnet-4-5) — AI report generation
- python-dotenv — API key management