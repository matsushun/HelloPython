# Define Fibonacci number (recursion version)
def Fibo(n):
    if n == 1:
        return 1
    elif n == 2:
        return 1
    else:
        return Fibo(n-1) + Fibo(n-2)

import sys
if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python Fibo.py <Max num.>")
        sys.exit(1)

    N = int(sys.argv[1])
    if (N < 1):
        print("Max num. should be greater than 1")
        sys.exit(1)

    for i in range(1,N+1):
        print(f"{i} : {Fibo(i)}")