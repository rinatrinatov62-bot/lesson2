# def sum_num(*args):
#     return sum(args)
# print(sum_num(1,2,3))

# def total(*args):
#     return sum(len(s) for s in args)
# print(total('привет', 'мир'))

# def get_min(*nums):
#     return min(nums)
# print(get_min(4, 7, 2, 9))

# def square_list(*args):
#     return [x**2 for x in args]
# print(square_list(1, 2, 3))

# def print_kwargs(**kwargs):
#     for k, v in kwargs.items():
#         print(f"{k}: {v}")
# print_kwargs(name="Alex", age=20)

# def count_kwargs(**kwargs):
#     return len(kwargs)
# print(count_kwargs(a=1, b=2))

# def check_password(**kwargs):
#     if "password" in kwargs:
#         print("Пароль принят")
#     else:
#         print("Пароль не найден")
# check_password(user="admin", password="1234")
# check_password(user="admin")

# def numeric_values(**kwargs):
#     return [v for v in kwargs.values() if isinstance(v, (int, float))]
# print(numeric_values(a=1, b="text", c=3.5))  # [1, 3.5]

# def greet(**kwargs):
#     if "name" in kwargs:
#         print(f"Привет, {kwargs['name']}!")
# greet(name="Иван")
# greet(age=10)

# def args_kwargs(*args, **kwargs):
#     print("Сумма args:", sum(args))
#     print("Ключи kwargs:", list(kwargs.keys()))
# args_kwargs(1, 2, 3, a=10, b=20)

# def count_args_kwargs(*args, **kwargs):
#     return {"args_count": len(args), "kwargs_count": len(kwargs)}
# print(count_args_kwargs(1, 2, a=3, b=4))

# sq = lambda x: x**2
# print(sq(5))

# ad = lambda a, b: a + b
# print(ad(3, 7))

# ev = lambda n: n % 2 == 0
# print(ev(4))

# lc = lambda s: s[-1]
# print(lc("Привет"))

# m10 = lambda n: n * 10
# print(m10(6))

# f1 = lambda *a: sum(a)
# print(f1(1,2,3,4))

# f2 = lambda *a: sum(len(x) for x in a)
# print(f2("hi","test"))

# f3 = lambda *a: min(a)
# print(f3(5,3,9,1))

# f4 = lambda *a: tuple(dict.fromkeys(a))
# print(f4(1,2,2,3,4,4))

# f5 = lambda *a: [x**2 for x in a]
# print(f5(1,2,3))

# f6 = lambda **k: [print(f"{x}: {y}") for x,y in k.items()]
# f6(a=1,b=2)

# f7 = lambda **k: len(k)
# print(f7(a=1,b=2,c=3))

# f8 = lambda **k: print("Пароль принят") if "password" in k else print("Пароль не найден")
# f8(user="max",password="123")
# f8(user="max")

# f9 = lambda **k: [v for v in k.values() if isinstance(v,(int,float))]
# print(f9(a=1,b="no",c=3.5))

# f10 = lambda **k: print(f"Привет, {k['name']}!") if "name" in k else None
# f10(name="Вася")

# f11 = lambda *a, **k: (print(sum(a)), print(list(k.keys())))
# f11(1,2,3,x=10,y=20)

# f12 = lambda *a, **k: {"args_count": len(a), "kwargs_count": len(k)}
# print(f12(1,2,3,a=4,b=5))

# f13 = lambda *a: max(a)
# print(f13(5,10,3))

# f14 = lambda **k: [k[x] for x in sorted(k.keys())]
# print(f14(b=2,a=1,c=3))

# f15 = lambda *a: [x for x in a if x % 2 == 0]
# print(f15(1,2,3,4,5,6))
