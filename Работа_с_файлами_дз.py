# 1
with open('data.txt', 'r', encoding='utf-8') as f:
    print(f.readline())

# 2
with open('text.txt', 'r', encoding='utf-8') as f:
    print(f.readline())
    print(f.readline())
    print(f.readline())

# 3
with open('storyi.txt', 'r', encoding='utf-8') as f:
    print(f.read())

# 4
with open('notes.txt', 'r', encoding='utf-8') as f:
    print(len(f.readlines()))

# 5
with open('words.txt', 'r', encoding='utf-8') as f:
    for line in f:
        print(line.strip())

# 6
with open('data.txt', 'r', encoding='utf-8') as f:
    for i, line in enumerate(f, 1):
        print(f"{i}: {line.strip()}")

# 7
with open('words.txt', 'r', encoding='utf-8') as f:
    words = f.read().split()
    print(max(words, key=len))

# 8
with open('text.txt', 'r', encoding='utf-8') as f:
    print(len(f.read()))

# 9
with open('messages.txt', 'r', encoding='utf-8') as f:
    for line in f:
        if 'привет' in line.lower():
           