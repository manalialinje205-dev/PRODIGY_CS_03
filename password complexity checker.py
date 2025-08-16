import re

def assess_password_strength(password):
    # Checking criteria
    has_numbers = any(char.isdigit() for char in password)
    has_upper_case = any(char.isupper() for char in password)
    has_lower_case = any(char.islower() for char in password)
    length_requirement = len(password) >= 8
    has_special_characters = bool(re.search(r"[!@#$%^&*(),.?\":{}|<>]", password))

    # Count the number of criteria meets
    criteria_meets = sum([has_numbers, has_upper_case, has_lower_case, length_requirement, has_special_characters])

    # Determine password strength based on criteria meets
    if criteria_meets == 5:
        return "Password Strength Level: Very Strong (All criteria are met)."
    elif criteria_meets == 4:
        return "Password Strength Level: Strong (4 out of 5 criteria are met)."
    elif criteria_meets == 3:
        return "Password Strength Level: Moderate (3 out of 5 criteria are met)."
    else:
        return "Password Strength Level: Weak (Less than 3 criteria are met)."

def main():
    print("---------------- Password Complexity Checking Tool -----------------")
    print("Here are some quick tips for creating a secure password:")
    tips = [
        "1. Length: Aim for at least more than 8 characters.",
        "2. Mix Characters: Use a combination of uppercase, lowercase, numbers, and symbols.",
        "3. No Personal Info: don't using names, birthdays, or personal details.",
        "4. Unique for Each Account: Don't use same passwords across multiple accounts.",
        "5. Enable 2FA: Use Two-Factor Authentication where possible.",
        "6. Be careful while entering passwords on suspicious sites.",
    ]
    for tip in tips:
        print(tip)

    # Get user input for the password (visible to the user)
    password_input = input("\nEnter the password: ")

    # Masked password for display
    if len(password_input) > 2:
        masked_password = password_input[0] + '#' * (len(password_input) - 2) + password_input[-1]
    else:
        masked_password = password_input

    # Assess the password strength
    result = assess_password_strength(password_input)

    # Display the masked password and strength result
    print("\nEntered Password: {}".format(masked_password))
    print("")
    print(result)

if __name__ == "__main__":
    main()
