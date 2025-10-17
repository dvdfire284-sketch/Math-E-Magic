import sympy as sp

# Define the matrix
A = sp.Matrix([[4, 2],
               [1, 3]])

# Eigenvalues
eigenvals = A.eigenvals()
print("Eigenvalues:", eigenvals)

# Eigenvectors
eigenvects = A.eigenvects()
print("\nEigenvectors:")
for val, mult, vects in eigenvects:
    print(f"λ = {val}")
    for v in vects:
        print(f"  {v}")
