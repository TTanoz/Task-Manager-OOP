from datetime import datetime, date
DATE_TYPE = "%Y-%m-%d"

def safe_int_input(prompt, input_func = input) -> int:
    while True:
        try:
            val = int(input(prompt).strip())
            return val
        except ValueError:
            print("❌ Please enter a valid number.")

def parse_csv(text) -> list[str]:
    if not text:
        return []
    return [item.strip() for item in text.split(",") if item.strip()]


def safe_date_input(prompt) -> str | None:
    while True:
        input_date = input(prompt).strip()
        if input_date == "":
            return None  # optional skip
        try:
            datetime.strptime(input_date, DATE_TYPE)
            return input_date
        except ValueError:
            print(f"❌ Invalid date. Please provide a valid date in format: {DATE_TYPE}")

def yes_no_input(prompt, input_func = input) -> bool:
    while True:
        choice = input(prompt + " (y/n): ").lower().strip()
        if choice == "y":
            return True
        elif choice == "n":
            return False
        else:
            print("❌ Please enter a valid letter(y/n).")

