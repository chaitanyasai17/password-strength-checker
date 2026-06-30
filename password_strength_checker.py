"""
Password Strength Checker
--------------------------
Evaluates the strength of a password based on:
  - Length
  - Use of uppercase letters
  - Use of lowercase letters
  - Use of numbers
  - Use of special characters

Classifies the password as Weak, Moderate, or Strong and gives
clear feedback on how to improve it.
"""

import re


def check_password_strength(password: str):
    """
    Evaluate a password and return:
      - score (int)
      - strength label (str)
      - list of feedback messages (list[str])
    """
    feedback = []
    score = 0

    # 1. Length check
    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long (12+ is better).")

    # 2. Uppercase letters
    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter (A-Z).")

    # 3. Lowercase letters
    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter (a-z).")

    # 4. Numbers
    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add at least one number (0-9).")

    # 5. Special characters
    if re.search(r"[!@#$%^&*(),.?\":{}|<>_\-+=\[\];'`~/\\]", password):
        score += 1
    else:
        feedback.append("Add at least one special character (e.g. !@#$%^&*).")

    # 6. Bonus checks
    if re.search(r"(.)\1{2,}", password):
        score -= 1
        feedback.append("Avoid repeating the same character 3+ times in a row.")

    common_passwords = {"password", "123456", "12345678", "qwerty", "abc123", "letmein"}
    if password.lower() in common_passwords:
        score = 0
        feedback.append("This password is too common. Choose something unique.")

    # Clamp score
    score = max(0, min(score, 6))

    # Classification
    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Moderate"
    else:
        strength = "Strong"

    if not feedback:
        feedback.append("Great job! Your password meets all the recommended criteria.")

    return score, strength, feedback


def print_strength_bar(score, max_score=6):
    filled = "█" * score
    empty = "░" * (max_score - score)
    print(f"Strength: [{filled}{empty}] {score}/{max_score}")


def main():
    print("=" * 50)
    print("        PASSWORD STRENGTH CHECKER")
    print("=" * 50)

    while True:
        password = input("\nEnter a password to check (or 'q' to quit): ")
        if password.lower() == "q":
            print("Goodbye!")
            break

        score, strength, feedback = check_password_strength(password)

        print(f"\nClassification: {strength}")
        print_strength_bar(score)
        print("\nFeedback:")
        for tip in feedback:
            print(f"  - {tip}")


if __name__ == "__main__":
    main()
