#!/usr/bin/env python3
"""password-strength-checker.py - scores a password against basic rules.

The password is typed hidden and is never stored or printed.

Usage:
    python3 password-strength-checker.py
"""

import getpass

MIN_LENGTH = 12

# Tiny sample list; real tools check against millions of leaked passwords
COMMON_PASSWORDS = {
    "password", "password1", "123456", "12345678", "123456789",
    "qwerty", "qwerty123", "letmein", "welcome", "admin",
    "iloveyou", "abc123", "monkey", "dragon",
}


def is_common(password):
    """True for common passwords and simple variations like Password123!"""
    lowered = password.lower()
    stripped = lowered.rstrip("0123456789!@#$%^&*")
    return lowered in COMMON_PASSWORDS or stripped in COMMON_PASSWORDS


def check_password_strength():
    password = getpass.getpass("Enter a password to analyze: ")
    print("\nAnalyzing password...\n")

    long_enough = len(password) >= MIN_LENGTH
    common = is_common(password)

    checks = [
        (f"At least {MIN_LENGTH} characters", long_enough,
         f"Use at least {MIN_LENGTH} characters."),
        ("Uppercase letter", any(c.isupper() for c in password),
         "Add an uppercase letter."),
        ("Lowercase letter", any(c.islower() for c in password),
         "Add a lowercase letter."),
        ("Number", any(c.isdigit() for c in password),
         "Add a number."),
        ("Symbol", any(not c.isalnum() for c in password),
         "Add a symbol."),
        ("Not a common password", not common,
         "Avoid common passwords and simple variations like Password123!"),
        ("Enough different characters", len(set(password)) >= 5,
         "Use a wider mix of characters, not repeats."),
    ]

    suggestions = []
    for label, passed, tip in checks:
        print(f"{'✅' if passed else '❌'} {label}")
        if not passed:
            suggestions.append(tip)

    score = sum(1 for _, passed, _ in checks if passed)
    total = len(checks)

    print("\nFinal Strength Rating:")
    print(f"Score: {score}/{total}")

    # Length and common-password failures cap the rating at Weak
    if not long_enough or common:
        print("⚠️ Weak")
    elif score == total:
        print("💪🏾 Strong")
    elif score >= total - 2:
        print("👍🏾 Medium")
    else:
        print("⚠️ Weak")

    if suggestions:
        print("\nSuggestions to improve your password:")
        for tip in suggestions:
            print("-", tip)


def main():
    while True:
        check_password_strength()
        again = input("\nCheck another? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
