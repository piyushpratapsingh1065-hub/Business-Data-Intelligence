Business Data Intelligence

Automated Business Data Cleaning & Validation

Overview

Business Data Intelligence is a Python-based solution designed to automate the cleaning, validation, and organization of business records.

It helps reduce repetitive manual data processing by identifying duplicate entries, cleaning inconsistent formatting, and separating valid and incomplete records.

What It Does

- Cleans unnecessary whitespace from business records.
- Detects duplicate records using business names and email addresses.
- Identifies missing required information.
- Separates valid and invalid records.
- Exports processed records into structured CSV files.
- Maintains application logs and records processing errors.

Sample Results

Tested using a sample dataset containing 5 business records.

Processing Result| Records
Total input records| 5
Valid records| 3
Duplicate records| 1
Invalid records| 1

Example

Input| Processing Result
" GreenLeaf Foods "| "GreenLeaf Foods"
Duplicate BrightTech record| Duplicate identified
Skyline Traders (missing email)| Invalid record

Duplicate Handling

Duplicate records are skipped during processing and are not exported to either the valid or invalid CSV file. Duplicate detection is recorded in the application log.

Matching rule: Duplicate detection uses the exact business name and email combination. Matching is case-sensitive.

Output

The system generates two CSV files:

- "valid_business.csv" — Records that pass validation.
- "invalid_business.csv" — Records that fail validation.

Duplicate records are excluded from both output files.

Technology Stack

- Python
- CSV Processing
- pathlib
- Logging
- unittest

Project Structure

Business-Data-Intelligence/
│
├── data/
│   └── raw_businesses.csv
│
├── output/
│   ├── valid_business.csv
│   └── invalid_business.csv
│
├── logs/
│   └── app.log
│
├── src/
│   ├── _init_.py
│   ├── main.py
│   ├── cleaner.py
│   ├── processor.py
│   └── validation.py
│
├── tests/
│   └── test_validation.py
│
├── README.md
└── requirements.txt

How to Run

Run the application from the project root directory:

py src/main.py

Run automated validation tests:

py -m unittest discover -s tests -v

Testing

The validation function has been tested using Python's built-in "unittest" framework.

Current tests cover:

- Valid business records.
- Invalid business records with missing required information.

Both tests passed successfully.

Project Scope

This is a local CSV-based portfolio prototype demonstrating automated business data cleaning, duplicate detection, validation, and structured output generation.

It currently does not include database integration, a web interface, or external API integrations.