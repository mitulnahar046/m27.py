print("=========================")
print("binary swap exchanger")
print("=========================")

a=12
b=232
print("before a =", a)
print("before b =", b)
a=a+b
b=a-b
a=a-b
print("after a = " ,a)
print("after b = " ,b)

x=23
y=56

print("numbers begore XOR swap")
print("Before x = ", x)
print("before y =", y)
x = x ^ y
y = y ^ x
x = x ^ y
print("after x = ", x)
print("after y = ", y)

number=7
print("Left shifts doubles the number ")
print("original number",number)
print(number,"<<1 = ",number << 1)
print(number,"<<2 = ",number <<2)
print(number,"<<3 = ",number << 3)
print(number,"<<4 = ",number << 4)

num1= -12
num2= 45
print("num1 = " , num1)
print("num2 = " ,num2)
if(num1 < 0) ^ (num2 < 0):
    print("the numbers have different sign")
else:
    print("the numbers have same sign")


divisor = 12
divident = 21
quotient = 0
remainder = divident
while remainder >= divisor:
    remainder = remainder - divisor
    quotient = quotient + 1
print("divisor: ", divisor)
print("divident: ", divident)
print("Quotient: " ,quotient)
print("remainder: ",remainder)

