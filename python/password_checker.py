def validate_password(password):
    if len(password) < 8:
        return False

    if len(password) > 16:
        return False

    if not any(char.isdigit() for char in password):
        return False

    if not any(char.isupper() for char in password):
        return False

    if not any(char.islower() for char in password):
        return False

    special_chars = "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~"
    if not any(char in special_chars for char in password):
        return False

    return True

def validate_password_with_reason(password):
    if len(password) < 8:
        return False, "Password must be at least 8 characters long"

    if len(password) > 16:
        return False, "Password must not exceed 16 characters"

    if not any(char.isdigit() for char in password):
        return False, "Password must contain at least one digit"

    if not any(char.isupper() for char in password):
        return False, "Password must contain at least one uppercase letter"

    if not any(char.islower() for char in password):
        return False, "Password must contain at least one lowercase letter"

    special_chars = "!@#$%^&*()-_=+[{]}\\|;:'\",<.>/?`~"
    if not any(char in special_chars for char in password):
        return False, "Password must contain at least one special character"

    return True, "Password is valid"
