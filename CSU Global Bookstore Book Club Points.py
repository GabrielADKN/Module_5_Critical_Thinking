# Part 2: CSU Global Bookstore Book Club Points
# Ayefoumi Adoukonou | CSC500 | Module 5 Critical Thinking
#

POINTS_TIERS = {
    0: 0,
    2: 5,
    4: 15,
    6: 30,
}
TIER_MAX_THRESHOLD = 8    # 8 or more books always earns the top tier
TIER_MAX_POINTS    = 60
VALID_EXACT_COUNTS = sorted(POINTS_TIERS.keys())


def get_non_negative_int(prompt):
    """Prompt until the user enters a non-negative integer."""
    while True:
        raw = input(prompt).strip()
        if not raw:
            print("  Input cannot be empty. Please try again.")
            continue
        try:
            value = int(raw)
        except ValueError:
            print(f"  '{raw}' is not a valid whole number. Please enter 0 or a positive integer.")
            continue
        if value < 0:
            print("  Number of books cannot be negative. Please try again.")
            continue
        return value


def calculate_points(books):
    """
    Return the points earned for a given number of books purchased.
    Returns (points, is_qualifying) tuple.
    Qualifying counts: 0, 2, 4, 6, 8+
    """
    if books >= TIER_MAX_THRESHOLD:
        return TIER_MAX_POINTS, True
    if books in POINTS_TIERS:
        return POINTS_TIERS[books], True
    return 0, False


def display_result(books, points, is_qualifying):
    """Display the points result with a clear summary."""
    separator = "-" * 40
    print(f"\n{separator}")
    print("  BOOK CLUB POINTS SUMMARY")
    print(separator)
    print(f"  Books purchased  : {books}")

    if is_qualifying:
        print(f"  Points awarded   : {points}")
    else:
        valid_str = ", ".join(str(c) for c in VALID_EXACT_COUNTS) + f", or {TIER_MAX_THRESHOLD}+"
        print(f"  Points awarded   : 0")
        print(f"  Note: '{books}' is not a qualifying purchase count.")
        print(f"  Qualifying counts: {valid_str}")

    print(separator)


def ask_again():
    """Ask the user if they want to look up another count."""
    while True:
        answer = input("\nLook up another purchase count? (yes/no): ").strip().lower()
        if answer in ("yes", "y"):
            return True
        if answer in ("no", "n"):
            return False
        print("  Please enter 'yes' or 'no'.")


def main():
    print("=" * 40)
    print("  CSU Global Book Club Points Calculator")
    print("=" * 40)

    while True:
        books = get_non_negative_int("\nEnter the number of books purchased this month: ")
        points, is_qualifying = calculate_points(books)
        display_result(books, points, is_qualifying)

        if not ask_again():
            break

    print("\nThank you for using the Book Club Points Calculator!")


if __name__ == "__main__":
    main()
