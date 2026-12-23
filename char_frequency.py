text = input("Enter a word: ").lower()

counts = {}
for ch in text:
    if ch.isalpha():
        counts[ch] = counts.get(ch, 0) + 1

for ch, n in sorted(counts.items()):
    print(f"{ch}: {n}")