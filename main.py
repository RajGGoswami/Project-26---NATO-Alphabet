# Day 26 - NATO Alphabet
# This program converts a user-entered word into its NATO phonetic alphabet equivalent

import pandas as pd

# Load the NATO phonetic alphabet data from CSV
# The CSV maps each letter to its corresponding NATO code word
nato_data = pd.read_csv("nato_phonetic_alphabet.csv")

# Create a dictionary for fast lookup:
# Example: {"A": "Alfa", "B": "Bravo"}
# This enables constant-time conversion from letter to phonetic code
nato_dict = {
    row.letter: row.code
    for (index, row) in nato_data.iterrows()
}


def generate_phonetic():
    """
    Prompts the user for a word and converts each letter
    into its NATO phonetic alphabet equivalent.
    """

    # Take user input and normalize it to uppercase
    # This ensures it matches the dictionary keys
    user_word = input("Enter a word: ").upper()

    try:
        # Convert each letter in the word to its NATO code
        # List comprehension keeps the logic concise and readable
        nato_code_list = [nato_dict[letter] for letter in user_word]

    except KeyError:
        # Handles cases where the input contains non-alphabet characters
        # Prevents the program from crashing and re-prompts the user
        print("Sorry, only letters in the alphabet please.")
        generate_phonetic()

    else:
        # Only executes if no exception occurs
        # Displays the final NATO phonetic translation
        print(nato_code_list)


# Start the program
generate_phonetic()
