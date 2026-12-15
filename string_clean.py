raw = "   hello world   "

print("Original:", repr(raw))
print("Strip:", repr(raw.strip()))
print("Title case:", raw.strip().title())
print("Remove spaces:", raw.replace(" ", ""))