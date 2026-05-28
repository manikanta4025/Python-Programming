def my_function(s,s1):
    if s==s1:
        return "palindrome"
    else:
        return "not palindrome"
s=input("enter the string:")
s1=s[::-1]
print(my_function(s,s1))