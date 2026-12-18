
# YuvaIntern Task 2
# Python Strings and String Methods

name = "  sai skandan  "

print("Original:", name)
print("Uppercase:", name.upper())
print("Lowercase:", name.lower())
print("Title Case:", name.title())
print("Without Spaces:", name.strip())
print("Replace:", name.replace("sai", "naga"))
print("Split:", name.split())
print("Length:", len(name))

# String concatenation
first_name = "Sai"
last_name = "Skandan"

full_name = first_name + " " + last_name

print("Full Name:", full_name)

# String formatting
age = 17
course = "AIML"

print(f"My name is {full_name}, I am {age} years old and studying {course}.")
