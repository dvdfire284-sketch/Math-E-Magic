# We start by calling the sympy library and all variables we are using, which include cos and sin incase we're given a trig function
from sympy import *
print("This code helps check if an equation is analytical using Cauchy Riemann's Equation. First of all;")

x, y  = symbols('x, y',real=True)
z = symbols('z')

w = sympify(input("W = "))
# Since our input is in terms of W = F(z), we substitute z = x + Iy
w = w.subs(z,x + y*I)

# Then we expand
j = simplify(expand(w)) 

print("When expanded, W =",j)


# And get coefficients of Real and Imaginary
u = expand(re(w))
v = expand(im(w))

print("The real part 'U' is =",u,"\nAnd the imaginary part 'V' is =",v)
print("Cauchy Riemann's equation states that: du/dx = dv/dy or -du/dy = dv/dx")

# We solve for du/dx, -du/dy, dv/dx and dv/dy respectfully
dudx = expand(diff(u,x))
dudy = expand(diff(u,y))
neg_dudy = -1*dudy
dvdx = expand(diff(v,x))
dvdy = expand(diff(v,y))
print("du/dx =",dudx,"\n-du/dy =",neg_dudy,"\ndv/dx =",dvdx,"\ndv/dy =",dvdy)
print("From Cauchy Riemann's equation:")

# Finally we equate them according to Cauchy Riemann's Equation to check if it is analytical or not
if dudx - dvdy == 0 and neg_dudy - dvdx == 0:
    print("The equation is analytical")
else:
    print("The eqaution is not analytical")