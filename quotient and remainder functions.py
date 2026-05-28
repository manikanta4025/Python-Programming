def my_function(n1,n2):
    if n2==0:
        return "error! quotient and remainder not possible"
    else:
        quo=n1/n2
        rem=n1%n2
        return f"quotient ={quo}\nremainder ={rem}"
n1=int(input("enter the dividend value:"))
n2=int(input("enter the divisior value:"))
print(my_function(n1,n2))