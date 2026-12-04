# File Data Cleaner

A Python command-line tool built using Pandas to clean file datasets - CSV and Excel

## Features

- Detect missing values across columns.
- Remove rows containing missing values.
- Fill missing values across all columns or a selected column.
- Detect duplicate rows and duplicate values in selected columns.
- Remove duplicate records.
- Undo the most recent cleaning operation.
- Export the cleaned dataset to an file.

## Technologies Used

- Python
- Pandas
- OpenPyXL

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Usage

Run the program:

```bash
python data-cleaner.py
```

Enter the filename when prompted and follow the menu.

## Learning Outcomes

This project helped me practice Python functions, Pandas DataFrames, data cleaning, conditional logic, and basic file handling.

## Future Improvements
- Take multiple files at the same time to clean.
- More flexible missing-value handling.
