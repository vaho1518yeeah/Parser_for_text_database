from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
import csv
from colorama import Fore, init

init(autoreset=True)

headers = ["ID", "username", "email", "status"]

def save_to_txt(rows, filename):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write(" | ".join(headers) + "\n" + "-" * 50 + "\n")
            for row in rows:
                f.write(" | ".join(map(str, row)) + "\n")
            with open(f"cleaned_{filename}", "w", encoding="utf-8") as e:
                e.write("\n".join(f))
                print(Fore.GREEN + f"База сохранена в cleaned{filename}.txt")
    except Exception as e:
        print(Fore.RED + f"Произошла непредвиденная ошибка: {e}")
    return    

def save_to_csv(rows, filename):
    try:
        with open(filename, "w", newline="", encoding="utf-8-sig") as f:
            writer = csv.writer(f, delimiter=";")
            writer.writerow(headers)
            writer.writerows(rows)
            print(Fore.GREEN + f"База данных сохранена в cleaned_{filename}.csv")
    except Exception as e:
        print(Fore.RED + f"Произошла непревиденная ошибка: {e}")
    return

def save_to_excel(rows, filename):
    try:
        wb = Workbook()
        ws = wb.active
        ws.title = "База данных"
        
        ws.append(headers)
        header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
        header_font = Font(bold=True, color="FFFFFF")
        for cell in ws[1]:
            cell.fill = header_fill
            cell.font = header_font
            cell.alignment = Alignment(horizontal="center")
            
        for row in rows:
            ws.append(row)
            
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = ws.dimensions
        for col in ws.columns:
            max_len = max(len(str(cell.value or "")) for cell in col)
            ws.column_dimensions[col[0].column_letter].width = min(max_len + 4, 45)
            
        wb.save(filename)
        print(Fore.GREEN + f"База данных сохранена в cleaned_{filename}.xlsx")
    except Exception as e:
        print(Fore.RED + f"Произошла непредвиденная ошибка: {e}")
    return