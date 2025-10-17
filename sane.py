from sympy import *
x, y = symbols('x, y', real=True)
z = symbols('z or Z',real=True)
print("Here we are given our equation on the Z-plane in the form(z = x + Iy) and our transformation equation (w = f(z) = u + Iv)\
    \nThecodes find the value of the real part of W-plane 'U' and the imaginary value 'V' ")
xvalue = int(input("What is the value of x: "))
yvalue = int(input("What is the value of y: "))
w = sympify(input("W = "))
z = x + I*y
z_val = z.subs({x:xvalue, y:yvalue})
print("Z =",z_val)
w = w.subs('z',z)
w_value = simplify(w.subs({x:xvalue, y:yvalue}))
print("W =",w_value)

U = re(w_value)
V = im(w_value)



print("U =",U,"\nV =",V)