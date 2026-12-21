lines = ["Первая строка", "Вторая строка", "Третья строка"]
with open("demo.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
count = 0
with open("demo.txt", "r", encoding="utf-8") as f:
    for i, line in enumerate(f, 1):
        text = line.rstrip("\n")
        if text:
            print(f"{i} {text}")
            count += 1
print(f"Всего строк: {count}")