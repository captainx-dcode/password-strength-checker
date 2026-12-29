
# Python Password Strength Checker

A Python-based password validation tool that evaluates password strength against predefined security requirements. The project demonstrates fundamental Python programming concepts and the implementation of basic password security controls.

## Project Overview

The Password Strength Checker is a command-line application designed to evaluate passwords before they are used in an account registration process.

It checks passwords against several predefined criteria, identifies weaknesses and provides recommendations to help users create stronger passwords.

The project was developed as a practical exercise in Python programming and cybersecurity, with a focus on authentication security and security automation.

### Project Objectives

- Validate passwords against predefined security requirements.
- Evaluate password length and character composition.
- Identify commonly used passwords.
- Provide actionable feedback when a password fails validation.
- Apply modular programming to simplify security checks and improve maintainability.
- Establish a foundation for developing more advanced password security features.

## Current Features

The current implementation provides the following functionality:

| Feature                      | Description                                                              |
| ---------------------------- | ------------------------------------------------------------------------ |
| Password length validation   | Checks whether a password contains at least 12 characters.               |
| Character case validation    | Checks for both uppercase and lowercase letters.                         |
| Digit validation             | Identifies whether the password contains at least one numeric character. |
| Special character validation | Uses regular expressions to identify non-word characters.                |
| Common password detection    | Compares passwords against a predefined list of commonly used passwords. |
| Security recommendations     | Identifies failed requirements and provides recommendations.             |
| Overall assessment           | Determines whether a password passes all implemented checks.             |
| Input validation             | Prevents users from submitting an empty password.                        |

## How It Works

The application follows a modular approach in which each password security requirement is implemented as an independent function.

The results are subsequently integrated into a central evaluation function, which determines whether the password satisfies all the implemented requirements.

### Development and Implementation Process

#### 1. Define the Scope and Requirements

The first step was identifying the functionality required from the password checker.

The application was designed to:

- Evaluate passwords before account creation.
- Check password length and character diversity.
- Identify common passwords.
- Provide recommendations when passwords fail validation.

#### 2. Implement Individual Validation Functions

Each security requirement was translated into a dedicated Python function.

**`check_length(password)`**

Checks whether the supplied password meets the minimum length requirement of 12 characters.

Returns a Boolean result and a corresponding feedback message.

**`check_case(password)`**

Evaluates the password for uppercase and lowercase letters.

Uses Python's `isupper()` and `islower()` string methods, together with `any()`, to determine whether both character types are present.

**`check_digits_special(password)`**

Checks for numeric and special characters.

Uses the `re.search()` function from Python's regular expression module:

- `\d` identifies numeric characters.
- `\W` identifies non-word characters.

The function returns a successful result only when both conditions are satisfied.

**`check_common_passwords(password)`**

Compares the supplied password against a predefined collection of commonly used passwords.

The comparison uses `lower()` to make matching case-insensitive.

**`check_password_strength(password)`**

Acts as the central evaluation function.

It calls the individual validation functions, collects their results in a list and uses `all()` to determine whether every security requirement has been satisfied.

When one or more checks fail, it extracts the corresponding feedback messages and presents them as recommendations.

#### 3. Implement User Input and Validation

The application uses Python's `input()` function to collect a password from the user.

A `while` loop ensures that an empty password cannot proceed to the evaluation stage.

#### 4. Integrate the Validation Functions

The individual functions are integrated into `check_password_strength()`.

Each function returns a tuple containing:

- A Boolean value indicating whether the requirement passed.
- A descriptive message explaining the result.

The collected results are evaluated to determine the overall password assessment.

#### 5. Generate Feedback and Recommendations

The application provides an overall assessment:

- **Strong Password:** All implemented security requirements are satisfied.
- **Weak Password:** One or more requirements have not been satisfied.

For weak passwords, the application displays specific recommendations corresponding to the failed checks.

*Note: The current implementation uses a pass/fail assessment rather than a numerical strength score.*

## Technologies and Concepts

**Programming language:** Python

**Libraries:**

- `re` — Regular expression operations for password character validation.

**Python concepts demonstrated:**

- Functions and modular programming.
- Conditional statements.
- Boolean logic.
- Lists and tuples.
- List comprehensions.
- Iteration using `for` and `while` loops.
- Built-in functions such as `any()` and `all()`.
- String methods such as `lower()`, `isupper()` and `islower()`.
- Regular expressions.
- User input and output handling.

## Installation and Usage

### Prerequisites

- Python 3.10 or later.
- Git (optional, for cloning the repository).

### Clone the repository

```bash
git clone https://github.com/captainx-dcode/password-strength-checker.git
cd password-strength-checker
```

### Run the application

```bash
python final_password_test.py
```

### Example execution

```text
Enter your password: SecurePass123!

Strong Password! [✓]
```

Example of a password that fails validation:

```text
Enter your password: Nta$3036

Weak Password!. Recommendations:
- [x] Password must be at least 12 characters long.
```

## Testing and Validation

Testing is an important part of verifying that the implemented password validation functions behave as expected.

The project includes automated unit tests using Python's built-in `unittest` framework.

The test cases cover:

- Passwords below the minimum length requirement.
- Passwords meeting the minimum length requirement.
- Passwords containing both uppercase and lowercase letters.
- Passwords missing either character case.
- Passwords containing digits and special characters.
- Passwords missing digits or special characters.
- Common password detection.
- Overall password evaluation.

### Run automated tests

```bash
python -m unittest discover -s tests -v
```

See the `tests/` directory for the test implementation.

### Manual testing

The application can also be tested using:

| Test scenario                              | Expected outcome              |
| ------------------------------------------ | ----------------------------- |
| Empty password                             | Rejected by input validation. |
| Password shorter than 12 characters        | Weak                          |
| Password without uppercase letters         | Weak                          |
| Password without lowercase letters         | Weak                          |
| Password without digits                    | Weak                          |
| Password without special characters        | Weak                          |
| Exact common password                      | Weak                          |
| Password satisfying all implemented checks | Strong                        |

## Security Considerations and Current Limitations

This project implements basic password validation, not a complete authentication system.

The following limitations are acknowledged:

1. Common-password detection currently relies on a small, predefined list.
2. Password variations and predictable combinations are not comprehensively detected.
3. The current implementation does not calculate password entropy.
4. It does not check passwords against known breached-password databases.
5. It does not implement password hashing or secure credential storage.
6. It does not provide authentication, account registration or brute-force protection.
7. Passing the implemented checks does not guarantee that a password is resistant to guessing or credential attacks.

The project is intended as a learning exercise and should not be used as the sole security control in a production authentication system.

## Development Roadmap

The following improvements are planned as the project evolves.

### Phase 1: Basic Password Validation

- [X] Minimum password length validation.
- [X] Uppercase and lowercase character validation.
- [X] Digit and special character validation.
- [X] Common-password detection.
- [X] Feedback and recommendations.
- [X] Command-line user input.
- [ ] Expand automated test coverage.

### Phase 2: Advanced Password Analysis

- [ ] Implement password entropy estimation.
- [ ] Introduce a larger dictionary of common passwords.
- [ ] Detect repeated characters and predictable sequences.
- [ ] Identify common dictionary words and predictable password patterns.
- [ ] Introduce a more comprehensive password-strength assessment.

### Phase 3: Secure Authentication Features

- [ ] Implement secure password hashing using Argon2id or bcrypt.
- [ ] Introduce unique salts for password hashing.
- [ ] Implement password verification.
- [ ] Explore authentication rate limiting.
- [ ] Investigate protection against brute-force attacks.

### Phase 4: Advanced Security Testing

- [ ] Expand unit testing using `unittest` and/or `pytest`.
- [ ] Introduce boundary-value testing.
- [ ] Test invalid and unexpected user inputs.
- [ ] Implement automated security test cases.
- [ ] Improve error handling and security reporting.

### Phase 5: Application Enhancement

- [ ] Support testing multiple passwords in one session.
- [ ] Develop a secure password generator using Python's `secrets` module.
- [ ] Integrate the Have I Been Pwned Pwned Passwords API using its k-anonymity approach to identify compromised passwords.
- [ ] Explore account registration and authentication integration.
- [ ] Introduce secure database credential storage using appropriate password-hashing techniques.
- [ ] Develop a more comprehensive password security assessment report.
- [ ] Implement configurable password policies to allow administrators to define and enforce password requirements.
- [ ] Introduce security audit logging to record password validation outcomes without exposing passwords or other sensitive information.
- [ ] Implement CI/CD using GitHub Actions to automatically execute unit tests whenever code is pushed or a pull request is submitted.

### Contributions and Feedback

This is an evolving learning project, and feedback from other developers and cybersecurity enthusiasts is welcome.

If you explore the repository, I would appreciate your suggestions on:

- Improving the password validation logic.
- Identifying potential security weaknesses.
- Improving the Python implementation.
- Expanding the automated test cases.
- Suggesting useful password security features.
- Improving the overall design and maintainability.

Feel free to open an issue or submit a pull request with your recommendations and contributions.

Constructive feedback is appreciated as I continue improving the project and expanding its security capabilities.

## Author

**Eugen Nyongesa**

GitHub: [@captainx-dcode](https://github.com/captainx-dcode)

---

*Built as a practical Python programming and cybersecurity learning project. Continuously improving through implementation, testing and community feedback.*
