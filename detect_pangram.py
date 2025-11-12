def is_pangram(st):
    alphabet = set("abcdefghijklmnopqrstuvwxyz")
    letters = set(st.lower()) # convert to lowercase and take unique characters

    return alphabet.issubset(letters) # Can also use alphabet <= letters for subset

print(is_pangram("The quick brown fox jumps over the lazy dog."))