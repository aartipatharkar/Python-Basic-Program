'''
age=20
if age >18:
    print("Adult")
else:
    print("Minor")

name=input("Enter your name:-")
print("Hello",name+"!")


name=input("Enter Your Name:- ")
age=int(input("Enter your age:- "))
Roll_no=int(input("Enter your roll no:- "))
clas=input("Enter your current class:- ")
print("This is you personal information:- ",name,age,Roll_no,clas)



first_no=float(input("Enter 1stt number:-"))
second_no=float(input("Enter 2nd number:-"))
add=first_no+second_no
sub=first_no-second_no
multiplication=first_no*second_no
division=first_no/second_no
print("Addition:-",add)
print("Subtraction:-",sub)
print("Multiplication:-",multiplication)
print("Division:-",division)




name=input("Enter Your Name:- ")
age=(input("Enter your name:- "))
print(name + age)



first_no=float(input("Enter 1stt number:-"))
second_no=float(input("Enter 2nd number:-"))
a=input("enter your operation:-")
if(a=="+"):
    z=first_no+second_no
    print("Add:",z)
elif(a=="-"):
    z=first_no-second_no
    print("Sub:",z)
elif(a=="*"):
    z=first_no*second_no
    print("Mul:",z)
elif(a=="/"):
    z=first_no/second_no
    print("division:",z)
else:
    print("Wrong")



#Area of rectangle
len=float(input("Enter len:-"))
width=float(input("Enter breadth:-"))
area=len*width
print("Area of Reactangle:-",area)


#Even or odd
num=int(input("Enter a number:-"))
if num%2==0:
    print("Num is even:-",num)
else:
    print("Num is odd",num)


#ask user number  and tell if number is positive,negative and zero
num=int(input("Enter a number:-"))
if (num>0):
    print("Number is positive")
elif (num<0):
    print("Number is negative")
else:
    print("Number is zero")



# ask birth year and print current age

birth_yr=int(input("Enter Birth Year:-"))
current_yr=int(input("Enter current  Year:-"))
current_age=current_yr-birth_yr
print("Your current age is:-",current_age)


# voting eligibiltity
age=int(input("Enter a age:-"))
if age>18:
    print("Eligible for voting")
else:
    print("Not eligible for voting")



#temperature converter(celsius to fahrenheit)
c=int(input("Enter a temperature:-"))
f=(c*1.8)+32
print("Temperature to fahrenheit convert:-",f)





#ATM simulation
bal=5000
s=input("Enter your service:-")
if (s=="d"):
    amt=int(input("Enter amt to deposit:"))
    t1=bal+amt
    print("Amount Deposited",t1)
elif (s=="w"):
    w_amt=int(input("Enter amt to withdraw:"))
    r=bal-w_amt
    print("Withdraw amount:-",r)
elif (s=="t"):
    t_amt=int(input("Enter amt to transfer:"))
    r1=bal-t_amt
    print(f"Withdraw amount {r1}")
else:
    print("transaction failed")



#ATM simulation
bal=5000
s=input("Enter your service:-")
if (s=="d"):
    amt=int(input("Enter amt to deposit:"))
    t1=bal+amt
    print("Amount Deposited",t1)
elif (s=="w"):
    w_amt=int(input("Enter amt to withdraw:"))
    if w_amt <= bal:
        bal -= w_amt
        print("Withdrawn Successfully. Remaining Balance:", bal)
    else:
        print("Insufficient balance.")
elif (s=="t"):
    t_amt=int(input("Enter amt to transfer:"))
    if w_amt <= bal:
         bal -= t_amt
         print("Withdrawn Successfully. Remaining Balance:", bal)
    else:
        print("Insufficient balance.")
else:
    print("transaction failed")




a=int(input("Enter 1st number:"))
b=int(input("Enter 2nd number:"))
op=int(input("\n1:Addition \n2:Subtraction \n3:Multiplication \n4:Division \n:"))
if op==1:
    add=a+b
    print(f"Addition is {add}")
elif op==2:
    sub=a-b
    print(f"Subtraction is {sub}")
elif op==3:
    mul=a*b
    print(f" Multiplication is {mul}")
elif op==4:
    division=a/b
    print(f"Division is {division}")
else:
    print("Wrong input")


#discount model
age=float(input("Enter age:-"))
if age>70:
    print(f"100% concession")
elif age<=10:
    print(f"50% concession")
elif age<70:
    gender = input("Enter gender \n1: Male \n2: Female\n: ")
    if gender == "1":
            print("No concession")
    elif gender == "2":
            print("50% concession")
    else:
        print("Invalid gender input")

'''
'''
age = float(input("Enter age: "))
if age > 70:
    print("100% concession")
elif age <= 10 or input("Enter gender \n1: Male \n2: Female \n: ") == "2":
    print("50% concession")
else:
    print("No concession")


'''



#prime numbers
def prime():
    num=int(input("Enter a number: "))
    for i in range(2,num):
        if num%i==0:
            print(f" {num} is not prime")
            break
    else:
            print(f" {num} is prime")
    

prime()

























