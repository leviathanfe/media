num1=int(input("digite o primeiro número:"))
num2=int(input("digite o segundo número:"))
num3=int(input("digite o terceiro número:"))
if num1>10 and num2>10 and num3>10:
    print("error")
else:
    nota=num1+num2+num3
    nota=nota/3
    print("sua média é:",nota)