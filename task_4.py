class User:
    
    def __init__(self):
        self._name = "Гость"
        self._age = 0
    
    @property
    def name(self):
        return self._name
    
    @name.setter
    def name(self, new_name):
        if len(new_name) >= 2:
            self._name = new_name
            print(f"Имя изменено на: {new_name}")
        else:
            print("Ошибка: имя должно быть не менее 2 символов!")
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, new_age):
        if 0 <= new_age <= 150:
            self._age = new_age
            print(f"Возраст изменен на: {new_age}")
        else:
            print("Ошибка: возраст должен быть от 0 до 150!")


print("ПРОФИЛЬ ПОЛЬЗОВАТЕЛЯ")
user = User()

while True:
    print(f"\nТекущий профиль:")
    print(f"Имя: {user.name}")
    print(f"Возраст: {user.age}")
    
    print("\nДоступные действия:")
    print("1 - Изменить имя")
    print("2 - Изменить возраст") 
    print("0 - Выход")
    
    choice = input("Ваш выбор: ")
    
    if choice == "1":
        name = input("Введите новое имя: ")
        user.name = name
    
    elif choice == "2":
        try:
            age = int(input("Введите новый возраст: "))
            user.age = age
        except ValueError:
            print("Ошибка: введите целое число!")
    
    elif choice == "0":
        print("Выход из программы.")
        break
    
    else:
        print("Неверный выбор. Попробуйте снова.")