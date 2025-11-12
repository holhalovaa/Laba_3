class DatabaseConnection:
    
    _instance = None
    _connection_count = 0
    _max_connections = 3
    _connected_users = []
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    def connect_user(self, user_name):
        if self._connection_count < self._max_connections:
            self._connection_count += 1
            self._connected_users.append(user_name)
            print(f"Пользователь {user_name} подключен. Всего подключений: {self._connection_count}")
            return True
        else:
            print(f"Ошибка: превышено максимальное количество подключений ({self._max_connections})")
            return False
    
    def disconnect_user(self, user_name):
        if user_name in self._connected_users:
            self._connection_count -= 1
            self._connected_users.remove(user_name)
            print(f"Пользователь {user_name} отключен. Осталось подключений: {self._connection_count}")
        else:
            print(f"Ошибка: пользователь {user_name} не найден в списке подключенных")
    
    def get_connection_info(self):
        return f"Активных подключений: {self._connection_count}/{self._max_connections}"
    
    def show_connected_users(self):
        if self._connected_users:
            print("Подключенные пользователи:")
            for user in self._connected_users:
                print(f"  - {user}")
        else:
            print("Нет подключенных пользователей")


print("УПРАВЛЕНИЕ ПОДКЛЮЧЕНИЯМИ К БАЗЕ ДАННЫХ")
db = DatabaseConnection()

while True:
    print(f"\n{db.get_connection_info()}")
    print("\nДоступные действия:")
    print("1 - Подключить пользователя")
    print("2 - Отключить пользователя")
    print("3 - Показать подключенных пользователей")
    print("0 - Выход")
    
    choice = input("Ваш выбор: ")
    
    if choice == "1":
        user_name = input("Введите имя пользователя: ")
        db.connect_user(user_name)
    
    elif choice == "2":
        user_name = input("Введите имя пользователя для отключения: ")
        db.disconnect_user(user_name)
    
    elif choice == "3":
        db.show_connected_users()
    
    elif choice == "0":
        print("Завершение работы.")
        break
    
    else:
        print("Неверный выбор.")