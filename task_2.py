class Iterator:
    
    def __init__(self, start, end):
        self.current = start
        self.end = end
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current > self.end:
            print("Введены некорректные данные!")
            raise StopIteration
        else:
            self.current += 1
            return self.current - 1


print(" ГЕНЕРАТОР ПОСЛЕДОВАТЕЛЬНОСТИ ")
start = int(input("Введите начальное число: "))
end = int(input("Введите конечное число: "))

print(f"\nПоследовательность от {start} до {end}:")
my_iterator = Iterator(start, end)

for number in my_iterator:
    print(number, end=" ")
print()