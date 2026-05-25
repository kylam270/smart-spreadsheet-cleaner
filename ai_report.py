import anthropic
import os
from dotenv import load_dotenv

load_dotenv()

def generate_report(row_count, column_names, cleaning_log, issues):
    api_key = os.getenv("ANTHROPIC_API_KEY")

    if not api_key:
        print("Error: API key not found. Please check your .env file.")
        return None

    if cleaning_log:
        cleaning_text = "\n".join(f"- {action}" for action in cleaning_log)
    else:
        cleaning_text = "- No cleaning actions were required"

    if issues:
        issues_text = "\n".join(f"- {issue}" for issue in issues)
        issues_count = len(issues)
    else:
        issues_text = "- No issues found"
        issues_count = 0

    columns_text = ", ".join(column_names)

    prompt = f"""You are a senior data quality analyst writing a report for a non-technical manager.

A Python tool has automatically cleaned and validated a spreadsheet. Here is the full detail of what was found:

DATASET OVERVIEW:
- Total rows after cleaning: {row_count}
- Columns in the dataset: {columns_text}

CLEANING ACTIONS TAKEN AUTOMATICALLY:
{cleaning_text}

VALIDATION ISSUES REQUIRING HUMAN ATTENTION:
{issues_text}
Total issues found: {issues_count}

Please write a professional data quality report covering these four sections:

1. OVERVIEW — briefly describe what the dataset contains based on the column names
2. WHAT WAS FIXED — explain in plain English what the automated cleaning did
3. WHAT NEEDS ATTENTION — explain each remaining issue clearly so a non-technical person understands what to do
4. DATA QUALITY RATING — give a rating out of 10 with a one sentence justification

Important: write in short, clear paragraphs. No bullet points. Professional but easy to understand.
Address the report as if writing to a line manager who will use this data for financial reporting."""

    try:
        client = anthropic.Anthropic(api_key=api_key)

        message = client.messages.create(
            model="claude-sonnet-4-5",
            max_tokens=1000,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        report = message.content[0].text
        return report

    except anthropic.AuthenticationError:
        print("Error: Your API key is invalid or expired.")
        print("Please check your .env file and make sure the key is correct.")
        return None

    except anthropic.RateLimitError:
        print("Error: API rate limit reached.")
        print("Please wait a moment and try again.")
        return None

    except anthropic.APIConnectionError:
        print("Error: Could not connect to the Claude API.")
        print("Please check your internet connection and try again.")
        return None

    except Exception as e:
        print(f"Error: Something went wrong generating the report. {e}")
        return None