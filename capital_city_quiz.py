# Defining variables

can_capital = "1. Ottawa"
us_capital = "2. Washington, D.C."
mex_capital = "3. Mexico City"
aus_capital = "4. Canberra"
jp_capital = "5. Tokyo"
score = 0
right_ans = [can_capital, us_capital, mex_capital, aus_capital, jp_capital]
wrong_ans = []

# Intro

print ("Capital city quiz!\nAnswer the next 5 questions to prove you're smarter than a 5th grader:")

# Checking inputs vs answers

can_input = input("1. What is Canada's capital city? ").strip().title()
if can_input == "Ottawa":
    print ("Correct!")
    score += 1
else:
    print ("Incorrect")
    wrong_ans.append("1. " + can_input)

us_input = input("2. What is the USA's capital city? ").strip().title()
if us_input == "Washington, D.C." or us_input == "Washington D.C.":
    print ("Correct!")
    score += 1
else:
    print ("Incorrect")
    wrong_ans.append("2. " + us_input)

mex_input = input("3. What is Mexico's capital city? ").strip().title()
if mex_input == "Mexico City":
    print ("Correct!")
    score += 1
else:
    print ("Incorrect")
    wrong_ans.append("3. " + mex_input)

aus_input = input("4. What is Australia's capital city? ").strip().title()
if aus_input == "Canberra":
    print ("Correct!")
    score += 1
else:
    print ("Incorrect")
    wrong_ans.append("4. " + aus_input)

jp_input = input("5. What is Japan's capital city? ").strip().title()
if jp_input == "Tokyo":
    print ("Correct!")
    score += 1
else:
    print ("Incorrect")
    wrong_ans.append("5. " + jp_input)

# Announcing score

print (f"Your score is {score}/5.")

# Giving the answers if there are wrong answers

if wrong_ans != []:
    print (f"Review:")

    print ("Wrong answers you got ->")
    for a in wrong_ans:
        print(f"{a};")

    print ("The right answers ->")
    for a in wrong_ans:
        for b in right_ans:
            if wrong_ans[wrong_ans.index(a)][0] == right_ans[right_ans.index(b)][0]:
                print(b)