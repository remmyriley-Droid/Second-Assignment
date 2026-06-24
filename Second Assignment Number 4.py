def validate_credentials(username, password):
    results = {"username_valid": True, "password_valid": True, "errors": []}

    # Username checks
    if len(username) < 6:
        results["username_valid"] = False
        results["errors"].append("Username must be at least 6 characters.")

    if " " in username:
        results["username_valid"] = False
        results["errors"].append("Username must not contain spaces.")

    if not username[0].isalpha():
        results["username_valid"] = False
        results["errors"].append("Username must start with a letter.")

    # Password checks
    has_upper = False
    has_lower = False
    has_digit = False
    has_special = False
    special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"

    for char in password:
        if char.isupper():
            has_upper = True
        elif char.islower():
            has_lower = True
        elif char.isdigit():
            has_digit = True
        elif char in special_chars:
            has_special = True

    if len(password) < 8:
        results["password_valid"] = False
        results["errors"].append("Password must be at least 8 characters.")
    if not has_upper:
        results["password_valid"] = False
        results["errors"].append("Password must contain an uppercase letter.")
    if not has_lower:
        results["password_valid"] = False
        results["errors"].append("Password must contain a lowercase letter.")
    if not has_digit:
        results["password_valid"] = False
        results["errors"].append("Password must contain a digit.")
    if not has_special:
        results["password_valid"] = False
        results["errors"].append("Password must contain a special character.")

    results["overall_valid"] = results["username_valid"] and results["password_valid"]
    return results


def generate_suggestions(password):
    suggestions = []
    if len(password) < 8:
        suggestions.append("Make your password longer (at least 8 characters).")
    if password == password.lower():
        suggestions.append("Add at least one uppercase letter.")
    if password == password.upper():
        suggestions.append("Add at least one lowercase letter.")
    if password.isalpha():
        suggestions.append("Add at least one digit and one special character.")
    if not suggestions:
        suggestions.append("Your password looks strong!")
    return suggestions


# Test with 6 combinations
test_cases = [
    ("remmy93", "Password123!"),       # valid username, valid password
    ("1remmy", "weakpass"),            # invalid username (starts with digit), weak password
    ("re mmy", "Str0ng@Pass"),         # invalid username (has space)
    ("gideon_u", "alllowercase1!"),    # valid username, missing uppercase
    ("ab", "NoDigits!"),               # invalid username (too short), missing digit
    ("udochi_remmy", "S3cur3P@ssword"),# valid username, strong password
]

for i, (uname, pword) in enumerate(test_cases, 1):
    print(f"""Test Case {i}: username='{uname}', password='{pword}'""")
    result = validate_credentials(uname, pword)
    print("Result:", result)
    if not result["password_valid"]:
        print("Suggestions:", generate_suggestions(pword))