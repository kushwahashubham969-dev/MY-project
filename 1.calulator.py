class Calulator:
    def add (self , a, b):
        return a+b 
    def sub (self , a, b):
    
        return a-b
    def mult (self,a,b):  
        return a*b
    def divid(self,a,b):
        if b == 0:
            print("it is unabel to divid ")
        else:
            return a/b

calualte=Calulator()         
print("simple opps calulator")

while True:

     num1=float(input("enter your first number :  "))
     op=input("enter your operator(+.-,*,/):")
     num2=float(input("enter your second number : ")) 


     if op == "+" :
        print("answer :" ,(num1+num2))
     elif op == "-" :
        print("answer : ",(num1-num2))
     elif op == "*" :
        print("answer : " ,(num1*num2))
     elif op == "/" :
        print("answer :" ,(num1/num2))
     else:
        print("invalid operator")
