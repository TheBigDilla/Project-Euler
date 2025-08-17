#How many Sundays fell on the first of the month during the twentieth century (1 Jan 1901 to 31 Dec 2000)?

def main():
    print(first_sundays())
    
def first_sundays():
    
    weekdays = ["mo", "di", "mi", "do", "fr", "sa", "so"]
    sunday = 6
    monday = 0
    
    count_first_sundays = 0
    
    #1 Jan 1900, Monday
    start_day = monday
    days_since_start = 0
    
    #1 Jan 1901
    days_since_start += 365

    for year in range(1901, 2000+1):
        year_split_in_months = leap_year(year)
        
        for month in year_split_in_months:
            
            if days_since_start % 7 == sunday:
                count_first_sundays += 1
                
            days_since_start += month
            
    
    return count_first_sundays


def leap_year(year):
    
    #check if leap year
    if (year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)):
        days_in_month = [31, 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    #no leap year
    else:
        days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    
    return days_in_month
        

if __name__ == "__main__":
    main()
    