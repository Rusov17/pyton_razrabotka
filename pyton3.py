name = input("Введите имя: ").strip()

if not name:
    print("Имя не может быть пустым!")
else:
    
    print({name.capitalize()})
    print({name.upper()})
    print({name.lower()})
    print({len(name)})
    print({name[::-1]})