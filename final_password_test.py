# Starter Script: Secure User Authentication System

# function to check password length
import re


def check_length(password):
    """Check if the password meets the minimum length requirement:
    at least 12 characters long."""
    if len(password) >= 12:
        return True, "[✓] Good Password Length"
    return False, "[x] Password must be at least 12 characters long."

# function to check uppercase and lowercase letters
def check_case(password):
    """Check if the password contains both uppercase and lowercase letters."""
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)

    if has_upper and has_lower:
        return True, "[✓] Contains both uppercase and lowercase letters."
    return False, "[x] Password must contain both uppercase and lowercase letters."

# function to check for digits and special characters
def check_digits_special(password):
    """Check if the password contains at least one digit and one special character."""
    has_digit = re.search(r'\d', password) is not None
    has_special = re.search(r'\W', password) is not None

    if has_digit and has_special:
        return True, "[✓] Contains both digits and special characters."
    return False, "[x] Password must contain at least one digit and one special character."

# function to check for common passwords
def check_common_passwords(password):
    """Check if the password is a common password."""
    common_passwords = ["password", "123456", "qwerty", "abc123", "letmein", "monkey", "dragon", "111111", "baseball", "iloveyou"]
    if password.lower() in common_passwords:
        return False, "[x] Password is too common. Please choose a more unique password."
    return True, "[✓] Not a common password."

# function to evaluate password strength and provide recommendations
def check_password_strength(password):
    """Function to evaluate password strength and return recommendations."""
    # call the individual check functions and collect their results
    results = [
        check_length(password),
        check_case(password),
        check_digits_special(password),
        check_common_passwords(password)
    ]

    if all(ok for ok, _ in results):
        return True, "\nStrong Password! [✓]"
    # If any check fails, return the corresponding messages in bulleted list format
    else:
        failed_msgs = "\n".join([f"- {msg}" for ok, msg in results if not ok])
        return False, f"\nWeak Password!. Recommendations:\n{failed_msgs}"

# main function execution
if __name__ == "__main__":
    # prompt the user to enter a password
    while True:
        user_password = input("Enter your password: ").strip()
        if user_password:
            break
        else:
            print("Password cannot be empty. Please try again.")

    # Step 6: Call the function and display the results following the results
    is_strong, message = check_password_strength(user_password)
    print(message)