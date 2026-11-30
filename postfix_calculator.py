# A postfix (Reverse Polish Notation) calculator is a textbook example of a stack (LIFO) data structure in action.

# Consider the expression 10 2 4 + - 2 2 * *

# Steps required for this type of problem:
# 1. Get our input
# 2. Split it up
# 2.5. Find the length
# 3. If we see a number → push
# 4. If it’s not a number → pop() 2x → push result
# 5. peek to see the answer

# 1. gets input
entry = input("Enter input: ")

stack = []

# 2. by default it splits by spaces
inputs = entry.split()

# 2.5 number of entries
number = len(inputs)

# 3. & 4.
for i in range(number):
    if inputs[i] == "+":
        x = stack.pop()
        y = stack.pop()
        stack.append(y + x)

    elif inputs[i] == "-":
        x = stack.pop()
        y = stack.pop()
        stack.append(y - x)

    elif inputs[i] == "*": # "elif" makes sure that if one is false, check the next one; if we check everything then we use the final "else".
        x = stack.pop()
        y = stack.pop()
        stack.append(y * x)

    elif inputs[i] == "/": # elif connects all your checks into one single group, while if starts a completely separate group that forgets what already happened.
        x = stack.pop()
        y = stack.pop()
        stack.append(y / x)

    elif inputs[i] == "^":
        x = stack.pop()
        y = stack.pop()
        stack.append(y ** x)

    else:
        stack.append(float(inputs[i])) # converting the string input into a float

# 5. peek
print(stack[-1])