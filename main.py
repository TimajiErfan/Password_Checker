# Get password from user
password = input("Enter your password please: ")

# Create variables
simple_passwords = ["123456", "qwerty", "password"]
special_chars = "!@#$%^&*+=-"

score = 0
has_upper = False
has_lower = False
has_digit = False
has_special = False
has_space = False

# Check length
if len(password) < 6:
    print("Your password is weak (too short).")
    exit()
elif len(password) >= 8:
    score += 1
    print(f"Your new score is {score}.")

# Loop on user password
for char in password:
    if char.isupper():
        has_upper = True
    if char.islower():
        has_lower = True
    if char.isdigit():
        has_digit = True
    if char.isspace():
        has_space = True
    if char in special_chars:
        has_special = True

# Update score based on flags
if has_upper:
    score += 1
    print(f"Your new score is {score}.")

if has_lower:
    score += 1
    print(f"Your new score is {score}.")

if has_digit:
    score += 1
    print(f"Your new score is {score}.")

if has_special:
    score += 1
    print(f"Your new score is {score}.")

if has_space:
    score -= 1
    print(f"Your new score is {score}.")

# Check simple/common passwords
if password.lower() in simple_passwords:
    score -= 2
    print("Your password is weak (too common).")
    exit()


# Check score user

if score <= 2:
    print("Your score is too low.")

elif 3 <= score <= 4:
    print("Your score is medium.")

elif score >= 5:
    print("Your score is strong.")


