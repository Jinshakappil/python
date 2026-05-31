import argparse
import secrets
import string
from typing import List

SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?/"


def generate_password(length: int, use_uppercase: bool = True, use_digits: bool = True, use_symbols: bool = True) -> str:
    """Create a secure random password."""
    groups: List[str] = [string.ascii_lowercase]

    if use_uppercase:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append(SYMBOLS)

    if not groups:
        raise ValueError("At least one character set must be selected.")

    if length < len(groups):
        raise ValueError(f"Length must be at least {len(groups)} for these options.")

    # Ensure at least one character from each selected group is present
    password_chars: List[str] = [secrets.choice(group) for group in groups]
    all_characters = "".join(groups)

    for _ in range(length - len(password_chars)):
        password_chars.append(secrets.choice(all_characters))

    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def ask_for_length(default: int = 12) -> int:
    """Prompt the user for password length with validation."""
    while True:
        user_input = input(f"Password length [{default}]: ").strip()
        if not user_input:
            return default
        try:
            length = int(user_input)
            if length <= 0:
                print("Please enter a positive integer.")
                continue
            return length
        except ValueError:
            print("Invalid input. Please enter a number (e.g., 16).")


def parse_args():
    parser = argparse.ArgumentParser(description="Generate secure random passwords.")
    parser.add_argument("-l", "--length", type=int, help="Password length")
    parser.add_argument("-c", "--count", type=int, default=1, help="How many passwords to create")
    parser.add_argument("--no-uppercase", action="store_true", help="Do not include uppercase letters")
    parser.add_argument("--no-digits", action="store_true", help="Do not include numbers")
    parser.add_argument("--no-symbols", action="store_true", help="Do not include symbols")
    return parser.parse_args()


def main():
    args = parse_args()

    try:
        if args.count < 1:
            raise ValueError("Count must be at least 1.")

        length = args.length if args.length is not None else ask_for_length()

        for number in range(args.count):
            password = generate_password(
                length,
                use_uppercase=not args.no_uppercase,
                use_digits=not args.no_digits,
                use_symbols=not args.no_symbols,
            )

            label = f"Password {number + 1}" if args.count > 1 else "Password"
            print(f"{label}: {password}")
    except ValueError as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()
