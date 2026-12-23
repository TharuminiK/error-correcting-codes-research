import numpy as np

# Field F7
p = 7
omega = 3 #prime root of unity in F7
N = 6

# DFT Matrix F6
F = np.zeros((N, N), dtype=int)

for i in range(N):
    for j in range(N):
        F[i, j] = pow(omega, i*j, p)

print("DFT Matrix F6:")
print(F)

# Inverse DFT Matrix
Finv = np.zeros((N, N), dtype=int)

for i in range(N):
    for j in range(N):
        Finv[i, j] = (6 * pow(5, i*j, p)) % p

print("\nInverse Matrix:")
print(Finv)

# Message COLUMN matrix
m = np.array([
    [1],
    [2],
    [3],
    [0],
    [0],
    [0]
])

print("\nMessage m:")
print(m)

# Encode
# c = F * m
c = (F @ m) % p

print("\nCodeword c:")
print(c)

# Recover using inverse
m_recovered = (Finv @ c) % p

print("\nRecovered Message:")
print(m_recovered)

# Add an error
r = c.copy()

# error at position 4
r[3,0] = (r[3,0] + 3) % p

print("\nReceived r:")
print(r)

# Syndrome Matrix
# Using last 3 rows of F as parity check matrix H
H = np.array([
    [1,6,1,6,1,6],
    [1,4,2,1,4,2],
    [1,5,4,6,2,3]
])

print("\nParity Matrix H:")
print(H)

# Syndrome
# s = H * r
s = (H @ r) % p

print("\nSyndrome s:")
print(s)