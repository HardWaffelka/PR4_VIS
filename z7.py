name = input("Имя файла: ")
try:
    with open(name, "r", encoding="utf-8") as f:
        lines = f.readlines()
except FileNotFoundError:
    print(f"Файл {name} не найден")
else:
    total = 0.0
    nums = 0
    junk = 0
    for line in lines:
        s = line.strip()
        if not s:
            continue
        try:
            total += float(s)
            nums += 1
        except ValueError:
            print(f"  пропущено: {s}")
            junk += 1
    print(f"Сумма: {total}")
    print(f"Чисел: {nums} | мусора: {junk}")