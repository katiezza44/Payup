# Create a function called register_student() that:
# Accepts the student's name and age.
# Prints the student's details.

def register_student() :
    register_student = input("Please enter your name.")
    age = int(input("Please enter your age."))
    print(f"Name: {register_student}, Age: {age}")

# 2. Calculate total score
# Create a function called calculate_total() that:
# Accepts three subject scores: Mathematics, English and Science.
# Calculates and returns the total score.
def calculate_total(mathematic, english, science):
    return mathematic + english + science 
results = calculate_total(43,50,39)
print(results)

# 3. Calculate average
# Create a function called calculate_average() that:
# Accepts the total score.
# Calculates and returns the average.
def calculate_average(results):
    return results / 3 
average = calculate_average(132)
print(average) 


# 4. Determine grade
# Create a function called get_grade() that:
# Accepts the average score.
# Returns the appropriate grade using these conditions:

def get_grade(average):
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "c"
    elif average >= 40:
        return "D" 
    else :
        return "F"

results = get_grade(70)

print(results)  