
def main():
    
    print(big_sum())
    
def big_sum():
    sum = 0
    with open("problem13.txt","r") as file:
        for line in file:
            sum += int(line)
    
    return sum

if __name__ == '__main__':
    main()