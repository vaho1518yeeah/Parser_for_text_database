import random

"""Генерато текстового txt файла для теста"""

DOMAINS = ["gmail.com", "mail.ru", "yandex.ru", "rambler.ru", "outlook.com", "yahoo.com", "bk.ru"]
URLS = ["https://steampowered.com", "https://discord.com", "https://github.com", "https://epicgames.com"]
NAMES = ["alex", "ivan", "dmitry", "max", "sergey", "anna", "elena", "pro_gamer", "dev_user", "trader"]
PASSWORDS = ["Qwerty123!", "Pass2026#", "Admin999", "SuperSecret1", "12345678a", "MyPass_77"]

def generate_test_file(filename: str = "test_dirty_base.txt", total_lines: int = 5000):
    lines = []

    for i in range(total_lines):
        choice = random.random()
        name = f"{random.choice(NAMES)}{random.randint(10, 9999)}"
        domain = random.choice(DOMAINS)
        pwd = random.choice(PASSWORDS)

        if choice < 0.10:
            # 10% пустых строк или мусора без разделителя
            lines.append("" if random.random() < 0.7 else f"broken_line_{i}")
        elif choice < 0.35:
            # 25% строк формата url:login:pass с лишними пробелами
            url = random.choice(URLS)
            lines.append(f"  {url}:{name}@{domain}:{pwd}  ")
        elif choice < 0.50:
            # 15% строк с разделителем ';' вместо ':'
            lines.append(f"{name}@{domain};{pwd}")
        else:
            # 50% обычных строк mail:pass / login:pass
            lines.append(f"{name}@{domain}:{pwd}")

    # Добавляем 15% намеренных дубликатов для проверки дедупликации
    duplicates = random.sample([l for l in lines if l.strip()], k=int(total_lines * 0.15))
    lines.extend(duplicates)
    random.shuffle(lines)

    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"[✓] Файл '{filename}' успешно создан! Всего строк: {len(lines)}")

if __name__ == "__main__":
    generate_test_file()
