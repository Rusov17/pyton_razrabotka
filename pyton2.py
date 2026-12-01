name = input("Введите имя: ").strip()

if not name:
    print("Имя не может быть пустым!")
else:
    
    print(f"Имя с большой буквы: {name.capitalize()}")
    print(f"Имя большими буквами: {name.upper()}")
    print(f"Имя маленькими буквами: {name.lower()}")
    print(f"Количество букв в имени: {len(name)}")
    print(f"Имя наоборот: {name[::-1]}")