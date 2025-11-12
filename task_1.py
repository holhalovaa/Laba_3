class Counter:
    
    def __init__(self, start_value=0):
        self.value = start_value
    
    def increment(self, step=1):
        self.value += step
        print(f"Увеличили на {step}. Текущее значение: {self.value}")
    
    def decrement(self, step=1):
        self.value -= step
        print(f"Уменьшили на {step}. Текущее значение: {self.value}")
    
    def get_value(self):
        return self.value


print(" УПРАВЛЕНИЕ СЧЁТЧИКОМ ")
start = int(input("Введите начальное значение счётчика: "))
counter = Counter(start)

while True:
    print("\nВыберите действие:")
    print("1 - Увеличить")
    print("2 - Уменьшить") 
    print("3 - Показать текущее значение")
    print("0 - Выход")
    
    choice = input("Ваш выбор: ")
    
    if choice == "1":
        step = int(input("На сколько увеличить? "))
        counter.increment(step)
    elif choice == "2":
        step = int(input("На сколько уменьшить? "))
        counter.decrement(step)
    elif choice == "3":
        print(f"Текущее значение: {counter.get_value()}")
    elif choice == "0":
        print("Программа завершена!")
        break
    else:
        print("Неверный выбор!")