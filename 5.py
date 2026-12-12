import string

print("Введите текст (пустая строка — конец ввода):")

word_count = {}
while True:
    line = input()
    if line == "":
        break
    for word in line.lower().split():
        word = word.strip(string.punctuation)
        if word:
            word_count[word] = word_count.get(word, 0) + 1

print(f"Статистика слов: {word_count}")
