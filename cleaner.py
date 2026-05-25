import pandas as pd
import os
import re


def load_csv(filepath):
    if not os.path.exists(filepath):
        print(f"Error: Could not find the file '{filepath}'")
        print("Please check the filename and try again.")
        return None
    if not filepath.endswith(".csv"):
        print(f"Error: '{filepath}' does not appear to be a CSV file.")
        print("Please provide a file ending in .csv")
        return None
    try:
        df = pd.read_csv(filepath, encoding="utf-8")
    except UnicodeDecodeError:
        try:
            df = pd.read_csv(filepath, encoding="latin-1")
            print("Note: File loaded using latin-1 encoding (special characters detected)")
        except Exception as e:
            print(f"Error: Could not read the file. {e}")
            return None
    except pd.errors.EmptyDataError:
        print("Error: The file is empty. Please provide a CSV file with data in it.")
        return None
    except Exception as e:
        print(f"Error: Something went wrong loading the file. {e}")
        return None
    if df.empty:
        print("Error: The file contains no data rows.")
        return None
    print(f"File loaded successfully!")
    print(f"Rows: {len(df)}")
    print(f"Columns: {list(df.columns)}")
    print("\nFirst 5 rows:")
    print(df.head())
    return df


def remove_empty_rows(df, log):
    before = len(df)
    df = df.dropna(how="all")
    after = len(df)
    removed = before - after
    if removed > 0:
        log.append(f"Removed {removed} completely empty row(s)")
    print(f"Empty rows removed: {removed}")
    return df


def strip_whitespace(df, log):
    for column in df.columns:
        if df[column].dtype == object:
            df[column] = df[column].str.strip()
    df.columns = df.columns.str.strip()
    log.append("Stripped extra whitespace from all text columns and column names")
    print("Whitespace stripped from all text columns")
    return df


def standardise_columns(df, log):
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    log.append(f"Standardised column names to lowercase with underscores")
    print(f"Column names standardised: {list(df.columns)}")
    return df


def remove_duplicates(df, log):
    before = len(df)
    df = df.drop_duplicates()
    after = len(df)
    removed = before - after
    if removed > 0:
        log.append(f"Removed {removed} duplicate row(s)")
    print(f"Duplicate rows removed: {removed}")
    return df


def clean_special_characters(df, log):
    cleaned_count = 0
    for column in df.columns:
        if df[column].dtype == object:
            for i, value in enumerate(df[column]):
                if pd.isna(value):
                    continue
                cleaned = re.sub(r'[^\w\s\.\-@,]', '', str(value))
                if cleaned != str(value):
                    df.at[i, column] = cleaned
                    cleaned_count += 1
    if cleaned_count > 0:
        log.append(f"Removed special characters from {cleaned_count} cell(s)")
    print(f"Special character cells cleaned: {cleaned_count}")
    return df, log


def clean_data(df):
    print("\n--- Starting data clean ---")
    log = []
    df = remove_empty_rows(df, log)
    df = strip_whitespace(df, log)
    df = standardise_columns(df, log)
    df = remove_duplicates(df, log)
    df, log = clean_special_characters(df, log)
    print("--- Data clean complete ---\n")
    return df, log