#!/bin/python3
#password check garam hai ta

import re

# ===== Colors =====
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
RESET = "\033[0m"

while True:
    print(CYAN + "\n ------ PASSWORD CHECKER MENU -----" + RESET)
    print("1. Check Password Strength")
    print("2. Exit")

    choice = input(YELLOW + "\nEnter your choice (1/2): " + RESET)

    if choice == "1":
        password = input(CYAN + "\nEnter a password to check: " + RESET)

        score = 0
        max_score = 6
        suggestions = []

        # Length scoring 
        if len(password) >= 8:
            score += 1
        else:
            suggestions.append("Use at least 8 characters.")

        if len(password) >= 12:
            score += 1
        else:
            suggestions.append("Use 12 or more characters for strong security.")

        # ------ Character type scoring -----
        if re.search(r"[a-z]", password):
            score += 1
        else:
            suggestions.append("Add lowercase letters (a-z).")

        if re.search(r"[A-Z]", password):
            score += 1
        else:
            suggestions.append("Add uppercase letters (A-Z).")

        if re.search(r"[0-9]", password):
            score += 1
        else:
            suggestions.append("Add numbers (0-9).")

        if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            score += 1
        else:
            suggestions.append("Add special characters (!@#$%^&*).")

        # ===== Strength Percentage =====
        percentage = int((score / max_score) * 100)
        bar_length = percentage // 10
        bar = "█" * bar_length + "-" * (10 - bar_length)

        print(CYAN + "\nPassword Strength Meter:" + RESET)
        print(YELLOW + f"[{bar}] {percentage}%" + RESET)

        # ===== Strength Category =====
        if percentage <= 30:
            print(RED + "Weak Password!" + RESET)
        elif percentage <= 60:
            print(YELLOW + "Moderate Password." + RESET)
        else:
            print(GREEN + "Strong Password!" + RESET)

        # ===== Suggestions =====
        print(CYAN + "\nSuggestions to Improve Your Password:" + RESET)

        if len(suggestions) == 0:
            print(GREEN + "Your password is strong. No suggestions needed!" + RESET)
        else:
            for s in suggestions:
                print(RED + "• " + s + RESET)

    elif choice == "2":
        print(GREEN + "\nExiting program. Goodbye!" + RESET)
        break

    else:
        print(RED + "\nInvalid choice! Please enter 1 or 2." + RESET)

