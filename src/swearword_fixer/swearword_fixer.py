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
def swearword_fixer (word_used):
    """First checks if the character requirements are met, then
    strips the word, then replaces each vowel with it's own unique censor."""
    if len(word_used) != 4:
        print("Not allowed.")
    else:
        word_used = word_used.strip()
        word_used.replace(" ", "")
        word_used = word_used.replace("u", "^")
        word_used = word_used.replace("U", "^")
        word_used = word_used.replace("a", "@")
        word_used = word_used.replace("A", "@")
        word_used = word_used.replace("o", "*")
        word_used = word_used.replace("O", "*")
        word_used = word_used.replace("i", "!")
        word_used = word_used.replace("I", "^")
        word_used = word_used.replace("e", "#")
        word_used = word_used.replace("E", "#")
        print(word_used)

user_word = input("4 letter word please: ")
swearword_fixer(user_word)

"""if __name__ == "__main__":
    print("Feel free to call and test your function here.")
    
    Sample tests:
    fixed = swearword_fixer("idea")
    print(fixed)
    """