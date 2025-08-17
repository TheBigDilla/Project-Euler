# A number is called abundant if the sum of its proper divisors is more than n
# eg 12: 1+ 2+ 3+ 4+ 6 = 16 > 12
# Find the sum of all the positive integers which cannot be written as the sum of two abundant numbers
# upper limit 28123

import math

def main():
    abundant = sum_abundant_numbers(28123)
    print(abundant)
    
#find all abundant numbers
#find all numbers that are the sum of two abundant numbers
#subtract the number from sum of all numbers
#because its faster to find the number that are the sum of abundant numbers and subraction from all numbers

#find all abundant numbers
def sum_abundant_numbers(end_number):
    abundant_list = []
    abundant_set = set()
    sum_non_abundant = int(end_number*(end_number+1)/2)
    
    for num in range(11,end_number+1):
        if is_abundant(num):
            abundant_list.append(num)
            abundant_set.add(num)
        
        if (sum_of_two_abundant_num(num, abundant_list, abundant_set)):
            sum_non_abundant -= num

            
    return sum_non_abundant

        
#check if number is abundant        
def is_abundant(number):
    sum = 1 
    for i in range(2, int(math.sqrt(number)+1)):
        if number % i == 0:
            if (i == (number / i)):
                sum += i
            else :
                sum += (i + number//i)
    
    if sum > number:
        return True
    else:
        return False
            
def sum_of_two_abundant_num(number, abundant_list, abundant_set):

    for i in abundant_list:
        if (i > number):
            return False
            
        if (number - i) in abundant_set:
            return True
    
    return False

if __name__ == "__main__":
    main()
    