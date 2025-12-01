import sys

sys.stdout.reconfigure(encoding='utf-8')

def hanoi(n, source, target, auxiliary, state):
    if n == 1:
        disk = state[source].pop()
        state[target].append(disk)
        print(f"Перемістити диск з {source} на {target}: {disk}")
        print(f"Проміжний стан: {state}")
        return

    # переміщуємо n-1 дисків на допоміжний стрижень
    hanoi(n - 1, source, auxiliary, target, state)
    
    # переміщуємо найбільший диск на цільовий стрижень
    disk = state[source].pop()
    state[target].append(disk)
    print(f"Перемістити диск з {source} на {target}: {disk}")
    print(f"Проміжний стан: {state}")
    
    # переміщуємо n-1 дисків з допоміжного на цільовий
    hanoi(n - 1, auxiliary, target, source, state)

def main():
    try:
        n = int(input("Введіть кількість дисків: "))
    except ValueError:
        print("Будь ласка, введіть ціле число.")
        return

    state = {
        'A': list(range(n, 0, -1)),
        'B': [],
        'C': []
    }
    
    print(f"Початковий стан: {state}")
    
    hanoi(n, 'A', 'C', 'B', state)
    
    print(f"Кінцевий стан: {state}")

if __name__ == "__main__":
    main()
