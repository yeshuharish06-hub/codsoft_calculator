a=int(input("Enter First number: "))
b=int(input("Enter Second number: "))

print("Available operations")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")
print("5.Modulus")

user_choice=input("Enter a operation: ")

if(user_choice== "Add"):
    print("a+b =", a+b)
elif(user_choice== "Subtract"):
    print("a-b =",a-b)
elif(user_choice== "Multiply"):
    print("axb =",a*b)
elif(user_choice=="Divide"):
    print("a/b =",a/b)
elif(user_choice=="Modulus"):
    print("a%b =",a%b)
else:
    print("Invalid operation")



