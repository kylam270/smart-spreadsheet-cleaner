import os
from datetime import datetime

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d_%H-%M")

def save_cleaned_csv(df, output_folder="outputs"):
    try:
        os.makedirs(output_folder, exist_ok=True)
        timestamp = get_timestamp()
        filename = f"cleaned_output_{timestamp}.csv"
        filepath = os.path.join(output_folder, filename)
        df.to_csv(filepath, index=False)
        print(f"Cleaned data saved to: {filepath}")
        return filepath
    except Exception as e:
        print(f"Error: Could not save the cleaned CSV. {e}")
        return None

def save_report(report, output_folder="outputs"):
    try:
        os.makedirs(output_folder, exist_ok=True)
        timestamp = get_timestamp()
        filename = f"ai_report_{timestamp}.txt"
        filepath = os.path.join(output_folder, filename)
        with open(filepath, "w") as f:
            f.write("=== AI DATA QUALITY REPORT ===\n\n")
            f.write(report)
            f.write("\n\n==============================\n")
            f.write(f"\nGenerated: {datetime.now().strftime('%d %B %Y at %H:%M')}")
        print(f"AI report saved to: {filepath}")
        return filepath
    except Exception as e:
        print(f"Error: Could not save the report. {e}")
        return None