ANKETA_FILE = "anketa.txt"
OK_FILE = "ok.txt"
ERRORS_FILE = "errors.txt"

print("Bye Bey World!")
print("hello world!")

def normalize_fio(raw):
    """Возвращает нормализованное ФИО или None, если слов меньше двух."""
    words = raw.split()
    if len(words) < 2:
        return None
    return " ".join(w.capitalize() for w in words)

def check_mail(raw):
    """Возвращает почту в нижнем регистре или None."""
    mail = raw.strip().lower()
    if mail.count("@") != 1:
        return None
    local, domain = mail.split("@")
    if not local or not domain:
        return None
    if "." not in domain:
        return None
    if domain.startswith(".") or domain.endswith("."):
        return None
    return mail

def check_phone(raw):
    """Возвращает телефон вида +7 (XXX) ***-**-XX или None."""
    digits = "".join(ch for ch in raw if ch.isdigit())
    if len(digits) != 11:
        return None
    if digits[0] not in "78":
        return None
    return f"+7 ({digits[1:4]}) ***-**-{digits[-2:]}"

def check_group(raw):
    g = raw.replace(" ", "").lower()
    return g if g else None

def parse_line(line):
    """
    Разбирает строку анкеты.
    Возвращает (anketa, None) при успехе или (None, причина) при браке.
    """
    fields = [p.strip() for p in line.split(";")]
    if len(fields) != 4:
        return None, f"полей не четыре, а {len(fields)}"
    raw_fio, raw_mail, raw_phone, raw_group = fields

    fio = normalize_fio(raw_fio)
    if fio is None:
        return None, f"в ФИО меньше двух слов: {raw_fio}"

    mail = check_mail(raw_mail)
    if mail is None:
        return None, f"почта неверная: {raw_mail}"

    phone = check_phone(raw_phone)
    if phone is None:
        return None, f"телефон неверный: {raw_phone}"

    group = check_group(raw_group)
    if group is None:
        return None, "пустая группа"

    return {
        "fio": fio,
        "mail": mail,
        "phone": phone,
        "group": group,
    }, None

def shorten(text, width):
    return text if len(text) <= width else text[:width - 1] + "…"

def print_table(records):
    header = f"{'№':>3}  {'ФИО':<27} {'Почта':<21} {'Телефон':<20} {'Группа':<8}"
    print(header)
    print("-" * len(header))
    for i, a in enumerate(records, 1):
        print(f"{i:>3}  {shorten(a['fio'], 27):<27} "
              f"{shorten(a['mail'], 21):<21} "
              f"{a['phone']:<20} {a['group']:<8}")
    print("-" * len(header))

def print_errors(errors):
    print(f"\nОтклонено строк: {len(errors)}")
    for lineno, line, reason in errors:
        print(f"  строка {lineno}: {reason}")
        print(f"      {line}")

def print_stats(total, accepted, errors, groups):
    print(f"\nВсего строк в файле: {total}")
    print(f"Принято: {len(accepted)} | Отклонено: {len(errors)}")
    print("\nПо группам:")
    for g in sorted(groups):
        print(f"  {g:<8} {groups[g]}")

def save_results(accepted, errors):
    with open(OK_FILE, "w", encoding="utf-8") as f:
        for a in accepted:
            f.write(f"{a['fio']};{a['mail']};{a['phone']};{a['group']}\n")
    with open(ERRORS_FILE, "w", encoding="utf-8") as f:
        for lineno, line, reason in errors:
            f.write(f"строка {lineno}: {reason}\n  {line}\n")

def main():
    try:
        with open(ANKETA_FILE, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        print(f"Файл {ANKETA_FILE} не найден")
        return

    accepted = []
    errors = []
    total = 0

    for lineno, line in enumerate(lines, 1):
        raw = line.rstrip("\n")
        if not raw.strip():
            continue
        total += 1
        anketa, reason = parse_line(raw)
        if anketa:
            accepted.append(anketa)
        else:
            errors.append((lineno, raw, reason))

    accepted.sort(key=lambda a: a["fio"])

    print_table(accepted)
    print_errors(errors)

    groups = {}
    for a in accepted:
        groups[a["group"]] = groups.get(a["group"], 0) + 1

    print_stats(total, accepted, errors, groups)

    save_results(accepted, errors)
    print(f"\nСохранено: {OK_FILE} и {ERRORS_FILE}")

if __name__ == "__main__":
    main()