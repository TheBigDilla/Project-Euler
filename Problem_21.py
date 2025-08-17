# Evaluate the sum of all the amicable numbers under 10.000
# alle Teiler der Zahl a summiert
# #d(a) = d(b); a != b


def main():

    amicable = amicable_numbers(10000)
    print(amicable)
    
    sum_amicable = sum(amicable)
    print(sum_amicable)
    
    
def amicable_numbers(endnumber):
    amicable = []


    for a in range(200,endnumber+1):
        if a in amicable:
            continue
        
        b = divisor_sum(a)
        
        if (a == divisor_sum(b) and a != b):
            amicable.append(a)
            amicable.append(b)

    
    return amicable
    
    
def divisor_sum(num):
    
    sum = 0
    
    for i in range(1,num):
        if num % i == 0:
            sum += i
            
    return sum
    
    
def sum(array_num):
    
    sum = 0
    
    for num in array_num:
        sum += num
    
    return sum


if __name__ == "__main__":
    main()
    