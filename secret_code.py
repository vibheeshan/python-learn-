# secret_code.py
message = input("Enter a message: ")
shifted = "".join(chr(ord(ch) + 1) if ch.isalpha() else ch for ch in message)

print("Coded:", shifted)