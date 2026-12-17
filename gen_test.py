import random

names = ["alex", "maria", "ivan", "dmitry", "elena", "sergey", "anna", "maxim", "olga", "artem", "nikita", "kate"]
tags = ["dev", "pro", "smm", "art", "code", "top", "vip", "1337", "99", "official", "work", "best"]
domains = ["gmail.com", "mail.ru", "yandex.ru", "bk.ru", "outlook.com", "list.ru"]
statuses = ["active", "premium", "valid", "banned", "invalid"]
separators = [":", ";", " | ", " "]

lines = []

for i in range(1, 501):
    # Каждая 15-я строка — пустая для проверки фильтрации
    if i % 15 == 0:
        lines.append("   ")
        continue

    # Каждая 10-я строка — дубликат предыдущей
    if i % 10 == 0 and lines:
        lines.append(lines[-1])
        continue

    user_id = 100000 + i
    name = random.choice(names)
    tag = random.choice(tags)
    username = f"{'@' if random.random() > 0.5 else ''}{name}_{tag}{random.randint(1, 99)}"
    email = f"{name}.{tag}{i}@{random.choice(domains)}"
    status = random.choice(statuses)
    sep = random.choice(separators)

    row = f"{user_id}{sep}{username}{sep}{email}{sep}{status}"
    # Добавляем случайные пробелы по краям для проверки .strip()
    if random.random() > 0.7:
        row = f"   {row}   "

    lines.append(row)

with open("base.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(lines))

print("[+] Файл base.txt на 500 строк успешно создан!")
