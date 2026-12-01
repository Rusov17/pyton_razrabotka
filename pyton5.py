name = input("Введите имя: ").strip()
age = input("Введите возраст: ").strip()

if not name or not age:
    print("Заполни все поля!")
elif not age.isdigit():
    print("Возраст должен быть числом!")
else:
    #Обработка данных
    
    name_formatted = name.capitalize()
    
    age_int = int(age)
    
    
    login = f"{name_formatted[0].lower()}.{age}"
    
   
    if age_int < 14:
        status = "Слишком молод"
    elif 14 <= age_int <= 17:
        status = "регистрация С ограничениями"
    else:
        status = "Полный доступ"
    
   
    has_a = "есть" if "а" in name_formatted.lower() else "нет"

    #Вывод красивого отчёта
   
    print(f"Имя:         {name_formatted:<12}")
    print(f"Возраст:     {age:<12}")
    print(f"Логин:       {login:<12}")
    print(f"Статус:      {status:<12}")
    print(f'Буква «а»:   {has_a}')