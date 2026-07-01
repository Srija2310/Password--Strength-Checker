import re

print("===== PASSWORD STRENGTH CHECKER =====")

password = input("Enter your password: ")

score = 0

# Length
if len(password) >= 8:
    score += 1

# Uppercase
if re.search(r"[A-Z]", password):
    score += 1

# Lowercase
if re.search(r"[a-z]", password):
    score += 1

# Number
if re.search(r"[0-9]", password):
    score += 1

# Special Character
if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1

print("\nPassword Analysis")
print("---------------------")

print("Length >= 8:", "Yes" if len(password) >= 8 else "No")
print("Uppercase:", "Yes" if re.search(r"[A-Z]", password) else "No")
print("Lowercase:", "Yes" if re.search(r"[a-z]", password) else "No")
print("Number:", "Yes" if re.search(r"[0-9]", password) else "No")
print("Special Character:", "Yes" if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password) else "No")

print("\nStrength:", end=" ")

if score == 5:
    print("Strong 💪")
elif score >= 3:
    print("Medium 👍")
else:
    print("Weak ⚠")