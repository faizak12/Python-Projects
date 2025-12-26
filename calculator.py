print("""
+addition
subtraction
* multiplication
/ division
""")
num1=int(input("enter num1"))
num2=int(input("enter num2"))
opr=input("enter opr..(+,-,/,*,%,**)")
if opr=="+":
    print(num1+num2)
elif opr=="-":
    print(num1-num2)
elif opr=="/":
    print(num1/num2)
elif opr=="*":
    print(num1*num2)
elif opr=="%":
    print(num1%num2)
elif opr=="**":
    print(num1**num2)
else:
    print("invalid operator")
#     #in if condition else part will run only for that particular if
# print("""
#   +addition
#   -subtraction
#   * multiplication
#   / division
#   """)
# num1 = int(input("enter num1"))
# num2 = int(input("enter num2"))
# opr = input("enter opr..(+,-,/,*)")
# if opr == "+":
#     print(num1 + num2)
# if opr == "-":
#     print(num1 - num2)
# if opr == "/":
#     print(num1 / num2)
# if opr == "*":
#     print(num1 * num2)
# else:
#     print("invalid operator")
# #for solving this use   logical operator and that is AND
# print("""
#   +addition
#   -subtraction
#   * multiplication
#   / division
#   """)
# num1 = int(input("enter num1"))
# num2 = int(input("enter num2"))
# opr = input("enter opr..(+,-,/,*)")
# if opr == "+":
#     print(num1 + num2)
# if opr == "-":
#     print(num1 - num2)
# if opr == "/":
#     print(num1 / num2)
# if opr == "*":
#     print(num1 * num2)
# if opr!="=" and opr!="/" and opr!="*" and opr!="-":
#     print("invalid operator")
#     #after that is give correct result
#