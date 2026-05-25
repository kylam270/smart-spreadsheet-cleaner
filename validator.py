import pandas as pd
import re

def check_missing_values(df):
    issues = []
    for column in df.columns:
        missing = df[column].isna().sum()
        if missing > 0:
            issues.append(f"Column '{column}': {missing} missing value(s) found")
    return issues

def check_email_format(df):
    issues = []
    email_columns = [col for col in df.columns if "email" in col.lower()]
    for column in email_columns:
        for i, value in enumerate(df[column]):
            if pd.isna(value):
                continue
            if not re.match(r"[^@]+@[^@]+\.[^@]+", str(value)):
                issues.append(f"Column '{column}', row {i + 1}: Invalid email '{value}'")
    return issues

def check_numeric_columns(df):
    issues = []
    numeric_columns = [col for col in df.columns if any(
        word in col.lower() for word in ["amount", "price", "cost", "total", "qty", "quantity"]
    )]
    for column in numeric_columns:
        for i, value in enumerate(df[column]):
            if pd.isna(value):
                continue
            try:
                float(str(value).replace(",", ""))
            except ValueError:
                issues.append(f"Column '{column}', row {i + 1}: Expected a number but found '{value}'")
    return issues

def validate_data(df):
    print("\n--- Starting validation ---")
    all_issues = []

    all_issues += check_missing_values(df)
    all_issues += check_email_format(df)
    all_issues += check_numeric_columns(df)

    if all_issues:
        print(f"{len(all_issues)} issue(s) found:\n")
        for issue in all_issues:
            print(f"  ⚠️  {issue}")
    else:
        print("No issues found — data looks clean!")

    print("\n--- Validation complete ---\n")
    return all_issues