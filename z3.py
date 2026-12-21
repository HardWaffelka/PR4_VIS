raw = input("ФИО: ")
parts = raw.split()
if len(parts) < 2:
    print("Ошибка: нужно хотя бы фамилия и имя")
else:
    fam = parts[0].capitalize()
    initials = "".join(p[0].upper() + "." for p in parts[1:])
    print(f"{fam} {initials}")