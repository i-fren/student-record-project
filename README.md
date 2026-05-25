# Student Record Project

An advanced Python project for processing, validating, reporting, and exporting student records.

## Features

- Parse text and CSV student records
- Validate IDs, names, marks, and city values
- Remove duplicate student IDs automatically
- Calculate total marks, average scores, and letter grades
- Sort students by department, average score, and name
- Generate summaries for departments, cities, and grade distributions
- Search students by `id`, `name`, `dept`, `city`, or `grade`
- Export processed results to JSON or CSV

## Requirements

- Python 3.8+

## Files

- `main.py` — application entry point and command-line interface
- `utils.py` — parsing, validation, and student dataclass logic
- `README.md` — project documentation
- `test_utils.py` — unit tests for utility functions
- `data/sample_records.csv` — sample input file

## Usage

### Run the default dataset

```bash
python main.py
```

### Run with an input file

```bash
python main.py --input-file data/sample_records.csv
```

### Search students

```bash
python main.py --search-field dept --search-value CS
```

### Export processed students

```bash
python main.py --export output/students.json
python main.py --export output/students.csv
```

## Command-line options

- `--input-file PATH` — path to a CSV or text input file
- `--search-field FIELD` — one of `id`, `name`, `dept`, `city`, `grade`
- `--search-value VALUE` — value to search for in the chosen field
- `--export PATH` — export processed student records to `.json` or `.csv`

## Sample CSV format

The input CSV should include headers and a pipe-separated marks field:

```csv
id,name,dept,marks,city
101,Ali,CS,78|82|91,Lahore
102,Sara,SE,88|79|85,Karachi
```

## Testing

Run the provided unit tests:

```bash
python test_utils.py
```

## Git setup

If you want to publish this project to GitHub, run:

```bash
git init
 git add .
 git commit -m "Add advanced student record project"
 git remote add origin https://github.com/<your-username>/<your-repo>.git
 git branch -M main
 git push -u origin main
```

## Notes

- Invalid records are listed when the app runs.
- Exports preserve the validated student data.
- The sample dataset is included in `data/sample_records.csv`.
