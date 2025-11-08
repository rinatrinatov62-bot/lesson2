#nm = int(input())
# print(nm)

gh = "2 + 3"  
Spisok = (gh.split(sep=None))
print(Spisok)  
i=0
numbers = []
for a in Spisok:
    if isinstance(a, int):
        b = int(a)
        numbers.append(b)
    else:
        operation = a
        # b = int(a)
    i=i+1
    print(a)
    

print(numbers)