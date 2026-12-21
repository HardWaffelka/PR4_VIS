text = input("Текст: ")
vowels = set("аеёиоуыэюяaeiouy")
consonants = set("бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxz")
v = c = d = o = 0
for ch in text.lower():
    if ch in vowels:
        v += 1
    elif ch in consonants:
        c += 1
    elif ch.isdigit():
        d += 1
    else:
        o += 1
print(f"гласных: {v}")
print(f"согласных: {c}")
print(f"цифр: {d}")
print(f"прочих: {o}")