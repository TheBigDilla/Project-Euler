#find sum of all primes < 2.000.000

import sympy

def main():
    
    print(sum_primfactors(2_000_000))


def sum_primfactors(limit):
    sum = 0
    
    for prim in range(1,limit):
        if sympy.isprime(prim):
            sum += prim
            
    return sum

    
if __name__ == '__main__':
    main()