# Project-26---NATO-Alphabet

This project converts any user-entered word into its NATO phonetic alphabet representation using data loaded from a CSV file.

It demonstrates:

File I/O with CSV data

Dictionary comprehensions

Error handling with try / except

Recursive function calls for input validation

Clean separation of data and logic

**How It Works**

The NATO alphabet is loaded from a CSV file into a dictionary.

The user enters a word.

Each letter is converted into its NATO code word.

If invalid characters are entered, the user is prompted again.

The final phonetic list is displayed.

**Example Output**

Enter a word: raj

['Romeo', 'Alfa', 'Juliett']

**File Structure**

├── main.py                      # User input handling and NATO conversion logic

├── nato_phonetic_alphabet.csv   # Source data mapping letters to NATO code words

**Concepts Practiced**

CSV data processing with Pandas

Dictionary creation from DataFrames

Exception handling (KeyError)

Recursion for retry logic

Clean, readable Python design
