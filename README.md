# CSV Dummy Data Generator

A Python script that creates dummy CSV data by randomizing letters and numbers while preserving all special characters and data structure. Perfect for creating test datasets that maintain the same format as your original data while obfuscating sensitive information.

## Features

- **Smart Obfuscation**: Randomizes only letters (a-z, A-Z) and digits (0-9)
- **Structure Preservation**: Keeps all special characters, punctuation, spaces, and CSV formatting intact
- **Excel Compatible**: Robust encoding detection and Excel-friendly output format
- **Flexible Exclusions**: Option to exclude specific characters from randomization
- **Reproducible Results**: Optional seed parameter for consistent dummy data generation
- **Auto-detection**: Automatically detects CSV delimiters and file encodings

## Installation

No additional dependencies required beyond Python's standard library.

```bash
# Clone or download the script
wget https://your-repo/dummy_data_generator.py
# or
curl -O https://your-repo/dummy_data_generator.py
```

## Usage

### Basic Usage

```bash
python dummy_data_generator.py input.csv output.csv
```

### Advanced Usage

```bash
# Use a seed for reproducible results
python dummy_data_generator.py data.csv dummy.csv --seed 42

# Exclude specific characters from modification
python dummy_data_generator.py data.csv dummy.csv --exclude "aeiou"

# Combine options
python dummy_data_generator.py data.csv dummy.csv --exclude "XYZ" --seed 123

# Auto-generate output filename
python dummy_data_generator.py input.csv
```

### Command Line Arguments

| Argument | Short | Description |
|----------|-------|-------------|
| `input_file` | | Input CSV file path (positional) |
| `output_file` | | Output CSV file path (positional) |
| `--input` | `-i` | Input CSV file path (alternative syntax) |
| `--output` | `-o` | Output CSV file path (alternative syntax) |
| `--seed` | `-s` | Random seed for reproducible results |
| `--exclude` | `-e` | Characters to exclude from modification |

## Examples

### Example 1: Basic Email Obfuscation

**Input CSV:**
```csv
Name,Email,Phone,Department
John Doe,john.doe@company.com,123-456-7890,Engineering
Jane Smith,jane.smith@company.com,098-765-4321,Marketing
```

**Command:**
```bash
python dummy_data_generator.py employees.csv dummy_employees.csv
```

**Output CSV:**
```csv
Name,Email,Phone,Department
Kpmi Fqr,kpmi.fqr@dpnqboz.com,789-012-3456,Fohjoffsjoh
Kbof Tnjui,kbof.tnjui@dpnqboz.com,543-210-9876,Nbslfujoh
```

### Example 2: Preserving Vowels

**Command:**
```bash
python dummy_data_generator.py employees.csv dummy_employees.csv --exclude "aeiouAEIOU"
```

**Output CSV:**
```csv
Name,Email,Phone,Department
Komi Foe,komi.foe@comoboz.com,789-012-3456,Engineering
Kane Smith,kane.smith@comoboz.com,543-210-9876,Marketing
```

### Example 3: Financial Data

**Input CSV:**
```csv
Account,Amount,Date,Description
ACC-12345,$1,250.00,2024-01-15,Payment received
ACC-67890,$850.75,2024-01-16,Service charge
```

**Output CSV:**
```csv
Account,Amount,Date,Description
ACC-78901,$3,847.22,7890-23-45,Payment received
ACC-23456,$174.31,7890-23-67,Service charge
```

## Character Transformation Rules

| Original Type | Action | Example |
|---------------|--------|---------|
| Lowercase (a-z) | **Randomized** | `john` → `kpmi` |
| Uppercase (A-Z) | **Randomized** | `JOHN` → `KPMI` |
| Digits (0-9) | **Randomized** | `1234` → `7890` |
| Special characters | **Preserved** | `@.-_/` → `@.-_/` |
| Spaces | **Preserved** | ` ` → ` ` |
| Excluded chars | **Preserved** | `a` → `a` (if excluded) |

## Why Special Characters Are Preserved

Special characters typically represent:
- **Structure**: `@` in emails, `.` in domains, `-` in phone numbers
- **Formatting**: Currency symbols `, decimal points `.`, separators `,`
- **Delimiters**: Forward slashes `/` in dates, colons `:` in times
- **Punctuation**: Periods, commas, parentheses in natural text

Preserving these maintains data format while still obfuscating the actual sensitive content (names, numbers, text).

## Use Cases

- **Testing**: Create realistic test datasets without exposing sensitive data
- **Development**: Generate sample data that maintains production data structure
- **Demos**: Show applications with realistic-looking data that isn't real
- **Privacy**: Share dataset structures without compromising actual information
- **QA**: Test data processing pipelines with obfuscated data
- **Training**: Provide safe datasets for training purposes

## Excel Compatibility

The script includes several Excel-friendly features:
- UTF-8 with BOM encoding for proper character display
- Robust delimiter detection and standardized comma output
- Proper CSV quoting and line termination
- Empty row handling to prevent import issues
- Multiple encoding support (UTF-8, Latin-1, CP1252)

## Requirements

- Python 3.6 or higher
- No external dependencies (uses only standard library)

## Security Notes

This tool is designed for creating test data and obfuscating sensitive information. While it effectively randomizes letters and numbers, consider your specific security requirements:

- **Preserved elements**: Special characters, formatting, and structure remain intact
- **Pattern preservation**: Email formats, phone patterns, etc. are maintained
- **Reproducibility**: Using the same seed produces identical results
- **Not cryptographically secure**: Uses Python's `random` module, not `secrets`

For highly sensitive data requiring cryptographic security, consider additional measures.
