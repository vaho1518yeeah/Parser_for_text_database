import os
import re
import exporter
from colorama import init, Fore

init(autoreset=True)


def parse_row(line):
    parts = [p.strip() for p in re.split(r"[:;,|\s]+", line) if p.strip()]
    user_id, username, email, status = "Нет", "Нет", "Нет", "Онлайн"

    for part in parts:
        if "@" in part and "." in part.split("@")[-1]:
            email = part
        elif part.isdigit():
            user_id = part
        elif part.lower() in ("active", "banned", "valid", "invalid", "premium"):
            status = part
        else:
            username = part if part.startswith("@") else f"@{part}"

    return [user_id, username, email, status]


def parser_for_textDB():
    file_name = input(Fore.GREEN + "Напишите название файла: ").strip()

    if not os.path.isfile(file_name):
        print(Fore.RED + f"Файл '{file_name}' не найден в директории!")
        return

    save_type = input("Под каким расширением сохранять БД? (txt, csv или xlsx): ").strip().lower().lstrip(".")
    if save_type not in ("txt", "csv", "xlsx"):
        print(Fore.RED + "Неверный формат! Введите txt, csv или xlsx.")
        return

    try:
        with open(file_name, "r", encoding="utf-8", errors="ignore") as f:
            raw_lines = f.readlines()

        # Чистим пробелы и убираем дубли (исправлено: перебираем raw_lines, а не имя файла)
        cleaned = [line.strip() for line in raw_lines if line.strip()]
        unique_lines = list(dict.fromkeys(cleaned))

        removed = len(raw_lines) - len(unique_lines)
        print(Fore.YELLOW + f"Исходных строк: {len(raw_lines)}")
        print(Fore.YELLOW + f"Осталось строк: {len(unique_lines)} (Удалено {removed} мусорных/дублей)")

        # Подготавливаем структурированные данные и сохраняем через твой модуль exporter
        structured_rows = [parse_row(line) for line in unique_lines]
        base_out_name = f"cleaned_{os.path.splitext(file_name)[0]}"

        if save_type == "txt":
            exporter.save_to_txt(structured_rows, f"{base_out_name}.txt")
        elif save_type == "csv":
            exporter.save_to_csv(structured_rows, f"{base_out_name}.csv")
        elif save_type == "xlsx":
            exporter.save_to_excel(structured_rows, f"{base_out_name}.xlsx")

    except Exception as e:
        print(Fore.RED + f"[-] Произошла ошибка при обработке файла: {e}")
        return

    # Сортировка по доменам почт (вынесена из блока except)
    choice = str(input("\nОтсортировать базу данных по доменам почт в папку? (y или n): ").strip().lower())
    if choice == "y":
        try:
            domains = {}
            for line in unique_lines:
                # Ищем email в любой части строки (независимо от разделителя)
                for part in re.split(r"[:;,|\s]+", line):
                    if "@" in part and "." in part.split("@")[-1]:
                        domain = part.split("@", 1)[1].lower()
                        domains.setdefault(domain, []).append(line)
                        break

            if not domains:
                print(Fore.RED + "[-] Строк формата email не найдено.")
                return

            os.makedirs("sorted_domain", exist_ok=True)
            for domain, lines in domains.items():
                safe_name = domain.replace("/", "_").replace("\\", "_")
                with open(f"sorted_domain/{safe_name}.txt", "w", encoding="utf-8") as f:
                    f.write("\n".join(lines))

            print(Fore.GREEN + f"[+] Домены успешно сохранены в папку sorted_domain/ ({len(domains)} шт.)")

        except Exception as e:
            print(Fore.RED + f"[-] Произошла ошибка при сортировке доменов: {e}")
            
    elif choice == "n":
        pass

if __name__ == "__main__":
    parser_for_textDB()
    end = input("Нажмите любую клавишу чтобы выйти")

        
        