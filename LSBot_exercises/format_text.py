# Write a function named format_text that takes two arguments: a string and a
# boolean flag named use_uppercase. If use_uppercase is True, the function
# should return the string converted to all uppercase letters. If use_uppercase
# is False, it should return the string converted to all lowercase letters.
# You can solve this with an if/else statement or a ternary expression.

def format_text(text, use_uppercase):
    return text.upper() if use_uppercase else text.lower()

# Test Cases:
text = "Hello World"

# Convert to uppercase
print(format_text(text, True))
# Expected output: "HELLO WORLD"

# Convert to lowercase
print(format_text(text, False))
# Expected output: "hello world"

print(format_text("PYTHON", False))
# Expected output: "python"
