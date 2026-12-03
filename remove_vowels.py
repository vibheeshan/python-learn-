text = input("Enter a sentence: ")
result = "".join(ch for ch in text if ch.lower() not in "aeiou")
print("Without vowels:", result)