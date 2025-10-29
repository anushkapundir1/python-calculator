def add(a,b): return a+b
def subtract(a,b): return a-b
def multiply(a,b): return a*b
def divide(a,b):
    if b!=0:
        return a/b
    else:
        return "Error: Division by zero"
def power(a,b): return a**b
def sqrt(a):
    if a>=0:
        return a**0.5
    else:
        return "Error: Square root of negative number"
def factorial(n):
    if n<0:
        return "Error: Factorial of negative number"
    elif n==0 or n==1:
        return 1
    else:
        result=1
        for i in range(2,n+1):
            result*=i
        return result
def mod(a,b):
    if b!=0:
        return a%b
    else:
        return "Error: Modulus by zero"
print ("Simple Calculator:")

num1=float(input("Enter first number: "))
num2=float(input("Enter second number: "))

print("Select operation:")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
print("5.Power")
print("6.Square Root")
print("7.Factorial")
print("8.Modulus")

choice=input("Enter choice(1/2/3/4/5/6/7/8): ") 

if choice in ['1','2','3','4','5','8']:
    if choice=='1':
        print(num1,"+",num2,"=",add(num1,num2))
    elif choice=='2':
        print(num1,"-",num2,"=",subtract(num1,num2))
    elif choice=='3':
        print(num1,"*",num2,"=",multiply(num1,num2))
    elif choice=='4':
        print(num1,"/",num2,"=",divide(num1,num2))
    elif choice=='5':
        print(num1,"^",num2,"=",power(num1,num2))
    elif choice=='8':
        print(num1,"%",num2,"=",mod(num1,num2))
elif choice in ['6','7']:
    if choice=='6':
        print("Square root of",num1,"=",sqrt(num1))
        print("Square root of",num2,"=",sqrt(num2))
    elif choice=='7':
        print("Factorial of",int(num1),"=",factorial(int(num1)))
        print("Factorial of",int(num2),"=",factorial(int(num2)))
else:
    print("Invalid input")