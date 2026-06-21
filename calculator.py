'''x=float(input("enter the number 1: "))
y=float(input("enter the number 2: "))
print(f"The sum is: {round(x+y, 2):,}")
print(f"The division is: {x/y:.2f}")'''

def main():
    x=float(input("Enter first number: "))
   # y=float(input("Enter second number: "))
    print(f"the square of {x} is {square(x)}")

def square(number):
   return number*number

main()


      


