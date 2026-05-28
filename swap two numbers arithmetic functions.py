def my_function(n1,n2):
    n1=n1+n2
    n2=n1-n2
    n1=n1-n2
    return f"after swapping first number ={n1}\nafter swapping second number ={n2}"
n1=int(input("enter the first number:"))
n2=int(input("enter the second number:"))
print("before swapping first number =",n1)
print("before swapping second number =",n2)
print(my_function(n1,n2))