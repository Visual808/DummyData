#!/usr/bin/env python3
"""
CSV Dummy Data Generator

This script takes a CSV file and creates a dummy version by randomizing each character
while preserving character types (lowercase, uppercase, digits, special characters).
Spaces are preserved as-is.
"""

import csv
import random
import string
import argparse
import sys
from pathlib import Path


def randomize_character(char, excluded_chars=None):
    """
    Randomize a character while preserving its type.
    
    Args:
        char (str): Single character to randomize
        excluded_chars (set): Set of characters to exclude from modification
        
    Returns:
        str: Randomized character of the same type, or original if excluded or special character
    """
    if excluded_chars and char in excluded_chars:
        return char  # Keep excluded characters as-is
    elif char == ' ':
        return ' '  # Keep spaces as-is
    elif char.islower():
        return random.choice(string.ascii_lowercase)
    elif char.isupper():
        return random.choice(string.ascii_uppercase)
    elif char.isdigit():
        return random.choice(string.digits)
    else:
        # Keep special characters unchanged for simplicity and Excel compatibility
        return char


def randomize_string(text, excluded_chars=None):
    """
    Randomize all characters in a string while preserving character types.
    
    Args:
        text (str): String to randomize
        excluded_chars (set): Set of characters to exclude from modification
        
    Returns:
        str: Randomized string
    """
    if not isinstance(text, str):
        text = str(text)
    
    return ''.join(randomize_character(char, excluded_chars) for char in text)


def process_csv(input_file, output_file, seed=None, excluded_chars=None):
    """
    Process CSV file and create dummy data version.
    
    Args:
        input_file (str): Path to input CSV file
        output_file (str): Path to output CSV file
        seed (int, optional): Random seed for reproducible results
        excluded_chars (set): Set of characters to exclude from modification
    """
    if seed is not None:
        random.seed(seed)
    
    try:
        # Try to detect encoding
        encodings_to_try = ['utf-8', 'utf-8-sig', 'latin-1', 'cp1252']
        input_encoding = 'utf-8'
        
        for encoding in encodings_to_try:
            try:
                with open(input_file, 'r', encoding=encoding) as test_file:
                    test_file.read()
                input_encoding = encoding
                break
            except UnicodeDecodeError:
                continue
        
        with open(input_file, 'r', newline='', encoding=input_encoding) as infile:
            # Detect delimiter more robustly
            sample = infile.read(4096)  # Read more data for better detection
            infile.seek(0)
            
            delimiter = ','  # Default to comma
            try:
                sniffer = csv.Sniffer()
                delimiter = sniffer.sniff(sample, delimiters=',;\t|').delimiter
            except csv.Error:
                # If sniffer fails, try to detect manually
                if sample.count(';') > sample.count(','):
                    delimiter = ';'
                elif sample.count('\t') > sample.count(','):
                    delimiter = '\t'
            
            reader = csv.reader(infile, delimiter=delimiter)
            
            # Use Excel-compatible settings for output
            with open(output_file, 'w', newline='', encoding='utf-8-sig') as outfile:
                writer = csv.writer(outfile, delimiter=',', quoting=csv.QUOTE_MINIMAL, 
                                  lineterminator='\n')
                
                row_count = 0
                for row in reader:
                    # Skip empty rows
                    if not any(cell.strip() for cell in row):
                        continue
                        
                    # Randomize each cell in the row
                    dummy_row = [randomize_string(cell, excluded_chars) for cell in row]
                    writer.writerow(dummy_row)
                    row_count += 1
                
                print(f"✅ Successfully processed {row_count} rows")
                print(f"📄 Input file: {input_file} (encoding: {input_encoding})")
                print(f"📄 Output file: {output_file} (Excel-compatible UTF-8 with BOM)")
                if excluded_chars:
                    print(f"🚫 Excluded characters: {', '.join(sorted(excluded_chars))}")
                
    except FileNotFoundError:
        print(f"❌ Error: Input file '{input_file}' not found.")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Error processing file: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Generate dummy CSV data by randomizing characters while preserving types",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python dummy_data_generator.py input.csv output.csv
  python dummy_data_generator.py data.csv dummy_data.csv --seed 42
  python dummy_data_generator.py --input data.csv --output obfuscated.csv
  python dummy_data_generator.py data.csv dummy.csv --exclude "./-"
  python dummy_data_generator.py data.csv dummy.csv --exclude "@." --seed 123
        """
    )
    
    parser.add_argument('input_file', nargs='?', help='Input CSV file path')
    parser.add_argument('output_file', nargs='?', help='Output CSV file path')
    parser.add_argument('-i', '--input', help='Input CSV file path (alternative syntax)')
    parser.add_argument('-o', '--output', help='Output CSV file path (alternative syntax)')
    parser.add_argument('-s', '--seed', type=int, help='Random seed for reproducible results')
    parser.add_argument('-e', '--exclude', type=str, default='', 
                       help='Characters to exclude from modification (e.g., "./-" to exclude periods, slashes, and hyphens)')
    
    args = parser.parse_args()
    
    # Determine input and output files
    input_file = args.input_file or args.input
    output_file = args.output_file or args.output
    
    if not input_file:
        print("❌ Error: Input file is required")
        parser.print_help()
        sys.exit(1)
    
    if not output_file:
        # Generate output filename if not provided
        input_path = Path(input_file)
        output_file = str(input_path.parent / f"{input_path.stem}_dummy{input_path.suffix}")
        print(f"📝 No output file specified. Using: {output_file}")
    
    # Check if input file exists
    if not Path(input_file).exists():
        print(f"❌ Error: Input file '{input_file}' does not exist.")
        sys.exit(1)
    
    # Convert exclude string to set of characters
    excluded_chars = set(args.exclude) if args.exclude else None
    
    # Process the CSV
    process_csv(input_file, output_file, args.seed, excluded_chars)


if __name__ == "__main__":
    main()
