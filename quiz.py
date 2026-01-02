print("Welcome to my Quiz")
score = 0
print("Which is the biggest planet in the solar system?")
print("1.Jupiter\n2.Mercury\n3.Earth\n\n")
answer = input("Enter Your Answer:")

if answer == "1":
    print("Correct Answer")
    score = score+1
else:
    print("Incorrect")



print("Which planet has living beings?")
print("1.Saturn\n2.Neptune\n3.Earth\n\n")
answer = input("Enter Your Answer:")

if answer == "3":
    print("Correct Answer")
    score = score+1
else:
    print("Incorrect")

print("How many moons does Jupiter have?")
print("1.107\n2.67\n3.95\n\n")
answer = input("Enter Your Answer:")

if answer == "3":
    print("Correct Answer")
    score = score+1
else:
    print("Incorrect")

print("Score: ",score)
