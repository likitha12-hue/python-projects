print("🎯 Welcome to the Python Quiz Game!")
print("Answer the following questions:\n")

score = 0

# Question 1
print("1. What is the output of 5 + 3?")
answer1 = input("Your answer: ")

if answer1 == "8":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is 8\n")

# Question 2
print("2. Which data type is used for decimal numbers?")
print("a) int")
print("b) float")
print("c) string")
answer2 = input("Your answer (a/b/c): ")

if answer2.lower() == "b":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is b) float\n")

# Question 3
print("3. What keyword is used to define a loop in Python?")
answer3 = input("Your answer: ")

if answer3.lower() == "for":
    print("Correct!\n")
    score += 1
else:
    print("Wrong! The correct answer is 'for'\n")

# Final Score
print("🎉 Quiz Completed!")
print("Your final score is:", score, "/ 3")