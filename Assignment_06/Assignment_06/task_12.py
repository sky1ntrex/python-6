expression = input().replace(" ", "")

for i in range(1, len(expression)):
    if expression[i] in "+-*/":
        operator = expression[i]
        a = float(expression[:i])
        b = float(expression[i + 1:])
        break

if operator == "+":
    result = a + b
elif operator == "-":
    result = a - b
elif operator == "*":
    result = a * b
elif b == 0:
    print("Division by zero")
    raise SystemExit
else:
    result = a / b

if result.is_integer():
    print(int(result))
else:
    print(result)
