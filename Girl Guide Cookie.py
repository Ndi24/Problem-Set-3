# PROG1700 - Problem Set 3
# Didi Ezurike
# November 29, 2026

# This program prints a list of all girl guides and their prizes

# Function to get a list of girl guides and number of cookies they sold
def get_guides_and_sales():
    guides = []
    cookie_boxes_sold = []

    # Input of number of total girl guides
    number_of_guides = int(input("Enter the number of guides selling cookies: "))

    # Loop to get guide names and number of boxes sold
    for x in range(number_of_guides):
        name = input(f"\nEnter the name of the guide#{x + 1}: ")
        guides.append(name)

        boxes = int(input(f"Enter the number of boxes sold by {name}: "))
        cookie_boxes_sold.append(boxes)

    return guides, cookie_boxes_sold

# Function to calculate the average amount of boxes sold
def calculate_average(cookie_boxes_sold):
    total = sum(cookie_boxes_sold)
    average = total / len(cookie_boxes_sold)
    return average

# Function to assign prizes
def assign_prizes(guides, cookie_boxes_sold, average):
    highest_sold_box_amount = max(cookie_boxes_sold)

    # Output
    print("\nGuide\t\tPrizes Won:")
    print("-" * 80)

    # Loop to determine if a guide gets a prize and which prize, if any
    for x in range(len(guides)):
        if cookie_boxes_sold[x] == 0:
            prize = ""

        elif cookie_boxes_sold[x] == highest_sold_box_amount:
            prize = "Trip to Girl Guide Jamboree in Aruba!"

        elif cookie_boxes_sold[x] > average:
            prize = "Super Seller Badge"

        else:
            prize = "Left over cookies"

        print(f"{guides[x]:<16}- {prize}")


# Main
# Getting guies names and amount of boxes sold
guides, cookie_boxes_sold = get_guides_and_sales()

#Calculating average
average_box_sold = calculate_average(cookie_boxes_sold)

# Output of average
print("\nThe average number of boxes sold by each guide was {:.1f}".format(average_box_sold))

# Out of guide and prize
assign_prizes(guides, cookie_boxes_sold, average_box_sold)
