from fractions import Fraction
a=Fraction(int(input("Ingrese a: ")))
b=Fraction(int(input("Ingrese b: ")))
c=Fraction(int(input("Ingrese c: ")))
x1=((-b)+((b**2)-4*a*c)**Fraction(1, 2))/(2*a)
x2=((-b)-((b**2)-4*a*c)**Fraction(1, 2))/(2*a)
print("x1 es"+str(x1))
print("x2 es", x2)