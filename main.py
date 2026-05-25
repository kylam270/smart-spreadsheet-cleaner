import argparse
from cleaner import load_csv, clean_data
from validator import validate_data
from ai_report import generate_report
from file_handler import save_cleaned_csv, save_report

def main():
    parser = argparse.ArgumentParser(
        description="Smart Spreadsheet Cleaner — automatically clean and validate CSV data using AI"
    )

    parser.add_argument(
        "--file",
        type=str,
        required=True,
        help="Path to the CSV file you want to clean"
    )

    parser.add_argument(
        "--output",
        type=str,
        default="outputs",
        help="Folder where cleaned data and report will be saved (default: outputs)"
    )

    parser.add_argument(
        "--no-report",
        action="store_true",
        help="Skip the AI report generation and just clean and validate the data"
    )

    args = parser.parse_args()

    print(f"\nSmart Spreadsheet Cleaner")
    print(f"=========================")
    print(f"File: {args.file}")
    print(f"Output folder: {args.output}\n")

    df = load_csv(args.file)

    if df is not None:
        df_clean, cleaning_log = clean_data(df)
        issues = validate_data(df_clean)

        save_cleaned_csv(df_clean, output_folder=args.output)

        if not args.no_report:
            print("\nGenerating AI report...\n")
            report = generate_report(
                row_count=len(df_clean),
                column_names=list(df_clean.columns),
                cleaning_log=cleaning_log,
                issues=issues
            )

            if report:
                print("=== AI DATA QUALITY REPORT ===\n")
                print(report)
                print("\n==============================")
                save_report(report, output_folder=args.output)

        print(f"\nAll done! Files saved to: {args.output}/")

if __name__ == "__main__":
    main()