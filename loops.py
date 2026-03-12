num1=5 

while num1<=15:
    print(num1)
    num1+=2
    
num2=50

while num2>=0:
    print(num2)
    num2-=5
    
secret=7
guess=8


while guess!=secret:
    guess=int(input("Enter the number"))
    if guess == secret:
        print("correct")
    else:
        print("Try again")
        
cars=["Mercedes","Volvo","BMW","Mazda","Subaru"]
