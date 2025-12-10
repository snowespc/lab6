# Файл: chmod_analyzer.py
# Автор: Ннчик
# Вариант: 11

def run():
    print("--- Анализатор прав (chmod) ---")
    val = input("Введите число (например, 777): ")
    
    perms = {
        '0': '---', '1': '--x', '2': '-w-', '3': '-wx',
        '4': 'r--', '5': 'r-x', '6': 'rw-', '7': 'rwx'
    }
    
    try:
        res = ""
        for digit in val:
            res += perms[digit]
        print(f"Права доступа: {res}")
    except:
        print("Ошибка: вводите только цифры 0-7")

if __name__ == "__main__":
    run()