def my_function(n1,n2):
    if n2==0:
        return "error! modulo division not possible"
    else:
        moddiv=n1%n2
        return f"modulo division two numbers ={moddiv}"
n1=int(input("enter the first number:"))
n2=int(input("enter the second number:"))
print(my_function(n1,n2))