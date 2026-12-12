text = "Samuel Jackson"

char_count = {}
for char in text.lower():
    char_count[char] = char_count.get(char, 0) + 1

print(char_count)

