#Find the sum of the digits in the number 100!

def main():
    print(factorial_sum(100))
    
def factorial_sum(fact):
    
    factorial = 1
    digit_sum = 0
    
    for i in range(2, fact+1):
        factorial *= i
        
    for digit in list(str(factorial)):
        digit_sum += int(digit)
    
    return digit_sum

if __name__ == "__main__":
    main()
    