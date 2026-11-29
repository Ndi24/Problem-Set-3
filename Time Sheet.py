# PROG1700 - Problem Set 3
# Didi Ezurike
# November 26, 2026

#This program accepts the number of hours worked on each of five work days from the user, 
# then displays different information calculated about those entries as output. 

# Function to collect the hours worked each day
def get_hours():

    hours = []
    days = ["1", "2", "3", "4", "5"]

    for day in days:
        daily_hours = float(input(f"Enter the hours worked on Day #{day}: "))
        hours.append(daily_hours)

    return hours

# Function to calculate the total hours worked
def total_hours_calculation(hours):
    return sum(hours)

# Function to calculate average hours worked
def average_hours_calculation(hours):
    return sum(hours) / len(hours)

# Function to find the day with the most hours worked
def day_most_hours(hours):
    days = ["1", "2", "3", "4", "5"]
    highest_hours = max(hours)
    
    print("The most hours worked was on:")

    for y in range(len(hours)):
        if hours[y] == highest_hours:
            print("Day #" + days[y] +" when you worked " + str(int(highest_hours)) + " hours.")

# Function to display days that has insuffcient hours
def days_with_insuffcient_hours(hours):
    days = ["1", "2", "3", "4", "5"]
    print("Days you slacked off (i.e. worked less than 7 hours):")

    for y in range(len(hours)):
        if hours[y] < 7:
            print(f"Day #{days[y]}: {int(hours[y])} hours ")


# User input of daily hours
weekly_hours = get_hours()

print("----------------------------------------------------------------------")

# Display day with most hours
day_most_hours(weekly_hours)

print("----------------------------------------------------------------------")

# Display total hours
total_hours = total_hours_calculation(weekly_hours)
print("The total number of hours worked was: " + str(int(total_hours)))

#Display average hours
average_hours = average_hours_calculation(weekly_hours)
print("The average number of hours worked each day was: " + str(average_hours))

print("----------------------------------------------------------------------")

# Display days with insufficient hours
days_with_insuffcient_hours(weekly_hours)
