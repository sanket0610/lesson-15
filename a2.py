def add(a,b):
    return a+b

def sub(a,b):
    return a-b

def mul(a,b):
    return a*b

def div(a,b):
    return a/b

ch=int(input("ENTER 1 FOR ADDITION, 2 FOR SUBTRACTION, 3 FOR MULTIPLICATION, AND 4 FOR DIVISION "))
a=int(input("ENTER FIRST NUMBER "))
b=int(input("ENTER SECOND NUMBER "))
if ch==1:
    print("SUM:",add(a,b))
elif ch==2:
    print("DIFFERENCE:",sub(a,b))
elif ch==3:
    print("PRODUCT:",mul(a,b))
elif ch==4:
    print("QUOTIENT:",div(a,b))
else:
    print("INVALID CHOICE")
    
