
## Development Roadmap

The following improvements are planned as the project evolves.

### Phase 1: Basic Password Validation

* [X] Minimum password length validation.
* [X] Uppercase and lowercase character validation.
* [X] Digit and special character validation.
* [X] Common-password detection.
* [X] Feedback and recommendations.
* [X] Command-line user input.
* [ ] Expand automated test coverage.

### Phase 2: Advanced Password Analysis

* [ ] Implement password entropy estimation.
* [ ] Introduce a larger dictionary of common passwords.
* [ ] Detect repeated characters and predictable sequences.
* [ ] Identify common dictionary words and predictable password patterns.
* [ ] Introduce a more comprehensive password-strength assessment.

### Phase 3: Secure Authentication Features

* [ ] Implement secure password hashing using Argon2id or bcrypt.
* [ ] Introduce unique salts for password hashing.
* [ ] Implement password verification.
* [ ] Explore authentication rate limiting.
* [ ] Investigate protection against brute-force attacks.

### Phase 4: Advanced Security Testing

* [ ] Expand unit testing using `<span>unittest</span>` and/or `<span>pytest</span>`.
* [ ] Introduce boundary-value testing.
* [ ] Test invalid and unexpected user inputs.
* [ ] Implement automated security test cases.
* [ ] Improve error handling and security reporting.

### Phase 5: Application Enhancement

* [ ] Support testing multiple passwords in one session.
* [ ] Develop a secure password generator.
* [ ] Integrate the Have I Been Pwned Pwned Passwords API using its k-anonymity approach.
* [ ] Explore account registration and authentication integration.
* [ ] Introduce secure database credential storage.
* [ ] Develop a more comprehensive security assessment report.
