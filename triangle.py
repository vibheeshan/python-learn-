
import math

a = int(input("Enter a: "))
b = int(input("Enter b: "))
c = int(input("Enter c: "))

if a+b <= c or a+c <= b or b+c <= a:
    print("Area: 0.000")
else:
    s = (a+b+c)/2

    area = math.sqrt(s*(s-a)*(s-b)*(s-c))

    area = int(area*1000)/1000

    print("Area:", format(area, ".3f"))
