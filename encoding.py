# creating a function that accepts two inputs
def polynomials(m, g): 

    # Result polynomial length
    result = [0] * (len(m) + len(g) - 1)

    # Multiply every term
    for i in range(len(m)):
        for j in range(len(g)):

            # Multiply coefficients
            product = m[i] * g[j]

            # Add modulo-2 using XOR
            result[i + j] ^= product

    return result


# Message polynomial
m = [1,0,1]

# Generator polynomial
g = [1,1]

# Encode
c = polynomials(m, g)

print("Codeword:", c)
    