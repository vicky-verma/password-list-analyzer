import re

COMMON_PASSWORDS = [
    "password", "123456", "admin", "welcome",
    "qwerty", "letmein", "abc123", "password123"
]

def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    if password.lower() not in COMMON_PASSWORDS:
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"

def analyze_passwords(file_name):
    weak = 0
    medium = 0
    strong = 0

    with open(file_name, "r") as file:
        passwords = file.readlines()

    print("\nPassword Strength Analysis")
    print("---------------------------")

    for pwd in passwords:
        pwd = pwd.strip()
        strength = check_strength(pwd)

        print(f"{pwd:15} -> {strength}")

        if strength == "Weak":
            weak += 1
        elif strength == "Medium":
            medium += 1
        else:
            strong += 1

    print("\nSummary")
    print("-------")
    print(f"Total Passwords : {len(passwords)}")
    print(f"Weak            : {weak}")
    print(f"Medium          : {medium}")
    print(f"Strong          : {strong}")

if __name__ == "__main__":
    analyze_passwords("passwords.txt")
