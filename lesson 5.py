# def shout(text):
#     return text.upper()
# print(shout("привет"))

def whisper(text):
    return text.lower()
print(whisper("HELLO"))

def first_letter(text):
    return text[0]
print(first_letter('Hello'))

def reverse(text):
    return text[::-1]
print(reverse("Привет"))

def count_a(text):
    return text.count("а")
print(count_a("ааааааааааааа"))

def count_to(n):
    for _ in range(0, n):   
        print(count_to())