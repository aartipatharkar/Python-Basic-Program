'''
#Even or Odd counter
i=1
for x in range(100):
    if x % 2 == 0:
        print("even")
    else:
        print("odd")
    print(x)

i=1
even=0
odd=0
for i in range(1,100):
    if i%2==0:
        print("even number",even)
        even +=1
    else:
        print("odd number",odd)
        odd +=1



n = int(input("Enter the value of n: "))
even= 0
odd= 0
for i in range(1, n + 1):
    if i % 2 == 0:
        even += 1
    else:
        odd += 1
print(f"Even numbers count: {even}")
print(f"Odd numbers count: {odd}")


#sum of multiples 3 or 5(1-100)
sum = 0
for i in range(1, 101):
    if i % 3 == 0 or i % 5 == 0:
        sum += i
print("Sum of multiples of 3 or 5 from 1 to 100:", sum)


#prime number checker

n=int(input("Enter the value: "))
for i  in range(2,101):
    if i%n==0:
        print("Prime numbers")
    else:
        print("Not prime")
    break





#calculate sum of first N natural numbers

n=int(input("Enter the value n: "))
sum=0
for i in range(1,n+1):
    sum +=i
print("The sum of the first", n," natural numbers is:", sum)
   


#check if number is positive,negative or zero

n=int(input("Enter the number:-"))
if n>0:
    print(f"Positive number {n}")
elif n==0:
    print(f"value is zero {n}")
else:
    print(f"Negative number {n}")



#Multiplication table of a number


n=int(input("Enter the value n: "))
for i in range(1,11):
    print(f"{n} * {i} = {n * i}")



#count vowels in word
count=0
v="aeiou"
word=(input("Enter word: "))
for c in word:
    if c in v:
        count +=1
print("Vowels in word",count)   


#pattern

rows=0
cols=0
for i in range(rows,5):
    for j in range(cols+1,5):
        print("*" ,end=" ")
    print()



#pattern triangle

for  i in range(5,0,-1):
    print("*" *i)



#pattern triangle

for  i in range(0,6,+1):
    print("*" *i)


#
for  i in range(1,6,+1):
    print(str(i)*i)


a=1
for i in range(6):
    for j in range(i):
        print(a,end=" ")
        a+=1
    print(" ")




'''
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
            break

    return prime()


'''

with open("cse.txt","w+") as f:
    f.write("Hello,Aarti Patharkar!\n")
    f.write("This will overwrite the content.")

content = f.read()
print(content)


























