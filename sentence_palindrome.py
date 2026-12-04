sentence = input("Enter a sentence: ")
cleaned = "".join(ch.lower() for ch in sentence if ch.isalnum())
if cleaned == cleaned[::-1]:
    print("Palindrome sentence!")
else:
    print("Not a palindrome sentence.")