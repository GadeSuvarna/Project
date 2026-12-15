a=int(input("Enter a value:"))
b=int(input("Enter b value:"))
c=input("Enter Arithmetic operater:")
match c:
   case 'add':
       print("Result:",a+b)
   case 'subtract':
       print("Result:",a-b)
   case 'multiply':
       print("Result:",a*b)
   case 'divide':
       if b!=0:
           print("Result:",a/b)
       else:
           print("It can't divisible by zero.")
   case _:
       print("invalid choice.")
    