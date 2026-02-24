first_number = int(input("enter number:"))
second_number = int(input("enter number:"))
operation = input("oprtaion:")
result = 0

if operation == '/':
    if second_number > 0:
        result = first_number/second_number
    else:
        print("division of zero can not be performed.")
elif operation == '*':
    result = first_number*second_number
elif operation == '-':
    result = first_number - second_number
elif operation == '+':
    result = first_number + second_number
else:
    print("opeartion can not be performed ")

print("Result:",result)
if result > 0 :
    print("Positive")
elif result == 0 :
    print("Zero")
else:
    print("Negative")
