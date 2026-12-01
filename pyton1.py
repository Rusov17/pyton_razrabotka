name = input("Введите имя: ").strip()
age = input("Введите возраст: ").strip()

if not name or not age:
    print("Заполни все поля!")

elif not age.isdigit():
    print("Возраст должен быть числом!")
else:
  
    print(f"Имя: {name}")
    print(f"Возраст: {age}")