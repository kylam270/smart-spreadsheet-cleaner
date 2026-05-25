import pandas as pd
from cleaner import clean_data
from validator import validate_data

print("Running tests...\n")

def test_empty_rows_removed():
    df = pd.DataFrame({
        "name": ["Alice", None, "Bob"],
        "amount": [100, None, 200]
    })
    df_clean, log = clean_data(df)
    assert len(df_clean) == 2, "Empty row should have been removed"
    print("✅ Test 1 passed: empty rows are removed correctly")

def test_duplicates_removed():
    df = pd.DataFrame({
        "name": ["Alice", "Alice", "Bob"],
        "amount": [100, 100, 200]
    })
    df_clean, log = clean_data(df)
    assert len(df_clean) == 2, "Duplicate row should have been removed"
    print("✅ Test 2 passed: duplicate rows are removed correctly")

def test_validation_catches_bad_email():
    df = pd.DataFrame({
        "name": ["Alice", "Bob"],
        "email": ["alice@email.com", "notanemail"],
        "amount": [100, 200]
    })
    issues = validate_data(df)
    assert any("notanemail" in issue for issue in issues), "Bad email should be flagged"
    print("✅ Test 3 passed: invalid emails are caught correctly")

test_empty_rows_removed()
test_duplicates_removed()
test_validation_catches_bad_email()

print("\nAll tests passed!")