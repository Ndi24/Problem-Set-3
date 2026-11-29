# PROG1700 - Problem Set 3
# Didi Ezurike
# November 26, 2026

# This program removes all desired letters from any user-entered sentence or phrase.

#Function to remve desired letters from a phrase
def remove_letters(user_phrase, letters):
    redacted_phrase = ""
    count = 0

    #loop to go through each character in phrase and check if in list of characters to remove
    for character in user_phrase:
        if character.lower() in letters:
            redacted_phrase += "_"
            count += 1
        else:
            redacted_phrase += character
    return redacted_phrase, count


# Main program
while True:

    # user input
    user_phrase = input("\n\nType a phrase (or quit to exit program): ")

    # Check to quit program
    if user_phrase.lower() == "quit":
        print("Program ended.")
        break

    # Request letter to remove from user and make into list
    letters_to_remove = input("\nType a comma-separated list of letters to redact: ")
    letters = letters_to_remove.lower().replace(" ", "").split(",")

    # Redact user phrase
    redacted_phrase, count = remove_letters(user_phrase, letters)

    # Output
    print("Number of letters redacted: " + str(count))
    print("Redacted phrase: " + redacted_phrase)
    
   


    
