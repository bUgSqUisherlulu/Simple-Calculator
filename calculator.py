global result
def add(x,y):
    result =x +y
    return result
def subtract(x,y):
    result =x -y
    return result
def multiply(x,y):
    result =x *y
    return result
def divide(x,y):
    result =x /y
    return result
op=input("Enter operation +,-,*,/: ")
num1=int(input("Enter first number: "))
num2=int(input("Enter second number: "))
if op=='+':
    result=add(num1,num2)
   
elif op=='-':
   result=subtract(num1,num2)
elif op=='*':
    result=multiply(num1,num2)
elif op=='/':
   result=divide(num1,num2)
print("The result is:",result)