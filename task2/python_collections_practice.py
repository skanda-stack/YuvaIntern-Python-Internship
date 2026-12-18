
# YuvaIntern Task 2
# Python Collections

# 1. List
print("LIST")
fruits = ["Apple", "Mango", "Banana"]
fruits.append("Orange")
print("Fruits:", fruits)
print("First fruit:", fruits[0])

# 2. Tuple
print("\nTUPLE")
colors = ("Red", "Green", "Blue")
print("Colors:", colors)
print("First color:", colors[0])

# 3. Set
print("\nSET")
numbers = {10, 20, 20, 30, 40}
print("Numbers:", numbers)
numbers.add(50)
print("After adding:", numbers)

# 4. Dictionary
print("\nDICTIONARY")
student = {
    "name": "Sai Skandan",
    "age": 17,
    "course": "B.Tech AIML"
}

print("Student:", student)
print("Name:", student["name"])

student["age"] = 18
print("Updated Student:", student)
