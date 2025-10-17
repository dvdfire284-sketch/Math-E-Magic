from sympy import *

x, y = symbols('x, y')

equa = expand(sympify(input("U = "))) 

dudx = diff(equa,x)
d2udx2 = diff(dudx,x)

dudy = diff(equa,y)
neg_dudy = -1 * dudy
d2udy2 = diff(dudy,y)

print("According to Harmonic functions, for a function to be harmonic; \n(d²U/dx² + d²U/dy² = 0)")
print("U =",equa,"\ndU/dx =",dudx,"    d²U/dx² =",d2udx2,"\ndU/dy =",dudy,"    d²U/dy² =",d2udy2)

if d2udx2 + d2udy2 == 0:
    print("The equation is harmonic and regular")
    print("From Cauchy Riemann's Equation:\ndu/dx = dv/dy or -du/dy = dv/dx, Hence;\n du/dx = dv/dy =",dudx,"\n-du/dy = dv/dx =",neg_dudy)
    dvdy = dudx
    v = integrate(dvdy,y)
    h = Function('h')(x)
    C = symbols('C')
    v_x = v + h
    dv_dx = diff(v_x,x) 
    
    h_prime = simplify(neg_dudy - dv_dx)
    h_x = integrate(h_prime,x)
    h_x = solve(h_x,h)[0]
    h_x = h_x + C
    
    v_final = expand(v_x.subs(h,h_x))
    print("V =",v_final)
    
    
else:
    print("The equation is not analytical")


