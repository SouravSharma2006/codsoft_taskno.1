num1=int(input("enter the value of num1="))                        # TAKING FIRST INPUT FROM USER
num2=int(input("enter the value of num2="))                        #TAKING SECOND INPUT FROM USER
OPERATION=input("enter the operation to be performed = ")          #TAKING OPERATION TO BE PERPHORMED BETWEEN TWO INPUTS
match OPERATION:
 case "+":
  print(num1,"+",num2,"=",num1+num2)
 case "-":
  print(num1,"-",num2,"=",num1-num2)
 case "*":
  print(num1,"*",num2,"=",num1*num2)
 case "/":
   print(num1,"/",num2,"=",num1/num2)
 case _:
  print("error")