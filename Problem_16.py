#find the sum of the digits of 2^1000

def main():
    print(sum_digits(1000))
    
    
def sum_digits(exponent):
    result = 2 ** exponent
    digits = list(str(result))
    print(digits)
    sum = 0
    
    for digit in digits:
        sum += int(digit)
    
    return sum
    
    
if __name__ == '__main__':
    main()