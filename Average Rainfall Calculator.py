# Part 1: Average Rainfall Calculator
# Ayefoumi Adoukonou
#

def get_positive_int(prompt):
    """Prompt until the user enters a positive integer."""
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("  Input cannot be empty. Please try again.")
            continue
        try:
            value = int(raw)
        except ValueError:
            print(f"  '{raw}' is not a valid whole number. Please enter a positive integer.")
            continue
        if value <= 0:
            print("  Value must be greater than zero. Please try again.")
            continue
        return value


def get_non_negative_float(prompt):
    """Prompt until the user enters a non-negative number (rainfall cannot be negative)."""
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("  Input cannot be empty. Please try again.")
            continue
        try:
            value = float(raw)
        except ValueError:
            print(f"  '{raw}' is not a valid number. Please enter a numeric value (e.g., 3.5).")
            continue
        if value < 0:
            print("  Rainfall cannot be negative. Please enter 0 or a positive value.")
            continue
        return value


MONTH_NAMES = [
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
]


def collect_rainfall(num_years):
    """Collect monthly rainfall data across all years using nested loops."""
    total_rainfall = 0.0

    for year in range(1, num_years + 1):
        print(f"\n  --- Year {year} ---")
        for month_index in range(12):
            month_name = MONTH_NAMES[month_index]
            rainfall = get_non_negative_float(
                f"    {month_name} rainfall (inches): "
            )
            total_rainfall += rainfall

    return total_rainfall


def display_summary(num_years, total_rainfall):
    """Compute and display the rainfall summary."""
    total_months = num_years * 12
    average = total_rainfall / total_months

    separator = "-" * 40
    print(f"\n{separator}")
    print("  RAINFALL SUMMARY")
    print(separator)
    print(f"  Years recorded   : {num_years}")
    print(f"  Months recorded  : {total_months}")
    print(f"  Total rainfall   : {total_rainfall:.2f} inches")
    print(f"  Monthly average  : {average:.2f} inches")
    print(separator)


def main():
    print("=" * 40)
    print("   Average Rainfall Calculator")
    print("=" * 40)

    num_years = get_positive_int("\nHow many years of data will you enter? ")
    total_rainfall = collect_rainfall(num_years)
    display_summary(num_years, total_rainfall)


if __name__ == "__main__":
    main()
