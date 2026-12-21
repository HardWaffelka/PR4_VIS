raw = input("Телефон: ")
digits = "".join(ch for ch in raw if ch.isdigit())
if len(digits) != 11:
    print(f"Ошибка: нужно 11 цифр, получено {len(digits)}")
else:
    print(f"+7 ({digits[1:4]}) ***-**-{digits[-2:]}")