# p=61, q=53
phi = (61-1)*(53-1)
d = pow(17, -1, phi)
m = pow(855, d, 3233)
print("Recovered plaintext:", m)
