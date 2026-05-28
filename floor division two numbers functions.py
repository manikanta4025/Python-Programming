def my_function(n1,n2):
    if n2==0:
        return "error! floor division not possible"
    else:
        flrdiv=n1//n2
        return f"foor division two numbers ={flrdiv}"
n1=int(input("enter the first number:"))
n2=int(input("enter the second number:"))
print(my_function(n1,n2))