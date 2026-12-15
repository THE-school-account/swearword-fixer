"""
Fix Four Letter Word
by me
TODO: READ the README for more specific details
    * Define the following function:
        + swearword_fixer: replace all vowels in a four-letter word with corresponding symbols
        + see the readme for more details
    * Run pytest `pytest`
"""



# Define function
def swearword_fixer (word):
    """First checks if the character requirements are met, then
    strips the word, then replaces each vowel with it's own unique censor."""
    if len(word) != 4:
        print("Not allowed.")
    else:
        word = word.strip()
        word.replace(" ", "")
        word = word.replace("u", "^")
        word = word.replace("U", "^")
        word = word.replace("a", "@")
        word = word.replace("A", "@")
        word = word.replace("o", "*")
        word = word.replace("O", "*")
        word = word.replace("i", "!")
        word = word.replace("I", "^")
        word = word.replace("e", "#")
        word = word.replace("E", "#")
        print(word)


user_word = input("4 letter word please: ")
swearword_fixer(user_word)

"""if __name__ == "__main__":
    print("Feel free to call and test your function here.")
    
    Sample tests:
    fixed = swearword_fixer("idea")
    print(fixed)
    """