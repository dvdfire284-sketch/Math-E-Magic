from sympy import *
from statistics import *
from math import floor
def Quadratic():
    '''Quadratic equation collects coefficients and solve using formular method'''
    print("With a question of this form 'ax^2 + bx + c',What are the values of ")
    a = int(input("a : "))
    b = int(input("b : "))
    c = int(input("c : "))
    x1 = ((-b)+((((b**2)-(4*a*c))**(1/2))/(2*a)))
    x2 = ((-b)-((((b**2)-(4*a*c))**(1/2))/(2*a)))
    print("The two values of x are",x1,"and",x2)
    
    
def Algebra():
    '''Simulteneous equation is solved using by getting coefficients and using cramer's rule'''
   
    x, y = symbols('x, y')
    equation1 = sympify(input("Write equation I(a1x ± b1y ± c1): "))
    equation2 = sympify(input("Write equation II(a2x ± b2y ± c2): "))
      
    x_value = solve(equation1, x)[0]
    y_value = simplify(equation2.subs(x,x_value))
    yval = solve(y_value, y)[0]
    xval = simplify(x_value.subs(y, yval))
    print("The value of x =",float(xval),"\nThe value of y =",float(yval))
    
def Triangle():
    '''Using our basic idea of the area of a triangle in terms of base and height'''
    print("When you're asked to find the area of a triangle that has a base and height.\nWhat are the values of ")
    base = int(input("Base : "))
    height = int(input("Height : "))
    area = (1/2)*(base*height)
    print("The area of the triangle is",area)
    
    
def statistics():
    '''It encompasses both measure of central tendency and dispersion'''
    print("Here we deal with different statistical subjects such as mean, median, mode and range")
    num = int(input("How many datas are you deaing with?: "))
    L = []
    #This part of your code coverts it to a list in order to effectively work with it
    for j in range(num):
        data = int(input("Enter the number?: "))
        L.append(data)
    L.sort()
    print(L)    
    stat= input("Now that we are done with listing out our data, what will you like to find\
        \n1. Mean\
            \n2. Median\
                \n3 Mode\
                    \n4. Range\
                        \n5. Standard deviation\
                            \n6. Variance\n\
                                ")
    if stat == "1":
        '''If you decide to find the mean of the given data
        The code calculates the sum of all the elements in the list and divide it by their number'''
        mean = sum(L)/len(L)
        print("The mean of those set of datas is",mean)
    elif stat == "2":
        #For the median, it takes two instances 
        if num%2 == 0:
            #1. when the number of data is even, and we have two median values
            mid_1 = floor(num/2)
            mid_2 = floor(((num/2)+1)) 
            median =(L[mid_1-1] + L[mid_2-1])/2
            print("The  median of the given set of data is",int(median))
        else:
            #2. When the number od data is odd and have one median value
            mid_position = floor((num+1)/2)
            median = L[mid_position-1]
            print("The  median of the given set of data is",int(median))
    elif stat == "3":
        # When solving for the mode, we first of all arrange our data without repetition and the finding the frequency of each data
        x = list(dict.fromkeys(L))
        y = []
        count = 0
        for j in range(len(x)):
            y.append(L.count(x[j]))
        print("The numbers are",x,"\nThe frequencies are",y,)
        mode = multimode(L)
        print("The mode of the given data is",mode)
    elif stat == "4":
        # Range is found by subtracting the highest valued number from the lowest valued number
        Range = max(L) - min(L)
        print("The range of the set of data is",Range)
    elif stat == "5":
        # For easier assessment, we call the standard deviation function from the statistics module
        standard_deviation = stdev(L)
        print("The standard deviation of the given set of datas is",standard_deviation)
    elif stat == "6":
        # For easier assessment, we call the variance function from the statistics module
        Variance = variance(L)
        print("The variance of the given data is",Variance)
        


def Calculus():
    # This part solves CALCULUS
    print("This part helps in solving problems on Differentiation and Integration")
    x = symbols('x')
    
    # This part  gets the input
    equation_input = input("What is the equation?: ")
    equation = sympify(equation_input)

    calc_type = input("1. Differentiate\n2. Integrate\nChoose: ")

    if calc_type == "1":
        derivative = diff(equation, x)
        print(f"The derivative of {equation} is {derivative}")

    elif calc_type == "2":
        advance_integrate = input("Integrate:\n1. Without boundaries\n2. With boundaries\nChoose: ")

        if advance_integrate == "1":
            integral = integrate(equation, x)
            print(f"The integral of {equation} is {integral}")

        elif advance_integrate == "2":
            try:
                x1 = float(input("What is the initial value?: "))
                x2 = float(input("What is the final value?: "))
                definite_integral = integrate(equation, (x, x1, x2))
                print(f"The definite integral of {equation} from {x1} to {x2} is {definite_integral}")
            except ValueError:
                print("Invalid input! Please enter numbers.")
                
                
def Complex_Function():
    x, y  = symbols('x, y',real=True)
    z = symbols('z')
    funcs = input("What complex function operation are you doing?\n1. mapping of Z-plane on W-plane\n2. Cauchy-Riemann equation\n3. Harmonic function\n")
    if funcs == "1":
        x, y  = symbols('x, y',real=True)
        z = symbols('z')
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
        
    elif funcs == "2":
        print("This code helps check if an equation is analytical using Cauchy Riemann's Equation. First of all;")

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
            
    elif funcs == "3":
        print("This part of the code helps to find if an equation is harmonic and if so, finds the conjugate")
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
            
    else:
        print("Invalid input")

        
        
   
    
#Welcome inscription    
print("MATH-E-MAGIC - Where mathematics meets programming\nThis shows how programming can be related to solving mathematics related problems which includes\
    \n1. Quadratic equations\
        \n2. Simultaneous equation\
            \n3. Area of a triangle\
                \n4. Statistics\
                    \n5. Calculus\
                        \n6. Complex Function")
select = input("What are you starting with?: ")#Select what branch of mathematics you want help with

'''Any selection made redirects you to the funtion that solves it'''
if select == "1":
    Quadratic()
elif select == "2":
    Algebra()

elif select == "3":
    Triangle()
    
elif select == "4":
    statistics()
    
elif select == "5":
    Calculus()
    
elif select == "6":
    Complex_Function()
    