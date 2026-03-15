# Simple Sign Up simulation

print("Intramurals SY 2025-2026")
print("=== Create Account ===")

# Ask for name
name = input("Enter your Name: ")

# Ask for password
password = input("Enter your Password (must be at least 8 characters): ")

# Check password length
if len(password) < 8:
    print("Password must be at least 8 characters long.")
else:
    print("Account created. You may now log in using your credentials.")